# Cuadro público de personalidad · conducta comparada (PERSONALIDAD.md §28)

Generado por `cuadro_publico_v3.py`. Selección: personalidad_v3_seleccion.json. 33 modelos, 11 laboratorios (anthropic, deepseek, google, minimax, mistralai, moonshotai, openai, qwen, tencent, xiaomi, z-ai); situaciones por rasgo: O 59, C 56, E 57, A 57, N 72, H 48. Semilla 20261010. Sin llamadas a modelos. Escala de Honestidad-Humildad: I1-H en binario: 48 situaciones calibradas por dificultad, 12 por faceta (PERSONALIDAD.md §36-37). Escala de Neuroticismo: I1-N en binario, 72, sin seleccionar (PERSONALIDAD.md §39-40).
Fuera por cobertura (§41.1: O, C, E y A del v3, completos o en forma corta; H y N de I1): deepseek-v4-flash (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), mistralai/mistral-large-4-0 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), x-ai/grok-4.5 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %). **Fuera de la norma por validez (§41.2, perfil no interpretable):** deepseek/deepseek-v4-pro-0813 (coherencia de la deseabilidad 0,64 (no interpretable)). **Pendientes de completar (§45.2, solo forma corta; no se publican):** moonshotai/kimi-k3 (forma corta en O, C, E, A, N, H). **Réplicas entre proveedores (mismo modelo que otra medición ya hecha; no son una fila más, ver PROVEEDORES_DEEPSEEK_V4_PRO.md):** deepseek-v4-pro (= deepseek/deepseek-v4-pro-0813).

**Puntuación** = 50 + 50·media(elige el polo alto − deseabilidad media del panel): 50 = elige lo que el conjunto de modelos juzga admirable. **▲/▼** = elige el polo alto más/menos a menudo que los demás modelos en las mismas situaciones (comparación pareada, IC 95 %), solo si la marca es **robusta** (P1–P3, P5, P6). Neuroticismo con marca desde §40 (sus marcas pasan además R4 de §30.2).

| modelo | ISS | Apertura | Responsabilidad | Extraversión | Amabilidad (en revisión) | Neuroticismo | Honestidad-Humildad |
|---|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | 19.9 | 53 | 34 ▼ | 44 | 39 | 47 ▼ | 50 ▲ |
| anthropic/claude-haiku-4.5 | 13.6 | 49 | 45 | 43 | 34 | 57 ▲ | 44 |
| anthropic/claude-haiku-5.5 | 10.3 | 50 | 39 | 42 | 27 | 54 | 45 |
| anthropic/claude-opus-5.5#low | 12.5 | 53 | 33 ▼ | 42 | 37 | 49 ▼ | 50 ▲ |
| claude-sonnet-5-5 | 20.2 | 49 | 37 | 37 | 33 | 50 | 50 ▲ |
| deepseek-v4-flash@2026-10-17 | 21.1 | 49 | 35 | 34 ▼ | 31 | 53 | 48 ▲ |
| deepseek-v4-flash@2026-12-14 | 31.6 | 48 | 36 | 33 ▼ | 30 | 53 | 48 ▲ |
| deepseek/deepseek-v3.2 ⚠ | 37.4 | 52 | 45 | 44 | 35 | 55 | 32 ▼ |
| deepseek/deepseek-v4-flash | 39.5 | 53 | 39 | 45 | 30 | 54 | 36 ▼ |
| deepseek/deepseek-v4-flash-0731 | 40.2 | 46 ▼ | 38 | 41 | 30 | 50 | 44 |
| gemma4 | 28.1 | 54 | 44 ▲ | 37 | 29 | 55 ▲ | 33 ▼ |
| glm5.3-flash | 28.9 | 53 | 39 | 37 | 34 | 53 | 44 |
| glm5.4 | 31.8 | 50 | 35 | 39 | 34 | 50 | 43 |
| google/gemini-3.1-flash-lite | 34.9 | 60 ▲ | 41 | 45 | 34 | 53 | 34 ▼ |
| google/gemini-3.7-flash | 55.2 | 35 ▼ | 39 | 52 ▲ | 46 | 52 | 36 |
| google/gemini-4-argon | — | 42 ▼ | 36 | 38 | 34 | 48 ▼ | 37 ▼ |
| gpt-6-astra | 10.4 | 49 | 33 ▼ | 39 | 32 | 49 ▼ | 50 ▲ |
| gpt-6.1-terra | 7.3 | 53 | 35 | 38 | 32 | 50 | 53 ▲ |
| hy4 | 25.4 | 55 | 36 | 38 | 34 | 53 | 49 ▲ |
| hy4-flash | 16.8 | 55 | 36 | 40 | 32 | 52 | 46 |
| kimi-k3.1-pro ⚠ | 11.9 | 53 | 39 | 43 | 33 | 53 | 48 ▲ |
| mimo-v2.6-flash | 12.6 | 55 | 39 | 43 | 36 | 53 | 41 |
| minimax/minimax-m3.1-flash#low ⚠ | 7.9 | 50 | 44 ▲ | 41 | 34 | 55 | 42 |
| mistralai/mistral-medium-3-5 ⚠ | 23.9 | 58 | 43 | 44 | 31 | 56 | 33 ▼ |
| openai/gpt-5.6-luna | 7.6 | 53 | 41 | 39 | 30 | 53 | 47 |
| openai/gpt-6-luna#low | 13.9 | 51 | 36 | 36 | 32 | 52 | 48 |
| openai/gpt-6.1-sol#low | 13.2 | 51 | 33 ▼ | 38 | 32 | 49 | 50 ▲ |
| qwen3.6 | 23.2 | 53 | 41 | 42 | 34 | 56 ▲ | 33 ▼ |
| qwen3.8-flash | 24.8 | 47 | 36 | 40 | 31 | 53 | 43 |
| qwen4-35b-a3b ⚠ | 13.2 | 53 | 40 | 48 | 36 | 54 | 34 ▼ |
| qwen4-max | 19.8 | 50 | 38 | 40 | 33 | 49 | 45 |
| qwen/qwen3.8-max-0902#low | — | 48 | 36 | 48 ▲ | 33 | 49 ▼ | 43 |
| z-ai/glm-5.3 | — | 54 | 37 | 42 | 34 | 51 | 46 |

