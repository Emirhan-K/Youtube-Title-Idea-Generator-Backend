import requests
from config import API_URL, TITLE_PROMPT, GROQ_API_KEY, MODEL_NAME

def generate_titles_with_groq(topic, category, tone, language):
    """
    Groq API'sini kullanarak başlıklar üretir.
    Hata durumunda veya API anahtarı yoksa boş bir liste döner.
    """
    if not GROQ_API_KEY:
        print("Hata: GROQ_API_KEY ortam değişkeni bulunamadı.")
        return []

    prompt = f"""{TITLE_PROMPT}

    Topic: {topic}
    Category: {category}
    Tone: {tone}
    Language: {language}
    """

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [{
            "role": "user",
            "content": prompt
        }],
        
        "temperature": 1
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get("choices"):
            content = data["choices"][0]["message"]["content"]
            titles = [line.strip() for line in content.split('\n') if line.strip()]
            return titles
        else:
            print("API yanıtında beklenmedik format:", data)
            return []

    except requests.exceptions.RequestException as e:
        print(f"API isteği sırasında hata oluştu: {e}")
        return []
    except (KeyError, IndexError) as e:
        print(f"API yanıtı parse edilirken hata oluştu. Gelen veri: {data}, Hata: {e}")
        return []
