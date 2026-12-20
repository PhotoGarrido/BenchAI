# Ampliación de NaN · control previo del 20 de diciembre de 2026

## Identidad de DeepSeek

El [catálogo oficial de NaN](https://nan.builders/docs/models) identifica la versión.
La consulta autenticada GET /v1/models del 20 de diciembre devolvió los dos
alias, sin versión ni tarifa. Su campo created es idéntico en ambos casos y
no identifica el despliegue. La comprobación no utilizó generación de texto.

| ID que recibe NaN | Versión documentada | Identidad en el banco | Estado |
|---|---|---|---|
| deepseek-v4-flash | V4.1 Flash 1214 desde el 14-12-2026 | `deepseek-v4-flash@2026-12-14` | Pendiente en ambas baterías |
| deepseek-v4-pro | V4 Pro 0813 | `deepseek-v4-pro` | Conservar la medición del 10-11-2026 y la réplica de personalidad |

0813 designa la versión. No consta cuándo la activó NaN. La entrada Pro sigue
fuera de la norma como réplica entre proveedores. Para Flash, la versión sin
etiqueta y la del 17 de octubre se reservan al archivo. Las solicitudes futuras
llevan el alias limpio, y los registros guardan por separado la etiqueta.
El identificador de publicación de la nueva versión es deepseek-v4-flash-1214.
Las fechas de las sesiones procederán de los registros reales.

Con cada cambio, actualizar el registro en catalogo_nan.py, el alias y la nota de
generar_benchmark.py y el nombre de web/modelos.json. Verificar los tres antes
de reanudar. La huella conductual consume inferencias y una coincidencia no
garantiza que los pesos sean idénticos.

## Lectura de los resultados

- **ISS.** Se conserva la fórmula v0.4. El archivo benchmark/sensibilidad.json
  contiene la inversión del orden al omitir cada componente, seguida de la
  cifra para pares con intervalos originales disjuntos. El comparador usa
  el intervalo percentil del 95 % de B − A para parejas clasificadas.
  Se reutilizan 2.000 réplicas por medición con permutación determinista por
  ID antes de restar. Supone cadenas independientes entre mediciones.
  Es una exploración sin corrección por multiplicidad. El solape de los
  intervalos individuales y el intervalo de la diferencia responden a
  preguntas distintas. Los intervalos puntuales pueden reflejar falta de
  diversidad observada en pocas cadenas.
- **Personalidad.** benchmark/referencia_26.json conserva los 26 perfiles de
  db6923c, 349 situaciones, su ajuste de deseabilidad y las marcas originales.
  Para cada rasgo la comparación fija usa 50 + 50 veces la media de la
  elección alta menos la deseabilidad congelada. Si falta algún ítem se
  omite el resultado fijo. Las marcas públicas siguen usando el panel actual.
- **Consistencia.** estabilidad.json recalcula G4a y G4b retirando cada
  modelo y cada laboratorio con los mismos ítems y el ajuste actual fijo.
  Esta sensibilidad complementa P5 y no cambia los umbrales de publicación.
- **Cruces.** Solo se enlaza automáticamente un ID único. La correspondencia
  declarada para la preview de MiniMax se señala aparte. La segunda correlación
  excluye previews enlazadas por alias y mediciones sin posición. Un vínculo
  directo tampoco prueba estabilidad de versión en fechas distintas.

## Verificación sin inferencias

Desde la raíz, con el entorno de spike, estas pruebas leen archivos locales.
El test de ampliación regenera el panel en un directorio temporal y verifica
la referencia por SHA-256. El generador de personalidad en modo normal
actualiza estabilidad.json junto al cuadro. No sobrescribe la referencia.

```sh
python spike/test_ampliacion.py
python spike/generar_benchmark.py --check
python web/generar_datos.py --check
```

La contabilidad actual distingue créditos sin valoración en USD y modelos
exentos. Para modelos sin tarifa, el plan social avisa y el alta de
personalidad con control de gasto requiere una tarifa antes de ejecutar.
Consultar [condiciones de la API](https://nan.builders/docs/api) y
[tarifas del plan](https://cloud.nan.builders/tokens) al preparar el presupuesto.
