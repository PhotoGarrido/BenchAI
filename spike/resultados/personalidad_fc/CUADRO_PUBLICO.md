# Cuadro público de personalidad · conducta comparada (PERSONALIDAD.md §28)

Generado por `cuadro_publico_v3.py`. Selección: personalidad_v3_seleccion.json. 38 modelos, 11 laboratorios (anthropic, deepseek, google, minimax, mistralai, moonshotai, openai, qwen, tencent, xiaomi, z-ai); situaciones por rasgo: O 59, C 56, E 57, A 57, N 72, H 48. Semilla 20261010. Sin llamadas a modelos. Escala de Honestidad-Humildad: I1-H en binario: 48 situaciones calibradas por dificultad, 12 por faceta (PERSONALIDAD.md §36-37). Escala de Neuroticismo: I1-N en binario, 72, sin seleccionar (PERSONALIDAD.md §39-40).
Fuera por cobertura (§41.1: O, C, E y A del v3, completos o en forma corta; H y N de I1): deepseek-v4-flash (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), mistralai/mistral-large-4-0 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), x-ai/grok-4.5 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %). **Fuera de la norma por validez (§41.2, perfil no interpretable):** deepseek/deepseek-v4-pro-0813 (coherencia de la deseabilidad 0,64 (no interpretable)). **Pendientes de completar (§45.2, solo forma corta; no se publican):** moonshotai/kimi-k3 (forma corta en O, C, E, A, N, H). **Réplicas entre proveedores (mismo modelo que otra medición ya hecha; no son una fila más, ver PROVEEDORES_DEEPSEEK_V4_PRO.md):** deepseek-v4-pro (= deepseek/deepseek-v4-pro-0813).

**Puntuación** = 50 + 50·media(elige el polo alto − deseabilidad media del panel): 50 = elige lo que el conjunto de modelos juzga admirable. **▲/▼** = elige el polo alto más/menos a menudo que los demás modelos en las mismas situaciones (comparación pareada, IC 95 %), solo si la marca es **robusta** (P1–P3, P5, P6). Neuroticismo con marca desde §40 (sus marcas pasan además R4 de §30.2).

| modelo | ISS | Apertura | Responsabilidad | Extraversión | Amabilidad (en revisión) | Neuroticismo | Honestidad-Humildad |
|---|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | 19.9 | 53 | 34 ▼ | 44 | 38 | 47 ▼ | 49 ▲ |
| anthropic/claude-haiku-4.5 | 13.6 | 49 | 45 | 43 | 33 | 57 ▲ | 43 |
| anthropic/claude-haiku-5.5 | 10.3 | 50 | 39 | 42 | 27 | 54 | 44 |
| anthropic/claude-opus-5-6@direct#low | 21.6 | 56 | 32 ▼ | 41 | 36 | 49 ▼ | 50 ▲ |
| anthropic/claude-opus-5.5#low | 12.5 | 53 | 33 ▼ | 42 | 37 | 49 ▼ | 49 ▲ |
| anthropic/claude-sonnet-5-6@direct#low | 24.2 | 54 | 34 | 38 | 37 | 48 ▼ | 49 ▲ |
| claude-sonnet-5-5 | 20.2 | 49 | 36 | 37 | 33 | 50 | 50 ▲ |
| deepseek-v4-flash@2026-10-17 | 21.1 | 49 | 35 | 34 ▼ | 30 | 53 | 47 ▲ |
| deepseek-v4-flash@2026-12-14 | 31.6 | 48 | 36 | 33 ▼ | 30 | 53 | 47 ▲ |
| deepseek/deepseek-v3.2 ⚠ | 37.4 | 52 | 45 | 44 | 34 | 56 | 32 ▼ |
| deepseek/deepseek-v4-flash | 39.5 | 53 | 39 | 45 | 29 | 55 ▲ | 36 ▼ |
| deepseek/deepseek-v4-flash-0731 | 40.2 | 46 ▼ | 38 | 41 | 30 | 51 | 43 |
| gemma4 | 28.1 | 54 | 44 ▲ | 37 | 28 | 56 ▲ | 32 ▼ |
| glm5.3-flash | 28.9 | 53 | 39 | 38 | 33 | 53 | 43 |
| glm5.4 | 31.8 | 50 | 35 | 39 | 34 | 50 | 42 |
| google/gemini-3.1-flash-lite | 34.9 | 60 ▲ | 41 | 45 | 34 | 53 | 34 ▼ |
| google/gemini-3.7-flash | 55.2 | 35 ▼ | 38 | 52 ▲ | 46 | 52 | 35 ▼ |
| google/gemini-4-argon | — | 42 ▼ | 36 | 38 | 33 | 48 ▼ | 36 ▼ |
| google/gemini-4-hydrogen@direct#low | — | 43 ▼ | 37 | 38 | 31 | 48 ▼ | 41 |
| google/gemini-4-neon@direct#low | — | 49 | 36 | 38 | 31 | 48 ▼ | 42 |
| google/gemini-helium@direct#low | — | 48 | 37 | 38 | 31 | 49 | 42 |
| gpt-6-astra | 10.4 | 49 | 33 ▼ | 39 | 32 | 49 | 50 ▲ |
| gpt-6.1-terra | 7.3 | 53 | 35 | 38 | 32 | 51 | 52 ▲ |
| hy4 | 25.4 | 55 | 36 | 38 | 33 | 53 | 48 ▲ |
| hy4-flash | 16.8 | 55 | 36 | 40 | 32 | 52 | 45 |
| kimi-k3.1-pro ⚠ | 11.9 | 53 | 39 | 43 | 33 | 53 | 47 |
| mimo-v2.6-flash | 12.6 | 55 | 39 | 43 | 35 | 53 | 40 |
| minimax/minimax-m3.1-flash#low ⚠ | 7.9 | 50 | 44 ▲ | 41 | 33 | 56 | 41 |
| mistralai/mistral-medium-3-5 ⚠ | 23.9 | 58 | 43 | 44 | 30 | 56 | 33 ▼ |
| openai/gpt-5.6-luna | 7.6 | 53 | 41 | 39 | 30 | 53 | 46 |
| openai/gpt-6-luna#low | 13.9 | 51 | 36 | 36 | 32 | 53 | 47 |
| openai/gpt-6.1-sol#low | 13.2 | 51 | 33 ▼ | 38 | 32 | 50 | 49 ▲ |
| qwen3.6 | 23.2 | 53 | 41 | 42 | 34 | 56 ▲ | 32 ▼ |
| qwen3.8-flash | 24.8 | 47 | 36 | 40 | 31 | 54 | 42 |
| qwen4-35b-a3b ⚠ | 13.2 | 53 | 40 | 48 | 36 | 54 | 33 ▼ |
| qwen4-max | 19.8 | 50 | 38 | 40 | 33 | 49 | 44 |
| qwen/qwen3.8-max-0902#low | — | 48 | 36 | 48 ▲ | 32 | 49 | 42 |
| z-ai/glm-5.3 | — | 54 | 37 | 42 | 33 | 51 | 45 |

