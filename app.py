
from flask import Flask
from flask_cors import CORS
from routes import main_routes

def create_app():
    """Flask uygulama fabrikası"""
    app = Flask(__name__)
    
    # Geliştirme için tüm kaynaklardan gelen isteklere izin ver
    CORS(app)
    
    # Blueprint'i kaydet
    app.register_blueprint(main_routes)
    
    return app

app = create_app()

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=False)
