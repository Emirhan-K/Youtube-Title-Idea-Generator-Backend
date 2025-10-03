import requests
from config import OPENAI_API_URL, TITLE_PROMPT

def generate_titles_with_openai(api_key, topic, category, tone, language, model):
    """
    OpenAI ChatGPT API'sini kullanarak başlıklar üretir.
    Hata durumunda veya API anahtarı yoksa boş bir liste döner.
    """
    if not api_key:
        print("Hata: OpenAI API anahtarı sağlanmadı.")
        return []

    prompt = f"""
    Topic: {topic}
    Category: {category}
    Tone: {tone}
    Language: {language}
    """

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,  # Use the selected model
        "messages": [{
            "role": "system",
            "content": TITLE_PROMPT
        }, {
            "role": "user",
            "content": prompt
        }],
        "temperature": 1
    }

    try:

        response = requests.post(OPENAI_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        data = response.json()
        titles = [choice['message']['content'] for choice in data.get('choices', [])]
        return titles
    except requests.exceptions.RequestException as e:
        print(f"API isteği sırasında hata: {e}")
        return []