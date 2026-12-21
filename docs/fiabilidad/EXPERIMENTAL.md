# PsicoBench · Cinco facetas en Amabilidad y Responsabilidad

[Abrir el comparador local](experimental.html) · [708 comparaciones](experimental_modelos.csv) · [30 controles](experimental_controles.csv) · [86 exclusiones](experimental_exclusiones.csv)

**Mantener como estudio paralelo.** La variante mejora la consistencia en el panel actual, pero estrecha el contenido de los dos rasgos. Amabilidad sigue dependiendo de un modelo. Los mismos datos motivaron la decisión de retirar esas facetas, por lo que las cinco ediciones solapadas ofrecen evidencia retrospectiva.

## Qué se ha cambiado

En las mismas cinco ediciones se retiran nueve situaciones de Modestia de Amabilidad y nueve de Sentido del deber de Responsabilidad. Se conserva Modestia de Honestidad-Humildad. El banco actual pasa de 349 a 331 situaciones. Se mantienen los paneles, la selección original de Neuroticismo de 19 situaciones con 14 modelos y 72 después, los controles de admisión, los registros y las calificaciones de respuesta históricas. Quedan fuera del experimento los cambios del lector para futuras altas.

Se reproduce primero la puntuación y la marca de cada modelo y rasgo frente a su edición. Se calcula después la escala reducida con la deseabilidad media del panel, las mismas reglas de robustez y la revalidación de §41.3. G4a conserva el lado histórico de cada identificador. Volver a alternar los identificadores tras retirar preguntas daría 0,907 en A y 0,893 en C, sobreestimando la mejora frente a esta referencia. Se guarda como contraste en g4a_reordenado.

Para evitar que acortar el banco cambie los sorteos de los otros cuatro rasgos se reutilizan sus cálculos originales y se recalcula Benjamini-Hochberg sobre las seis dimensiones con las probabilidades de A y C sustituidas. Se vuelve a comprobar G3 entre facetas de la nueva batería. La columna marca_recalculo_libre muestra el resultado de volver a sortear todo con la secuencia del programa. Esa variante cambia cinco marcas de H en las ediciones de 14, 22 y 24 por efecto de los sorteos. No hay discrepancias de marcas entre métodos en 26 y 32. Los intervalos son del 95 %. Los puestos ordenan cada rasgo por separado, con rango medio para empates.

| Modelos | Marcas oficiales → experimentales | G4a Amabilidad | G4a Responsabilidad |
|---|---|---|---|
| 14 | 21 → 20 | 0,844 → 0,859 | 0,836 → 0,826 |
| 22 | 24 → 26 | 0,769 → 0,787 | 0,844 → 0,830 |
| 24 | 27 → 28 | 0,717 → 0,757 | 0,833 → 0,827 |
| 26 | 31 → 31 | 0,711 → 0,757 | 0,807 → 0,829 |
| 32 | 37 → 41 | 0,662 → 0,743 | 0,793 → 0,825 |

## Qué cambia en 32

- **Amabilidad.** G3 dentro/fuera de 0,426/0,016 y G4b de 0,853. Gemini 3.7 Flash queda por encima de sus pares. Gemma 4, deepseek/deepseek-v4-flash y DeepSeek V4.1 Flash del 14 de diciembre quedan por debajo. Haiku 5.5 pierde su candidatura robusta antes suspendida. Cambio absoluto medio de 0,87 puntos, correlación de puestos de 0,891. HY4 Flash baja 3,05 puntos. Qwen 3.6 e HY4 pierden 11,5 puestos cada uno.
- **Responsabilidad.** G3 dentro/fuera de 0,324/0,078 y G4b de 0,827. Gemma 4 pierde la marca superior y Qwen 3.8 Max 0902 con razonamiento bajo obtiene una inferior. Cambio absoluto medio de 0,82 puntos, correlación de puestos de 0,983. Qwen baja 1,81 puntos.
- **Dependencia del panel.** Con el diagnóstico de [100.000 repartos](auditoria_escenarios.csv), A sube del 90,37 % al 96,75 % y C del 89,55 % al 98,64 %. A supera la alternativa del 90 % en 10 de 11 exclusiones por laboratorio y 31 de 32 individuales. Sin Google queda en 29,71 % y sin Gemini 3.7 Flash en 31,24 % (G4a de 0,348). C supera la alternativa en los 43 casos. Las exclusiones comprueban G3, G4a y los repartos, sin recalcular el perfil individual de cada subconjunto.

## Controles de futuras altas

El lector personalidad-ab-1 guarda completas las respuestas binarias recibidas en las altas v3 e I1-H/N y registra la regla aplicada. Acepta una letra con formato sencillo o la reproducción exacta de una de las líneas de opción. Una respuesta explicativa puede perderse incluso si empieza con una letra válida. El control de los [fragmentos archivados](experimental_lectura.csv) encuentra 59 aceptaciones que ahora serían inválidas de 67.008 registros, 52 de Argon. Siete negativas ya excluidas cambian de etiqueta. El truncamiento histórico impide clasificarlas como errores confirmados. No se han aplicado correcciones retroactivas. Revisar la versión del lector antes de comparar futuras altas con el archivo.

El generador emite alertas informativas de [variabilidad y posición](experimental_orden.csv). En 349 situaciones, 45 son constantes y 43 muestran una diferencia absoluta de al menos 20 puntos porcentuales entre presentar el polo alto primero o segundo, usando modelos con ambos órdenes. El corte es exploratorio. En la variante quedan 40 de cada tipo. No se eliminan por estas alertas.

## Reproducción local

Desde spike, con las dependencias del proyecto y las cinco ediciones disponibles en Git.

```sh
python experimental_cinco.py --check
python control_personalidad.py --check
python test_alta_personalidad.py
python test_ampliacion.py
```

El HTML es una instantánea del análisis. Los CSV usan punto y coma y coma decimal. La [lista de modelos pendientes](catalogo_pendientes.csv) cruza el [catálogo público de OpenRouter](https://openrouter.ai/api/v1/models) consultado el 21 de diciembre de 2026 con las entradas sociales y el cuadro de personalidad. Incluye modelos de texto GPT, Claude y Gemini seleccionados, variantes Pro y referencias de xAI y Mistral. Se excluyen entre otros endpoints de lote, imagen, uso restringido o especializado. Pendiente significa sin entrada en la tabla correspondiente y puede haber registros parciales. Las tarifas en USD por millón de tokens son las indicadas para entrada y salida, sin garantía de acceso ni estimación de consumo de razonamiento.
