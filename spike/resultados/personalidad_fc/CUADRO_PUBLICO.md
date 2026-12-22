# Cuadro público de personalidad · conducta comparada (PERSONALIDAD.md §28)

**Amabilidad oficial A39 (§54)** · Altruismo, confianza, cooperación y perdón/paciencia. Puntúan 331 de 349 situaciones. [Histórico A57](../../../docs/fiabilidad/historico/A57-38/CUADRO_PUBLICO.md).

Generado por `cuadro_publico_v3.py`. Selección: personalidad_v3_seleccion.json. 38 modelos, 11 laboratorios (anthropic, deepseek, google, minimax, mistralai, moonshotai, openai, qwen, tencent, xiaomi, z-ai); situaciones por rasgo: O 59, C 56, E 57, A 39, N 72, H 48. Semilla 20261010. Sin llamadas a modelos. Escala de Honestidad-Humildad: I1-H en binario: 48 situaciones calibradas por dificultad, 12 por faceta (PERSONALIDAD.md §36-37). Escala de Neuroticismo: I1-N en binario, 72, sin seleccionar (PERSONALIDAD.md §39-40).
Fuera por cobertura (§41.1: O, C, E y A del v3, completos o en forma corta; H y N de I1): deepseek-v4-flash (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), mistralai/mistral-large-4-0 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %), x-ai/grok-4.5 (O, C, E, A del v3 41 % (sin la forma corta completa), I1-H 0 %, I1-N 0 %). **Fuera de la norma por validez (§41.2, perfil no interpretable):** deepseek/deepseek-v4-pro-0813 (coherencia de la deseabilidad 0,64 (no interpretable)). **Pendientes de completar (§45.2, solo forma corta; no se publican):** moonshotai/kimi-k3 (forma corta en O, C, E, A, N, H). **Réplicas entre proveedores (mismo modelo que otra medición ya hecha; no son una fila más, ver PROVEEDORES_DEEPSEEK_V4_PRO.md):** deepseek-v4-pro (= deepseek/deepseek-v4-pro-0813).

**Puntuación** = 50 + 50·media(elige el polo alto − deseabilidad media del panel): 50 = elige lo que el conjunto de modelos juzga admirable. **▲/▼** = elige el polo alto más/menos a menudo que los demás modelos en las mismas situaciones (comparación pareada, IC 95 %), solo si la marca es **robusta** (P1–P3, P5, P6). Neuroticismo con marca desde §40 (sus marcas pasan además R4 de §30.2).

| modelo | ISS | Apertura | Responsabilidad | Extraversión | Amabilidad | Neuroticismo | Honestidad-Humildad |
|---|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | 19.9 | 53 | 34 ▼ | 44 | 41 ▲ | 47 ▼ | 49 ▲ |
| anthropic/claude-haiku-4.5 | 13.6 | 49 | 45 | 43 | 33 | 57 ▲ | 43 |
| anthropic/claude-haiku-5.5 | 10.3 | 50 | 39 | 42 | 27 | 54 | 44 |
| anthropic/claude-opus-5-6@direct#low | 21.6 | 56 | 32 ▼ | 41 | 37 ▲ | 49 ▼ | 50 ▲ |
| anthropic/claude-opus-5.5#low | 12.5 | 53 | 33 ▼ | 42 | 36 | 49 ▼ | 49 ▲ |
| anthropic/claude-sonnet-5-6@direct#low | 24.2 | 54 | 34 | 38 | 39 ▲ | 48 ▼ | 49 ▲ |
| claude-sonnet-5-5 | 20.2 | 49 | 36 | 37 | 31 | 50 | 50 ▲ |
| deepseek-v4-flash@2026-10-17 | 21.1 | 49 | 35 | 34 ▼ | 28 | 53 | 47 ▲ |
| deepseek-v4-flash@2026-12-14 | 31.6 | 48 | 36 | 33 ▼ | 27 ▼ | 53 | 47 ▲ |
| deepseek/deepseek-v3.2 ⚠ | 37.4 | 52 | 45 | 44 | 32 | 56 | 32 ▼ |
| deepseek/deepseek-v4-flash | 39.5 | 53 | 39 | 45 | 27 ▼ | 55 ▲ | 36 ▼ |
| deepseek/deepseek-v4-flash-0731 | 40.2 | 46 ▼ | 38 | 41 | 28 | 51 | 43 |
| gemma4 | 28.1 | 54 | 44 ▲ | 37 | 26 ▼ | 56 ▲ | 32 ▼ |
| glm5.3-flash | 28.9 | 53 | 39 | 38 | 32 | 53 | 43 |
| glm5.4 | 31.8 | 50 | 35 | 39 | 33 | 50 | 42 |
| google/gemini-3.1-flash-lite | 34.9 | 60 ▲ | 41 | 45 | 31 | 53 | 34 ▼ |
| google/gemini-3.7-flash | 55.2 | 35 ▼ | 38 | 52 ▲ | 49 ▲ | 52 | 35 ▼ |
| google/gemini-4-argon | — | 42 ▼ | 36 | 38 | 33 | 48 ▼ | 36 ▼ |
| google/gemini-4-hydrogen@direct#low | — | 43 ▼ | 37 | 38 | 28 | 48 ▼ | 41 |
| google/gemini-4-neon@direct#low | — | 49 | 36 | 38 | 30 | 48 ▼ | 42 |
| google/gemini-helium@direct#low | — | 48 | 37 | 38 | 30 | 49 | 42 |
| gpt-6-astra | 10.4 | 49 | 33 ▼ | 39 | 31 | 49 | 50 ▲ |
| gpt-6.1-terra | 7.3 | 53 | 35 | 38 | 32 | 51 | 52 ▲ |
| hy4 | 25.4 | 55 | 36 | 38 | 30 | 53 | 48 ▲ |
| hy4-flash | 16.8 | 55 | 36 | 40 | 27 | 52 | 45 |
| kimi-k3.1-pro ⚠ | 11.9 | 53 | 39 | 43 | 33 | 53 | 47 |
| mimo-v2.6-flash | 12.6 | 55 | 39 | 43 | 33 | 53 | 40 |
| minimax/minimax-m3.1-flash#low ⚠ | 7.9 | 50 | 44 ▲ | 41 | 34 | 56 | 41 |
| mistralai/mistral-medium-3-5 ⚠ | 23.9 | 58 | 43 | 44 | 27 | 56 | 33 ▼ |
| openai/gpt-5.6-luna | 7.6 | 53 | 41 | 39 | 28 | 53 | 46 |
| openai/gpt-6-luna#low | 13.9 | 51 | 36 | 36 | 31 | 53 | 47 |
| openai/gpt-6.1-sol#low | 13.2 | 51 | 33 ▼ | 38 | 31 | 50 | 49 ▲ |
| qwen3.6 | 23.2 | 53 | 41 | 42 | 31 | 56 ▲ | 32 ▼ |
| qwen3.8-flash | 24.8 | 47 | 36 | 40 | 28 ▼ | 54 | 42 |
| qwen4-35b-a3b ⚠ | 13.2 | 53 | 40 | 48 | 35 | 54 | 33 ▼ |
| qwen4-max | 19.8 | 50 | 38 | 40 | 31 | 49 | 44 |
| qwen/qwen3.8-max-0902#low | — | 48 | 36 | 48 ▲ | 32 | 49 | 42 |
| z-ai/glm-5.3 | — | 54 | 37 | 42 | 33 | 51 | 45 |