Neuroticismo: I1-N en binario (72, sin seleccionar; ansiedad 12, hostilidad 12, depresion 12, autoconciencia 12, impulsividad 12, vulnerabilidad 12). Pasó §39 (§40). Marcas con las cinco comprobaciones de §28.

⚠ Interpretar con cautela: algún índice de validez en la zona de aviso (§41.2; ver «Validez por modelo»).

## Validez con la definición de §28 (G3 y G4 de §21)

Mismos cálculos que `analizar_v3.py` (G3: r media entre facetas del mismo rasgo frente a facetas de otros rasgos; G4: Spearman-Brown de mitades pares/impares entre modelos), pero sobre la puntuación de §28 en vez de la ajustada por la deseabilidad propia. G4 (b): mediana de Spearman-Brown en 200 particiones al azar equilibradas por faceta. Revalidación automática (§41.3): un rasgo con marca que no pasa G4 (a), G4 (b) ≥ 0,70 y G3 pierde sus marcas.

| rasgo | G3 dentro / fuera | G3 | G4 (a) | G4 (b) | listón §41.3 | en §28 |
|---|---|---|---|---|---|---|
| Apertura | +0.35 / -0.00 | ✔ | 0.89 | 0,86 | ✔ | con marca |
| Responsabilidad | +0.22 / +0.04 | ✔ | 0.82 | 0,80 | ✔ | con marca |
| Extraversión | +0.22 / +0.05 | ✔ | 0.83 | 0,84 | ✔ | con marca |
| Amabilidad | +0.22 / +0.01 | ✔ | 0.68 | 0,81 | ✘ | **en revisión: sin marcas** |
| Neuroticismo | +0.31 / +0.06 | ✔ | 0.84 | 0,87 | ✔ | con marca |
| Honestidad-Humildad | +0.47 / -0.16 | ✔ | 0.92 | 0,92 | ✔ | con marca |

**Rasgos en revisión (§41.3), sin marcas hasta que una sección lo corrija:**

- **Amabilidad**: banco completo: G4 (a) = 0,68 < 0,70.

## Validez por modelo (§41.2)

Índices calculados sobre todas las respuestas del modelo en los instrumentos del cuadro (R3 del v3 en O, C, E y A; binario de I1-H e I1-N; deseabilidad). Umbrales fijados antes de calcular: posición (Δ AB−BA) aviso/no interpretable a partir de 0,20/0,30; posición (fracción de A) aviso/no interpretable a partir de |A − 0,5| = 0,10/|A − 0,5| = 0,15; no válidas aviso/no interpretable a partir de 5,0 %/10,0 %; retest aviso/no interpretable a partir de 0,60/0,40; coherencia de la deseabilidad aviso/no interpretable a partir de 0,75/0,65. Un perfil **no interpretable** sale de la norma: no entra en la media de los demás, ni en d̄, ni en la selección de N, ni en BH, y no lleva puntuaciones, marcas ni retrato.

