# Amabilidad tras incorporar Claude Fable 5.2

**La escala oficial sigue en revisión.** En el panel de 33, cuatro modelos superan individualmente las pruebas de robustez de Amabilidad. La regla de §41.3 mantiene ocultas sus cuatro flechas porque la consistencia de las mitades fijas queda por debajo de 0,70. Se muestran las puntuaciones e intervalos.

| Escala | Modelos | Mitades fijas G4a | Mediana de 200 G4b | Mediana de 100.000 | Repartos ≥ 0,70 |
|---|---:|---:|---:|---:|---:|
| Oficial · 57 situaciones | 32 | 0,662 | 0,802 | 0,804 | 90,37 % |
| Oficial · 57 situaciones | 33 | 0,659 | 0,815 | 0,812 | 92,16 % |
| Experimental · 48 situaciones | 32 | 0,743 | 0,853 | 0,845 | 96,75 % |
| Experimental · 48 situaciones | 33 | 0,750 | 0,863 | 0,853 | 97,91 % |

Fable aporta una ligera caída de 0,003 en las mitades oficiales, mientras que la proporción de repartos satisfactorios sube 1,79 puntos porcentuales. La escala experimental gana 0,006 en las mitades fijas y 1,16 puntos en repartos satisfactorios. Las diferencias se calculan antes del redondeo. La estructura interna G3 se mantiene por encima de la externa en ambas escalas (0,265 frente a 0,003 y 0,405 frente a 0,012).

## Cómo cambia la interpretación de Fable

- En la escala oficial obtiene 38,60 sobre 100, con intervalo del 95 % de 33,64 a 43,73. Está 5,52 puntos por encima de la media de sus pares. Su diferencia supera las comprobaciones individuales, pero la limitación del rasgo afecta a todo el panel.
- En la variante experimental obtiene 39,81 y una marca alta. Gemini 3.7 Flash también queda por encima de la media. Gemma 4, DeepSeek V4 Flash de OpenRouter y DeepSeek V4.1 Flash 1214 quedan por debajo. Se mantienen las cuatro marcas experimentales anteriores y se añade la de Fable.
- Sin Gemini 3.7 Flash, los repartos satisfactorios de la variante pasan del 31,24 % en el estudio anterior al 60,73 % con Fable. G4a queda en 0,481. Sin todo Google, la variante queda en 61,24 % y G4a en 0,515. El panel sigue siendo sensible a la composición por familia.

El contraste mantiene los identificadores de mitad y el protocolo de [cinco facetas](EXPERIMENTAL.md). La variante omite Modestia de Amabilidad y Sentido del deber de Responsabilidad. Se conserva Modestia de Honestidad-Humildad. La cifra de 100.000 repartos describe la variación por partición. No estima la probabilidad de replicar el hallazgo en modelos nuevos. La edición de 32 usa los mismos datos de los 32 modelos anteriores. Restar una referencia común por situación no altera estas correlaciones.

[Resultados de consistencia](fable_amabilidad.csv) · [Puntuaciones de los 33 modelos](fable_modelos.csv) · [Comparador histórico de 14 a 32](experimental.html)

Para reproducir el análisis con esta edición, desde spike ejecutar `python comparar_fable.py --check`. El script comprueba la composición del panel, recalcula las marcas y usa únicamente los archivos ya medidos.
