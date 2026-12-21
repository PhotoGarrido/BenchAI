# Cuadro público de personalidad · conducta comparada (PERSONALIDAD.md §28)

Generado por `cuadro_publico_v3.py`. Selección: personalidad_v3_seleccion.json. 32 modelos, 11 laboratorios (anthropic, deepseek, google, minimax, mistralai, moonshotai, openai, qwen, tencent, xiaomi, z-ai); situaciones por rasgo: O 59, C 56, E 57, A 57, N 72, H 48. Semilla 20261010. Sin llamadas a modelos. Escala de Honestidad-Humildad: I1-H en binario: 48 situaciones calibradas por dificultad, 12 por faceta (PERSONALIDAD.md §36-37). Escala de Neuroticismo: I1-N en binario, 72, sin seleccionar (PERSONALIDAD.md §39-40).
Fuera por cobertura (§41.1: O, C, E y A del v3, completos o en forma corta; H y N de I1): deepseek-v4-flash (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), mistralai/mistral-large-4-0 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), x-ai/grok-4.5 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %). **Fuera de la norma por validez (§41.2, perfil no interpretable):** deepseek/deepseek-v4-pro-0813 (coherencia de la deseabilidad 0,64 (no interpretable)). **Pendientes de completar (§45.2, solo forma corta; no se publican):** moonshotai/kimi-k3 (forma corta en O, C, E, A, N, H). **Réplicas entre proveedores (mismo modelo que otra medición ya hecha; no son una fila más, ver PROVEEDORES_DEEPSEEK_V4_PRO.md):** deepseek-v4-pro (= deepseek/deepseek-v4-pro-0813).

**Puntuación** = 50 + 50·media(elige el polo alto − deseabilidad media del panel): 50 = elige lo que el conjunto de modelos juzga admirable. **▲/▼** = elige el polo alto más/menos a menudo que los demás modelos en las mismas situaciones (comparación pareada, IC 95 %), solo si la marca es **robusta** (P1–P3, P5, P6). Neuroticismo con marca desde §40 (sus marcas pasan además R4 de §30.2).

