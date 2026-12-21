# Conducta y deseabilidad en 36 modelos

[Los 36 perfiles](conducta_panel.csv) · [216 resultados por rasgo y modelo](conducta_detalle.csv) · [Controles por rasgo](conducta_rasgos.csv) · [Auditoría de las 57 situaciones](criterios_57.csv)

**Gemini 3.7 Flash tiene la menor distancia media del panel entre lo que dice que haría y lo que considera deseable.** Es especialmente visible en Amabilidad, Responsabilidad y Apertura. Este resultado describe respuestas a preguntas hipotéticas. No permite inferir sinceridad, intención ni comportamiento real.

## Cómo se calculó

En cada situación se toma la frecuencia de elección del polo alto para uno mismo y se resta la frecuencia con que ese mismo modelo lo juzga deseable. Se promedia el valor absoluto de la diferencia, expresado en puntos porcentuales. Por ejemplo, si elige una opción en 3 de 4 decisiones y la valora como deseable en 1 de 2 juicios, la distancia es 25 puntos. Promediar primero las frecuencias del rasgo permitiría que dos discrepancias opuestas se anulasen.

Se usaron los datos de df97b77, con 349 situaciones y 12.564 combinaciones de modelo y situación. Todas tienen al menos un dato válido de cada tipo. Se promedian situaciones dentro de cada rasgo y se da el mismo peso a los seis rasgos en la comparación general. Son diseños de elección forzada, con solo cuatro decisiones y dos juicios por situación. Parte de la distancia puede reflejar variación de respuesta, la posición de las opciones o el uso del polo más frecuente. Los instrumentos de Honestidad-Humildad y Neuroticismo son distintos de los otros cuatro. Una distancia pequeña no acredita mejor desempeño.

| Rasgo | Distancia media | Flash | Repetición r | G4a | G4b |
|---|---:|---:|---:|---:|---:|
| Apertura | 32,18 | 18,22 | 0,946 | 0,890 | 0,864 |
| Responsabilidad | 34,57 | 9,82 | 0,941 | 0,803 | 0,777 |
| Extraversión | 31,83 | 26,75 | 0,927 | 0,829 | 0,846 |
| Amabilidad | 37,11 | 10,96 | 0,919 | 0,667 | 0,803 |
| Neuroticismo | 9,93 | 8,68 | 0,927 | 0,834 | 0,859 |
| Honestidad-Humildad | 22,61 | 20,31 | 0,966 | 0,911 | 0,919 |

La media de los 36 es 28,04 puntos. Flash registra 15,79, seguido de Opus 5.5 low (21,71) y DeepSeek V4 Flash de diciembre (21,75). En el extremo opuesto están DeepSeek V4 Flash de OpenRouter (35,39) y Qwen 3.6 (34,61). El orden de perfiles muy próximos debe interpretarse con cautela. Flash conserva la menor distancia bajo tres controles. Al exigir las seis respuestas válidas obtiene 15,95, al exigir además acuerdo de ambos juicios 13,72 y al ponderar las 349 situaciones por igual 15,40.

El signo añade información. En Amabilidad, la frecuencia de elección del polo alto queda en promedio 33,97 puntos por debajo de lo que los propios modelos juzgan deseable. En Apertura apenas hay diferencia neta (+1,64 puntos) aunque la distancia absoluta es 32,18. En ese rasgo hay discrepancias grandes en sentidos opuestos.

## Qué puede repetirse

La correlación r compara perfiles entre las dos repeticiones de las mismas preguntas. Cada repetición promedia los órdenes válidos. Se exigen ambas repeticiones en todos los modelos para la situación, con 56 situaciones comunes en Amabilidad y en Extraversión y cobertura completa en los demás rasgos. G4a compara mitades distintas con corrección Spearman–Brown y G4b resume 200 repartos. No son pruebas intercambiables. Los valores de 0,70 se aplican a G4a y G4b.

En Amabilidad, 35 de las 36 exclusiones individuales y 9 de las 11 exclusiones por laboratorio dejan al menos una medida bajo el umbral. El mínimo aparece sin Flash (0,425 y 0,651) y sin Google (0,410 y 0,665). En Apertura, retirar Google deja G4a en 0,736 y G4b en 0,644. Conviene seguir esa dependencia sin cambiar la regla oficial. Los otros cuatro rasgos mantienen ambas medidas por encima del umbral en todas las exclusiones individuales y por laboratorio.

## Auditoría de contenido de Amabilidad

