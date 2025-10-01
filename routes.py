
from flask import Blueprint, request, jsonify
from groq_service import generate_titles_with_groq

# Blueprint oluştur
main_routes = Blueprint('main_routes', __name__)

@main_routes.route('/generate-titles', methods=['POST'])
def handle_generate_titles():
    """
    Başlık üretme için API endpoint'i.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Geçersiz JSON verisi"}), 400

    topic = data.get('topic')
    category = data.get('category')
    tone = data.get('tone')
    language = data.get('language')

    if not all([topic, category, tone, language]):
        return jsonify({"error": "Eksik alanlar: topic, category, tone, language gerekli"}), 400

    titles = generate_titles_with_groq(topic, category, tone, language)

    if not titles:
        return jsonify({"error": "Başlık üretilemedi. Backend loglarını kontrol edin."}), 500

    return jsonify({"titles": titles})