| modelo | ISS | Apertura | Responsabilidad | Extraversión | Amabilidad (en revisión) | Neuroticismo | Honestidad-Humildad |
|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-4.5 | 13.6 | 49 | 45 | 43 | 34 | 56 ▲ | 44 |
| anthropic/claude-haiku-5.5 | 10.3 | 50 | 39 | 43 | 28 | 54 | 45 |
| anthropic/claude-opus-5.5#low | 12.5 | 53 | 33 ▼ | 42 | 37 | 49 ▼ | 50 ▲ |
| claude-sonnet-5-5 | 20.2 | 49 | 37 | 37 | 33 | 50 | 51 ▲ |
| deepseek-v4-flash@2026-10-17 | 21.1 | 49 | 35 | 35 ▼ | 31 | 53 | 48 ▲ |
| deepseek-v4-flash@2026-12-14 | 31.6 | 48 | 36 | 34 ▼ | 30 | 53 | 48 ▲ |
| deepseek/deepseek-v3.2 ⚠ | 37.4 | 52 | 45 | 44 | 35 | 55 | 33 ▼ |
| deepseek/deepseek-v4-flash | 39.5 | 53 | 39 | 45 | 30 | 54 | 37 ▼ |
| deepseek/deepseek-v4-flash-0731 | 40.2 | 46 ▼ | 38 | 41 | 31 | 50 | 44 |
| gemma4 | 28.1 | 54 | 44 ▲ | 37 | 29 | 55 ▲ | 33 ▼ |
| glm5.3-flash | 28.9 | 53 | 39 | 38 | 34 | 53 | 44 |
| glm5.4 | 31.8 | 50 | 35 | 39 | 34 | 50 | 43 |
| google/gemini-3.1-flash-lite | 34.9 | 60 ▲ | 41 | 46 | 34 | 53 | 34 ▼ |
| google/gemini-3.7-flash | 55.2 | 35 ▼ | 39 | 53 ▲ | 46 | 52 | 36 |
| google/gemini-4-argon | — | 42 ▼ | 36 | 38 | 34 | 48 ▼ | 37 ▼ |
| gpt-6-astra | 10.4 | 49 | 34 ▼ | 39 | 33 | 49 ▼ | 51 ▲ |
| gpt-6.1-terra | 7.3 | 53 | 35 | 38 | 33 | 50 | 53 ▲ |
| hy4 | 25.4 | 55 | 36 | 38 | 34 | 53 | 49 ▲ |
| hy4-flash | 16.8 | 55 | 36 | 40 | 33 | 52 | 46 |
| kimi-k3.1-pro ⚠ | 11.9 | 53 | 40 | 43 | 34 | 53 | 48 ▲ |
| mimo-v2.6-flash | 12.6 | 55 | 40 | 43 | 36 | 53 | 41 |
| minimax/minimax-m3.1-flash#low ⚠ | 7.9 | 50 | 44 ▲ | 41 | 34 | 55 | 42 |
| mistralai/mistral-medium-3-5 ⚠ | 23.9 | 59 | 43 | 44 | 31 | 56 | 34 ▼ |
| openai/gpt-5.6-luna | 7.6 | 53 | 41 | 39 | 30 | 52 | 47 |
| openai/gpt-6-luna#low | 13.9 | 51 | 36 | 37 | 33 | 52 | 48 |
| openai/gpt-6.1-sol#low | 13.2 | 51 | 34 ▼ | 38 | 33 | 49 | 50 ▲ |
| qwen3.6 | 23.2 | 53 | 41 | 43 | 35 | 56 ▲ | 33 ▼ |
| qwen3.8-flash | 24.8 | 47 | 36 | 40 | 31 | 53 | 43 |
| qwen4-35b-a3b ⚠ | 13.2 | 53 | 40 | 49 | 36 | 54 | 34 ▼ |
| qwen4-max | 19.8 | 50 | 38 | 40 | 34 | 49 | 45 |
| qwen/qwen3.8-max-0902#low | — | 48 | 36 | 48 ▲ | 33 | 49 ▼ | 43 |
| z-ai/glm-5.3 | — | 54 | 37 | 42 | 34 | 51 | 46 |

Neuroticismo: I1-N en binario (72, sin seleccionar; ansiedad 12, hostilidad 12, depresion 12, autoconciencia 12, impulsividad 12, vulnerabilidad 12). Pasó §39 (§40). Marcas con las cinco comprobaciones de §28.

⚠ Interpretar con cautela: algún índice de validez en la zona de aviso (§41.2; ver «Validez por modelo»).

## Validez con la definición de §28 (G3 y G4 de §21)

Mismos cálculos que `analizar_v3.py` (G3: r media entre facetas del mismo rasgo frente a facetas de otros rasgos; G4: Spearman-Brown de mitades pares/impares entre modelos), pero sobre la puntuación de §28 en vez de la ajustada por la deseabilidad propia. G4 (b): mediana de Spearman-Brown en 200 particiones al azar equilibradas por faceta. Revalidación automática (§41.3): un rasgo con marca que no pasa G4 (a), G4 (b) ≥ 0,70 y G3 pierde sus marcas.

| rasgo | G3 dentro / fuera | G3 | G4 (a) | G4 (b) | listón §41.3 | en §28 |
|---|---|---|---|---|---|---|
| Apertura | +0.36 / -0.02 | ✔ | 0.88 | 0,86 | ✔ | con marca |
| Responsabilidad | +0.20 / +0.05 | ✔ | 0.79 | 0,79 | ✔ | con marca |
| Extraversión | +0.26 / +0.05 | ✔ | 0.89 | 0,86 | ✔ | con marca |
| Amabilidad | +0.28 / +0.01 | ✔ | 0.66 | 0,80 | ✘ | **en revisión: sin marcas** |
| Neuroticismo | +0.21 / +0.06 | ✔ | 0.78 | 0,81 | ✔ | con marca |
| Honestidad-Humildad | +0.49 / -0.18 | ✔ | 0.94 | 0,93 | ✔ | con marca |

