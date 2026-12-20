"""Registro verificado el 20-12-2026 en https://nan.builders/docs/models y /docs/api.

GET /models conserva los alias y no identifica el despliegue. Las fechas de
estas etiquetas son de cambio de versión, nunca fechas de una nueva muestra.
"""
FAMILIA_NAN = {
    "qwen": "qwen", "deepseek": "deepseek", "gemma": "google",
    "glm": "z-ai", "mimo": "xiaomi", "hy": "tencent", "kimi": "moonshotai",
    "gpt-": "openai", "claude-": "anthropic", "minimax-": "minimax",
}
FLASH = "deepseek-v4-flash@2026-12-14"
VERSIONES = {
    FLASH: {"version": "DeepSeek V4.1 Flash 1214", "desde": "2026-12-14"},
    "deepseek-v4-pro": {"version": "DeepSeek V4 Pro 0813", "desde": None},
}
# Conservar el coste histórico por separado. Los créditos no son USD.
SIN_CREDITOS = {"gemma4", "qwen3.6"}
# Créditos/M de entrada, entrada en caché y salida. Sin suscripción.
SOLO_PAQUETES = {"qwen4-35b-a3b": (3.45, 0.17, 20.7)}


def comprobar_version(modelo):
    if modelo.partition("@")[0] == "deepseek-v4-flash" and modelo != FLASH:
        raise SystemExit(f"NaN sirve {FLASH}. No se puede iniciar ni reanudar {modelo}.")
    if modelo.startswith("deepseek-v4-pro@"):
        raise SystemExit("NaN sigue sirviendo Pro 0813. Verifica la versión antes de crear otra etiqueta.")


def coste_actual(modelo):
    """USD/M. El plan y la conversión de créditos no se deducen del id."""
    return (0.0, 0.0) if modelo.partition("@")[0] in SIN_CREDITOS else (None, None)


def aviso_creditos(modelo):
    base = modelo.partition("@")[0]
    if base in SIN_CREDITOS:
        return None
    if base in SOLO_PAQUETES:
        entrada, cache, salida = SOLO_PAQUETES[base]
        return (f"{modelo} no consume créditos con suscripción. Solo con paquetes cuesta "
                f"{entrada}/{cache}/{salida} créditos por millón de tokens de entrada/caché/salida.")
    return f"{modelo} puede consumir créditos de NaN. Comprueba el precio en https://cloud.nan.builders/tokens."


def validar_lote(modelos, reanudar=None):
    """Antes del sondeo y de escribir el manifiesto, también en batería directa."""
    import json
    from pathlib import Path
    for modelo in modelos:
        comprobar_version(modelo)
    if not reanudar:
        return
    ruta = Path(reanudar) / "manifest.json"
    if not ruta.exists():
        if FLASH in modelos:
            raise SystemExit("Falta el manifiesto original para confirmar la versión de Flash")
        return
    originales = json.loads(ruta.read_text(encoding="utf-8"))["modelos"]
    for m in modelos:
        if m not in originales and m.partition("@")[0] in {"deepseek-v4-flash", "deepseek-v4-pro"}:
            raise SystemExit(f"No se puede añadir {m} al reanudar un lote de otra versión")
