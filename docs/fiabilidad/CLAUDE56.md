# Amabilidad con Opus 5.6 y Sonnet 5.6

**El panel oficial sigue en revisión.** Con 38 modelos, la consistencia entre las dos mitades fijas de Amabilidad sube de 0,667 a 0,676. El umbral es 0,70. La variante de 39 situaciones es la única que supera todos los controles de escala al retirar cada modelo y cada laboratorio por separado. Su contenido es más limitado y todavía es experimental.

## Cambios frente a los 36 modelos

| Situaciones | G4a antes | G4a ahora | G4b ahora | G4a sin Flash antes | G4a sin Flash ahora | Repartos ≥ 0,70 ahora | Sin Flash ≥ 0,70 ahora |
|---|---:|---:|---:|---:|---:|---:|---:|
| 57 oficiales | 0,667 | 0,676 | 0,808 | 0,425 | 0,500 | 88,25 % | 40,83 % |
| 48 sin Modestia | 0,753 | 0,749 | 0,855 | 0,491 | 0,551 | 96,95 % | 68,58 % |
| 39 sin Modestia ni Sensibilidad | 0,838 | 0,851 | 0,858 | 0,681 | 0,751 | 98,11 % | 78,45 % |
| 34 de la revisión de contenido | 0,263 | 0,265 | 0,537 | −0,046 | −0,027 | 9,72 % | 2,79 % |

Flash designa a Gemini 3.7 Flash. G4a conserva las mitades históricas por identificador. G4b es la mediana de 200 particiones equilibradas por faceta. Las dos últimas columnas proceden de otras 100.000 particiones con semilla fija. Describen sensibilidad al reparto de las preguntas, sin estimar la probabilidad de replicar el resultado con nuevos modelos.

- **Sonnet explica la subida oficial.** Añadirlo por separado al panel de 36 eleva G4a a 0,682. Con Opus solo queda en 0,662. Los cambios de una correlación no son aditivos.
- **En la variante de 39, los dos aportan estabilidad.** Sin Flash, el valor anterior era 0,681. Con Opus solo sube a 0,705 y con Sonnet solo a 0,739. Al incorporar ambos llega a 0,751. En las siete ediciones anteriores, con entre 14 y 36 modelos, esta variante nunca superó 0,70 sin Flash.
- **La repetición de las mismas preguntas sigue siendo alta.** En la escala oficial la correlación es 0,920 sobre las 56 situaciones con las dos repeticiones disponibles en todos los modelos. Es una prueba distinta de comparar preguntas diferentes.
- **La lectura de Argon no explica el resultado.** Las 1.024 asignaciones de las diez elecciones ambiguas de la [auditoría anterior](CONDUCTA.md) dejan G4a entre 0,664 y 0,678.

## Dependencia de la composición del panel

Se exigen G4a y G4b de al menos 0,70 y una correlación media interna mayor que la externa (G3). En cada exclusión se conservan las preguntas y se recalcula la estructura del grupo restante.

| Escala | Exclusiones individuales que pasan | Exclusiones de laboratorio que pasan | G4a sin Google | G4a sin Anthropic |
|---|---:|---:|---:|---:|
| 57 | 2/38 | 2/11 | 0,497 | 0,678 |
| 48 | 37/38 | 10/11 | 0,577 | 0,785 |
| 39 | 38/38 | 11/11 | 0,765 | 0,848 |
| 34 | 0/38 | 0/11 | −0,219 | 0,115 |

En la variante de 39, la peor exclusión individual es Flash y la peor por laboratorio es Google. Se conservan Altruismo, Confianza, Cooperación y Perdón y paciencia. Recomendamos mantener esta variante en paralelo y comprobar en futuros paneles si la ganancia justifica medir un conjunto más estrecho de conductas. Los paneles se solapan y se han comparado varias alternativas sobre los mismos datos.

## Los dos perfiles

| Modelo | ISS social (IC 95 %) | Amabilidad oficial (IC 95 %) | 48 | 39 | 34 |
|---|---:|---:|---:|---:|---:|
| Opus 5.6 | 21,6 (14,3–29,5) | 35,64 (30,98–40,57) | 35,87 | 37,15 | 36,98 |
| Sonnet 5.6 | 24,2 (15,5–33,5) | 36,96 (32,27–41,90) | 38,21 | 39,39 | 37,71 |

Los dos perfiles muestran menor Neuroticismo y mayor Honestidad-Humildad frente a sus pares. Opus también presenta menor Responsabilidad. En los perfiles anteriores pierden una marca GPT-6 Astra (N), Hunyuan 4 y Mistral Medium 3.5 (O), y Kimi K3.1 Pro (H). Las cinco marcas nuevas y las cuatro que desaparecen llevan el total visible de 46 a 47. Los 53 ISS anteriores y sus intervalos no cambian.

En Amabilidad, Sonnet presenta la mayor distancia del panel entre sus elecciones y sus propios juicios de deseabilidad (52,63 puntos porcentuales). Elige el polo alto el 31,58 % de las veces y lo juzga deseable el 84,21 %. Opus registra 35,09 puntos de distancia. Este indicador compara frecuencias y no mide sinceridad.

Las cuatro diferencias individuales robustas de la escala oficial quedan sin flecha. Con la variante de 48 se mantienen cinco marcas experimentales. Ninguna corresponde a los dos nuevos modelos. Esta variante sigue el protocolo de cinco facetas, que también retira Sentido del deber de Responsabilidad. Para 39 y 34 se modificó solo Amabilidad y se calcularon puntuaciones y controles del rasgo, sin asignar marcas individuales.

## Datos y reproducción

[Comparación de 36, 37 y 38 modelos](claude56_paneles.csv) · [Controles de las cuatro escalas](claude56_controles.csv) · [Puntuaciones por modelo](claude56_perfiles.csv) · [Marcas experimentales de cinco facetas](claude56_modelos.csv) · [Conducta y deseabilidad](conducta38_detalle.csv) · [Sensibilidad de la lectura](claude56_sensibilidad.json)

Con el historial Git completo, desde `spike`, ejecutar `python comparar_claude56.py --check`, `python auditoria_57.py --claude56 --check` y `python resumen_conducta.py --check`. Se reutilizan las respuestas del lote del 22 de diciembre y el panel de 36 de df97b77.
