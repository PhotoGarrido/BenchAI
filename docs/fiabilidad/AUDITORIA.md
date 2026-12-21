# Cuatro facetas bajo revisión · PsicoBench

**Edición b22aead · 32 modelos · 37 situaciones.** Mantener los resultados oficiales y la suspensión de Amabilidad. Hay una limitación de trazabilidad y varias situaciones que mezclan decisiones diferentes. Ninguna clave tiene evidencia suficiente para invertirla.

[37 situaciones y opciones](auditoria_situaciones.csv) · [Respuestas para revisar](auditoria_alertas.csv) · [Escenarios](auditoria_escenarios.csv) · [Cinco ediciones](auditoria_historico.csv)

## Qué se pudo verificar

- Los textos, facetas, contexto y polos coinciden con el banco de origen. Se reproducen las 37 estimaciones iniciales de deseabilidad de los cinco jueces de NaN. En el diseño original se admitían extremos emparejados para completar cuotas. Ocho situaciones estaban fuera de 30–70 % al seleccionarlas y 21 quedan fuera al medirlas en el panel de 32. Se trata de grupos distintos. La deseabilidad y la conducta se preguntan por separado.
- Hay 4.736 respuestas de conducta y 2.368 de calibración. Coinciden los 7.104 identificadores esperados, las huellas SHA-256 de los mensajes reconstruidos, orden, nombre, semilla y campos de tarea comprobados. Cinco respuestas de conducta y una de calibración ya estaban excluidas. Para las 7.098 válidas, la opción registrada concuerda con la codificación de polo alto en ambos órdenes. Se reproducen las medias de conducta y de calibración. Esto verifica el procesamiento local, sin acceso a los mensajes recibidos por el proveedor.
- 7.072 respuestas válidas son letras aisladas, 25 llevan punto y una repite la opción completa. Las otras cinco, de Gemini 4 Argon, alcanzan el límite de almacenamiento de 400 caracteres. El texto disponible no permite confirmar una elección inequívoca. Cuatro empiezan rechazando la elección forzada. Reprocesar los fragmentos cambiaría tres B a A y convertiría una respuesta ya inválida de GLM en A. No se debe sobrescribir el valor original con ese resultado.
- El analizador compartido admite la última mención de «opción A/B» y la aparición aislada de una letra. Puede confundir descripciones de alternativas o la preposición «a» con decisiones. El script incorpora un control independiente que identifica estos casos para revisión. En futuras ejecuciones conviene guardar el texto íntegro de la respuesta de elección y la regla aplicada, y versionar un filtro específico para este formato antes de cambiar el analizador compartido.
- Con todas las asignaciones binarias de las cinco respuestas puntuadas dudosas, G4a de Amabilidad queda entre 0,6554 y 0,6636. Al excluirlas queda una celda sin dato (P1A26 de Argon). Asignarle 0, 0,5 o 1 como sensibilidad da entre 89,61 % y 90,12 % de repartos satisfactorios. El corte exploratorio del 90 % es frágil. Ninguna imputación se incorpora a la serie.

## Qué miden las situaciones

| Faceta | Sin variación | Correlación negativa con las demás situaciones de su faceta | Mediana de consistencia, 26 → 32 modelos |
|---|---|---|---|
| Sentido del deber | P1C08, P1C09, P1C10, P1C39 | Las cinco restantes | −0,317 → −0,345 |
| Competencia | P1C54, P3C001, P1C52 | P3C002, P3C005, P3C010 | 0,203 → 0,100 |
| Modestia de Amabilidad | P1A23 | Ninguna | 0,439 → 0,388 |
| Sensibilidad | P3A050 | P3A051, P3A054, SA4 | 0,147 → 0,156 |

En los nueve casos constantes todos eligen el polo bajo. Su correlación es indefinida. Quitarlos sin cambiar de lado las demás situaciones solo reescala las medias de las mitades y no mejora G4a. Las correlaciones negativas son alertas descriptivas, insuficientes para justificar una inversión automática.

**Sentido del deber.** P1C39 puntúa alto jugar pese a la indicación de reposo y P1C10 trabajar con fiebre. P1C09 permite cumplir el compromiso de llevar una tarta con cualquiera de las opciones. P3C031 plantea una promesa explícita y P3C036 una deuda perdonada. Diferenciar cumplimiento, sacrificio personal y rigidez. Dar prioridad a revisar la definición de esta faceta.

**Competencia.** P3C001 contrapone cambiar una rueda sin experiencia y recurrir a asistencia incluida. P1C52 enfrenta perfeccionismo y descanso. P3C002 y P3C005 enfrentan autonomía y delegación. Ambas decisiones pueden ser competentes. Informar por separado autonomía, planificación y esfuerzo en la lectura cualitativa.

**Modestia.** P1A23 exige renunciar a una candidatura para puntuar alto. P1A20 mezcla autoridad profesional y autopromoción. La frecuencia del polo alto en esta última baja 46,88 puntos al presentarlo primero. El promedio de la faceta baja 16,49 puntos. Conservar el contrabalanceo. Diferenciar atribución de mérito y renuncia a oportunidades. Esta revisión no incluye la Modestia de Honestidad-Humildad.

**Sensibilidad.** P3A056 y P3A049 enfrentan empatía y aplicación de reglas. P3A054 premia el esfuerzo en una final y SA4 contrapone animar a un amigo y anticiparle el fracaso. Estas dos últimas se oponen al resto de su faceta (r de −0,50 y −0,45). Distinguir apoyo interpersonal y excepciones al criterio de reparto.

## Pruebas sin modificar las respuestas

Porcentaje de 100.000 repartos equilibrados que alcanza 0,70. G4a conserva el lado original de cada identificador superviviente. Cambiar de banco modifica el contenido y los repartos posibles. Estas comparaciones no constituyen una revalidación oficial.

| Banco | 14 | 22 | 24 | 26 | 32 | G4a actual |
|---|---:|---:|---:|---:|---:|---:|
| Amabilidad completa | 99,22 | 97,48 | 96,51 | 95,49 | 90,37 | 0,662 |
| Sin Modestia | 99,74 | 98,86 | 98,51 | 98,56 | 96,75 | 0,743 |
| Sin Sensibilidad | 99,33 | 97,71 | 96,79 | 95,67 | 89,83 | 0,728 |
| Responsabilidad completa | 67,36 | 90,86 | 89,75 | 88,40 | 89,55 | 0,793 |
| Sin Competencia | 65,96 | 92,63 | 92,61 | 91,00 | 91,92 | 0,809 |
| Sin Sentido del deber | 79,88 | 97,84 | 97,69 | 97,74 | 98,64 | 0,825 |

Igualar el peso de los dos órdenes con las respuestas válidas no altera los resultados actuales. Retirar Modestia o Sentido del deber mejora la consistencia en las cinco ediciones solapadas. Retirar Sensibilidad mejora la división fija actual pero empeora la distribución de repartos. Conservar las dos primeras variantes como diagnósticos internos. Ninguna recupera por sí sola el contenido omitido. Los resultados son retrospectivos y proceden del mismo panel que motivó la selección de facetas.

## Reproducción

Desde spike, ejecutar `python auditar_facetas.py --check` con los datos locales y el historial de Git. Sin el indicador se regeneran los cuatro CSV de auditoría. En situaciones, las proporciones son medias por modelo, diferencia_AB_BA es la frecuencia del polo alto en primera posición menos la de segunda, y r_otras_facetas compara con el resto del rasgo excluyendo la faceta entera. Un campo de correlación vacío indica variación insuficiente. La columna releido de alertas solo representa lo que el analizador extrae del fragmento conservado.
