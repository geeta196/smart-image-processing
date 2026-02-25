from flask import request
from utils.logger import logger

def register_middleware(app):

    @app.before_request
    def log_request():
        logger.info(f"{request.method} {request.path}")