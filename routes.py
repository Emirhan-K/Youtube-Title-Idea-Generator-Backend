from flask import Blueprint, request, jsonify
from openai_service import generate_titles_with_openai

# Blueprint oluştur
main_routes = Blueprint('main_routes', __name__)

@main_routes.route('/generate-titles', methods=['POST'])
def handle_generate_titles():
    """
    Başlık üretme için API endpoint'i.
    """
    data = request.get_json()
    api_key = data.get('api_key')
    topic = data.get('topic')
    category = data.get('category')
    tone = data.get('tone')
    language = data.get('language')
    model = data.get('model', 'gpt-3.5-turbo')  # Default to 'gpt-4' if no model is provided

    if not all([api_key, topic, category, tone, language]):
        return jsonify({"error": "Eksik alanlar: api_key, topic, category, tone, language gerekli"}), 400

    try:
        titles = generate_titles_with_openai(api_key, topic, category, tone, language, model)
        return jsonify({"titles": titles})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
