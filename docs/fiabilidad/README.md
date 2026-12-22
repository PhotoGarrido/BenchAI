# PsicoBench · Fiabilidad de personalidad

**Edición vigente · [Amabilidad A39](A39.md)** · [Cuadro de 38 modelos](../../spike/resultados/personalidad_fc/CUADRO_PUBLICO.md) · [Histórico A57](historico/A57-38/CUADRO_PUBLICO.md) · [Conducta y deseabilidad por rasgo](conducta_a39_rasgos.csv)

## Revisión inicial · archivo

[Explorar resultados](informe.html) · [Diseño fijado antes de la comparación](PROTOCOLO.md) · [Mitades por identificador](mitades.json)

**Recomendación. Mantener §41.3 y sus 37 marcas visibles.** La alternativa del 90 % activaría las tres marcas suspendidas de Amabilidad y ocultaría las cinco de Responsabilidad. Quedarían 35 si solo se sustituye el filtro del rasgo. La decisión depende demasiado del corte y de los modelos incluidos para justificar el cambio.

## Qué se ha comprobado

Se reconstruyeron las 30 combinaciones de edición y rasgo. Coinciden los tamaños, G3, G4a, G4b y decisiones originales con tolerancia absoluta de 10⁻⁹. Para correlaciones entre modelos basta con las elecciones puntuadas. Restar una constante común a todos los modelos en cada situación deja intactas esas correlaciones. El control de regeneración comprueba también G4a con las puntuaciones ajustadas y las mitades archivadas.

G3 exige que la correlación media entre facetas del mismo rasgo supere a la que tienen con otros rasgos. Los seis lo cumplen en las cinco ediciones. La regla oficial exige además 0,70 tanto en las mitades fijas (G4a) como en la mediana de 200 repartos equilibrados (G4b). Solo falla Amabilidad en 32 modelos, por G4a.

## Porcentaje de repartos que alcanzan 0,70

Cada columna usa los mismos 100.000 repartos por banco. Se compara la consistencia entre mitades, no el nivel medio del rasgo. Los porcentajes se redondean solo para presentar.

| Rasgo | 14 | 22 | 24 | 26 | 32 | Cambio 26 → 32 en puntos porcentuales |
|---|---:|---:|---:|---:|---:|---:|
| Apertura | 99,93 | 99,98 | 99,97 | 99,98 | 99,85 | −0,13 |
| Responsabilidad | 67,36 | 90,86 | 89,75 | 88,40 | 89,55 | +1,15 |
| Extraversión | 99,38 | 98,02 | 97,88 | 97,25 | 99,00 | +1,75 |
| Amabilidad | 99,22 | 97,48 | 96,51 | 95,49 | 90,37 | −5,12 |
| Neuroticismo | 89,81* | 95,97 | 94,24 | 95,98 | 96,48 | +0,50 |
| Honestidad-Humildad | 99,94 | 100 | 100 | 100 | 100 | 0,00 |

\* Control retrospectivo con las 72 situaciones posteriores en los 14 modelos iniciales. La edición original de 19 obtuvo 100 % y G4a de 0,884. Con 72, G4a sería 0,688. La diferencia existe incluso manteniendo el panel fijo. El control no reemplaza el registro histórico.

## Dónde está el riesgo

En el panel actual, con G3 y un mínimo del 80 % de repartos satisfactorios pasarían seis rasgos. Con el 90 % pasarían cinco y con el 95 % pasarían cuatro. La tabla cuenta cuántas veces se supera la alternativa del 90 % al retirar de uno en uno los 11 laboratorios o los 32 modelos. El análisis individual se añadió tras observar el efecto de Google y es exploratorio.

| Rasgo | G4a | G4b | Mediana de 100.000 | Sin un laboratorio | Sin un modelo |
|---|---:|---:|---:|---:|---:|
| Apertura | 0,883 | 0,863 | 0,863 | 10/11 | 31/32 |
| Responsabilidad | 0,793 | 0,790 | 0,792 | 6/11 | 19/32 |
| Extraversión | 0,888 | 0,859 | 0,854 | 11/11 | 32/32 |
| Amabilidad | 0,662 | 0,802 | 0,804 | 8/11 | 26/32 |
| Neuroticismo | 0,784 | 0,814 | 0,817 | 11/11 | 32/32 |
| Honestidad-Humildad | 0,945 | 0,927 | 0,929 | 11/11 | 32/32 |

- **Amabilidad** pierde consistencia en toda la serie. De 26 a 32, G4a baja de 0,711 a 0,662 y la mediana de 0,835 a 0,804. La mitad fija actual queda incluso por debajo del percentil 5 (0,663). Sin Gemini 3.7 Flash, solo el 19,61 % alcanza el umbral. Sin Google queda el 18,17 %. Ese modelo sostiene buena parte de la correlación actual. Esta prueba de sensibilidad no atribuye la caída histórica a ese modelo. Modestia apenas correlaciona con el resto (−0,003) y sensibilidad tiene una mediana de 0,156.
- **Responsabilidad** solo superaría el 90 % en la edición de 22. Sin DeepSeek V3.2 queda en 80,02 %. Revisar primero sentido del deber (mediana −0,345, correlación con el resto −0,092) y competencia (0,100). Un valor negativo señala desacuerdo entre mitades y no se interpreta como una cantidad negativa de fiabilidad.
- **Apertura** parece estable en la serie, pero sin Google baja al 36,06 % y sin Gemini 3.7 Flash al 86,55 %. Revisar valores (mediana 0,331).
- **Extraversión** mejora en los repartos pese al descenso de G4a de 0,905 a 0,888. Asertividad se relaciona poco con el resto (0,013).
- **Neuroticismo** se mantiene por encima del 94 % desde los 22 modelos. Vulnerabilidad apenas correlaciona con el resto (0,015).
- **Honestidad-Humildad** es el resultado más estable. Destacan sinceridad y equidad con medianas de 0,899 y 0,871.

Las 34 facetas actuales son escalas cortas. Sus estimaciones sirven para revisar contenido y codificación, sin retirar ítems a posteriori. Los percentiles miden variación entre repartos. No cuantifican la incertidumbre sobre nuevos modelos. Las ediciones se solapan y retirar modelos cambia también el rango de puntuaciones. Conservar ambos diagnósticos y contrastarlos en futuras incorporaciones ordinarias antes de cambiar el filtro.

## Reproducción sin red

Desde spike, con las dependencias del proyecto, los registros existentes y las cinco revisiones de Git disponibles, ejecutar lo siguiente.

```sh
python revision_fiabilidad.py --check
python test_ampliacion.py
```

[Ediciones y control](ediciones.csv) · [Facetas](facetas.csv) · [Sin cada laboratorio](laboratorios.csv) · [Sin cada modelo](modelos.csv)

Los CSV usan punto y coma y coma decimal. Las proporciones van de 0 a 1. Los campos vacíos indican estimaciones no disponibles. El modo sin --check regenera los CSV y rechaza cambios del inventario fijado. El informe HTML es una instantánea local de esta revisión.
