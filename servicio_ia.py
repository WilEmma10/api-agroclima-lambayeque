import os

from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):
    """Consulta a la API de Gemini para obtener una accion correctiva en campo."""
    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    try:
        cliente_ia = genai.Client(api_key=clave_api)

        prompt = (
            "Actua como un ingeniero agronomo especialista en exportacion de arandanos en Lambayeque, Peru. "
            "Reglas estrictas de planta (NO las cuestiones ni contradigas): "
            "temperatura menor a 4.0°C es CONGELAMIENTO; entre 4.0°C y 6.0°C es OPTIMO; "
            "mayor a 6.0°C es DESCOMPOSICION. "
            f"Una camara frigorifica reporta: Lote={lote}, Temperatura={temperatura}°C, "
            f"Humedad={humedad}%, Estado={estado_alerta}. "
            "Aceptando el estado reportado como valido sin declararlo falso, redacta en maximo 2 oraciones cortas "
            "una recomendacion tecnica inmediata para el operario."
        )

        respuesta = cliente_ia.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return respuesta.text.strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {str(error)}"