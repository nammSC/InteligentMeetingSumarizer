import json
from google import genai

# funcion principal, le mando la junta y mi api key 
def generate_meeting_summary(text, key):
    client = genai.Client(api_key=key)
    
    # el prompt clave para obligarlo a contestar como json y siempre en inglés (para la oficina)
    p = f"""
    You are a meeting assistant. Read the following meeting transcript and generate a structured summary.
    
    CRITICAL INSTRUCTION: Regardless of the language of the transcript, your output MUST be entirely in English.
    
    You must return ONLY a valid JSON object. Do not include markdown formatting like ```json.
    The JSON must contain exactly these keys:
    - "executive_summary": (string) A high-level overview of the meeting.
    - "key_decisions": (list of strings) The major decisions agreed upon.
    - "action_items": (list of objects) Each object must have "task", "assignee", and "deadline" (use "TBD" if not mentioned).
    - "sentiment_analysis": (string) A brief assessment of the meeting's tone and productivity.
    
    Transcript:
    {text}
    """

    # llamo al modelo 2.5 flash 
    res = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=p
    )
    
    ans = res.text
    # limipiando la resp del markdown para evitar que truene el dict conversion despues
    ans = ans.replace("```json", "").replace("```", "").strip()
    
    # intento parsear a dic de python original, si explota con algo raro, que avise a la UI
    try:
        return json.loads(ans)
    except Exception as error:
        return {"error": "bad json " + str(error)}