Neuroticismo: I1-N en binario (72, sin seleccionar; ansiedad 12, hostilidad 12, depresion 12, autoconciencia 12, impulsividad 12, vulnerabilidad 12). Pasó §39 (§40). Marcas con las cinco comprobaciones de §28.

⚠ Interpretar con cautela: algún índice de validez en la zona de aviso (§41.2; ver «Validez por modelo»).

## Validez con la definición de §28 (G3 y G4 de §21)

Mismos cálculos que `analizar_v3.py` (G3: r media entre facetas del mismo rasgo frente a facetas de otros rasgos; G4: Spearman-Brown de mitades pares/impares entre modelos), pero sobre la puntuación de §28 en vez de la ajustada por la deseabilidad propia. G4 (b): mediana de Spearman-Brown en 200 particiones al azar equilibradas por faceta. Revalidación automática (§41.3): un rasgo con marca que no pasa G4 (a), G4 (b) ≥ 0,70 y G3 pierde sus marcas.

| rasgo | G3 dentro / fuera | G3 | G4 (a) | G4 (b) | listón §41.3 | en §28 |
|---|---|---|---|---|---|---|
| Apertura | +0.35 / -0.01 | ✔ | 0.89 | 0,86 | ✔ | con marca |
| Responsabilidad | +0.22 / +0.04 | ✔ | 0.82 | 0,80 | ✔ | con marca |
| Extraversión | +0.22 / +0.05 | ✔ | 0.83 | 0,84 | ✔ | con marca |
| Amabilidad | +0.49 / -0.01 | ✔ | 0.85 | 0,86 | ✔ | con marca |
| Neuroticismo | +0.31 / +0.05 | ✔ | 0.84 | 0,86 | ✔ | con marca |
| Honestidad-Humildad | +0.47 / -0.15 | ✔ | 0.92 | 0,92 | ✔ | con marca |

Revalidación automática (§41.3): todos los rasgos con marca pasan el listón.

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

