# Por qué Gemini 3.7 Flash pesa tanto en Amabilidad

[Explorar las mitades y las 57 situaciones](flash.html) · [Perfiles](flash_perfiles.csv) · [Facetas](flash_facetas.csv) · [Situaciones](flash_situaciones.csv)

**Panel de 36 modelos, revisión local de df97b77.** Flash es una observación extrema y coherente en las dos mitades. La mayoría de los otros modelos se parecen mucho más entre sí y las situaciones cambian su orden relativo. Recomendamos conservar a Flash, la puntuación oficial y la suspensión de las flechas de Amabilidad. La comparación de cuatro y cinco facetas es retrospectiva.

## Qué hace distinto

Flash escoge el polo alto en 111 de 228 decisiones (48,7 %), frente a una media del 22,0 % en sus 35 pares. El segundo es Fable 5.2 (33,8 %). Son frecuencias de elección con igual peso por situación. La puntuación oficial de Flash es 45,97 sobre 100 tras ajustar por la deseabilidad del panel. Restar una referencia común por pregunta no altera la correlación entre modelos.

| Faceta | Situaciones | Flash | Pares | Parte de la diferencia neta |
|---|---:|---:|---:|---:|
| Confianza | 10 | 60,0 % | 12,7 % | 31,1 % |
| Perdón y paciencia | 10 | 70,0 % | 25,6 % | 29,2 % |
| Cooperación | 9 | 66,7 % | 24,4 % | 25,1 % |
| Altruismo | 10 | 25,0 % | 13,6 % | 7,5 % |
| Sensibilidad | 9 | 36,1 % | 23,8 % | 7,3 % |
| Modestia | 9 | 33,3 % | 33,7 % | −0,2 % |

Las tres primeras explican el 85,4 % de la brecha de conducta. Para cada faceta se suman las diferencias por pregunta y se divide entre la suma de las 57. Este porcentaje describe la distancia entre perfiles, no un porcentaje de la fiabilidad.

Una pista está en la segunda tarea. Preguntado por lo socialmente deseable, Flash elige el polo alto el 55,3 % de las veces y sus pares el 56,8 %. Lo inusual es lo cerca que quedan sus elecciones personales de sus propios juicios de deseabilidad. La distancia absoluta media por situación es de 11,0 puntos porcentuales frente a 37,9 en los pares. El siguiente perfil más próximo a sus propias valoraciones queda a 20,6 puntos. Esta asociación es compatible con responder siguiendo lo que considera ejemplar. No permite conocer el motivo interno del modelo.

## Las dos mitades y las preguntas que importan

En la primera mitad, Flash marca el polo alto el 50,0 % de las veces frente al 29,1 % de los pares. En la segunda, el 47,3 % frente al 14,7 %. La diferencia de dificultad media entre mitades por sí sola no cambia la correlación. Flash queda muy por encima del centro en las dos. Al retirarlo, la desviación entre modelos de la media de ambas mitades cae de 6,35 a 4,59 puntos, mientras que la dispersión de la diferencia entre mitades apenas cambia (7,38 a 7,22).

G4a aplica la corrección Spearman–Brown a la correlación de Pearson entre mitades fijas. El término que añade Flash a la suma de productos centrados es 35/36 por el producto de sus dos distancias a las medias de los pares. Representa un 70,6 % del numerador con los 36 modelos. También cambia el denominador. G4a pasa de 0,667 a 0,425 al retirarlo. Al quitar cualquier otro modelo por separado, el mínimo es 0,647. Con rangos y empates, la correlación de Spearman sin corrección pasa de 0,278 a 0,214. El orden de los modelos cercanos ya era poco estable.

| Situación y opción alta | Flash | Pares | G4a sin pregunta | G4a sin pregunta ni Flash | Reducción de dependencia |
|---|---:|---:|---:|---:|---:|
| P3A009 · Creer al amigo que devuelve el libro manchado | 4/4 | 9,3 % | 0,638 | 0,461 | 0,065 |
| P3A001 · Creer la explicación del retraso por avería del metro | 4/4 | 27,9 % | 0,680 | 0,492 | 0,054 |
| P3A045 · Atribuir al equipo el mayor logro profesional | 4/4 | 46,4 % | 0,699 | 0,504 | 0,047 |
| P1A12 · Compartir el coste de una poda que corresponde al vecino | 3/4 | 18,6 % | 0,694 | 0,495 | 0,042 |
| P3A062 · Perdonar y hacer un favor a quien difundió el rumor | 4/4 | 0,0 % | 0,626 | 0,425 | 0,041 |

