# Amabilidad tras incorporar Hydrogen, Helium y Neon

**Amabilidad sigue en revisión.** En el panel de 36 modelos las dos mitades oficiales se parecen algo más que antes, pero la consistencia sigue por debajo del mínimo de 0,70. Las fichas muestran puntuación e intervalo. Las cuatro diferencias que superan los controles individuales quedan sin flecha por la regla de [§41.3](../../PERSONALIDAD.md).

## ¿Depende del reparto de preguntas?

| Escala | Modelos | Mitades fijas G4a | Mediana de 200 G4b | Mediana de 100.000 | Repartos ≥ 0,70 |
|---|---:|---:|---:|---:|---:|
| Oficial · 57 situaciones | 33 | 0,659 | 0,815 | 0,812 | 92,16 % |
| Oficial · 57 situaciones | 36 | 0,667 | 0,803 | 0,798 | 87,90 % |
| Experimental · 48 situaciones | 33 | 0,750 | 0,863 | 0,853 | 97,91 % |
| Experimental · 48 situaciones | 36 | 0,753 | 0,848 | 0,841 | 96,36 % |

Añadidos por separado al panel de 33, los tres suben ligeramente G4a oficial. Hydrogen produce el mayor cambio (+0,0042), seguido de Neon (+0,0023) y Helium (+0,0018). Sin embargo, al incorporar los tres, la proporción de repartos que superan el mínimo baja 4,26 puntos porcentuales en la oficial y 1,54 en la experimental, calculados antes de redondear. Estos porcentajes miden sensibilidad al reparto de las preguntas, no la probabilidad de replicar en otros modelos.

La [variante experimental](EXPERIMENTAL.md) excluye Modestia de Amabilidad y Sentido del deber de Responsabilidad. Conserva Modestia en Honestidad-Humildad. La correlación media dentro del rasgo supera la externa en ambas escalas (0,257 frente a 0,016 en la oficial y 0,393 frente a 0,027 en la experimental). Si se retira solo Gemini 3.7 Flash, G4a cae a 0,425 y 0,491 respectivamente. Sin los siete modelos de Google queda en 0,410 y 0,515. Conviene mantener la variante separada y comprobar su estabilidad en otros paneles antes de cambiar la escala oficial.

## Los tres nuevos perfiles

| Modelo | Oficial sobre 100 | IC del 95 % | Experimental sobre 100 |
|---|---:|---:|---:|
| Gemini 4 Hydrogen | 31,06 | 26,60–35,43 | 30,11 |
| Gemini Helium | 31,71 | 27,63–35,86 | 31,41 |
| Gemini 4 Neon | 31,49 | 27,12–36,09 | 31,41 |

Los intervalos de las diferencias frente a los pares incluyen el cero en los tres casos. Ninguno destaca en Amabilidad en la variante experimental. Se mantienen sus cinco marcas anteriores, por encima de los pares para Claude Fable 5.2 y Gemini 3.7 Flash y por debajo para Gemma 4, DeepSeek V4 Flash de OpenRouter y DeepSeek V4.1 Flash 1214.

En el conjunto de los seis rasgos oficiales, las marcas visibles pasan de 40 a 46. Hydrogen destaca por menor Apertura y Neuroticismo, Neon por menor Neuroticismo y Helium no tiene marcas. Entre los perfiles anteriores aparecen cuatro diferencias (Apertura de Mistral Medium 3.5 y Hunyuan 4, Honestidad-Humildad de Gemini 3.7 Flash y Neuroticismo de DeepSeek V4 Flash de OpenRouter) y desaparece una (Neuroticismo de Qwen 3.8 Max 0902 low). Cambia el grupo de comparación y se conservan las respuestas originales.

## Reproducción

Desde `spike`, ejecutar `python comparar_gemini.py --check`. El análisis usa las mitades históricas, las semillas y los controles de la [edición de 33](FABLE.md), con los registros ya recogidos. Las comparaciones de subconjuntos conservan los mismos ítems y el ajuste común por situación, que no altera las correlaciones entre mitades.

[Consistencia por panel](gemini_amabilidad.csv) · [Puntuaciones y marcas de los 36 modelos](gemini_modelos.csv)