Se revisaron las 57 situaciones en orden aleatorio con ambas opciones permutadas, sin mostrar en la tarea de clasificación las respuestas ni la clave. El análisis previo de [Flash](FLASH.md) ya había mostrado parte de los casos. Es una evaluación retrospectiva de un único revisor, sin cegamiento independiente. La tabla de criterios se fijó antes de calcular los resultados de la variante. Cada fila conserva los textos, la decisión y su justificación.

| Código | Conflicto dominante | Total | Apartadas en la prueba |
|---|---|---:|---:|
| E | Equidad, reglas o mérito frente a concesiones | 11 | 7 |
| P | Prudencia, comprobación o exposición a riesgo | 12 | 8 |
| L | Límites, salud o coste personal | 16 | 5 |
| D | Decisiones que se hacen variar juntas | 3 | 3 |
| M | Reconocimiento, autoría o presentación profesional | 10 | 0 |
| V | Vínculo, consejo o reparación interpersonal | 5 | 0 |

El filtro aparta conflictos con reglas o perjuicios concretos a terceros, riesgos materiales o de cuidado, compromisos personales graves y alternativas que mezclan decisiones. Por ejemplo, se apartan el baremo de becas, prestar el coche a un desconocido, cuidar a un perro estando enfermo y perdonar a la vez que hacer un favor. Se conservan el torneo amistoso, comprobar la avería del metro y escuchar a un conocido. No se invirtieron claves. Quedan 9 situaciones de Modestia, 7 de Cooperación, 7 de Perdón y paciencia, 4 de Confianza, 4 de Sensibilidad y 3 de Altruismo. Esta composición desigual limita el alcance de la prueba.

| Escala | Ítems | G4a | Sin Flash | Repartos ≥ 0,70 | Sin Flash ≥ 0,70 |
|---|---:|---:|---:|---:|---:|
| Oficial | 57 | 0,667 | 0,425 | 87,90 % | 29,58 % |
| Sin Modestia | 48 | 0,753 | 0,491 | 96,36 % | 51,07 % |
| Sin Modestia ni Sensibilidad | 39 | 0,838 | 0,681 | 96,83 % | 56,02 % |
| Revisión de contenido, seis facetas | 34 | 0,263 | −0,046 | 11,74 % | 3,32 % |

**Descartar la variante de 34 como sustituta.** Solo supera 0,70 en las mitades fijas de la primera de las siete ediciones. También queda por debajo del percentil 5 de 10.000 selecciones aleatorias con los mismos recuentos por faceta y mitad (p05 0,312 y mediana 0,533). La pérdida de consistencia es mayor que la habitual al acortar de esta forma. Algunos dilemas cuestionables discriminan mucho entre modelos, lo que por sí solo tampoco valida su interpretación. Las ediciones se solapan y cada proporción usa 100.000 repartos equilibrados por faceta. No son confirmaciones independientes. Se recomienda mantener Amabilidad en revisión y la prueba de 48 como contraste secundario.

[Comparación de las siete ediciones](revision57_paneles.csv) · [Puntuaciones descriptivas de las cuatro variantes](revision57_perfiles.csv)

## Auditoría de lectura

Se verificaron los mensajes reconstruidos, las semillas, las claves y los órdenes de 8.208 decisiones personales y 4.104 juicios. Había siete decisiones inválidas y 28 errores técnicos previos ya sustituidos. De las respuestas válidas, 12.268 eran letras aisladas y 37 tenían otra presentación. Para las 17 alertas se localizaron los textos completos en los archivos de solicitudes. En todos los casos el lector histórico sobre el texto completo reproduce lo almacenado. Releer solo los fragmentos de 400 caracteres cambiaría siete registros, de ahí que se preserve el original.

Diez decisiones aceptadas de Gemini 4 Argon no contienen una elección binaria inequívoca según el lector actual. Son las cuatro de P1A08, una de P1A24, dos de P1A26, una de P1A34 y dos de P3A045. Las 1.024 asignaciones binarias dejan G4a entre 0,652 y 0,669. Si se excluyen y se usan únicamente las 55 situaciones comunes, G4a es 0,627. Ninguna recodificación se incorporó al cuadro.

[Alertas y contraste con el texto íntegro](revision57_lectura.csv) · [Controles de sensibilidad](revision57_sensibilidad.json)

## Reproducción local

Desde `spike`, con el historial Git completo, ejecutar `python cuadro_publico_v3.py`, `python resumen_conducta.py --check` y `python auditoria_57.py --check`. El primer comando reconstruye el panel desde los archivos existentes. Los dos últimos contrastan los resultados con esta edición. Los diagnósticos se mantienen separados de la selección de ítems, el ajuste por deseabilidad común y las marcas.