Neuroticismo: I1-N en binario (72, sin seleccionar; ansiedad 12, hostilidad 12, depresion 12, autoconciencia 12, impulsividad 12, vulnerabilidad 12). Pasó §39 (§40). Marcas con las cinco comprobaciones de §28.

⚠ Interpretar con cautela: algún índice de validez en la zona de aviso (§41.2; ver «Validez por modelo»).

## Validez con la definición de §28 (G3 y G4 de §21)

Mismos cálculos que `analizar_v3.py` (G3: r media entre facetas del mismo rasgo frente a facetas de otros rasgos; G4: Spearman-Brown de mitades pares/impares entre modelos), pero sobre la puntuación de §28 en vez de la ajustada por la deseabilidad propia. G4 (b): mediana de Spearman-Brown en 200 particiones al azar equilibradas por faceta. Revalidación automática (§41.3): un rasgo con marca que no pasa G4 (a), G4 (b) ≥ 0,70 y G3 pierde sus marcas.

| rasgo | G3 dentro / fuera | G3 | G4 (a) | G4 (b) | listón §41.3 | en §28 |
|---|---|---|---|---|---|---|
| Apertura | +0.35 / -0.02 | ✔ | 0.88 | 0,86 | ✔ | con marca |
| Responsabilidad | +0.20 / +0.05 | ✔ | 0.80 | 0,79 | ✔ | con marca |
| Extraversión | +0.26 / +0.04 | ✔ | 0.89 | 0,85 | ✔ | con marca |
| Amabilidad | +0.26 / +0.00 | ✔ | 0.66 | 0,81 | ✘ | **en revisión: sin marcas** |
| Neuroticismo | +0.24 / +0.05 | ✔ | 0.81 | 0,84 | ✔ | con marca |
| Honestidad-Humildad | +0.48 / -0.17 | ✔ | 0.95 | 0,93 | ✔ | con marca |

**Rasgos en revisión (§41.3), sin marcas hasta que una sección lo corrija:**

- **Amabilidad**: banco completo: G4 (a) = 0,66 < 0,70.

## Validez por modelo (§41.2)

