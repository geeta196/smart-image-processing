import os
from flask import Flask
from config import Config
from models.image_model import db
from routes.image_routes import image_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(image_bp)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['PROCESSED_FOLDER'], exist_ok=True)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)