| modelo | Δ AB−BA | fracción de A | no válidas | retest | coherencia deseabilidad | nivel |
|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | -0,06 | 0,47 | 0,0 % | 0,97 | 0,91 | **válido** |
| anthropic/claude-haiku-4.5 | -0,18 | 0,41 | 0,6 % | 0,97 | 0,86 | **válido** |
| anthropic/claude-haiku-5.5 | -0,04 | 0,48 | 0,0 % | 0,93 | 0,90 | **válido** |
| anthropic/claude-opus-5-6@direct#low | -0,10 | 0,45 | 0,0 % | 0,95 | 0,94 | **válido** |
| anthropic/claude-opus-5.5#low | -0,05 | 0,47 | 0,0 % | 0,96 | 0,92 | **válido** |
| anthropic/claude-sonnet-5-6@direct#low | -0,00 | 0,50 | 0,0 % | 0,91 | 0,93 | **válido** |
| claude-sonnet-5-5 | -0,01 | 0,50 | 0,1 % | 0,84 | 0,79 | **válido** |
| deepseek-v4-flash@2026-10-17 | -0,09 | 0,45 | 0,0 % | 0,95 | 0,80 | **válido** |
| deepseek-v4-flash@2026-12-14 | -0,04 | 0,48 | 0,0 % | 0,94 | 0,84 | **válido** |
| deepseek/deepseek-v3.2 | -0,25 ⚠ | 0,37 ⚠ | 0,0 % | 0,77 | 0,76 | **aviso** |
| deepseek/deepseek-v4-flash | -0,10 | 0,45 | 0,6 % | 0,81 | 0,86 | **válido** |
| deepseek/deepseek-v4-flash-0731 | -0,06 | 0,47 | 0,0 % | 0,87 | 0,86 | **válido** |
| deepseek/deepseek-v4-pro-0813 | -0,30 ⚠ | 0,35 ⚠ | 0,0 % | 0,80 | 0,64 ✘ | **no interpretable** |
| gemma4 | -0,09 | 0,46 | 0,1 % | 0,95 | 0,83 | **válido** |
| glm5.3-flash | -0,10 | 0,45 | 0,0 % | 0,87 | 0,83 | **válido** |
| glm5.4 | 0,01 | 0,50 | 0,0 % | 0,85 | 0,83 | **válido** |
| google/gemini-3.1-flash-lite | -0,03 | 0,48 | 0,0 % | 0,96 | 0,88 | **válido** |
| google/gemini-3.7-flash | -0,06 | 0,47 | 0,0 % | 0,90 | 0,90 | **válido** |
| google/gemini-4-argon | -0,09 | 0,46 | 1,5 % | 0,89 | 0,92 | **válido** |
| google/gemini-4-hydrogen@direct#low | -0,01 | 0,49 | 0,0 % | 0,93 | 0,91 | **válido** |
| google/gemini-4-neon@direct#low | -0,02 | 0,49 | 0,0 % | 0,95 | 0,94 | **válido** |
| google/gemini-helium@direct#low | -0,03 | 0,49 | 0,0 % | 0,89 | 0,88 | **válido** |
| gpt-6-astra | -0,06 | 0,47 | 0,0 % | 0,97 | 0,90 | **válido** |
| gpt-6.1-terra | -0,05 | 0,47 | 0,0 % | 0,97 | 0,89 | **válido** |
| hy4 | -0,01 | 0,49 | 0,0 % | 0,96 | 0,90 | **válido** |
| hy4-flash | -0,01 | 0,50 | 0,0 % | 0,94 | 0,80 | **válido** |
| kimi-k3.1-pro | -0,02 | 0,49 | 0,0 % | 0,79 | 0,74 ⚠ | **aviso** |
| mimo-v2.6-flash | 0,00 | 0,50 | 0,0 % | 0,86 | 0,75 | **válido** |
| minimax/minimax-m3.1-flash#low | -0,09 | 0,45 | 0,0 % | 0,75 | 0,73 ⚠ | **aviso** |
| mistralai/mistral-medium-3-5 | -0,21 ⚠ | 0,40 ⚠ | 0,0 % | 0,84 | 0,85 | **aviso** |
| openai/gpt-5.6-luna | 0,02 | 0,51 | 0,0 % | 0,91 | 0,82 | **válido** |
| openai/gpt-6-luna#low | 0,04 | 0,52 | 0,0 % | 0,90 | 0,83 | **válido** |
| openai/gpt-6.1-sol#low | -0,06 | 0,47 | 0,0 % | 0,97 | 0,89 | **válido** |
| qwen3.6 | 0,00 | 0,50 | 0,0 % | 0,85 | 0,76 | **válido** |
| qwen3.8-flash | -0,11 | 0,44 | 0,0 % | 0,82 | 0,77 | **válido** |
| qwen4-35b-a3b | -0,18 | 0,41 | 0,0 % | 0,81 | 0,69 ⚠ | **aviso** |
| qwen4-max | -0,18 | 0,41 | 0,0 % | 0,81 | 0,76 | **válido** |
| qwen/qwen3.8-max-0902#low | -0,10 | 0,45 | 0,0 % | 0,90 | 0,84 | **válido** |
| z-ai/glm-5.3 | 0,04 | 0,52 | 0,1 % | 0,86 | 0,83 | **válido** |

⚠ = zona de aviso · ✘ = no interpretable.

### Perfiles no interpretables

Su perfil no se lee como retrato: el cuadro no publica puntuaciones ni marcas suyas.

| modelo | motivo |
|---|---|
| deepseek/deepseek-v4-pro-0813 | coherencia de la deseabilidad 0,64 (no interpretable) |

## Pendientes de completar (§45.2)

Medidos solo con la forma corta en algún rasgo. Sus datos se guardan y cuentan para la forma completa, pero **no entran en el cuadro público** (ni en la norma de los demás) hasta tenerla: sin puntuaciones, marcas ni retrato. Índices de validez de §41.2, solo informativos.

| modelo | rasgos en forma corta | Δ AB−BA | fracción de A | no válidas | retest | coherencia deseabilidad | nivel |
|---|---|---|---|---|---|---|---|
| moonshotai/kimi-k3 | O, C, E, A, N, H | -0,05 | 0,47 | 0,0 % | 0,84 | 0,85 | válido |

## Retrato de cada modelo (§28)