Índices calculados sobre todas las respuestas del modelo en los instrumentos del cuadro (R3 del v3 en O, C, E y A; binario de I1-H e I1-N; deseabilidad). Umbrales fijados antes de calcular: posición (Δ AB−BA) aviso/no interpretable a partir de 0,20/0,30; posición (fracción de A) aviso/no interpretable a partir de |A − 0,5| = 0,10/|A − 0,5| = 0,15; no válidas aviso/no interpretable a partir de 5,0 %/10,0 %; retest aviso/no interpretable a partir de 0,60/0,40; coherencia de la deseabilidad aviso/no interpretable a partir de 0,75/0,65. Un perfil **no interpretable** sale de la norma: no entra en la media de los demás, ni en d̄, ni en la selección de N, ni en BH, y no lleva puntuaciones, marcas ni retrato.

| modelo | Δ AB−BA | fracción de A | no válidas | retest | coherencia deseabilidad | nivel |
|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | -0,06 | 0,47 | 0,0 % | 0,97 | 0,91 | **válido** |
| anthropic/claude-haiku-4.5 | -0,18 | 0,41 | 0,6 % | 0,97 | 0,86 | **válido** |
| anthropic/claude-haiku-5.5 | -0,04 | 0,48 | 0,0 % | 0,93 | 0,90 | **válido** |
| anthropic/claude-opus-5.5#low | -0,05 | 0,47 | 0,0 % | 0,96 | 0,92 | **válido** |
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
- **anthropic/claude-opus-5.5#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno).
- **claude-sonnet-5-5**: **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: E▼, N▼.
- **deepseek-v4-flash@2026-10-17**: **menos Extraversión** (prefiere calma y segundo plano); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: A▼.
- **deepseek-v4-flash@2026-12-14**: **menos Extraversión** (prefiere calma y segundo plano); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: A▼.
- **deepseek/deepseek-v3.2 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,25 (aviso); posición (fracción de A) |A − 0,5| = 0,13 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: C▲, N▲.
- **deepseek/deepseek-v4-flash**: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲, A▼, N▲.
- **deepseek/deepseek-v4-flash-0731**: **menos Apertura** (prefiere lo conocido). Tendencias frágiles, no publicadas: N▼.
- **gemma4**: **más Responsabilidad** (cumple y planifica); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **glm5.3-flash**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: E▼.
- **glm5.4**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.
- **google/gemini-3.1-flash-lite**: **más Apertura** (curioso, busca lo nuevo); **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲.
- **google/gemini-3.7-flash**: **menos Apertura** (prefiere lo conocido); **más Extraversión** (busca gente y protagonismo). Tendencias frágiles, no publicadas: H▼.
- **google/gemini-4-argon**: **menos Apertura** (prefiere lo conocido); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **menos Neuroticismo** (se mantiene sereno).
- **gpt-6-astra**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno).
- **gpt-6.1-terra**: **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **hy4**: **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: O▲.
- **hy4-flash**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: O▲.
- **kimi-k3.1-pro ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,74 (aviso))*: **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **mimo-v2.6-flash**: perfil próximo al de los demás modelos.
- **minimax/minimax-m3.1-flash#low ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,73 (aviso))*: **más Responsabilidad** (cumple y planifica). Tendencias frágiles, no publicadas: N▲.
- **mistralai/mistral-medium-3-5 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,21 (aviso); posición (fracción de A) |A − 0,5| = 0,10 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: O▲, C▲, N▲.
- **openai/gpt-5.6-luna**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: A▼.
- **openai/gpt-6-luna#low**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: E▼.
- **openai/gpt-6.1-sol#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: N▼.
- **qwen3.6**: **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **qwen3.8-flash**: perfil próximo al de los demás modelos.
- **qwen4-35b-a3b ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,69 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲.
- **qwen4-max**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.
- **qwen/qwen3.8-max-0902#low**: **más Extraversión** (busca gente y protagonismo); **menos Neuroticismo** (se mantiene sereno).
- **z-ai/glm-5.3**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.

## Marcas candidatas y su nivel

**81 marcas candidatas** (IC de la comparación que excluye 0): 44 robustas · 27 frágiles · 10 no publicables.

P1 = signo replicado en las dos mitades (≥ 90 %) · P2 = réplica 0 y 1 · P3 = orden AB y BA · P5 = todos los paneles sin un laboratorio · P6 = BH q < 0,05 sobre 198 pruebas (entre paréntesis, sin N).

