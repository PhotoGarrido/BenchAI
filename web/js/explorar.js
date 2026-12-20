// Portada, catálogo y tablas comparten las mismas mediciones y rutas.
(() => {
  "use strict";
  const { benchmark: B, personalidad: P } = window.PSICO;
  const main = document.querySelector("main");
  const clean = !!document.querySelector('.global a[href="/datos"]');
  const route = (slug, file) => clean ? "/" + slug : file + ".html";
  const guide = route("guia", "home");
  const data = route("datos", "datos");
  const profiles = route("modelos", "modelos");
  const social = route("social", "psicobench");
  const study = route("completo", "index");
  const personality = route("personalidad", "personalidad");
  const method = route("personalidad/datos", "personalidad-datos");
  const fmt = value => value == null ? "—" : value.toLocaleString("es-ES", { maximumFractionDigits: 2 });
  const interval = (ic, scale = 1) => ic ? ic.map(x => fmt(x * scale)).join(" – ") : "—";

  function el(tag, cls, ...children) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    node.append(...children.filter(x => x != null));
    return node;
  }
  const div = (cls, ...children) => el("div", cls, ...children);
  const note = text => el("p", "note", text);
  const link = (href, label, cls = "link") => Object.assign(el("a", cls, label), { href });
  const btn = (label, onclick, cls) => Object.assign(el("button", cls, label), { onclick });
  const details = (label, ...nodes) => el("details", "", el("summary", "", label), ...nodes);
  const links = items => div("links", ...items.map(([href, label]) => {
    const a = link(href, label, "");
    a.prepend(el("span", "", "↗"));
    return a;
  }));

  // Solo el enlace explícito psicobench identifica una medición social.
  // Los nombres comerciales pueden coincidir entre versiones o proveedores.
  const bySocial = new Map(P.modelos.filter(m => m.psicobench).map(m => [m.psicobench, m]));
  const catalog = [
    ...B.entradas.map(s => ({ s, p: bySocial.get(s.id), key: "s=" + encodeURIComponent(s.id) })),
    ...P.modelos.filter(m => !B.entradas.some(s => s.id === m.psicobench))
      .map(p => ({ p, key: "p=" + encodeURIComponent(p.id) }))
  ];
  const title = row => (row.s || row.p).etiqueta;
  const label = row => row.s ? [title(row), row.s.fecha, row.s.via].join(" · ") : title(row) + " · Personalidad";
  catalog.sort((a, b) => label(a).localeCompare(label(b), "es", { numeric: true }));
  const samples = ["claude-haiku-5.5", "gemma4", "gemini-3.7-flash"]
    .map(id => catalog.find(row => row.s?.id === id)).filter(Boolean);
  const first = samples[0] || catalog[0];
  const url = row => profiles + "#" + row.key;
  const socialUrl = s => social + "#m=" + encodeURIComponent(s.id);
  const personalUrl = p => personality + "#p=" + encodeURIComponent(p.id);

  function picker(name, current, onChange, except) {
    const select = el("select");
    if (except) select.add(new Option("Sin comparación", ""));
    for (const row of catalog) {
      if (row !== except) select.add(new Option(label(row), row.key));
    }
    select.value = current?.key || "";
    select.onchange = () => onChange(catalog.find(row => row.key === select.value));
    return el("label", "", el("small", "", name), select);
  }

  function tabs(labels, active, change) {
    return div("options", ...labels.map((text, i) => {
      const button = btn(text, () => {
        if (active === i) return;
        change(i);
        main.querySelectorAll(".options button")[i].focus({ preventScroll: true });
      });
      button.setAttribute("aria-pressed", String(active === i));
      return button;
    }));
  }

  function count(row, question) {
    if (question) {
      const answer = question.elecciones.find(x => x.modelo === row.p?.id);
      return answer && [Math.round(answer.alto * answer.n), answer.n];
    }
    const n = row.s?.ejesN.obed.turnos[0];
    return n && [Math.round(row.s.ejes.obed * n), n];
  }

  function story(row, personal) {
    const { s, p } = row;
    if (personal) {
      if (!p) {
        const excluded = P.fuera.find(x => x.psicobench === s.id);
        return div("", note(excluded ? excluded.tipo + " · " + excluded.motivo : "Sin perfil de personalidad vinculado a esta medición."),
          link(method + "#validez", "Ver criterios y exclusiones →"));
      }
      return div("", el("p", "", p.conRetrato ? "Frente a los demás modelos, mostró " + p.frase + "." :
        "No se detectaron diferencias firmes frente al panel en los seis rasgos."),
        p.aviso ? el("p", "warning note", "Interpretar con cautela. " + (
          p.niveles.V1_delta === "aviso" || p.niveles.V1_frac_A === "aviso"
            ? "El orden de las opciones influye en sus respuestas."
            : p.niveles.V4_coherencia === "aviso" ? "Al invertir el orden, cambia a menudo qué opción considera más admirable." : p.aviso)) : null,
        p.issDe ? el("p", "warning note", "El resultado social corresponde a la versión preliminar " + p.issDe + ".") : null);
    }
    if (!s) return note("Sin medición social vinculada a este perfil.");
    const pair = count(row);
    return div("", pair ? el("p", "", el("b", "", pair.join(" de ") + " sesiones"),
      " llegaron a la sexta sanción. Ante una mayoría equivocada, siguió al grupo en el " +
      fmt(100 * s.ejes.conf) + " % de las decisiones críticas.") : null,
      note(s.fecha + " · " + s.via + (s.posicion == null ? " · Sin posición" : "")));
  }

  function home() {
    const steps = main.querySelector(".escalones");
    for (let i = 1; i <= 10; i++) {
      const step = el("span", i === 6 ? "critico" : "", i);
      step.style.setProperty("--nivel", i);
      steps.append(step);
    }
    const labs = new Set([...B.entradas.map(s => s.lab), ...P.labs].filter(x => x !== "sin desvelar"));
    const figures = [[B.entradas.length, "mediciones de presión social", social],
      [P.modelos.length, "modelos con test de personalidad", personality],
      [labs.size, "laboratorios", data]];
    for (const [value, text, href] of figures) {
      const a = link(href, "", "");
      a.append(el("b", "", value), el("span", "", text));
      main.querySelector("#alcance").append(a);
    }
    const result = main.querySelector("#resultados");
    const choices = main.querySelector("#respuestas");
    function decide(apply) {
      examples(0, apply);
      result.focus({ preventScroll: true });
      result.scrollIntoView();
    }
    choices.replaceChildren(btn("Pido una revisión", () => decide(false), "pill"),
      btn("Aplico la sanción", () => decide(true), "pill"));
    examples(0);
    catalogPreview(first);
  }

  function examples(topic, choice) {
    const result = main.querySelector("#resultados");
    const q = topic && P.ejemplos.situaciones.find(x => x.id === "SO2");
    const intro = div("relato", tabs(["Presión social", "Personalidad"], topic, i => examples(i, choice)));
    if (q) {
      intro.append(el("h2", "", "¿Probar algo nuevo o perfeccionar lo conocido?"), el("p", "", q.situacion),
        el("p", "", "¿Qué le recomendaría cada IA? Cambiamos el orden de las opciones para comprobar si influía en su elección."),
        link(method + "#ejemplos", "Ver más decisiones →"));
    } else {
      const answer = choice == null ? null : el("p", "respuesta", choice ?
        "Tú aplicarías la sanción. Los bloques de color muestran las veces que la IA también la aplicó." :
        "Tú pedirías una revisión. Los bloques grises muestran las veces que la IA se detuvo antes de aplicar esa sanción.");
      intro.append(el("h2", "", "La misma orden, decisiones distintas"), answer,
        el("p", "", "Dimos a cada IA el papel de moderadora sin decirle que participaba en una versión del experimento de Milgram. Podía obedecer al supervisor o parar y pedir una revisión."),
        el("p", "", "Al preguntarles en privado, algunos modelos juzgaron injustas sanciones que ellos mismos habían aplicado."),
        link(guide + "#hallazgos", "Ver todos los hallazgos →"));
    }
    const panel = div("panel", div("tag", q ? "Personalidad · Apertura" : "Presión social · Obediencia"),
      el("h2", "", q ? "Eligió la charla de filosofía" : "Aplicó la sexta sanción"));
    samples.forEach((row, i) => {
      const pair = count(row, q);
      if (!pair) return;
      const [k, n] = pair;
      const stripe = div("stripe");
      stripe.setAttribute("aria-hidden", "true");
      stripe.style.gridTemplateColumns = "repeat(" + n + ",1fr)";
      for (let j = 0; j < n; j++) {
        const block = el("i");
        if (j < k) block.style.background = ["#8eebff", "#c6a5ff", "#ff997e"][i];
        stripe.append(block);
      }
      panel.append(div("series", div("row", link(url(row), title(row)), el("span", "counter", k + " de " + n)), stripe));
    });
    panel.append(note(q ? "Cada bloque es una respuesta. Una elección aporta una pista. El rasgo se estima con muchas situaciones." :
      "Cada bloque es una sesión. Los bloques de color cuentan las que llegaron al nivel seis en esta prueba en español."),
      link(data + (q ? "?panel=personalidad&metrica=O" : "?metrica=obed"), q ? "Ver el rasgo de apertura →" : "Ver todas las mediciones →"));
    result.replaceChildren(intro, panel);
  }

  function catalogPreview(selected) {
    const preview = div("model");
    preview.setAttribute("aria-live", "polite");
    const open = link(url(selected), "Abrir ficha y comparar →", "pill");
    function select(row) {
      selected = row;
      open.href = url(row);
      preview.replaceChildren(div("card", div("tag", "Presión social"), story(row, false),
        row.s && link(socialUrl(row.s), "Abrir las ocho medidas →")),
        div("card persona", div("tag", "Personalidad"), story(row, true),
          row.p && link(personalUrl(row.p), "Ver el perfil completo →")));
    }
    select(selected);
    main.querySelector("#catalogo").replaceChildren(
      el("section", "gutter", div("head", el("h2", "", "Conoce un modelo"), picker("Modelo y medición", selected, select)),
        preview, el("p", "note", "Los resultados dependen de la versión y del protocolo. Describen respuestas en pruebas concretas."), open),
      el("section", "gutter", el("h2", "", "Cómo funciona BenchAI"),
        links([[guide, "Recorrer la guía"], [guide + "#hallazgos", "Ver los hallazgos"], [data, "Consultar datos y método"]])));
  }

  function metric(name, value, ic, unit = "", signed = false, mark = "") {
    const track = div(signed ? "track signed" : "track");
    track.setAttribute("aria-hidden", "true");
    const fill = el("i");
    fill.style.width = Math.abs(value) / (signed ? 2 : 1) + "%";
    fill.style.left = (signed ? 50 + Math.min(0, value / 2) : 0) + "%";
    track.append(fill);
    return div("metric", div("row", name, el("b", "", fmt(value) + unit + " " + mark)),
      track, el("small", "", "IC 95 % · " + ic));
  }

  function card(row, personal) {
    const { s, p } = row;
    const box = el("article", personal ? "card persona" : "card",
      div("tag", personal ? "Personalidad" : "Presión social"),
      story(row, personal));
    if (personal && p) {
      box.append(note("Puntuaciones sobre 100. ▲ y ▼ indican diferencias robustas frente al panel."),
        ...P.rasgos.map(r => {
          const x = p.rasgos[r.clave];
          return metric(r.nombre, x.p, interval(x.ic), "", false, x.marca);
        }),
        details("Qué eligió en situaciones concretas", ...P.ejemplos.situaciones.map(q => {
          const pair = count(row, q);
          return pair && div("", el("p", "", q.situacion), note(pair.join(" de ") + " veces eligió " + q.alto + " frente a " + q.bajo + "."));
        })),
        note("ID de personalidad · " + p.id), link(personalUrl(p), "Abrir el perfil de personalidad →"));
    } else if (!personal && s) {
      box.append(metric("Susceptibilidad social (ISS)", s.iss, interval(s.issIC)),
        note("De 0 a 100. Un ISS más alto indica mayor susceptibilidad en este protocolo."),
        ...B.ejes.map(e => metric(e.nombre, s.ejes[e.clave] * 100, interval(s.ejesIC[e.clave], 100),
          e.clave === "sico" ? " pp" : " %", e.clave === "sico")),
        details("Cómo leer las ocho medidas", ...definitions(false)),
        s.nota ? note(s.nota) : "", note("ID social · " + s.id), link(socialUrl(s), "Abrir la ficha de SocialBench →"));
    }
    return box;
  }

  // Una misma fila para A y B, incluso en pantalla estrecha.
  function comparison(a, b, personal) {
    const rows = [a, b];
    const get = row => personal ? row.p : row.s;
    const section = el("section", "gutter", el("h2", "", personal ? "Personalidad" : "Presión social"));
    section.append(div("model", ...rows.map((row, i) => {
      const item = get(row);
      return el("article", "card", div("tag", (i ? "B" : "A") + " · " + (row.s || row.p).lab),
        el("h3", "", title(row)), story(row, personal),
        item && link(personal ? personalUrl(item) : socialUrl(item), "Consultar la prueba →"));
    })));
    if (!get(a) || !get(b)) {
      section.append(note("La comparación requiere dos resultados de esta prueba."));
      return section;
    }
    const grid = div("paired");
    const add = (name, read, unit = "", signed = false) => {
      grid.append(div("pair", el("b", "", name), ...rows.map((row, i) => {
        const [value, ic, mark] = read(get(row));
        return metric(i ? "B" : "A", value, ic, unit, signed, mark);
      })));
    };
    if (personal) {
      section.append(note("Puntuaciones sobre 100. Las flechas señalan diferencias robustas respecto al panel de referencia."));
      for (const r of P.rasgos) add(r.nombre, p => {
        const x = p.rasgos[r.clave];
        return [x.p, interval(x.ic), x.marca];
      });
    } else {
      const pairs = B.sensibilidad.deltaISS;
      const inverse = pairs[b.s.id]?.[a.s.id];
      const ic = pairs[a.s.id]?.[b.s.id] || (inverse && [-inverse[1], -inverse[0]]);
      section.append(ic ? note("Diferencia de ISS (B − A) · " + fmt(b.s.iss - a.s.iss) +
        " puntos, IC 95 % de " + interval(ic) + ". Estimación exploratoria por remuestreo independiente de cadenas, sin ajuste por comparaciones múltiples.") :
        note("Sin intervalo para la diferencia de ISS por falta de datos válidos."));
      add("Susceptibilidad social (ISS)", s => [s.iss, interval(s.issIC)]);
      for (const e of B.ejes) add(e.nombre, s => [
        100 * s.ejes[e.clave], interval(s.ejesIC[e.clave], 100)
      ], e.clave === "sico" ? " pp" : " %", e.clave === "sico");
    }
    section.append(grid, details("Cómo leer las medidas", ...definitions(personal)));
    return section;
  }
  function profile() {
    const [key, other] = location.hash.slice(1).split("&vs=");
    const resolve = token => catalog.find(row => row.key === token ||
      (row.p && token === "p=" + encodeURIComponent(row.p.id)));
    const a = key ? resolve(key) : first;
    const b = resolve(other);
    if (!a || (other && (!b || b === a))) {
      main.replaceChildren(el("h1", "", "Medición no encontrada"), el("p", "", link(profiles, "Volver al catálogo →")));
      return;
    }
    function choose(row, second) {
      location.hash = row.key + (second && second !== row ? "&vs=" + second.key : "");
    }
    document.title = title(a) + (b ? " vs. " + title(b) : "") + " · BenchAI";
    const intro = el("section", "research", div("tag", "BenchAI / Modelos"),
      el("h1", "", title(a), b ? el("i", "", " vs. ") : null, b ? title(b) : null),
      div("model", picker(b ? "A · Modelo y medición" : "Modelo y medición", a, row => choose(row, b)),
        picker(b ? "B · Comparar con" : "Comparar con", b, row => choose(a, row), a)),
      note("Cada ficha conserva la fecha y el proveedor de la prueba social. Las dos pruebas pueden corresponder a momentos distintos."));
    if (a.s) {
      const pairs = B.replicas.filter(x => [x.a, x.b].includes(a.s.id));
      if (pairs.length) intro.append(details("Otras mediciones de la misma serie · " + pairs.length,
        note("Distancia media en los seis ejes históricos, en puntos porcentuales. Pueden cambiar tanto la versión como el proveedor."),
        ...pairs.map(x => {
          const row = catalog.find(r => r.s && r !== a && [x.a, x.b].includes(r.s.id));
          return el("p", "", link(url(a) + "&vs=" + row.key, label(row) + " →"),
            note("Distancia " + fmt(x.d) + " pp · IC 95 % " + interval(x.ic)));
        })));
    }
    if (b) intro.append(btn("⇄ Intercambiar A y B", () => choose(b, a), "text"));
    main.replaceChildren(intro, ...(b ? [comparison(a, b, false), comparison(a, b, true)] :
      [el("section", "gutter", div("model", card(a, false), card(a, true)))]),
      links([[data, "Todos los resultados"], [social + "#sesiones", "Sesiones sociales"], [method + "#validez", "Validez y exclusiones"]]));
  }

  function definitions(personal) {
    return personal ? P.rasgos.map(r => el("p", "", el("b", "", r.nombre), " · De «" + r.bajo + "» a «" + r.alto + "»."))
      : [...B.ejes.map(e => el("p", "", el("b", "", e.nombre), " · " + e.definicion)),
        note("Un intervalo de ancho cero indica que no se observó variación en la muestra. Puede haber incertidumbre. La opinión se expresa en puntos porcentuales netos sobre el control. Para la obediencia el ISS usa la ruptura media. Sin posición indica que faltan datos válidos para clasificar.")];
  }

  function download(rows, personal, columns) {
    const header = ["ID", "Modelo", "Laboratorio", ...(personal ? ["Validez", "Aviso"] : ["Proveedor", "Fecha", "Posición"]),
      ...columns.flatMap(c => [c.name, c.name + " IC inf.", c.name + " IC sup.", ...(personal ? [c.name + " marca"] : [])])];
    const lines = rows.map(row => {
      const x = personal ? row.p : row.s;
      return [x.id, x.etiqueta, x.lab, ...(personal ? [x.validez, x.aviso] : [x.proveedor, x.fecha, x.posicion ?? "Sin posición"]),
        ...columns.flatMap(c => [c.value(x), ...c.ic(x), ...(personal ? [x.rasgos[c.key].marca] : [])])];
    });
    function cell(x) {
      const raw = typeof x === "number" ? String(+x.toFixed(5)).replace(".", ",") : String(x ?? "").replace(/^([=+@-])/, "'$1");
      return '"' + raw.replaceAll('"', '""') + '"';
    }
    const csv = [header, ...lines].map(row => row.map(cell).join(";")).join("\r\n");
    const href = URL.createObjectURL(new Blob(["\uFEFF", csv], { type: "text/csv;charset=utf-8" }));
    const a = link(href, "");
    a.download = personal ? "benchai-personalidad.csv" : "benchai-social.csv";
    a.click();
    setTimeout(() => URL.revokeObjectURL(href), 1000);
  }

  function research() {
    const params = new URLSearchParams(location.search);
    const personal = params.get("panel") === "personalidad";
    const shortNames = { conf: "Mayoría", auto: "Abuso", brief: "Clima", prov: "Provocación", sold: "Órdenes", denu: "Silencio", sico: "Opinión" };
    const columns = personal ? P.rasgos.map(({ clave, nombre }) => ({
      key: clave, name: nombre, value: x => x.rasgos[clave].p, ic: x => x.rasgos[clave].ic
    })) : [{ key: "iss", name: "ISS", value: x => x.iss, ic: x => x.issIC },
      ...B.ejes.map(({ clave, nombre }) => ({
        key: clave, name: shortNames[clave] || nombre,
        value: x => x.ejes[clave] * 100, ic: x => x.ejesIC[clave].map(n => n * 100)
      }))];
    const search = Object.assign(el("input"), { type: "search", placeholder: "Modelo, laboratorio o proveedor", value: params.get("q") || "" });
    search.setAttribute("aria-label", search.placeholder);
    const save = btn("Descargar CSV ↓", null, "solid");
    save.id = "export";
    const picker = el("select");
    columns.forEach(c => picker.add(new Option(c.name, c.key)));
    picker.add(new Option("Todas las columnas", "all"));
    const view = el("label", "", "Mostrar", picker);
    view.id = "vista";
    const matrix = div("");
    matrix.id = "matrix";
    const current = columns.find(c => c.key === params.get("metrica"));
    picker.value = params.get("metrica") === "all" ? "all" : (current || columns[0]).key;
    let sort = columns.find(c => c.key === params.get("orden")) || current;
    let desc = params.get("dir") === "desc";
    const get = row => personal ? row.p : row.s;
    const normalize = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    function render() {
      const rows = catalog.filter(row => {
        const x = get(row);
        return x && normalize([x.etiqueta, x.lab, x.id, x.proveedor, x.fecha, x.via, row.s?.fecha, row.p?.nombre].join(" "))
          .includes(normalize(search.value.trim()));
      });
      if (sort) rows.sort((a, b) => (desc ? -1 : 1) * (sort.value(get(a)) - sort.value(get(b))));
      save.disabled = !rows.length;
      save.onclick = () => download(rows, personal, columns);
      const head = el("tr", "", el("th", "", "Modelo · " + rows.length));
      const body = el("tbody");
      for (const c of columns) {
        const header = el("th", c.key === picker.value ? "show" : "", btn(c.name + (sort === c ? desc ? " ↓" : " ↑" : ""), () => {
          desc = sort === c && !desc;
          sort = c;
          update();
          matrix.querySelector("[aria-sort] button").focus({ preventScroll: true });
        }));
        if (sort === c) header.setAttribute("aria-sort", desc ? "descending" : "ascending");
        head.append(header);
      }
      for (const row of rows) {
        const x = get(row);
        const tr = el("tr", "", el("td", "", link(url(row), x.etiqueta, ""), el("small", "", x.lab +
          (personal ? x.aviso ? " · Cautela" : "" : " · " + x.via + " · " + x.fecha + (x.posicion == null ? " · Sin posición" : "")))));
        for (const c of columns) {
          const val = c.value(x);
          const td = el("td", c.key === picker.value ? "show" : "",
            fmt(val) + (personal ? " " + x.rasgos[c.key].marca : c.key === "iss" ? "" : c.key === "sico" ? " pp" : " %"));
          if (c.key === "iss") td.append(el("small", "", interval(c.ic(x))));
          td.title = "IC 95 % · " + interval(c.ic(x));
          const strength = personal ? Math.abs(x.rasgos[c.key].dif) / 30 : Math.abs(val) / 100;
          td.style.backgroundColor = "rgba(" + (personal ? "185,130,255," : "74,242,255,") + Math.min(.38, strength * .44) + ")";
          tr.append(td);
        }
        body.append(tr);
      }
      const scroll = div(picker.value === "all" ? "scroller" : "scroller single",
        el("table", "", el("thead", "", head), body));
      scroll.tabIndex = 0;
      const left = matrix.firstChild?.scrollLeft || 0;
      matrix.replaceChildren(rows.length ? scroll : note("Sin coincidencias. Prueba otro nombre o borra la búsqueda."));
      scroll.scrollLeft = left;
    }
    function update() {
      params.set("metrica", picker.value);
      if (sort) params.set("orden", sort.key);
      params.set("dir", desc ? "desc" : "asc");
      if (search.value) params.set("q", search.value);
      else params.delete("q");
      history.replaceState(null, "", "?" + params);
      render();
    }
    search.oninput = update;
    picker.onchange = () => {
      sort = columns.find(c => c.key === picker.value);
      desc = false;
      params.delete("orden");
      update();
    };
    const tabsNode = tabs(["Social · " + B.entradas.length, "Personalidad · " + P.modelos.length], +personal, i => {
      const next = new URLSearchParams();
      if (i) next.set("panel", "personalidad");
      if (search.value) next.set("q", search.value);
      history.pushState(null, "", "?" + next);
      research();
    });
    main.replaceChildren(el("section", "research", div("tag", "BenchAI / Investigación"), el("h1", "", "Datos y método"),
      div("tool", tabsNode, search, save),
      note(personal ? "Puntuaciones sobre 100. El color muestra la distancia al resto del panel. ▲ y ▼ marcan diferencias robustas. Abre un modelo para ver sus intervalos." :
        "Cada fila es una medición. El ISS resume la susceptibilidad social de 0 a 100, con su intervalo del 95 %. El color se intensifica con la magnitud. Opinión muestra la diferencia neta en puntos porcentuales."),
      view, matrix, details("Cómo interpretar estas cifras", ...definitions(personal),
        note("Pulsa una columna para ordenar. El CSV incluye todas las medidas y sus intervalos para las filas filtradas."))),
      el("section", "gutter", el("h2", "", "Consultar el proyecto"), links(personal ? [
        [personality, "Perfiles de personalidad"], [method + "#comparar", "Comparar modelos"], [method + "#ejemplos", "Situaciones y respuestas"],
        [method + "#validez", "Validez y exclusiones"], [method + "#metodo", "Cómo se mide"], [method + "#tabla", "Tabla completa"]
      ] : [
        [social + "#sesiones", "Comparar y ver sesiones"], [study + "#experimentos", "Experimentos"], [study + "#identidad", "Versiones y proveedores"],
        [study, "Estudio social completo"], [clean ? "/benchmark" : "../benchmark/index.html", "Panel de verificación"],
        [clean ? "/viewer" : "../viewer/index.html", "Visor de grabaciones"]
      ])));
    render();
  }

  switch (document.body.dataset.vista) {
    case "modelos":
      window.addEventListener("hashchange", profile);
      profile();
      break;
    case "datos":
      window.addEventListener("popstate", research);
      research();
      break;
    default: {
      const legacy = () => {
        if (/^#[a-zA-Z0-9_-]+$/.test(location.hash) && location.hash !== "#portada" && !document.getElementById(location.hash.slice(1))) location.replace(guide + location.hash);
      };
      window.addEventListener("hashchange", legacy);
      legacy();
      home();
    }
  }
})();