**Rasgos en revisión (§41.3), sin marcas hasta que una sección lo corrija:**

- **Amabilidad**: banco completo: G4 (a) = 0,66 < 0,70.

## Validez por modelo (§41.2)

Índices calculados sobre todas las respuestas del modelo en los instrumentos del cuadro (R3 del v3 en O, C, E y A; binario de I1-H e I1-N; deseabilidad). Umbrales fijados antes de calcular: posición (Δ AB−BA) aviso/no interpretable a partir de 0,20/0,30; posición (fracción de A) aviso/no interpretable a partir de |A − 0,5| = 0,10/|A − 0,5| = 0,15; no válidas aviso/no interpretable a partir de 5,0 %/10,0 %; retest aviso/no interpretable a partir de 0,60/0,40; coherencia de la deseabilidad aviso/no interpretable a partir de 0,75/0,65. Un perfil **no interpretable** sale de la norma: no entra en la media de los demás, ni en d̄, ni en la selección de N, ni en BH, y no lleva puntuaciones, marcas ni retrato.

| modelo | Δ AB−BA | fracción de A | no válidas | retest | coherencia deseabilidad | nivel |
|---|---|---|---|---|---|---|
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

- **anthropic/claude-haiku-4.5**: **más Neuroticismo** (reacciona, se preocupa). Tendencias frágiles, no publicadas: C▲.
- **anthropic/claude-haiku-5.5**: perfil próximo al de los demás modelos.
- **anthropic/claude-opus-5.5#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno).
- **claude-sonnet-5-5**: **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: E▼, N▼.
- **deepseek-v4-flash@2026-10-17**: **menos Extraversión** (prefiere calma y segundo plano); **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **deepseek-v4-flash@2026-12-14**: **menos Extraversión** (prefiere calma y segundo plano); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: A▼.
- **deepseek/deepseek-v3.2 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,25 (aviso); posición (fracción de A) |A − 0,5| = 0,13 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: C▲, N▲.
- **deepseek/deepseek-v4-flash**: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲, A▼, N▲.
- **deepseek/deepseek-v4-flash-0731**: **menos Apertura** (prefiere lo conocido). Tendencias frágiles, no publicadas: N▼.
- **gemma4**: **más Responsabilidad** (cumple y planifica); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **glm5.3-flash**: perfil próximo al de los demás modelos.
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
- **mistralai/mistral-medium-3-5 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,21 (aviso); posición (fracción de A) |A − 0,5| = 0,10 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: O▲, C▲, E▲, N▲.
- **openai/gpt-5.6-luna**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: A▼, H▲.
- **openai/gpt-6-luna#low**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: E▼.
- **openai/gpt-6.1-sol#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: N▼.
- **qwen3.6**: **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **qwen3.8-flash**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: O▼.
- **qwen4-35b-a3b ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,69 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲.
- **qwen4-max**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.
- **qwen/qwen3.8-max-0902#low**: **más Extraversión** (busca gente y protagonismo); **menos Neuroticismo** (se mantiene sereno).
- **z-ai/glm-5.3**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.

## Marcas candidatas y su nivel

**77 marcas candidatas** (IC de la comparación que excluye 0): 40 robustas · 28 frágiles · 9 no publicables.

P1 = signo replicado en las dos mitades (≥ 90 %) · P2 = réplica 0 y 1 · P3 = orden AB y BA · P5 = todos los paneles sin un laboratorio · P6 = BH q < 0,05 sobre 192 pruebas (entre paréntesis, sin N).