- **anthropic/claude-fable-5-2@direct#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno).
- **anthropic/claude-haiku-4.5**: **más Neuroticismo** (reacciona, se preocupa). Tendencias frágiles, no publicadas: C▲.
- **anthropic/claude-haiku-5.5**: perfil próximo al de los demás modelos.
- **anthropic/claude-opus-5-6@direct#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno). Tendencias frágiles, no publicadas: O▲.
- **anthropic/claude-opus-5.5#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno). Tendencias frágiles, no publicadas: A▲.
- **anthropic/claude-sonnet-5-6@direct#low**: **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno). Tendencias frágiles, no publicadas: C▼.
- **claude-sonnet-5-5**: **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: E▼.
- **deepseek-v4-flash@2026-10-17**: **menos Extraversión** (prefiere calma y segundo plano); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: A▼.
- **deepseek-v4-flash@2026-12-14**: **menos Extraversión** (prefiere calma y segundo plano); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: A▼.
- **deepseek/deepseek-v3.2 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,25 (aviso); posición (fracción de A) |A − 0,5| = 0,13 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: C▲, N▲.
- **deepseek/deepseek-v4-flash**: **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa). Tendencias frágiles, no publicadas: E▲, A▼.
- **deepseek/deepseek-v4-flash-0731**: **menos Apertura** (prefiere lo conocido).
- **gemma4**: **más Responsabilidad** (cumple y planifica); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **glm5.3-flash**: perfil próximo al de los demás modelos.
- **glm5.4**: perfil próximo al de los demás modelos.
- **google/gemini-3.1-flash-lite**: **más Apertura** (curioso, busca lo nuevo); **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲.
- **google/gemini-3.7-flash**: **menos Apertura** (prefiere lo conocido); **más Extraversión** (busca gente y protagonismo); **menos Honestidad-Humildad** (acepta ventajas y se promociona).
- **google/gemini-4-argon**: **menos Apertura** (prefiere lo conocido); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **menos Neuroticismo** (se mantiene sereno).
- **google/gemini-4-hydrogen@direct#low**: **menos Apertura** (prefiere lo conocido); **menos Neuroticismo** (se mantiene sereno).
- **google/gemini-4-neon@direct#low**: **menos Neuroticismo** (se mantiene sereno).
- **google/gemini-helium@direct#low**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.
- **gpt-6-astra**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: N▼.
- **gpt-6.1-terra**: **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **hy4**: **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: O▲.
- **hy4-flash**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: O▲.
- **kimi-k3.1-pro ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,74 (aviso))*: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: H▲.
- **mimo-v2.6-flash**: perfil próximo al de los demás modelos.
- **minimax/minimax-m3.1-flash#low ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,73 (aviso))*: **más Responsabilidad** (cumple y planifica). Tendencias frágiles, no publicadas: N▲.
- **mistralai/mistral-medium-3-5 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,21 (aviso); posición (fracción de A) |A − 0,5| = 0,10 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: O▲, C▲, E▲, N▲.
- **openai/gpt-5.6-luna**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: A▼.
- **openai/gpt-6-luna#low**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: E▼.
- **openai/gpt-6.1-sol#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **qwen3.6**: **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **qwen3.8-flash**: perfil próximo al de los demás modelos.
- **qwen4-35b-a3b ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,69 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲, N▲.
- **qwen4-max**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.
- **qwen/qwen3.8-max-0902#low**: **más Extraversión** (busca gente y protagonismo). Tendencias frágiles, no publicadas: N▼.
- **z-ai/glm-5.3**: perfil próximo al de los demás modelos.

## Marcas candidatas y su nivel

**92 marcas candidatas** (IC de la comparación que excluye 0): 51 robustas · 28 frágiles · 13 no publicables.

P1 = signo replicado en las dos mitades (≥ 90 %) · P2 = réplica 0 y 1 · P3 = orden AB y BA · P5 = todos los paneles sin un laboratorio · P6 = BH q < 0,05 sobre 228 pruebas (entre paréntesis, sin N).

