# Mi Resumidor de Reuniones

Este es una app que hice para no tener que volver a leer transcripciones larguísimas de Zoom o Teams usando Streamlit. La idea es que subas el archivo `.txt` o `.vtt` de tu junta y te escupa un reporte con las decisiones y tareas para pasarle al jefe. Usa el modelo gemini-2.5-flash de Google, el cual es ideal para meterle textos gigantes de reuniones de horas ya que su ventana de contexto y tier gratuito es enorme.

Lo que puede hacer:
- Te da un resumen rápido de lo que se habló.
- Saca la lista de las decisiones clave que tomaron.
- Encuentra las tareas que dejaron, a quién se la dejaron y para cuándo.
- Te traduce todo a inglés automáticamente, no importa en qué idioma hablaron en la llamada.
- Arma un bloque de texto que te copia todo a Slack o Notion directo (para no tener que teclear a mano las checklists jaja).

Instrucciones rápidas:
- Crea tu entorno virtual: `python -m venv venv`.
- Instala las librerías: `pip install -r requirements.txt`.
- En el archivo `.env` pon tu API KEY de Google: `GEMINI_API_KEY=tu_clave_aca`.
- Para prenderlo: `streamlit run app.py`.

Cualquier cosa del prompt, si quieres que busque otra información en las llamadas en lugar del sentimiento, se cambia muy fácil en el archivo `summarizer.py`.