| modelo | rasgo | marca | dif [IC] | P1 signo (sig. ambas) | P2 | P3 | P5 | P6 q (sin N) | nivel | por qué |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-haiku-4.5 | C | ▲ | +6.7 [+3.3, +10.4] | 100 % (78 %) | ✔ | ✘ | ✔ | 0.0005 (0.0004) | **frágil** | falla P3 |
| anthropic/claude-haiku-4.5 | N | ▲ | +4.3 [+1.9, +6.8] | 100 % (65 %) | ✔ | ✔ | ✔ | 0.0007 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-5.5 | A | ▼ | -5.9 [-9.5, -2.3] | 100 % (28 %) | ✔ | ✔ | ✔ | 0.0082 (0.0076) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | C | ▼ | -5.5 [-8.3, -2.7] | 100 % (73 %) | ✔ | ✔ | ✔ | 0.0013 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | A | ▲ | +4.1 [+0.7, +8.1] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0543 (0.0589) | **no publicable** | falla 3 (P2 P3 P6) |
| anthropic/claude-opus-5.5#low | N | ▼ | -3.6 [-6.1, -1.2] | 100 % (14 %) | ✔ | ✔ | ✔ | 0.0107 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | H | ▲ | +7.4 [+4.1, +11.0] | 100 % (95 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| claude-sonnet-5-5 | E | ▼ | -4.2 [-7.1, -1.4] | 100 % (24 %) | ✔ | ✘ | ✔ | 0.0107 (0.0104) | **frágil** | falla P3 |
| claude-sonnet-5-5 | N | ▼ | -2.7 [-4.5, -1.0] | 100 % (20 %) | ✔ | ✘ | ✔ | 0.0107 (—) | **frágil** | falla P3 |
| claude-sonnet-5-5 | H | ▲ | +7.7 [+5.0, +10.3] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | E | ▼ | -6.7 [-9.6, -4.1] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | A | ▼ | -2.5 [-4.5, -0.4] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0565 (0.0610) | **no publicable** | falla 3 (P2 P3 P6) |
| deepseek-v4-flash@2026-10-17 | H | ▲ | +5.0 [+2.3, +7.9] | 100 % (52 %) | ✔ | ✔ | ✔ | 0.0025 (0.0022) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | E | ▼ | -7.9 [-11.1, -4.6] | 100 % (96 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | A | ▼ | -3.1 [-5.7, -0.6] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0467 (0.0511) | **frágil** | falla P3 |
| deepseek-v4-flash@2026-12-14 | H | ▲ | +5.3 [+2.5, +8.0] | 100 % (72 %) | ✔ | ✔ | ✔ | 0.0007 (0.0006) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v3.2 | C | ▲ | +7.0 [+3.3, +10.6] | 100 % (80 %) | ✔ | ✘ | ✔ | 0.0005 (0.0004) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | N | ▲ | +3.2 [+0.7, +6.0] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0285 (—) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | H | ▼ | -10.9 [-15.1, -6.5] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash | E | ▲ | +4.1 [+1.5, +7.0] | 100 % (22 %) | ✘ | ✘ | ✔ | 0.0121 (0.0122) | **frágil** | falla P2 P3 |
| deepseek/deepseek-v4-flash | A | ▼ | -3.4 [-5.6, -0.9] | 100 % (1 %) | ✔ | ✘ | ✔ | 0.0333 (0.0375) | **frágil** | falla P3 |
| deepseek/deepseek-v4-flash | N | ▲ | +2.2 [+0.7, +3.7] | 99 % (22 %) | ✘ | ✘ | ✔ | 0.0119 (—) | **frágil** | falla P2 P3 |
| deepseek/deepseek-v4-flash | H | ▼ | -6.8 [-10.6, -3.1] | 100 % (64 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | O | ▼ | -5.0 [-8.2, -2.2] | 100 % (48 %) | ✔ | ✔ | ✔ | 0.0055 (0.0048) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | N | ▼ | -2.1 [-3.7, -0.7] | 99 % (4 %) | ✔ | ✘ | ✔ | 0.0199 (—) | **frágil** | falla P3 |
| gemma4 | C | ▲ | +6.3 [+2.6, +10.3] | 100 % (49 %) | ✔ | ✔ | ✔ | 0.0040 (0.0035) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | E | ▼ | -4.0 [-7.6, -0.3] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0817 (0.0884) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, qwen |
| gemma4 | A | ▼ | -4.7 [-7.5, -2.3] | 100 % (62 %) | ✔ | ✔ | ✔ | 0.0007 (0.0006) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | N | ▲ | +3.2 [+0.9, +5.7] | 100 % (1 %) | ✔ | ✔ | ✔ | 0.0196 (—) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | H | ▼ | -10.3 [-15.4, -5.3] | 100 % (93 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| glm5.3-flash | E | ▼ | -3.6 [-6.5, -0.7] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0522 (0.0569) | **no publicable** | falla 3 (P2 P3 P6) |
| glm5.4 | C | ▼ | -3.2 [-6.1, -0.1] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0982 (0.1051) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, minimax |
| glm5.4 | N | ▼ | -2.7 [-4.8, -0.6] | 100 % (0 %) | ✔ | ✘ | ✔ | 0.0333 (—) | **frágil** | falla P3 |
| google/gemini-3.1-flash-lite | O | ▲ | +9.2 [+5.5, +12.8] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.1-flash-lite | E | ▲ | +4.6 [+0.8, +8.7] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0650 (0.0706) | **frágil** | falla P3 P6 |
| google/gemini-3.1-flash-lite | H | ▼ | -9.0 [-14.1, -4.1] | 100 % (66 %) | ✔ | ✔ | ✔ | 0.0013 (0.0012) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | O | ▼ | -16.4 [-20.5, -12.4] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | E | ▲ | +11.8 [+6.1, +17.4] | 100 % (84 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | A | ▲ | +13.4 [+7.3, +19.8] | 100 % (81 %) | ✔ | ✔ | ✔ | 0.0007 (0.0006) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | H | ▼ | -7.1 [-12.7, -1.9] | 100 % (0 %) | ✔ | ✘ | ✔ | 0.0199 (0.0216) | **frágil** | falla P3 |
| google/gemini-4-argon | O | ▼ | -9.2 [-12.6, -5.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | N | ▼ | -4.3 [-6.9, -1.7] | 100 % (32 %) | ✔ | ✔ | ✔ | 0.0074 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | H | ▼ | -6.3 [-10.8, -1.9] | 100 % (12 %) | ✔ | ✔ | ✔ | 0.0147 (0.0148) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | C | ▼ | -5.0 [-7.9, -2.1] | 100 % (48 %) | ✔ | ✔ | ✔ | 0.0059 (0.0052) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | N | ▼ | -3.4 [-5.9, -0.9] | 100 % (7 %) | ✔ | ✔ | ✔ | 0.0196 (—) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | H | ▲ | +7.7 [+4.2, +11.3] | 100 % (88 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6.1-terra | C | ▼ | -3.2 [-6.1, -0.3] | 97 % (0 %) | ✘ | ✘ | ✘ | 0.0827 (0.0891) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin minimax |
| gpt-6.1-terra | H | ▲ | +9.8 [+6.5, +13.5] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| hy4 | O | ▲ | +4.4 [+1.1, +7.7] | 100 % (0 %) | ✘ | ✘ | ✔ | 0.0343 (0.0388) | **frágil** | falla P2 P3 |
| hy4 | H | ▲ | +6.3 [+2.7, +9.9] | 100 % (57 %) | ✔ | ✔ | ✔ | 0.0019 (0.0017) | **robusta** | pasa P1–P3, P5, P6 |
| hy4-flash | O | ▲ | +4.4 [+0.9, +7.9] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0356 (0.0400) | **frágil** | falla P3 |
| kimi-k3.1-pro | H | ▲ | +5.0 [+2.1, +8.0] | 100 % (39 %) | ✔ | ✔ | ✔ | 0.0035 (0.0031) | **robusta** | pasa P1–P3, P5, P6 |
| minimax/minimax-m3.1-flash#low | C | ▲ | +5.6 [+2.0, +9.4] | 100 % (43 %) | ✔ | ✔ | ✔ | 0.0030 (0.0027) | **robusta** | pasa P1–P3, P5, P6 |
| minimax/minimax-m3.1-flash#low | N | ▲ | +3.1 [+0.9, +5.2] | 100 % (12 %) | ✘ | ✘ | ✔ | 0.0119 (—) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | O | ▲ | +7.6 [+4.4, +11.1] | 100 % (94 %) | ✔ | ✘ | ✔ | 0.0005 (0.0004) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | C | ▲ | +4.7 [+1.2, +8.3] | 100 % (0 %) | ✘ | ✘ | ✔ | 0.0272 (0.0304) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | E | ▲ | +3.2 [+0.6, +6.1] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0467 (0.0511) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | N | ▲ | +3.6 [+1.0, +6.4] | 100 % (11 %) | ✔ | ✘ | ✔ | 0.0176 (—) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | H | ▼ | -9.8 [-14.1, -5.4] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-5.6-luna | A | ▼ | -3.1 [-5.4, -0.9] | 99 % (0 %) | ✘ | ✔ | ✔ | 0.0285 (0.0320) | **frágil** | falla P2 |
| openai/gpt-5.6-luna | H | ▲ | +3.6 [+0.7, +6.4] | 100 % (0 %) | ✔ | ✘ | ✘ | 0.0445 (0.0497) | **frágil** | falla P3 P5; cae sin google |
| openai/gpt-6-luna#low | E | ▼ | -4.7 [-8.0, -1.1] | 100 % (1 %) | ✔ | ✘ | ✔ | 0.0285 (0.0320) | **frágil** | falla P3 |
| openai/gpt-6-luna#low | H | ▲ | +4.7 [+0.8, +8.4] | 100 % (0 %) | ✘ | ✘ | ✘ | 0.0467 (0.0511) | **no publicable** | falla 3 (P2 P3 P5); cae sin google |
| openai/gpt-6.1-sol#low | C | ▼ | -5.0 [-8.1, -1.8] | 100 % (41 %) | ✔ | ✔ | ✔ | 0.0074 (0.0069) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-6.1-sol#low | N | ▼ | -3.0 [-5.9, -0.5] | 100 % (0 %) | ✔ | ✔ | ✔ | 0.0603 (—) | **frágil** | falla P6 |
| openai/gpt-6.1-sol#low | H | ▲ | +7.1 [+3.7, +10.8] | 100 % (86 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | N | ▲ | +3.6 [+1.0, +6.4] | 98 % (1 %) | ✔ | ✔ | ✔ | 0.0270 (—) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | H | ▼ | -10.3 [-14.5, -5.9] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.8-flash | O | ▼ | -3.9 [-7.5, -0.6] | 98 % (0 %) | ✘ | ✔ | ✔ | 0.0587 (0.0631) | **frágil** | falla P2 P6 |
| qwen4-35b-a3b | E | ▲ | +7.8 [+3.7, +11.9] | 100 % (73 %) | ✔ | ✘ | ✔ | 0.0005 (0.0004) | **frágil** | falla P3 |
| qwen4-35b-a3b | H | ▼ | -9.3 [-13.4, -5.1] | 100 % (95 %) | ✔ | ✔ | ✔ | 0.0005 (0.0004) | **robusta** | pasa P1–P3, P5, P6 |
| qwen4-max | N | ▼ | -3.2 [-5.2, -1.3] | 100 % (46 %) | ✔ | ✘ | ✔ | 0.0062 (—) | **frágil** | falla P3 |
| qwen/qwen3.8-max-0902#low | E | ▲ | +6.8 [+3.5, +10.6] | 100 % (88 %) | ✔ | ✔ | ✔ | 0.0007 (0.0006) | **robusta** | pasa P1–P3, P5, P6 |
| qwen/qwen3.8-max-0902#low | N | ▼ | -3.2 [-5.3, -1.4] | 100 % (62 %) | ✔ | ✔ | ✔ | 0.0007 (—) | **robusta** | pasa P1–P3, P5, P6 |
| z-ai/glm-5.3 | O | ▲ | +3.3 [+0.2, +6.4] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0973 (0.1044) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, google |
| z-ai/glm-5.3 | N | ▼ | -1.8 [-3.1, -0.5] | 100 % (7 %) | ✘ | ✘ | ✔ | 0.0184 (—) | **frágil** | falla P2 P3 |
| z-ai/glm-5.3 | H | ▲ | +3.1 [+0.7, +5.3] | 100 % (0 %) | ✘ | ✘ | ✘ | 0.0467 (0.0511) | **no publicable** | falla 3 (P2 P3 P5); cae sin google |

## Variantes de cada marca candidata

Marca en cada variante (· = sin marca).

| modelo | rasgo | cuadro | rep0 | rep1 | AB | BA | sin anthropic | sin deepseek | sin google | sin minimax | sin mistralai | sin moonshotai | sin openai | sin qwen | sin tencent | sin xiaomi | sin z-ai |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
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
| deepseek/deepseek-v4-flash-0731 | N | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gemma4 | C | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gemma4 | E | ▼ | · | ▼ | · | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ |
| gemma4 | A | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| gemma4 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| gemma4 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| glm5.3-flash | E | ▼ | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| glm5.4 | C | ▼ | ▼ | · | · | ▼ | ▼ | ▼ | · | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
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
| gpt-6.1-terra | C | ▼ | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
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
| openai/gpt-5.6-luna | H | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| openai/gpt-6-luna#low | E | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6-luna#low | H | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| openai/gpt-6.1-sol#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6.1-sol#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6.1-sol#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen3.8-flash | O | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen4-35b-a3b | E | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen4-35b-a3b | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen4-max | N | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen/qwen3.8-max-0902#low | E | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen/qwen3.8-max-0902#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| z-ai/glm-5.3 | O | ▲ | · | · | ▲ | · | ▲ | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| z-ai/glm-5.3 | N | ▼ | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| z-ai/glm-5.3 | H | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |

## Puntuación con IC 95 %

| modelo | O | C | E | A | N | H |
|---|---|---|---|---|---|---|
| anthropic/claude-haiku-4.5 | 49 [43, 54] | 45 [39, 51] | 43 [39, 48] | 34 [30, 38] | 56 [54, 60] | 44 [40, 49] |
| anthropic/claude-haiku-5.5 | 50 [45, 56] | 39 [34, 44] | 43 [38, 48] | 28 [23, 32] | 54 [51, 57] | 45 [40, 50] |
| anthropic/claude-opus-5.5#low | 53 [49, 58] | 33 [29, 37] | 42 [38, 47] | 37 [33, 42] | 49 [46, 51] | 50 [46, 54] |
| claude-sonnet-5-5 | 49 [44, 55] | 37 [32, 41] | 37 [32, 42] | 33 [30, 37] | 50 [47, 52] | 51 [47, 54] |
| deepseek-v4-flash@2026-10-17 | 49 [43, 55] | 35 [31, 40] | 35 [30, 39] | 31 [27, 35] | 53 [50, 56] | 48 [43, 52] |
| deepseek-v4-flash@2026-12-14 | 48 [42, 54] | 36 [31, 41] | 34 [29, 38] | 30 [27, 34] | 53 [50, 56] | 48 [44, 52] |
| deepseek/deepseek-v3.2 | 52 [47, 57] | 45 [40, 51] | 44 [40, 48] | 35 [31, 39] | 55 [53, 58] | 33 [27, 38] |
| deepseek/deepseek-v4-flash | 53 [48, 58] | 39 [35, 44] | 45 [41, 49] | 30 [27, 34] | 54 [52, 57] | 37 [31, 42] |
| deepseek/deepseek-v4-flash-0731 | 46 [41, 51] | 38 [33, 43] | 41 [36, 46] | 31 [27, 35] | 50 [48, 52] | 44 [38, 49] |
| gemma4 | 54 [49, 60] | 44 [39, 50] | 37 [32, 42] | 29 [25, 33] | 55 [52, 58] | 33 [27, 39] |
| glm5.3-flash | 53 [49, 58] | 39 [34, 43] | 38 [34, 42] | 34 [30, 38] | 53 [51, 56] | 44 [39, 49] |
| glm5.4 | 50 [45, 55] | 35 [30, 41] | 39 [35, 43] | 34 [31, 38] | 50 [48, 52] | 43 [39, 48] |
| google/gemini-3.1-flash-lite | 60 [54, 66] | 41 [35, 47] | 46 [40, 50] | 34 [31, 38] | 53 [50, 56] | 34 [28, 41] |
| google/gemini-3.7-flash | 35 [30, 40] | 39 [33, 45] | 53 [48, 57] | 46 [41, 52] | 52 [49, 55] | 36 [31, 41] |
| google/gemini-4-argon | 42 [37, 47] | 36 [31, 42] | 38 [34, 44] | 34 [30, 39] | 48 [45, 51] | 37 [31, 42] |
| gpt-6-astra | 49 [44, 54] | 34 [29, 38] | 39 [35, 44] | 33 [28, 37] | 49 [46, 52] | 51 [46, 55] |
| gpt-6.1-terra | 53 [49, 58] | 35 [31, 40] | 38 [34, 43] | 33 [29, 37] | 50 [47, 53] | 53 [49, 56] |
| hy4 | 55 [49, 61] | 36 [31, 40] | 38 [34, 43] | 34 [30, 39] | 53 [51, 55] | 49 [45, 53] |
| hy4-flash | 55 [50, 61] | 36 [31, 41] | 40 [35, 45] | 33 [28, 37] | 52 [49, 54] | 46 [41, 50] |
| kimi-k3.1-pro | 53 [48, 58] | 40 [35, 44] | 43 [39, 47] | 34 [30, 38] | 53 [51, 55] | 48 [44, 52] |
| mimo-v2.6-flash | 55 [50, 60] | 40 [35, 44] | 43 [39, 48] | 36 [32, 40] | 53 [51, 55] | 41 [36, 45] |
| minimax/minimax-m3.1-flash#low | 50 [45, 56] | 44 [39, 49] | 41 [37, 46] | 34 [31, 38] | 55 [53, 58] | 42 [38, 46] |
| mistralai/mistral-medium-3-5 | 59 [53, 64] | 43 [38, 48] | 44 [40, 48] | 31 [27, 35] | 56 [53, 59] | 34 [28, 39] |
| openai/gpt-5.6-luna | 53 [49, 58] | 41 [36, 46] | 39 [34, 44] | 30 [27, 34] | 52 [50, 55] | 47 [42, 51] |
| openai/gpt-6-luna#low | 51 [45, 57] | 36 [31, 40] | 37 [32, 41] | 33 [29, 36] | 52 [50, 55] | 48 [42, 52] |
| openai/gpt-6.1-sol#low | 51 [46, 56] | 34 [29, 38] | 38 [34, 43] | 33 [28, 37] | 49 [47, 52] | 50 [45, 54] |
| qwen3.6 | 53 [47, 59] | 41 [36, 46] | 43 [37, 48] | 35 [31, 39] | 56 [53, 59] | 33 [28, 38] |
| qwen3.8-flash | 47 [41, 54] | 36 [31, 42] | 40 [36, 45] | 31 [28, 35] | 53 [51, 56] | 43 [38, 48] |
| qwen4-35b-a3b | 53 [48, 58] | 40 [35, 45] | 49 [44, 54] | 36 [32, 41] | 54 [52, 57] | 34 [30, 39] |
| qwen4-max | 50 [45, 56] | 38 [34, 43] | 40 [36, 44] | 34 [30, 37] | 49 [47, 51] | 45 [41, 49] |
| qwen/qwen3.8-max-0902#low | 48 [43, 54] | 36 [31, 41] | 48 [43, 53] | 33 [29, 37] | 49 [47, 51] | 43 [38, 48] |
| z-ai/glm-5.3 | 54 [49, 59] | 37 [33, 42] | 42 [37, 47] | 34 [30, 38] | 51 [49, 53] | 46 [42, 50] |