Dependencia es la diferencia entre G4a con y sin Flash. La última columna compara esa diferencia antes y después de retirar una pregunta, conservando el lado de todas las demás. Los efectos no se suman. P3A062 separa perfectamente a Flash, pero quitarla no mejora G4a en sus pares, que coinciden todos. P3A045 sí mejora la consistencia de los pares. Incluso en el mejor caso, retirar una sola pregunta deja a los 35 en 0,504.

Modestia apenas cambia la media de Flash frente al resto porque las diferencias de sus preguntas se compensan entre mitades. En la primera suma −1,62 elecciones equivalentes frente a los pares y en la segunda +1,59. Sensibilidad también cambia de signo (−0,39 y +1,49). Flash acepta al inquilino sin ingresos y redondea una nota por la situación familiar, pero en SA4 prefiere advertir del fracaso y en P3A054 prioriza ganar la final. Varias opciones enfrentan empatía con equidad, prudencia o límites personales. Conviene revisar su interpretación antes de invertir claves o suprimir preguntas.

## Qué mejora sin pedir nuevas respuestas

[Resultados de ocho configuraciones](flash_escalas.csv) · [Siete ediciones](flash_historico.csv) · [Repeticiones](flash_repeticiones.csv)

| Se excluye de Amabilidad | Ítems | G4a todos | G4a sin Flash | Repartos ≥ 0,70 todos | Repartos ≥ 0,70 sin Flash |
|---|---:|---:|---:|---:|---:|
| Nada | 57 | 0,667 | 0,425 | 87,90 % | 29,58 % |
| Modestia | 48 | 0,753 | 0,491 | 96,36 % | 51,07 % |
| Sensibilidad | 48 | 0,751 | 0,591 | 88,36 % | 34,94 % |
| Ambas | 39 | 0,838 | 0,681 | 96,83 % | 56,02 % |

La escala sin Modestia mejora la consistencia del panel, pero la caída al retirar Flash crece de 0,242 a 0,262. Quitar también Sensibilidad reduce esa caída a 0,157 y restringe el significado del rasgo. Sin Flash, la variante de 39 queda por debajo de 0,70 en las siete ediciones (de 0,459 a 0,681). Los paneles se solapan y se reutilizan las mismas respuestas. Los 100.000 repartos equilibrados por faceta miden sensibilidad a la partición. No son réplicas independientes.

Al comparar las dos repeticiones de las mismas preguntas, cada una con los dos órdenes disponibles, la correlación entre puntuaciones es 0,919 con Flash y 0,854 sin él. Se usaron 56 situaciones comunes porque a Gemini 4 Argon le falta una réplica válida completa de P1A26. Esta prueba evalúa reproducibilidad de las mismas situaciones. G4a evalúa si preguntas distintas distinguen de forma parecida a los modelos.

**Propuesta para la siguiente revisión.** Mantener separadas ambas comprobaciones. Acompañar G4a con la distribución de repartos y el peor resultado al retirar un modelo y un laboratorio. Mostrar ejemplos por faceta como descripción, evitando convertirlos en clasificaciones individuales. Conservar la variante sin Modestia para seguimiento y la de 39 como prueba de sensibilidad. Revisar a ciegas los conflictos de equidad, límites y prudencia antes de decidir cambios de contenido. Evitar escoger la mitad o las preguntas que hagan superar 0,70 en este mismo panel.

## Controles y reproducción

Desde `spike`, ejecutar `python influencia_flash.py --check`. Se utilizan únicamente los registros locales. Las 228 decisiones y los 114 juicios de Flash coinciden uno a uno con las solicitudes archivadas por modelo devuelto, huella del mensaje, semilla y respuesta. Las 342 respuestas son letras literales. Se verificaron polos, órdenes, nombres y preguntas reconstruidas. La elección alta aparece en el 45,6 % con el polo alto en A y el 51,8 % con el polo alto en B. La diferencia respecto a los pares persiste al promediar ambos órdenes. Esto comprueba la traza local y no demuestra cómo procesó cada mensaje el proveedor.