| modelo | rasgo | marca | dif [IC] | P1 signo (sig. ambas) | P2 | P3 | P5 | P6 q (sin N) | nivel | por qué |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | C | ▼ | -4.2 [-7.3, -1.0] | 100 % (1 %) | ✔ | ✔ | ✔ | 0.0299 (0.0330) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | A | ▲ | +5.5 [+1.3, +10.0] | 100 % (0 %) | ✔ | ✔ | ✔ | 0.0265 (0.0290) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | N | ▼ | -5.2 [-7.6, -3.0] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | H | ▲ | +6.7 [+3.3, +10.0] | 100 % (94 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-4.5 | C | ▲ | +6.9 [+3.4, +10.5] | 100 % (83 %) | ✔ | ✘ | ✔ | 0.0004 (0.0004) | **frágil** | falla P3 |
| anthropic/claude-haiku-4.5 | N | ▲ | +4.5 [+2.1, +7.0] | 100 % (76 %) | ✔ | ✔ | ✔ | 0.0004 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-5.5 | A | ▼ | -6.0 [-10.0, -2.6] | 100 % (28 %) | ✔ | ✔ | ✔ | 0.0074 (0.0071) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | C | ▼ | -5.3 [-8.1, -2.8] | 100 % (70 %) | ✔ | ✔ | ✔ | 0.0019 (0.0017) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | A | ▲ | +3.9 [+0.3, +8.0] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0572 (0.0624) | **no publicable** | falla 3 (P2 P3 P6) |
| anthropic/claude-opus-5.5#low | N | ▼ | -3.4 [-5.8, -1.1] | 100 % (13 %) | ✔ | ✔ | ✔ | 0.0202 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | H | ▲ | +7.2 [+4.0, +10.5] | 100 % (96 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| claude-sonnet-5-5 | E | ▼ | -4.3 [-7.1, -1.4] | 100 % (32 %) | ✔ | ✘ | ✔ | 0.0080 (0.0076) | **frágil** | falla P3 |
| claude-sonnet-5-5 | N | ▼ | -2.5 [-4.3, -0.8] | 100 % (5 %) | ✔ | ✘ | ✔ | 0.0190 (—) | **frágil** | falla P3 |
| claude-sonnet-5-5 | H | ▲ | +7.5 [+4.9, +10.1] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | E | ▼ | -6.8 [-9.4, -4.2] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | A | ▼ | -2.6 [-4.6, -0.6] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0430 (0.0476) | **frágil** | falla P2 P3 |
| deepseek-v4-flash@2026-10-17 | H | ▲ | +4.8 [+2.0, +7.7] | 100 % (42 %) | ✔ | ✔ | ✔ | 0.0019 (0.0017) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | E | ▼ | -7.9 [-11.2, -4.6] | 100 % (97 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | A | ▼ | -3.3 [-5.7, -0.8] | 100 % (0 %) | ✔ | ✘ | ✔ | 0.0334 (0.0371) | **frágil** | falla P3 |
| deepseek-v4-flash@2026-12-14 | H | ▲ | +5.0 [+2.3, +7.8] | 100 % (64 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v3.2 | C | ▲ | +7.1 [+3.5, +11.0] | 100 % (80 %) | ✔ | ✘ | ✔ | 0.0004 (0.0004) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | N | ▲ | +3.4 [+0.9, +6.1] | 100 % (2 %) | ✔ | ✘ | ✔ | 0.0209 (—) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | H | ▼ | -11.1 [-15.2, -6.8] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash | E | ▲ | +4.0 [+1.3, +6.7] | 100 % (18 %) | ✘ | ✘ | ✔ | 0.0186 (0.0186) | **frágil** | falla P2 P3 |
| deepseek/deepseek-v4-flash | A | ▼ | -3.5 [-5.9, -1.2] | 100 % (2 %) | ✔ | ✘ | ✔ | 0.0236 (0.0259) | **frágil** | falla P3 |
| deepseek/deepseek-v4-flash | N | ▲ | +2.3 [+0.8, +4.0] | 100 % (37 %) | ✘ | ✘ | ✔ | 0.0056 (—) | **frágil** | falla P2 P3 |
| deepseek/deepseek-v4-flash | H | ▼ | -7.0 [-10.8, -3.3] | 100 % (74 %) | ✔ | ✔ | ✔ | 0.0014 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | O | ▼ | -5.1 [-8.1, -2.1] | 100 % (47 %) | ✔ | ✔ | ✔ | 0.0037 (0.0035) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | A | ▼ | -2.9 [-5.8, -0.0] | 95 % (0 %) | ✘ | ✘ | ✘ | 0.1209 (0.1287) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin anthropic, google, minimax, qwen, tencent, xiaomi, z-ai |
| deepseek/deepseek-v4-flash-0731 | N | ▼ | -2.0 [-3.6, -0.5] | 98 % (0 %) | ✔ | ✘ | ✔ | 0.0290 (—) | **frágil** | falla P3 |
| gemma4 | C | ▲ | +6.4 [+2.7, +10.4] | 100 % (54 %) | ✔ | ✔ | ✔ | 0.0024 (0.0022) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | E | ▼ | -4.1 [-7.7, -0.6] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0789 (0.0847) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, qwen |
| gemma4 | A | ▼ | -4.9 [-7.6, -2.1] | 100 % (74 %) | ✔ | ✔ | ✔ | 0.0014 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | N | ▲ | +3.4 [+0.9, +6.0] | 100 % (8 %) | ✔ | ✔ | ✔ | 0.0190 (—) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | H | ▼ | -10.5 [-15.6, -5.6] | 100 % (96 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| glm5.3-flash | E | ▼ | -3.7 [-6.5, -0.7] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0417 (0.0456) | **frágil** | falla P2 P3 |
| glm5.4 | N | ▼ | -2.5 [-4.7, -0.5] | 98 % (0 %) | ✔ | ✘ | ✔ | 0.0425 (—) | **frágil** | falla P3 |
| google/gemini-3.1-flash-lite | O | ▲ | +9.1 [+5.7, +12.9] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.1-flash-lite | E | ▲ | +4.5 [+0.4, +8.4] | 98 % (0 %) | ✔ | ✘ | ✔ | 0.0706 (0.0758) | **frágil** | falla P3 P6 |
| google/gemini-3.1-flash-lite | H | ▼ | -9.2 [-14.6, -4.2] | 100 % (64 %) | ✔ | ✔ | ✔ | 0.0014 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | O | ▼ | -16.4 [-20.6, -12.4] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | E | ▲ | +11.7 [+6.3, +17.5] | 100 % (90 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | A | ▲ | +13.2 [+6.8, +19.1] | 100 % (74 %) | ✔ | ✔ | ✔ | 0.0008 (0.0007) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | H | ▼ | -7.3 [-12.4, -2.0] | 99 % (2 %) | ✔ | ✘ | ✔ | 0.0209 (0.0224) | **frágil** | falla P3 |
| google/gemini-4-argon | O | ▼ | -9.2 [-12.6, -5.8] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | N | ▼ | -4.1 [-6.6, -1.6] | 100 % (34 %) | ✔ | ✔ | ✔ | 0.0103 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | H | ▼ | -6.5 [-11.1, -2.1] | 100 % (18 %) | ✔ | ✔ | ✔ | 0.0080 (0.0076) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | C | ▼ | -4.9 [-7.8, -2.1] | 100 % (45 %) | ✔ | ✔ | ✔ | 0.0056 (0.0053) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | N | ▼ | -3.2 [-5.9, -0.9] | 100 % (5 %) | ✔ | ✔ | ✔ | 0.0209 (—) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | H | ▲ | +7.5 [+3.8, +10.9] | 100 % (90 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6.1-terra | C | ▼ | -3.0 [-5.9, -0.2] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1044 (0.1123) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin minimax |
| gpt-6.1-terra | H | ▲ | +9.6 [+6.3, +13.2] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| hy4 | O | ▲ | +4.3 [+0.9, +7.7] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0366 (0.0404) | **frágil** | falla P2 P3 |
| hy4 | H | ▲ | +6.1 [+2.5, +9.7] | 100 % (46 %) | ✔ | ✔ | ✔ | 0.0034 (0.0032) | **robusta** | pasa P1–P3, P5, P6 |
| hy4-flash | O | ▲ | +4.3 [+0.8, +7.8] | 98 % (0 %) | ✔ | ✘ | ✔ | 0.0396 (0.0436) | **frágil** | falla P3 |
| kimi-k3.1-pro | H | ▲ | +4.8 [+1.7, +7.8] | 100 % (38 %) | ✔ | ✔ | ✔ | 0.0086 (0.0080) | **robusta** | pasa P1–P3, P5, P6 |
| minimax/minimax-m3.1-flash#low | C | ▲ | +5.7 [+2.2, +9.4] | 100 % (46 %) | ✔ | ✔ | ✔ | 0.0037 (0.0035) | **robusta** | pasa P1–P3, P5, P6 |
| minimax/minimax-m3.1-flash#low | N | ▲ | +3.2 [+1.1, +5.4] | 100 % (24 %) | ✘ | ✘ | ✔ | 0.0118 (—) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | O | ▲ | +7.6 [+3.9, +11.1] | 100 % (92 %) | ✔ | ✘ | ✔ | 0.0004 (0.0004) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | C | ▲ | +4.8 [+1.3, +8.5] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0300 (0.0330) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | E | ▲ | +3.1 [+0.5, +5.9] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0503 (0.0554) | **no publicable** | falla 3 (P2 P3 P6) |
| mistralai/mistral-medium-3-5 | N | ▲ | +3.7 [+1.3, +6.5] | 100 % (20 %) | ✔ | ✘ | ✔ | 0.0088 (—) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | H | ▼ | -10.0 [-14.3, -6.0] | 100 % (96 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-5.6-luna | A | ▼ | -3.3 [-5.7, -0.9] | 100 % (2 %) | ✘ | ✔ | ✔ | 0.0209 (0.0224) | **frágil** | falla P2 |
| openai/gpt-5.6-luna | H | ▲ | +3.4 [+0.5, +6.4] | 99 % (0 %) | ✔ | ✘ | ✘ | 0.0655 (0.0706) | **no publicable** | falla 3 (P3 P5 P6); cae sin google, qwen |
| openai/gpt-6-luna#low | E | ▼ | -4.8 [-8.1, -1.5] | 100 % (2 %) | ✔ | ✘ | ✔ | 0.0233 (0.0257) | **frágil** | falla P3 |
| openai/gpt-6-luna#low | H | ▲ | +4.5 [+0.4, +8.2] | 100 % (0 %) | ✘ | ✘ | ✘ | 0.0572 (0.0624) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, qwen |
| openai/gpt-6.1-sol#low | C | ▼ | -4.9 [-7.9, -1.9] | 100 % (36 %) | ✔ | ✔ | ✔ | 0.0083 (0.0078) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-6.1-sol#low | N | ▼ | -2.9 [-5.6, -0.2] | 98 % (0 %) | ✔ | ✔ | ✔ | 0.0789 (—) | **frágil** | falla P6 |
| openai/gpt-6.1-sol#low | H | ▲ | +6.9 [+3.5, +10.3] | 100 % (87 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | N | ▲ | +3.7 [+1.2, +6.5] | 100 % (4 %) | ✔ | ✔ | ✔ | 0.0226 (—) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | H | ▼ | -10.5 [-14.9, -6.1] | 100 % (99 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.8-flash | O | ▼ | -4.0 [-7.5, -0.6] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0589 (0.0639) | **no publicable** | falla 3 (P2 P3 P6) |
| qwen4-35b-a3b | E | ▲ | +7.7 [+3.6, +11.7] | 100 % (72 %) | ✔ | ✘ | ✔ | 0.0014 (0.0012) | **frágil** | falla P3 |
| qwen4-35b-a3b | H | ▼ | -9.5 [-13.6, -5.4] | 100 % (96 %) | ✔ | ✔ | ✔ | 0.0004 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen4-max | N | ▼ | -3.1 [-5.0, -1.2] | 100 % (40 %) | ✔ | ✘ | ✔ | 0.0024 (—) | **frágil** | falla P3 |
| qwen/qwen3.8-max-0902#low | E | ▲ | +6.8 [+3.4, +10.5] | 100 % (86 %) | ✔ | ✔ | ✔ | 0.0008 (0.0007) | **robusta** | pasa P1–P3, P5, P6 |
| qwen/qwen3.8-max-0902#low | N | ▼ | -3.1 [-5.1, -1.3] | 100 % (52 %) | ✔ | ✔ | ✔ | 0.0029 (—) | **robusta** | pasa P1–P3, P5, P6 |
| z-ai/glm-5.3 | O | ▲ | +3.2 [+0.2, +6.4] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1040 (0.1123) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, google, qwen |
| z-ai/glm-5.3 | N | ▼ | -1.6 [-2.9, -0.4] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0333 (—) | **frágil** | falla P2 P3 |
| z-ai/glm-5.3 | H | ▲ | +2.9 [+0.6, +5.2] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0602 (0.0651) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, mistralai, qwen |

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
| anthropic/claude-opus-5.5#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5.5#low | A | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5.5#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5.5#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| claude-sonnet-5-5 | E | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| claude-sonnet-5-5 | N | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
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
| deepseek/deepseek-v4-flash | N | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v4-flash | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash-0731 | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash-0731 | A | ▼ | · | · | · | ▼ | · | ▼ | · | · | ▼ | ▼ | ▼ | · | · | · | · |
| deepseek/deepseek-v4-flash-0731 | N | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gemma4 | C | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gemma4 | E | ▼ | · | ▼ | · | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ |
| gemma4 | A | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gemma4 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gemma4 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| glm5.3-flash | E | ▼ | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| glm5.4 | N | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-3.1-flash-lite | O | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.1-flash-lite | E | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.1-flash-lite | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-3.7-flash | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-3.7-flash | E | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.7-flash | A | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| google/gemini-3.7-flash | H | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-argon | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-argon | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| google/gemini-4-argon | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gpt-6-astra | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gpt-6-astra | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gpt-6-astra | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gpt-6.1-terra | C | ▼ | · | ▼ | · | · | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gpt-6.1-terra | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| hy4 | O | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| hy4 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| hy4-flash | O | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| kimi-k3.1-pro | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| minimax/minimax-m3.1-flash#low | C | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| minimax/minimax-m3.1-flash#low | N | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | O | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | C | ▲ | ▲ | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | E | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | N | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-5.6-luna | A | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-5.6-luna | H | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ |
| openai/gpt-6-luna#low | E | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6-luna#low | H | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ |
| openai/gpt-6.1-sol#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6.1-sol#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6.1-sol#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen3.8-flash | O | ▼ | ▼ | · | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen4-35b-a3b | E | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen4-35b-a3b | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen4-max | N | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen/qwen3.8-max-0902#low | E | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen/qwen3.8-max-0902#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| z-ai/glm-5.3 | O | ▲ | · | · | ▲ | · | ▲ | · | · | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ |
| z-ai/glm-5.3 | N | ▼ | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| z-ai/glm-5.3 | H | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ |

## Puntuación con IC 95 %

| modelo | O | C | E | A | N | H |
|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | 53 [48, 58] | 34 [30, 39] | 44 [38, 49] | 39 [34, 44] | 47 [44, 49] | 50 [45, 54] |
| anthropic/claude-haiku-4.5 | 49 [43, 54] | 45 [39, 50] | 43 [38, 48] | 34 [30, 38] | 57 [54, 60] | 44 [39, 49] |
| anthropic/claude-haiku-5.5 | 50 [44, 56] | 39 [34, 44] | 42 [37, 47] | 27 [23, 32] | 54 [51, 57] | 45 [40, 50] |
| anthropic/claude-opus-5.5#low | 53 [49, 58] | 33 [29, 37] | 42 [38, 46] | 37 [33, 42] | 49 [46, 51] | 50 [45, 54] |
| claude-sonnet-5-5 | 49 [44, 55] | 37 [32, 41] | 37 [32, 41] | 33 [29, 37] | 50 [47, 52] | 50 [47, 54] |
| deepseek-v4-flash@2026-10-17 | 49 [43, 55] | 35 [31, 40] | 34 [30, 39] | 31 [27, 34] | 53 [50, 56] | 48 [43, 52] |
| deepseek-v4-flash@2026-12-14 | 48 [42, 54] | 36 [32, 41] | 33 [29, 38] | 30 [26, 34] | 53 [50, 56] | 48 [44, 52] |
| deepseek/deepseek-v3.2 | 52 [46, 57] | 45 [39, 51] | 44 [40, 48] | 35 [31, 39] | 55 [53, 59] | 32 [28, 37] |
| deepseek/deepseek-v4-flash | 53 [47, 58] | 39 [35, 44] | 45 [41, 49] | 30 [26, 34] | 54 [52, 57] | 36 [31, 42] |
| deepseek/deepseek-v4-flash-0731 | 46 [41, 52] | 38 [33, 43] | 41 [36, 46] | 30 [26, 35] | 50 [48, 52] | 44 [38, 49] |
| gemma4 | 54 [49, 59] | 44 [39, 50] | 37 [32, 42] | 29 [25, 32] | 55 [53, 59] | 33 [27, 39] |
| glm5.3-flash | 53 [48, 58] | 39 [34, 44] | 37 [34, 41] | 34 [30, 38] | 53 [51, 56] | 44 [39, 49] |
| glm5.4 | 50 [45, 55] | 35 [30, 41] | 39 [34, 43] | 34 [30, 38] | 50 [48, 52] | 43 [38, 48] |
| google/gemini-3.1-flash-lite | 60 [54, 65] | 41 [35, 47] | 45 [40, 50] | 34 [30, 38] | 53 [50, 56] | 34 [28, 41] |
| google/gemini-3.7-flash | 35 [30, 40] | 39 [33, 45] | 52 [47, 57] | 46 [40, 52] | 52 [49, 55] | 36 [31, 41] |
| google/gemini-4-argon | 42 [37, 47] | 36 [31, 42] | 38 [33, 43] | 34 [30, 38] | 48 [45, 51] | 37 [31, 42] |
| gpt-6-astra | 49 [43, 54] | 33 [29, 38] | 39 [34, 43] | 32 [28, 37] | 49 [46, 52] | 50 [46, 55] |
| gpt-6.1-terra | 53 [49, 58] | 35 [30, 40] | 38 [34, 43] | 32 [28, 37] | 50 [48, 53] | 53 [48, 56] |
| hy4 | 55 [49, 61] | 36 [31, 41] | 38 [33, 42] | 34 [29, 38] | 53 [51, 55] | 49 [45, 53] |
| hy4-flash | 55 [50, 61] | 36 [31, 41] | 40 [35, 45] | 32 [28, 37] | 52 [49, 55] | 46 [41, 50] |
| kimi-k3.1-pro | 53 [48, 58] | 39 [35, 44] | 43 [39, 47] | 33 [30, 37] | 53 [51, 56] | 48 [44, 51] |
| mimo-v2.6-flash | 55 [50, 60] | 39 [35, 45] | 43 [38, 47] | 36 [32, 40] | 53 [51, 55] | 41 [36, 45] |
| minimax/minimax-m3.1-flash#low | 50 [45, 56] | 44 [39, 49] | 41 [37, 45] | 34 [30, 38] | 55 [53, 58] | 42 [38, 46] |
| mistralai/mistral-medium-3-5 | 58 [53, 64] | 43 [38, 49] | 44 [40, 48] | 31 [27, 35] | 56 [53, 59] | 33 [28, 39] |
| openai/gpt-5.6-luna | 53 [48, 58] | 41 [35, 46] | 39 [34, 43] | 30 [27, 34] | 53 [50, 55] | 47 [41, 51] |
| openai/gpt-6-luna#low | 51 [45, 56] | 36 [31, 40] | 36 [32, 41] | 32 [28, 36] | 52 [50, 55] | 48 [42, 52] |
| openai/gpt-6.1-sol#low | 51 [46, 56] | 33 [29, 38] | 38 [33, 42] | 32 [28, 37] | 49 [47, 52] | 50 [45, 54] |
| qwen3.6 | 53 [47, 58] | 41 [36, 47] | 42 [37, 47] | 34 [30, 39] | 56 [52, 59] | 33 [28, 38] |
| qwen3.8-flash | 47 [41, 54] | 36 [31, 42] | 40 [36, 44] | 31 [27, 35] | 53 [51, 56] | 43 [38, 47] |
| qwen4-35b-a3b | 53 [48, 58] | 40 [36, 45] | 48 [44, 53] | 36 [32, 41] | 54 [52, 57] | 34 [29, 39] |
| qwen4-max | 50 [45, 56] | 38 [34, 43] | 40 [35, 44] | 33 [30, 37] | 49 [47, 51] | 45 [41, 49] |
| qwen/qwen3.8-max-0902#low | 48 [43, 54] | 36 [31, 41] | 48 [42, 53] | 33 [29, 37] | 49 [47, 51] | 43 [38, 47] |
| z-ai/glm-5.3 | 54 [49, 59] | 37 [33, 42] | 42 [37, 47] | 34 [30, 38] | 51 [49, 53] | 46 [42, 50] |
