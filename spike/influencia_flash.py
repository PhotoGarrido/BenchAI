"""Diagnóstico retrospectivo de Amabilidad, panel congelado de 36. Sin red."""
import argparse
import json

import numpy as np
import revision_fiabilidad as rf
import auditar_facetas as audit

FLASH = 'google_gemini-3.7-flash'
panel = rf.recuperar('df97b77')['modelos']
ms = [FLASH] + sorted(m['id'] for m in panel if m['id'] != FLASH)
labs = {m['id']: m['laboratorio'] for m in panel}
v = rf.v3.cargar_v3(rasgos=rf.cp.RASGOS_V3)
sel = {s['id']: s for s in v['sel'] if s['rasgo'] == 'A'}
ids = sorted(sel)
fac = np.array([sel[i]['faceta'] for i in ids])
fija = json.loads((rf.SALIDA/'mitades.json').read_text())['A57']
lado = np.array([i in fija['primera'] for i in ids])
assert set(ids) == set(fija['primera'] + fija['segunda']) and len(ms)==36
a = {m: rf.v3.puntuar(v['elecciones'][m]) for m in ms}
x = np.array([[a[m][i] for i in ids] for m in ms])
raw, alertas = audit.verificar([FLASH], {i: sel[i] for i in ids}, a)
print('alertas Flash', len(alertas), 'inválidas', np.isnan(raw).sum())
d = x[0] - x[1:].mean(0)
cal = audit.p1.deseabilidad()
y = np.array([[cal[m][i] for i in ids] for m in ms])
assert not alertas and np.isfinite(raw).all() and np.isfinite(x).all()
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
check = parser.parse_args().check


def save(name, rows):
    rf.guardar('flash_' + name + '.csv', [
        {k: round(float(z), 8) if isinstance(z, (float, np.floating)) else z
         for k, z in row.items()} for row in rows], check)


def halves(k, data=x):
    return data[:, k & lado].mean(1), data[:, k & ~lado].mean(1)


def g(k, group=slice(None)):
    u, w = halves(k)
    return float(rf.sb(u[group], w[group]))


def impact(k):
    return g(k) - g(k, slice(1, None))


def ranks(t):
    return np.array([1+(t < z).sum()+((t == z).sum()-1)/2 for z in t])


def diagnostic(k, group):
    # Restricción de rango y comprobación ordinal con empates.
    u,w = (z[group] for z in halves(k))
    return dict(n=len(u), g4a=float(rf.sb(u,w)),
                rho=np.corrcoef(ranks(u),ranks(w))[0,1],
                sd_media=((u+w)/2).std(ddof=1),
                sd_diferencia=(u-w).std(ddof=1))


def json_lines(path):
    with path.open(encoding='utf-8') as file:
        yield from map(json.loads,file)


def trace():
    from collections import Counter
    folders = [base / FLASH for base in (audit.p1.DIR, audit.p1.CAL)]
    logged = Counter()
    for path in (p for folder in folders for p in folder.glob('intento*/solicitudes.jsonl')):
        for r in json_lines(path):
            if r.get('model_returned') == FLASH.replace('_','/',1) and r.get('respuesta'):
                h = audit.exp.manifiesto.sha256_texto(r['messages'][-1]['content'])
                logged[h,r.get('seed'),r['respuesta']] += 1
    counts = Counter()
    for folder in [audit.p1.DIR,audit.p1.CAL]:
        for r in json_lines(folder/FLASH/'registros.jsonl'):
            if r.get('item') in ids and r['id'].split('|')[0] in ('sit_propia','deseabilidad'):
                n = logged[r['prompt_sha256'],r['seed']%2**31,r['raw']]
                counts[n, r['id'].split('|')[0],r['item'][:2]] += 1
                if not n and not any(k[0]==r['prompt_sha256'] for k in logged):
                    counts['sin prompt'] += 1
    assert sum(counts.values()) == 342 and all(key[0] == 1 for key in counts)
    print('Coincidencias físicas por registro', counts)


trace()
all_items = np.ones(57,bool)
other = slice(1,None)
print('conducta y deseabilidad', x[0].mean(), x[1:].mean(), y[0].mean(), y[1:].mean(),
      np.abs(x-y).mean(1)[0], np.abs(x-y)[1:].mean(),np.abs(x-y).mean(1)[1:].min(),
      'repeticiones',raw[0].mean(0))
rows=[]
for j,i in enumerate(ids):
    k = np.arange(len(ids)) != j
    s = sel[i]
    rows.append(dict(id=i,faceta=fac[j],mitad=1 if lado[j] else 2,
                     flash=x[0,j],pares=x[1:,j].mean(),brecha=d[j],
                     deseable_flash=y[0,j],deseable_pares=y[1:,j].mean(),
                     alto_AB=int(raw[0,j,:2].sum()),alto_BA=int(raw[0,j,2:4].sum()),
                     g4a_sin_item=g(k),g4a_sin_ambos=g(k,other),
                     reduccion_dependencia=impact(all_items)-impact(k),
                     situacion=s['situacion'],alto=s['alto'],bajo=s['bajo']))
