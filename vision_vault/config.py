import os

class Config:
    UPLOAD_FOLDER = "static/uploads"
    PROCESSED_FOLDER = "static/processed"
    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:root@localhost/vision_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False