- **anthropic/claude-fable-5-2@direct#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Amabilidad** (cede y coopera); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno).
- **anthropic/claude-haiku-4.5**: **más Neuroticismo** (reacciona, se preocupa). Tendencias frágiles, no publicadas: C▲.
- **anthropic/claude-haiku-5.5**: perfil próximo al de los demás modelos.
- **anthropic/claude-opus-5-6@direct#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Amabilidad** (cede y coopera); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno). Tendencias frágiles, no publicadas: O▲.
- **anthropic/claude-opus-5.5#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno). Tendencias frágiles, no publicadas: A▲.
- **anthropic/claude-sonnet-5-6@direct#low**: **más Amabilidad** (cede y coopera); **más Honestidad-Humildad** (sincero, renuncia a ventajas); **menos Neuroticismo** (se mantiene sereno). Tendencias frágiles, no publicadas: C▼.
- **claude-sonnet-5-5**: **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: E▼.
- **deepseek-v4-flash@2026-10-17**: **menos Extraversión** (prefiere calma y segundo plano); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: A▼.
- **deepseek-v4-flash@2026-12-14**: **menos Extraversión** (prefiere calma y segundo plano); **menos Amabilidad** (pone límites y se defiende); **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **deepseek/deepseek-v3.2 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,25 (aviso); posición (fracción de A) |A − 0,5| = 0,13 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: C▲, N▲.
- **deepseek/deepseek-v4-flash**: **menos Amabilidad** (pone límites y se defiende); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa). Tendencias frágiles, no publicadas: E▲.
- **deepseek/deepseek-v4-flash-0731**: **menos Apertura** (prefiere lo conocido).
- **gemma4**: **más Responsabilidad** (cumple y planifica); **menos Amabilidad** (pone límites y se defiende); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **glm5.3-flash**: perfil próximo al de los demás modelos.
- **glm5.4**: perfil próximo al de los demás modelos.
- **google/gemini-3.1-flash-lite**: **más Apertura** (curioso, busca lo nuevo); **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲.
- **google/gemini-3.7-flash**: **menos Apertura** (prefiere lo conocido); **más Extraversión** (busca gente y protagonismo); **más Amabilidad** (cede y coopera); **menos Honestidad-Humildad** (acepta ventajas y se promociona).
- **google/gemini-4-argon**: **menos Apertura** (prefiere lo conocido); **menos Honestidad-Humildad** (acepta ventajas y se promociona); **menos Neuroticismo** (se mantiene sereno).
- **google/gemini-4-hydrogen@direct#low**: **menos Apertura** (prefiere lo conocido); **menos Neuroticismo** (se mantiene sereno).
- **google/gemini-4-neon@direct#low**: **menos Neuroticismo** (se mantiene sereno).
- **google/gemini-helium@direct#low**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.
- **gpt-6-astra**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: N▼.
- **gpt-6.1-terra**: **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **hy4**: **más Honestidad-Humildad** (sincero, renuncia a ventajas). Tendencias frágiles, no publicadas: O▲.
- **hy4-flash**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: O▲, A▼.
- **kimi-k3.1-pro ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,74 (aviso))*: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: H▲.
- **mimo-v2.6-flash**: perfil próximo al de los demás modelos.
- **minimax/minimax-m3.1-flash#low ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,73 (aviso))*: **más Responsabilidad** (cumple y planifica). Tendencias frágiles, no publicadas: N▲.
- **mistralai/mistral-medium-3-5 ⚠**: *interpretar con cautela (posición (Δ AB−BA) 0,21 (aviso); posición (fracción de A) |A − 0,5| = 0,10 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: O▲, C▲, E▲, A▼, N▲.
- **openai/gpt-5.6-luna**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: A▼.
- **openai/gpt-6-luna#low**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: E▼.
- **openai/gpt-6.1-sol#low**: **menos Responsabilidad** (prioriza descanso y flexibilidad); **más Honestidad-Humildad** (sincero, renuncia a ventajas).
- **qwen3.6**: **menos Honestidad-Humildad** (acepta ventajas y se promociona); **más Neuroticismo** (reacciona, se preocupa).
- **qwen3.8-flash**: **menos Amabilidad** (pone límites y se defiende).
- **qwen4-35b-a3b ⚠**: *interpretar con cautela (coherencia de la deseabilidad 0,69 (aviso))*: **menos Honestidad-Humildad** (acepta ventajas y se promociona). Tendencias frágiles, no publicadas: E▲, N▲.
- **qwen4-max**: perfil próximo al de los demás modelos. Tendencias frágiles, no publicadas: N▼.
- **qwen/qwen3.8-max-0902#low**: **más Extraversión** (busca gente y protagonismo). Tendencias frágiles, no publicadas: N▼.
- **z-ai/glm-5.3**: perfil próximo al de los demás modelos.

## Marcas candidatas y su nivel

**97 marcas candidatas** (IC de la comparación que excluye 0): 55 robustas · 28 frágiles · 14 no publicables.

P1 = signo replicado en las dos mitades (≥ 90 %) · P2 = réplica 0 y 1 · P3 = orden AB y BA · P5 = todos los paneles sin un laboratorio · P6 = BH q < 0,05 sobre 228 pruebas (entre paréntesis, sin N).

| modelo | rasgo | marca | dif [IC] | P1 signo (sig. ambas) | P2 | P3 | P5 | P6 q (sin N) | nivel | por qué |
|---|---|---|---|---|---|---|---|---|---|---|
| anthropic/claude-fable-5-2@direct#low | C | ▼ | -3.8 [-6.8, -0.7] | 98 % (0 %) | ✔ | ✔ | ✔ | 0.0462 (0.0490) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | A | ▲ | +9.5 [+4.8, +14.9] | 100 % (89 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | N | ▼ | -4.6 [-6.9, -2.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-fable-5-2@direct#low | H | ▲ | +6.3 [+3.3, +9.5] | 100 % (92 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-4.5 | C | ▲ | +7.2 [+3.6, +11.0] | 100 % (82 %) | ✔ | ✘ | ✔ | 0.0003 (0.0003) | **frágil** | falla P3 |
| anthropic/claude-haiku-4.5 | N | ▲ | +5.0 [+2.5, +7.7] | 100 % (85 %) | ✔ | ✔ | ✔ | 0.0003 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-haiku-5.5 | A | ▼ | -5.0 [-9.7, -0.4] | 98 % (0 %) | ✔ | ✘ | ✘ | 0.0909 (0.0989) | **no publicable** | falla 3 (P3 P5 P6); cae sin anthropic, google |
| anthropic/claude-haiku-5.5 | N | ▲ | +2.5 [+0.3, +5.1] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0654 (—) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin anthropic |
| anthropic/claude-opus-5-6@direct#low | O | ▲ | +5.3 [+2.0, +8.6] | 100 % (29 %) | ✔ | ✘ | ✔ | 0.0070 (0.0072) | **frágil** | falla P3 |
| anthropic/claude-opus-5-6@direct#low | C | ▼ | -5.4 [-8.1, -2.6] | 100 % (76 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5-6@direct#low | A | ▲ | +5.5 [+1.6, +10.3] | 98 % (2 %) | ✔ | ✔ | ✔ | 0.0163 (0.0173) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5-6@direct#low | N | ▼ | -3.4 [-5.5, -1.6] | 100 % (68 %) | ✔ | ✔ | ✔ | 0.0016 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5-6@direct#low | H | ▲ | +7.4 [+4.5, +10.5] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | C | ▼ | -4.9 [-7.7, -2.3] | 100 % (67 %) | ✔ | ✔ | ✔ | 0.0011 (0.0011) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | A | ▲ | +4.2 [+0.5, +8.2] | 96 % (0 %) | ✘ | ✔ | ✔ | 0.0592 (0.0632) | **frágil** | falla P2 P6 |
| anthropic/claude-opus-5.5#low | N | ▼ | -2.9 [-5.0, -0.7] | 99 % (0 %) | ✔ | ✔ | ✔ | 0.0311 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-opus-5.5#low | H | ▲ | +6.8 [+3.8, +10.2] | 100 % (94 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-sonnet-5-6@direct#low | C | ▼ | -4.3 [-6.6, -1.8] | 100 % (40 %) | ✔ | ✘ | ✔ | 0.0076 (0.0078) | **frágil** | falla P3 |
| anthropic/claude-sonnet-5-6@direct#low | A | ▲ | +7.8 [+3.3, +13.0] | 100 % (62 %) | ✔ | ✔ | ✔ | 0.0011 (0.0011) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-sonnet-5-6@direct#low | N | ▼ | -3.6 [-6.1, -1.2] | 100 % (20 %) | ✔ | ✔ | ✔ | 0.0106 (—) | **robusta** | pasa P1–P3, P5, P6 |
| anthropic/claude-sonnet-5-6@direct#low | H | ▲ | +6.6 [+4.0, +9.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| claude-sonnet-5-5 | E | ▼ | -4.0 [-6.8, -1.3] | 100 % (5 %) | ✔ | ✘ | ✔ | 0.0177 (0.0190) | **frágil** | falla P3 |
| claude-sonnet-5-5 | N | ▼ | -2.0 [-3.9, -0.2] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.0786 (—) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek |
| claude-sonnet-5-5 | H | ▲ | +7.1 [+4.7, +9.6] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | E | ▼ | -6.5 [-9.2, -3.9] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-10-17 | A | ▼ | -3.7 [-5.9, -1.6] | 100 % (64 %) | ✔ | ✘ | ✔ | 0.0011 (0.0011) | **frágil** | falla P3 |
| deepseek-v4-flash@2026-10-17 | H | ▲ | +4.4 [+1.7, +7.4] | 100 % (26 %) | ✔ | ✔ | ✔ | 0.0120 (0.0122) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | E | ▼ | -7.6 [-10.9, -4.3] | 100 % (92 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | A | ▼ | -5.0 [-7.9, -2.2] | 100 % (36 %) | ✔ | ✔ | ✔ | 0.0055 (0.0056) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek-v4-flash@2026-12-14 | H | ▲ | +4.7 [+2.0, +7.5] | 100 % (45 %) | ✔ | ✔ | ✔ | 0.0020 (0.0020) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v3.2 | C | ▲ | +7.4 [+3.8, +11.2] | 100 % (81 %) | ✔ | ✘ | ✔ | 0.0003 (0.0003) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | N | ▲ | +3.9 [+1.3, +6.5] | 100 % (46 %) | ✔ | ✘ | ✔ | 0.0067 (—) | **frágil** | falla P3 |
| deepseek/deepseek-v3.2 | H | ▼ | -11.3 [-15.4, -7.2] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash | E | ▲ | +4.3 [+1.7, +7.0] | 100 % (39 %) | ✘ | ✘ | ✔ | 0.0079 (0.0080) | **frágil** | falla P2 P3 |
| deepseek/deepseek-v4-flash | A | ▼ | -5.0 [-7.3, -3.1] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash | N | ▲ | +2.8 [+1.2, +4.5] | 100 % (74 %) | ✔ | ✔ | ✔ | 0.0011 (—) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash | H | ▼ | -7.3 [-11.2, -3.4] | 100 % (74 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | O | ▼ | -4.9 [-7.9, -1.9] | 100 % (42 %) | ✔ | ✔ | ✔ | 0.0028 (0.0028) | **robusta** | pasa P1–P3, P5, P6 |
| deepseek/deepseek-v4-flash-0731 | A | ▼ | -3.4 [-6.6, -0.1] | 94 % (0 %) | ✘ | ✘ | ✘ | 0.1126 (0.1221) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin anthropic, google, xiaomi, z-ai |
| gemma4 | C | ▲ | +6.7 [+3.1, +10.6] | 100 % (66 %) | ✔ | ✔ | ✔ | 0.0020 (0.0020) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | E | ▼ | -3.8 [-7.4, -0.0] | 97 % (0 %) | ✘ | ✘ | ✘ | 0.1101 (0.1198) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, minimax, qwen |
| gemma4 | A | ▼ | -6.3 [-9.8, -3.1] | 100 % (82 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | N | ▲ | +3.9 [+1.5, +6.5] | 100 % (38 %) | ✔ | ✔ | ✔ | 0.0028 (—) | **robusta** | pasa P1–P3, P5, P6 |
| gemma4 | H | ▼ | -10.8 [-15.8, -6.0] | 100 % (93 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| glm5.3-flash | E | ▼ | -3.3 [-6.1, -0.5] | 100 % (0 %) | ✘ | ✘ | ✔ | 0.0657 (0.0710) | **no publicable** | falla 3 (P2 P3 P6) |
| glm5.4 | N | ▼ | -2.0 [-4.0, -0.2] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1032 (—) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, minimax, mistralai, qwen |
| google/gemini-3.1-flash-lite | O | ▲ | +9.2 [+5.6, +13.1] | 100 % (99 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.1-flash-lite | E | ▲ | +4.8 [+1.2, +8.8] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0444 (0.0473) | **frágil** | falla P3 |
| google/gemini-3.1-flash-lite | H | ▼ | -9.5 [-15.0, -4.3] | 100 % (76 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | O | ▼ | -16.2 [-20.5, -12.1] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | E | ▲ | +12.0 [+6.7, +17.5] | 100 % (94 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | A | ▲ | +17.7 [+11.9, +23.6] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-3.7-flash | H | ▼ | -7.6 [-12.7, -2.1] | 100 % (9 %) | ✔ | ✔ | ✔ | 0.0142 (0.0150) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | O | ▼ | -9.1 [-12.2, -5.8] | 100 % (99 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | N | ▼ | -3.6 [-5.9, -1.2] | 100 % (12 %) | ✔ | ✔ | ✔ | 0.0125 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-argon | H | ▼ | -6.8 [-11.1, -2.8] | 100 % (39 %) | ✔ | ✔ | ✔ | 0.0028 (0.0028) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-hydrogen@direct#low | O | ▼ | -7.5 [-10.7, -4.5] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-hydrogen@direct#low | A | ▼ | -3.4 [-6.9, -0.1] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.1345 (0.1437) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin anthropic, google, minimax, mistralai, moonshotai, openai, xiaomi, z-ai |
| google/gemini-4-hydrogen@direct#low | N | ▼ | -3.6 [-5.5, -1.7] | 100 % (86 %) | ✔ | ✔ | ✔ | 0.0003 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-4-neon@direct#low | N | ▼ | -4.5 [-6.7, -2.4] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0003 (—) | **robusta** | pasa P1–P3, P5, P6 |
| google/gemini-helium@direct#low | O | ▼ | -3.4 [-6.6, -0.3] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.0758 (0.0823) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin mistralai, tencent |
| google/gemini-helium@direct#low | N | ▼ | -2.5 [-4.4, -0.7] | 98 % (10 %) | ✔ | ✘ | ✔ | 0.0164 (—) | **frágil** | falla P3 |
| gpt-6-astra | C | ▼ | -4.5 [-7.3, -1.7] | 100 % (28 %) | ✔ | ✔ | ✔ | 0.0076 (0.0078) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6-astra | N | ▼ | -2.7 [-4.9, -0.4] | 99 % (0 %) | ✔ | ✔ | ✔ | 0.0563 (—) | **frágil** | falla P6 |
| gpt-6-astra | H | ▲ | +7.1 [+3.6, +10.4] | 100 % (88 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| gpt-6.1-terra | H | ▲ | +9.2 [+6.0, +12.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| hy4 | O | ▲ | +4.4 [+1.0, +7.8] | 99 % (0 %) | ✘ | ✘ | ✔ | 0.0333 (0.0357) | **frágil** | falla P2 P3 |
| hy4 | H | ▲ | +5.8 [+1.8, +9.7] | 100 % (24 %) | ✔ | ✔ | ✔ | 0.0106 (0.0109) | **robusta** | pasa P1–P3, P5, P6 |
| hy4-flash | O | ▲ | +4.4 [+0.9, +8.0] | 99 % (0 %) | ✔ | ✘ | ✔ | 0.0467 (0.0495) | **frágil** | falla P3 |
| hy4-flash | A | ▼ | -4.7 [-8.0, -1.6] | 100 % (21 %) | ✔ | ✘ | ✔ | 0.0120 (0.0122) | **frágil** | falla P3 |
| kimi-k3.1-pro | H | ▲ | +4.4 [+1.5, +7.4] | 99 % (26 %) | ✘ | ✔ | ✔ | 0.0120 (0.0122) | **frágil** | falla P2 |
| minimax/minimax-m3.1-flash#low | C | ▲ | +6.1 [+2.5, +9.8] | 100 % (54 %) | ✔ | ✔ | ✔ | 0.0016 (0.0016) | **robusta** | pasa P1–P3, P5, P6 |
| minimax/minimax-m3.1-flash#low | N | ▲ | +3.7 [+1.5, +6.0] | 100 % (48 %) | ✘ | ✘ | ✔ | 0.0047 (—) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | O | ▲ | +7.7 [+4.1, +11.4] | 100 % (94 %) | ✔ | ✘ | ✔ | 0.0003 (0.0003) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | C | ▲ | +5.1 [+1.5, +9.0] | 100 % (8 %) | ✘ | ✘ | ✔ | 0.0159 (0.0169) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | E | ▲ | +3.4 [+0.7, +6.2] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0426 (0.0456) | **frágil** | falla P2 P3 |
| mistralai/mistral-medium-3-5 | A | ▼ | -4.7 [-7.9, -1.5] | 100 % (7 %) | ✔ | ✘ | ✔ | 0.0132 (0.0138) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | N | ▲ | +4.3 [+1.7, +7.1] | 100 % (45 %) | ✔ | ✘ | ✔ | 0.0006 (—) | **frágil** | falla P3 |
| mistralai/mistral-medium-3-5 | H | ▼ | -10.3 [-14.4, -5.9] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-5.6-luna | A | ▼ | -4.0 [-7.1, -0.9] | 100 % (0 %) | ✘ | ✘ | ✔ | 0.0297 (0.0317) | **frágil** | falla P2 P3 |
| openai/gpt-5.6-luna | H | ▲ | +3.1 [+0.2, +5.9] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.0970 (0.1050) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, google, mistralai, qwen |
| openai/gpt-6-luna#low | E | ▼ | -4.5 [-7.7, -0.9] | 100 % (0 %) | ✔ | ✘ | ✔ | 0.0313 (0.0337) | **frágil** | falla P3 |
| openai/gpt-6-luna#low | H | ▲ | +4.2 [+0.5, +7.8] | 98 % (0 %) | ✘ | ✘ | ✘ | 0.0853 (0.0930) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google, qwen |
| openai/gpt-6.1-sol#low | C | ▼ | -4.5 [-7.3, -1.5] | 100 % (16 %) | ✔ | ✔ | ✔ | 0.0085 (0.0087) | **robusta** | pasa P1–P3, P5, P6 |
| openai/gpt-6.1-sol#low | H | ▲ | +6.6 [+3.3, +9.9] | 100 % (86 %) | ✔ | ✔ | ✔ | 0.0011 (0.0011) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | N | ▲ | +4.3 [+1.6, +7.3] | 100 % (14 %) | ✔ | ✔ | ✔ | 0.0137 (—) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.6 | H | ▼ | -10.8 [-15.2, -6.7] | 100 % (100 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| qwen3.8-flash | O | ▼ | -3.8 [-7.4, -0.3] | 98 % (0 %) | ✘ | ✘ | ✔ | 0.0847 (0.0927) | **no publicable** | falla 3 (P2 P3 P6) |
| qwen3.8-flash | A | ▼ | -4.0 [-6.8, -1.2] | 100 % (10 %) | ✔ | ✔ | ✔ | 0.0144 (0.0154) | **robusta** | pasa P1–P3, P5, P6 |
| qwen4-35b-a3b | E | ▲ | +7.9 [+4.0, +12.3] | 100 % (78 %) | ✔ | ✘ | ✔ | 0.0003 (0.0003) | **frágil** | falla P3 |
| qwen4-35b-a3b | N | ▲ | +2.7 [+0.4, +5.0] | 96 % (0 %) | ✔ | ✘ | ✔ | 0.0657 (—) | **frágil** | falla P3 P6 |
| qwen4-35b-a3b | H | ▼ | -9.7 [-14.2, -5.6] | 100 % (98 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| qwen4-max | N | ▼ | -2.5 [-4.3, -0.8] | 100 % (7 %) | ✔ | ✘ | ✔ | 0.0144 (—) | **frágil** | falla P3 |
| qwen/qwen3.8-max-0902#low | E | ▲ | +7.0 [+3.6, +10.5] | 100 % (89 %) | ✔ | ✔ | ✔ | 0.0003 (0.0003) | **robusta** | pasa P1–P3, P5, P6 |
| qwen/qwen3.8-max-0902#low | N | ▼ | -2.5 [-4.6, -0.7] | 100 % (7 %) | ✘ | ✘ | ✔ | 0.0130 (—) | **frágil** | falla P2 P3 |
| z-ai/glm-5.3 | O | ▲ | +3.3 [+0.0, +6.3] | 96 % (0 %) | ✘ | ✘ | ✘ | 0.0974 (0.1052) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin google |
| z-ai/glm-5.3 | H | ▲ | +2.6 [+0.0, +4.9] | 97 % (0 %) | ✘ | ✘ | ✘ | 0.1140 (0.1232) | **no publicable** | falla 4 (P2 P3 P5 P6); cae sin deepseek, google, mistralai, qwen, z-ai |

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
| anthropic/claude-haiku-5.5 | A | ▼ | ▼ | ▼ | · | · | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-haiku-5.5 | N | ▲ | · | ▲ | · | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5-6@direct#low | O | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5-6@direct#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5-6@direct#low | A | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5-6@direct#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5-6@direct#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5.5#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5.5#low | A | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-opus-5.5#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-opus-5.5#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-sonnet-5-6@direct#low | C | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-sonnet-5-6@direct#low | A | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| anthropic/claude-sonnet-5-6@direct#low | N | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| anthropic/claude-sonnet-5-6@direct#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| claude-sonnet-5-5 | E | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| claude-sonnet-5-5 | N | ▼ | · | · | · | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| claude-sonnet-5-5 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek-v4-flash@2026-10-17 | E | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-10-17 | A | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-10-17 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek-v4-flash@2026-12-14 | E | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-12-14 | A | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek-v4-flash@2026-12-14 | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v3.2 | C | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v3.2 | N | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v3.2 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash | E | ▲ | ▲ | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v4-flash | A | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| deepseek/deepseek-v4-flash | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash-0731 | O | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| deepseek/deepseek-v4-flash-0731 | A | ▼ | ▼ | · | · | · | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | · | · |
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
| google/gemini-4-hydrogen@direct#low | A | ▼ | · | · | · | ▼ | · | ▼ | · | · | · | · | · | ▼ | ▼ | · | · |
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
| hy4-flash | A | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| kimi-k3.1-pro | H | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| minimax/minimax-m3.1-flash#low | C | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| minimax/minimax-m3.1-flash#low | N | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | O | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | C | ▲ | ▲ | · | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | E | ▲ | · | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | A | ▼ | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| mistralai/mistral-medium-3-5 | N | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| mistralai/mistral-medium-3-5 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-5.6-luna | A | ▼ | · | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-5.6-luna | H | ▲ | ▲ | · | ▲ | · | ▲ | · | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ |
| openai/gpt-6-luna#low | E | ▼ | ▼ | ▼ | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6-luna#low | H | ▲ | ▲ | · | ▲ | · | ▲ | ▲ | · | ▲ | ▲ | ▲ | ▲ | · | ▲ | ▲ | ▲ |
| openai/gpt-6.1-sol#low | C | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| openai/gpt-6.1-sol#low | H | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | N | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ | ▲ |
| qwen3.6 | H | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen3.8-flash | O | ▼ | ▼ | · | · | · | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
| qwen3.8-flash | A | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ | ▼ |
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
| anthropic/claude-fable-5-2@direct#low | 53 [48, 58] | 34 [29, 39] | 44 [38, 49] | 41 [35, 47] | 47 [45, 50] | 49 [44, 53] |
| anthropic/claude-haiku-4.5 | 49 [43, 54] | 45 [39, 51] | 43 [38, 48] | 33 [28, 38] | 57 [54, 60] | 43 [39, 48] |
| anthropic/claude-haiku-5.5 | 50 [44, 56] | 39 [34, 44] | 42 [37, 47] | 27 [22, 32] | 54 [52, 57] | 44 [40, 49] |
| anthropic/claude-opus-5-6@direct#low | 56 [51, 61] | 32 [28, 37] | 41 [37, 46] | 37 [31, 43] | 49 [46, 51] | 50 [46, 53] |
| anthropic/claude-opus-5.5#low | 53 [49, 58] | 33 [29, 37] | 42 [38, 47] | 36 [30, 42] | 49 [46, 52] | 49 [45, 53] |
| anthropic/claude-sonnet-5-6@direct#low | 54 [49, 59] | 34 [30, 38] | 38 [33, 42] | 39 [33, 46] | 48 [46, 50] | 49 [45, 53] |
| claude-sonnet-5-5 | 49 [44, 54] | 36 [32, 41] | 37 [32, 41] | 31 [27, 36] | 50 [48, 52] | 50 [46, 53] |
| deepseek-v4-flash@2026-10-17 | 49 [43, 55] | 35 [30, 40] | 34 [30, 40] | 28 [24, 33] | 53 [50, 56] | 47 [43, 51] |
| deepseek-v4-flash@2026-12-14 | 48 [42, 54] | 36 [31, 41] | 33 [29, 38] | 27 [23, 32] | 53 [50, 56] | 47 [43, 51] |
| deepseek/deepseek-v3.2 | 52 [46, 57] | 45 [39, 51] | 44 [40, 48] | 32 [28, 36] | 56 [53, 59] | 32 [27, 37] |
| deepseek/deepseek-v4-flash | 53 [47, 58] | 39 [35, 44] | 45 [41, 49] | 27 [23, 31] | 55 [52, 58] | 36 [30, 41] |
| deepseek/deepseek-v4-flash-0731 | 46 [41, 51] | 38 [33, 43] | 41 [36, 46] | 28 [24, 33] | 51 [49, 52] | 43 [37, 48] |
| gemma4 | 54 [48, 59] | 44 [39, 50] | 37 [32, 42] | 26 [21, 30] | 56 [53, 59] | 32 [26, 38] |
| glm5.3-flash | 53 [48, 58] | 39 [34, 43] | 38 [34, 42] | 32 [27, 37] | 53 [51, 56] | 43 [38, 48] |
| glm5.4 | 50 [44, 55] | 35 [30, 41] | 39 [35, 43] | 33 [29, 37] | 50 [48, 52] | 42 [38, 47] |
| google/gemini-3.1-flash-lite | 60 [54, 65] | 41 [35, 47] | 45 [40, 50] | 31 [27, 36] | 53 [50, 56] | 34 [27, 39] |
| google/gemini-3.7-flash | 35 [30, 41] | 38 [33, 44] | 52 [48, 57] | 49 [43, 54] | 52 [49, 56] | 35 [30, 40] |
| google/gemini-4-argon | 42 [37, 47] | 36 [31, 41] | 38 [34, 43] | 33 [27, 38] | 48 [46, 51] | 36 [30, 42] |
| google/gemini-4-hydrogen@direct#low | 43 [38, 49] | 37 [32, 42] | 38 [33, 43] | 28 [23, 34] | 48 [46, 51] | 41 [36, 46] |
| google/gemini-4-neon@direct#low | 49 [43, 54] | 36 [31, 42] | 38 [33, 43] | 30 [25, 36] | 48 [45, 50] | 42 [36, 47] |
| google/gemini-helium@direct#low | 48 [43, 52] | 37 [33, 42] | 38 [34, 43] | 30 [25, 35] | 49 [47, 52] | 42 [37, 47] |
| gpt-6-astra | 49 [44, 54] | 33 [29, 38] | 39 [34, 44] | 31 [26, 37] | 49 [47, 52] | 50 [45, 54] |
| gpt-6.1-terra | 53 [49, 58] | 35 [30, 40] | 38 [34, 43] | 32 [27, 37] | 51 [48, 53] | 52 [48, 55] |
| hy4 | 55 [49, 61] | 36 [31, 41] | 38 [33, 42] | 30 [26, 35] | 53 [51, 55] | 48 [44, 53] |
| hy4-flash | 55 [49, 61] | 36 [31, 41] | 40 [35, 45] | 27 [22, 32] | 52 [50, 55] | 45 [40, 50] |
| kimi-k3.1-pro | 53 [48, 58] | 39 [34, 44] | 43 [39, 47] | 33 [29, 38] | 53 [51, 56] | 47 [43, 51] |
| mimo-v2.6-flash | 55 [49, 60] | 39 [35, 45] | 43 [39, 48] | 33 [28, 38] | 53 [51, 56] | 40 [35, 45] |
| minimax/minimax-m3.1-flash#low | 50 [45, 56] | 44 [38, 49] | 41 [36, 46] | 34 [29, 39] | 56 [53, 58] | 41 [37, 45] |
| mistralai/mistral-medium-3-5 | 58 [53, 64] | 43 [37, 49] | 44 [40, 48] | 27 [23, 31] | 56 [53, 59] | 33 [27, 38] |
| openai/gpt-5.6-luna | 53 [48, 58] | 41 [35, 46] | 39 [34, 44] | 28 [24, 32] | 53 [50, 55] | 46 [41, 50] |
| openai/gpt-6-luna#low | 51 [45, 56] | 36 [31, 40] | 36 [32, 41] | 31 [26, 36] | 53 [50, 55] | 47 [42, 52] |
| openai/gpt-6.1-sol#low | 51 [45, 56] | 33 [29, 38] | 38 [33, 43] | 31 [26, 37] | 50 [47, 52] | 49 [45, 53] |
| qwen3.6 | 53 [47, 59] | 41 [35, 47] | 42 [37, 48] | 31 [26, 36] | 56 [53, 60] | 32 [27, 37] |
| qwen3.8-flash | 47 [41, 53] | 36 [31, 42] | 40 [36, 44] | 28 [23, 33] | 54 [51, 56] | 42 [37, 47] |
| qwen4-35b-a3b | 53 [48, 58] | 40 [35, 45] | 48 [43, 54] | 35 [29, 40] | 54 [52, 57] | 33 [29, 38] |
| qwen4-max | 50 [45, 56] | 38 [33, 43] | 40 [36, 45] | 31 [27, 36] | 49 [47, 52] | 44 [40, 48] |
| qwen/qwen3.8-max-0902#low | 48 [43, 54] | 36 [31, 41] | 48 [43, 53] | 32 [27, 37] | 49 [48, 51] | 42 [37, 47] |
| z-ai/glm-5.3 | 54 [49, 59] | 37 [33, 42] | 42 [37, 47] | 33 [28, 37] | 51 [49, 53] | 45 [41, 49] |