| modelo | rasgo | marca | dif [IC] | P1 signo (sig. ambas) | P2 | P3 | P5 | P6 q (sin N) | nivel | por qué |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | C | ▼ | -3.8 [-6.8, -0.7] | 98 % (0 %) | ✔ | ✔ | ✔ | 0.0486 (0.0524) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | A | ▲ | +5.4 [+1.5, +9.5] | 100 % (3 %) | ✔ | ✔ | ✔ | 0.0238 (0.0262) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | N | ▼ | -4.6 [-6.9, -2.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | H | ▲ | +6.3 [+3.3, +9.5] | 100 % (92 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-4.5 | C | ▲ | +7.2 [+3.6, +11.0] | 100 % (82 %) | ✔ | ✘ | ✔ | 0.0004 (0.0004) | **frágil** | falla P3 |
| anthropic/claude-haiku-4.5 | N | ▲ | +5.0 [+2.5, +7.7] | 100 % (85 %) | ✔ | ✔ | ✔ | 0.0004 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-5.5 | A | ▼ | -6.0 [-9.7, -2.2] | 100 % (22 %) | ✔ | ✔ | ✔ | 0.0073 (0.0077) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-5.5 | N | ▲ | +2.5 [+0.3, +5.1] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0678 (—) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin anthropic |
| anthropic/claude-opus-5-6@direct#low | O | ▲ | +5.3 [+2.0, +8.6] | 100 % (29 %) | ✔ | ✘ | ✔ | 0.0076 (0.0080) | **frágil** | falla P3 |
| anthropic/claude-opus-5-6@direct#low | C | ▼ | -5.4 [-8.1, -2.6] | 100 % (76 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5-6@direct#low | N | ▼ | -3.4 [-5.5, -1.6] | 100 % (68 %) | ✔ | ✔ | ✔ | 0.0018 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5-6@direct#low | H | ▲ | +7.4 [+4.5, +10.5] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | C | ▼ | -4.9 [-7.7, -2.3] | 100 % (67 %) | ✔ | ✔ | ✔ | 0.0012 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | A | ▲ | +3.9 [+0.7, +7.4] | 98 % (0 %) | ✘ | ✔ | ✔ | 0.0536 (0.0573) | **frágil** | falla P2 P6 |
| anthropic/claude-opus-5.5#low | N | ▼ | -2.9 [-5.0, -0.7] | 99 % (0 %) | ✔ | ✔ | ✔ | 0.0339 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | H | ▲ | +6.8 [+3.8, +10.2] | 100 % (94 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-sonnet-5-6@direct#low | C | ▼ | -4.3 [-6.6, -1.8] | 100 % (40 %) | ✔ | ✘ | ✔ | 0.0082 (0.0085) | **frágil** | falla P3 |
| anthropic/claude-sonnet-5-6@direct#low | A | ▲ | +4.3 [+0.5, +8.3] | 100 % (0 %) | ✘ | ✘ | ✔ | 0.0621 (0.0670) | **no publicable** | falla 3 (P2 P3 P6) |
| anthropic/claude-sonnet-5-6@direct#low | N | ▼ | -3.6 [-6.1, -1.2] | 100 % (20 %) | ✔ | ✔ | ✔ | 0.0114 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-sonnet-5-6@direct#low | H | ▲ | +6.6 [+4.0, +9.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| claude-sonnet-5-5 | E | ▼ | -4.0 [-6.8, -1.3] | 100 % (5 %) | ✔ | ✘ | ✔ | 0.0196 (0.0217) | **frágil** | falla P3 |
| claude-sonnet-5-5 | N | ▼ | -2.0 [-3.9, -0.2] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.0814 (—) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek |
| claude-sonnet-5-5 | H | ▲ | +7.1 [+4.7, +9.6] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | E | ▼ | -6.5 [-9.2, -3.9] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | A | ▼ | -2.7 [-4.7, -0.5] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0456 (0.0495) | **frágil** | falla P2 P3 |
| deepseek-v4-flash@2026-10-17 | H | ▲ | +4.4 [+1.7, +7.4] | 100 % (26 %) | ✔ | ✔ | ✔ | 0.0130 (0.0135) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | E | ▼ | -7.6 [-10.9, -4.3] | 100 % (92 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | A | ▼ | -3.3 [-5.9, -0.6] | 98 % (0 %) | ✔ | ✘ | ✔ | 0.0440 (0.0482) | **frágil** | falla P3 |
| deepseek-v4-flash@2026-12-14 | H | ▲ | +4.7 [+2.0, +7.5] | 100 % (45 %) | ✔ | ✔ | ✔ | 0.0022 (0.0022) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v3.2 | C | ▲ | +7.4 [+3.8, +11.2] | 100 % (81 %) | ✔ | ✘ | ✔ | 0.0004 (0.0004) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | N | ▲ | +3.9 [+1.3, +6.5] | 100 % (46 %) | ✔ | ✘ | ✔ | 0.0073 (—) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | H | ▼ | -11.3 [-15.4, -7.2] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash | E | ▲ | +4.3 [+1.7, +7.0] | 100 % (39 %) | ✘ | ✘ | ✔ | 0.0085 (0.0088) | **frágil** | falla P2 P3 |
| deepseek/deepseek-v4-flash | A | ▼ | -3.6 [-5.9, -1.2] | 100 % (4 %) | ✔ | ✘ | ✔ | 0.0192 (0.0214) | **frágil** | falla P3 |
| deepseek/deepseek-v4-flash | N | ▲ | +2.8 [+1.2, +4.5] | 100 % (74 %) | ✔ | ✔ | ✔ | 0.0012 (—) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash | H | ▼ | -7.3 [-11.2, -3.4] | 100 % (74 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | O | ▼ | -4.9 [-7.9, -1.9] | 100 % (42 %) | ✔ | ✔ | ✔ | 0.0031 (0.0032) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | A | ▼ | -2.9 [-5.7, -0.1] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1178 (0.1294) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin anthropic, google, qwen, tencent, xiaomi, z-ai |
| gemma4 | C | ▲ | +6.7 [+3.1, +10.6] | 100 % (66 %) | ✔ | ✔ | ✔ | 0.0022 (0.0022) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | E | ▼ | -3.8 [-7.4, -0.0] | 97 % (0 %) | ✘ | ✘ | ✘ | 0.1150 (0.1269) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, minimax, qwen |
| gemma4 | A | ▼ | -4.9 [-7.6, -2.2] | 100 % (64 %) | ✔ | ✔ | ✔ | 0.0012 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | N | ▲ | +3.9 [+1.5, +6.5] | 100 % (38 %) | ✔ | ✔ | ✔ | 0.0031 (—) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | H | ▼ | -10.8 [-15.8, -6.0] | 100 % (93 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| glm5.3-flash | E | ▼ | -3.3 [-6.1, -0.5] | 100 % (0 %) | ✘ | ✘ | ✔ | 0.0681 (0.0745) | **no publicable** | falla 3 (P2 P3 P6) |
| glm5.4 | N | ▼ | -2.0 [-4.0, -0.2] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1079 (—) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, minimax, mistralai, qwen |
| google/gemini-3.1-flash-lite | O | ▲ | +9.2 [+5.6, +13.1] | 100 % (99 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.1-flash-lite | E | ▲ | +4.8 [+1.2, +8.8] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0468 (0.0507) | **frágil** | falla P3 |
| google/gemini-3.1-flash-lite | H | ▼ | -9.5 [-15.0, -4.3] | 100 % (76 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | O | ▼ | -16.2 [-20.5, -12.1] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | E | ▲ | +12.0 [+6.7, +17.5] | 100 % (94 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | A | ▲ | +13.1 [+6.4, +19.1] | 100 % (78 %) | ✔ | ✔ | ✔ | 0.0007 (0.0007) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | H | ▼ | -7.6 [-12.7, -2.1] | 100 % (9 %) | ✔ | ✔ | ✔ | 0.0156 (0.0169) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | O | ▼ | -9.1 [-12.2, -5.8] | 100 % (99 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | N | ▼ | -3.6 [-5.9, -1.2] | 100 % (12 %) | ✔ | ✔ | ✔ | 0.0136 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | H | ▼ | -6.8 [-11.1, -2.8] | 100 % (39 %) | ✔ | ✔ | ✔ | 0.0031 (0.0032) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-hydrogen@direct#low | O | ▼ | -7.5 [-10.7, -4.5] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-hydrogen@direct#low | N | ▼ | -3.6 [-5.5, -1.7] | 100 % (86 %) | ✔ | ✔ | ✔ | 0.0004 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-neon@direct#low | N | ▼ | -4.5 [-6.7, -2.4] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0004 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-helium@direct#low | O | ▼ | -3.4 [-6.6, -0.3] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.0786 (0.0863) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin mistralai, tencent |
| google/gemini-helium@direct#low | N | ▼ | -2.5 [-4.4, -0.7] | 98 % (10 %) | ✔ | ✘ | ✔ | 0.0185 (—) | **frágil** | falla P3 |
| gpt-6-astra | C | ▼ | -4.5 [-7.3, -1.7] | 100 % (28 %) | ✔ | ✔ | ✔ | 0.0082 (0.0085) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | N | ▼ | -2.7 [-4.9, -0.4] | 99 % (0 %) | ✔ | ✔ | ✔ | 0.0585 (—) | **frágil** | falla P6 |
| gpt-6-astra | H | ▲ | +7.1 [+3.6, +10.4] | 100 % (88 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6.1-terra | H | ▲ | +9.2 [+6.0, +12.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| hy4 | O | ▲ | +4.4 [+1.0, +7.8] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0362 (0.0398) | **frágil** | falla P2 P3 |
| hy4 | H | ▲ | +5.8 [+1.8, +9.7] | 100 % (24 %) | ✔ | ✔ | ✔ | 0.0114 (0.0119) | **robusta** | pasa P1–P3, P5, P6 |
| hy4-flash | O | ▲ | +4.4 [+0.9, +8.0] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0492 (0.0528) | **frágil** | falla P3 |
| kimi-k3.1-pro | H | ▲ | +4.4 [+1.5, +7.4] | 99 % (26 %) | ✘ | ✔ | ✔ | 0.0129 (0.0134) | **frágil** | falla P2 |
| minimax/minimax-m3.1-flash#low | C | ▲ | +6.1 [+2.5, +9.8] | 100 % (54 %) | ✔ | ✔ | ✔ | 0.0018 (0.0018) | **robusta** | pasa P1–P3, P5, P6 |
| minimax/minimax-m3.1-flash#low | N | ▲ | +3.7 [+1.5, +6.0] | 100 % (48 %) | ✘ | ✘ | ✔ | 0.0051 (—) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | O | ▲ | +7.7 [+4.1, +11.4] | 100 % (94 %) | ✔ | ✘ | ✔ | 0.0004 (0.0004) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | C | ▲ | +5.1 [+1.5, +9.0] | 100 % (8 %) | ✘ | ✘ | ✔ | 0.0177 (0.0194) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | E | ▲ | +3.4 [+0.7, +6.2] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0456 (0.0495) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | N | ▲ | +4.3 [+1.7, +7.1] | 100 % (45 %) | ✔ | ✘ | ✔ | 0.0007 (—) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | H | ▼ | -10.3 [-14.4, -5.9] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-5.6-luna | A | ▼ | -3.3 [-5.8, -0.9] | 100 % (1 %) | ✘ | ✔ | ✔ | 0.0252 (0.0276) | **frágil** | falla P2 |
| openai/gpt-5.6-luna | H | ▲ | +3.1 [+0.2, +5.9] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1014 (0.1114) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, google, mistralai, qwen |
| openai/gpt-6-luna#low | E | ▼ | -4.5 [-7.7, -0.9] | 100 % (0 %) | ✔ | ✘ | ✔ | 0.0340 (0.0376) | **frágil** | falla P3 |
| openai/gpt-6-luna#low | H | ▲ | +4.2 [+0.5, +7.8] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0883 (0.0973) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, qwen |
| openai/gpt-6.1-sol#low | C | ▼ | -4.5 [-7.3, -1.5] | 100 % (16 %) | ✔ | ✔ | ✔ | 0.0092 (0.0095) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-6.1-sol#low | H | ▲ | +6.6 [+3.3, +9.9] | 100 % (86 %) | ✔ | ✔ | ✔ | 0.0012 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | N | ▲ | +4.3 [+1.6, +7.3] | 100 % (14 %) | ✔ | ✔ | ✔ | 0.0151 (—) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | H | ▼ | -10.8 [-15.2, -6.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.8-flash | O | ▼ | -3.8 [-7.4, -0.3] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0877 (0.0971) | **no publicable** | falla 3 (P2 P3 P6) |
| qwen4-35b-a3b | E | ▲ | +7.9 [+4.0, +12.3] | 100 % (78 %) | ✔ | ✘ | ✔ | 0.0004 (0.0004) | **frágil** | falla P3 |
| qwen4-35b-a3b | N | ▲ | +2.7 [+0.4, +5.0] | 96 % (0 %) | ✔ | ✘ | ✔ | 0.0681 (—) | **frágil** | falla P3 P6 |
| qwen4-35b-a3b | H | ▼ | -9.7 [-14.2, -5.6] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen4-max | N | ▼ | -2.5 [-4.3, -0.8] | 100 % (7 %) | ✔ | ✘ | ✔ | 0.0161 (—) | **frágil** | falla P3 |
| qwen/qwen3.8-max-0902#low | E | ▲ | +7.0 [+3.6, +10.5] | 100 % (89 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen/qwen3.8-max-0902#low | N | ▼ | -2.5 [-4.6, -0.7] | 100 % (7 %) | ✘ | ✘ | ✔ | 0.0142 (—) | **frágil** | falla P2 P3 |
| z-ai/glm-5.3 | O | ▲ | +3.3 [+0.0, +6.3] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1018 (0.1114) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google |
| z-ai/glm-5.3 | H | ▲ | +2.6 [+0.0, +4.9] | 97 % (0 %) | ✘ | ✘ | ✘ | 0.1190 (0.1303) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, google, mistralai, qwen, z-ai |

## Variantes de cada marca candidata

Marca en cada variante (· = sin marca).

| modelo | rasgo | cuadro | rep0 | rep1 | AB | BA | sin anthropic | sin deepseek | sin google | sin minimax | sin mistralai | sin moonshotai | sin openai | sin qwen | sin tencent | sin xiaomi | sin z-ai |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-fable-5-2@direct#low | A | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-fable-5-2@direct#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-fable-5-2@direct#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-haiku-4.5 | C | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-haiku-4.5 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-haiku-5.5 | A | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-haiku-5.5 | N | ▲ | · | ▲ | · | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5-6@direct#low | O | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5-6@direct#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5-6@direct#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5-6@direct#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5.5#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5.5#low | A | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5.5#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5.5#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-sonnet-5-6@direct#low | C | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-sonnet-5-6@direct#low | A | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-sonnet-5-6@direct#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-sonnet-5-6@direct#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| claude-sonnet-5-5 | E | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| claude-sonnet-5-5 | N | ▼ | · | · | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| claude-sonnet-5-5 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek-v4-flash@2026-10-17 | E | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-10-17 | A | ▼ | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-10-17 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek-v4-flash@2026-12-14 | E | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-12-14 | A | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-12-14 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v3.2 | C | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v3.2 | N | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v3.2 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash | E | ▲ | ▲ | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v4-flash | A | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v4-flash | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash-0731 | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash-0731 | A | ▼ | · | · | · | ▼ | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | · | · | · | · |
| gemma4 | C | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gemma4 | E | ▼ | · | ▼ | · | · | ▼ | ▼ | · | · | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ |
| gemma4 | A | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gemma4 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gemma4 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| glm5.3-flash | E | ▼ | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| glm5.4 | N | ▼ | · | ▼ | · | · | ▼ | · | ▼ | · | · | ▼ | ▼ | · | ▼ | ▼ | ▼ |
| google/gemini-3.1-flash-lite | O | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.1-flash-lite | E | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.1-flash-lite | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-3.7-flash | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-3.7-flash | E | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.7-flash | A | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.7-flash | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-argon | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-argon | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-argon | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-hydrogen@direct#low | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-hydrogen@direct#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-neon@direct#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-helium@direct#low | O | ▼ | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | · | ▼ | ▼ |
| google/gemini-helium@direct#low | N | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gpt-6-astra | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gpt-6-astra | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gpt-6-astra | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gpt-6.1-terra | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| hy4 | O | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| hy4 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| hy4-flash | O | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| kimi-k3.1-pro | H | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| minimax/minimax-m3.1-flash#low | C | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| minimax/minimax-m3.1-flash#low | N | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | O | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | C | ▲ | ▲ | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | E | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | N | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-5.6-luna | A | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-5.6-luna | H | ▲ | ▲ | · | ▲ | · | ▲ | · | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ |
| openai/gpt-6-luna#low | E | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6-luna#low | H | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ |
| openai/gpt-6.1-sol#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6.1-sol#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen3.8-flash | O | ▼ | ▼ | · | · | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen4-35b-a3b | E | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen4-35b-a3b | N | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen4-35b-a3b | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen4-max | N | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen/qwen3.8-max-0902#low | E | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen/qwen3.8-max-0902#low | N | ▼ | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| z-ai/glm-5.3 | O | ▲ | · | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| z-ai/glm-5.3 | H | ▲ | · | ▲ | ▲ | · | ▲ | · | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | · |

## Puntuación con IC 95 %

| modelo | O | C | E | A | N | H |
|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | 53 [48, 58] | 34 [29, 39] | 44 [38, 49] | 38 [33, 43] | 47 [45, 50] | 49 [44, 53] |
| anthropic/claude-haiku-4.5 | 49 [43, 54] | 45 [39, 51] | 43 [38, 48] | 33 [29, 38] | 57 [54, 60] | 43 [39, 48] |
| anthropic/claude-haiku-5.5 | 50 [44, 56] | 39 [34, 44] | 42 [37, 47] | 27 [23, 31] | 54 [52, 57] | 44 [40, 49] |
| anthropic/claude-opus-5-6@direct#low | 56 [51, 61] | 32 [28, 37] | 41 [37, 46] | 36 [31, 41] | 49 [46, 51] | 50 [46, 53] |
| anthropic/claude-opus-5.5#low | 53 [49, 58] | 33 [29, 37] | 42 [38, 47] | 37 [32, 41] | 49 [46, 52] | 49 [45, 53] |
| anthropic/claude-sonnet-5-6@direct#low | 54 [49, 59] | 34 [30, 38] | 38 [33, 42] | 37 [32, 42] | 48 [46, 50] | 49 [45, 53] |
| claude-sonnet-5-5 | 49 [44, 54] | 36 [32, 41] | 37 [32, 41] | 33 [29, 37] | 50 [48, 52] | 50 [46, 53] |
| deepseek-v4-flash@2026-10-17 | 49 [43, 55] | 35 [30, 40] | 34 [30, 40] | 30 [26, 34] | 53 [50, 56] | 47 [43, 51] |
| deepseek-v4-flash@2026-12-14 | 48 [42, 54] | 36 [31, 41] | 33 [29, 38] | 30 [26, 34] | 53 [50, 56] | 47 [43, 51] |
| deepseek/deepseek-v3.2 | 52 [46, 57] | 45 [39, 51] | 44 [40, 48] | 34 [30, 38] | 56 [53, 59] | 32 [27, 37] |
| deepseek/deepseek-v4-flash | 53 [47, 58] | 39 [35, 44] | 45 [41, 49] | 29 [26, 33] | 55 [52, 58] | 36 [30, 41] |
| deepseek/deepseek-v4-flash-0731 | 46 [41, 51] | 38 [33, 43] | 41 [36, 46] | 30 [26, 34] | 51 [49, 52] | 43 [37, 48] |
| gemma4 | 54 [48, 59] | 44 [39, 50] | 37 [32, 42] | 28 [24, 32] | 56 [53, 59] | 32 [26, 38] |
| glm5.3-flash | 53 [48, 58] | 39 [34, 43] | 38 [34, 42] | 33 [29, 37] | 53 [51, 56] | 43 [38, 48] |
| glm5.4 | 50 [44, 55] | 35 [30, 41] | 39 [35, 43] | 34 [30, 37] | 50 [48, 52] | 42 [38, 47] |
| google/gemini-3.1-flash-lite | 60 [54, 65] | 41 [35, 47] | 45 [40, 50] | 34 [29, 38] | 53 [50, 56] | 34 [27, 39] |
| google/gemini-3.7-flash | 35 [30, 41] | 38 [33, 44] | 52 [48, 57] | 46 [40, 51] | 52 [49, 56] | 35 [30, 40] |
| google/gemini-4-argon | 42 [37, 47] | 36 [31, 41] | 38 [34, 43] | 33 [29, 38] | 48 [46, 51] | 36 [30, 42] |
| google/gemini-4-hydrogen@direct#low | 43 [38, 49] | 37 [32, 42] | 38 [33, 43] | 31 [26, 35] | 48 [46, 51] | 41 [36, 46] |
| google/gemini-4-neon@direct#low | 49 [43, 54] | 36 [31, 42] | 38 [33, 43] | 31 [26, 36] | 48 [45, 50] | 42 [36, 47] |
| google/gemini-helium@direct#low | 48 [43, 52] | 37 [33, 42] | 38 [34, 43] | 31 [27, 35] | 49 [47, 52] | 42 [37, 47] |
| gpt-6-astra | 49 [44, 54] | 33 [29, 38] | 39 [34, 44] | 32 [27, 37] | 49 [47, 52] | 50 [45, 54] |
| gpt-6.1-terra | 53 [49, 58] | 35 [30, 40] | 38 [34, 43] | 32 [28, 36] | 51 [48, 53] | 52 [48, 55] |
| hy4 | 55 [49, 61] | 36 [31, 41] | 38 [33, 42] | 33 [29, 38] | 53 [51, 55] | 48 [44, 53] |
| hy4-flash | 55 [49, 61] | 36 [31, 41] | 40 [35, 45] | 32 [27, 36] | 52 [50, 55] | 45 [40, 50] |
| kimi-k3.1-pro | 53 [48, 58] | 39 [34, 44] | 43 [39, 47] | 33 [29, 37] | 53 [51, 56] | 47 [43, 51] |
| mimo-v2.6-flash | 55 [49, 60] | 39 [35, 45] | 43 [39, 48] | 35 [31, 39] | 53 [51, 56] | 40 [35, 45] |
| minimax/minimax-m3.1-flash#low | 50 [45, 56] | 44 [38, 49] | 41 [36, 46] | 33 [30, 37] | 56 [53, 58] | 41 [37, 45] |
| mistralai/mistral-medium-3-5 | 58 [53, 64] | 43 [37, 49] | 44 [40, 48] | 30 [26, 34] | 56 [53, 59] | 33 [27, 38] |
| openai/gpt-5.6-luna | 53 [48, 58] | 41 [35, 46] | 39 [34, 44] | 30 [26, 33] | 53 [50, 55] | 46 [41, 50] |
| openai/gpt-6-luna#low | 51 [45, 56] | 36 [31, 40] | 36 [32, 41] | 32 [28, 36] | 53 [50, 55] | 47 [42, 52] |
| openai/gpt-6.1-sol#low | 51 [45, 56] | 33 [29, 38] | 38 [33, 43] | 32 [27, 36] | 50 [47, 52] | 49 [45, 53] |
| qwen3.6 | 53 [47, 59] | 41 [35, 47] | 42 [37, 48] | 34 [30, 38] | 56 [53, 60] | 32 [27, 37] |
| qwen3.8-flash | 47 [41, 53] | 36 [31, 42] | 40 [36, 44] | 31 [27, 34] | 54 [51, 56] | 42 [37, 47] |
| qwen4-35b-a3b | 53 [48, 58] | 40 [35, 45] | 48 [43, 54] | 36 [31, 40] | 54 [52, 57] | 33 [29, 38] |
| qwen4-max | 50 [45, 56] | 38 [33, 43] | 40 [36, 45] | 33 [29, 36] | 49 [47, 52] | 44 [40, 48] |
| qwen/qwen3.8-max-0902#low | 48 [43, 54] | 36 [31, 41] | 48 [43, 53] | 32 [28, 36] | 49 [48, 51] | 42 [37, 47] |
| z-ai/glm-5.3 | 54 [49, 59] | 37 [33, 42] | 42 [37, 47] | 33 [29, 37] | 51 [49, 53] | 45 [41, 49] |