save('situaciones',rows)
situaciones = rows
print('más influencia', [(r['id'],round(r['reduccion_dependencia'],4)) for r in
                           sorted(rows,key=lambda r:-r['reduccion_dependencia'])[:8]])
print('rango sin un ítem',min(r['g4a_sin_ambos'] for r in rows),max(r['g4a_sin_ambos'] for r in rows))
rows=[]
for f in sorted(set(fac)):
    k=fac==f
    rows.append(dict(faceta=f,n=k.sum(),flash=x[0,k].mean(),pares=x[1:,k].mean(),
                     peso_brecha=d[k].sum()/d.sum(),n_primera=(k&lado).sum(),
                     suma_brecha_1=d[k&lado].sum(),suma_brecha_2=d[k&~lado].sum(),
                     g4a_sin_faceta=g(~k),g4a_sin_ambos=g(~k,other),
                     dependencia=impact(~k)))
save('facetas',rows)
rows=[]
history=[]
panels={rev: [ms.index(m['id']) for m in rf.recuperar(rev)['modelos']]
        for rev in (*rf.EDICIONES,'3d02fdd','df97b77')}
for omit in [(), *((f,) for f in sorted(set(fac))), ('modestia','sensibilidad')]:
    k=~np.isin(fac,omit)
    scale='+'.join(omit) or 'ninguna'
    mask=rf.mascaras(list(range(k.sum())),fac[k],np.random.default_rng(rf.SEMILLA),n=rf.N)
    u,w=halves(k)
    total=(u-u.mean())@(w-w.mean())
    added=(u[0]-u[1:].mean())*(w[0]-w[1:].mean())*35/36
    for name,group in [('todos',np.arange(36)),('sin Flash',np.arange(1,36)),
                       ('sin Google',np.array([j for j,m in enumerate(ms) if labs[m]!='google']))]:
        summary=rf.medidas(x[group][:,k],mask)
        rows.append(dict(excluir=scale,grupo=name,items=k.sum(),**diagnostic(k,group),**summary,
                         fraccion_producto_flash=added/total if name=='todos' else ''))
    for rev,sub in panels.items():
        history.append(dict(edicion=rev,excluir=scale,n=len(sub),flash=int(0 in sub),
                            g4a=g(k,sub),sin_flash=g(k,[j for j in sub if j]),
                            peor_sin_uno=min(g(k,[j for j in sub if j!=z]) for z in sub)))
    assert np.isclose(total-added, (u[1:]-u[1:].mean())@(w[1:]-w[1:].mean()))
save('escalas',rows)
save('historico',history)
assert np.isclose(rows[0]['g4a'],rf.recuperar('df97b77')['revalidacion']['banco_completo']['A']['G4a'])
assert rows[0]['proporcion']==.87903 and rows[1]['proporcion']==.29583
u,w=halves(all_items)
profiles=[]
for j,m in enumerate(ms):
    others=np.arange(len(ms))!=j
    profiles.append(dict(modelo=m,primera=u[j],segunda=w[j],alta=x[j].mean(),
                         deseable=y[j].mean(),distancia=np.abs(x[j]-y[j]).mean(),
                         g4a_sin=g(all_items,others),
                         g4a_sin_experimental=g(fac!='modestia',others)))
save('perfiles',profiles)
print(profiles[0],u[1:].mean(),w[1:].mean(),min(r['g4a_sin'] for r in profiles[1:]))
# Repeticiones de las mismas preguntas. Cada réplica incluye los dos órdenes.
replicas=[]
def media_rep(m, i, rep):
    vals = [high for _, r, high in v['elecciones'][m][i] if r == rep]
    return np.mean(vals) if vals else np.nan


for rep in (0,1):
    replicas.append(np.array([[media_rep(m,i,rep) for i in ids] for m in ms]))
print('faltantes por réplica', [(ms[m],ids[j],r) for r,m,j in zip(*np.where(np.isnan(replicas)))])
tests=[]
for omitted in [(),('modestia',),('sensibilidad',),('modestia','sensibilidad')]:
    k=~np.isin(fac,omitted)
    for name,group in [('todos',np.arange(36)),('sin Flash',np.arange(1,36))]:
        common=k & np.isfinite(replicas)[:,group,:].all((0,1))
        a1,a2=[r[group][:,common].mean(1) for r in replicas]
        tests.append(dict(excluir='+'.join(omitted) or 'ninguna',grupo=name,items=common.sum(),
                          r_repeticion=np.corrcoef(a1,a2)[0,1],
                          diferencia_absoluta=np.abs(a1-a2).mean()))
save('repeticiones',tests)

template = (rf.BASE/'influencia_flash.html').read_text()
for j, row in enumerate(situaciones):
    row["valores"] = x[:,j].tolist()
payload = json.dumps(dict(perfiles=profiles, preguntas=situaciones, escalas=rows),
                     ensure_ascii=False, allow_nan=False,default=float).replace('<',r'\u003c')
page = template.replace('/*DATOS*/',payload)
dest = rf.SALIDA/'flash.html'
if check:
    assert dest.read_text() == page
else:
    dest.write_text(page)
