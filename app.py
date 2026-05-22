import os
import logging
from logging.handlers import RotatingFileHandler
from flask import Flask, jsonify
from flask_cors import CORS
from models import db
from routes import register_blueprints


def create_app() -> Flask:
    app = Flask(__name__, static_folder='static', template_folder='templates')
    app.config.from_object('config.Config')

    CORS(app, resources={r"/api/*": {"origins": "*"}})
    db.init_app(app)

    register_blueprints(app)
    setup_logging(app)
    register_error_handlers(app)

    return app


def setup_logging(app: Flask) -> None:
    log_dir = os.path.dirname(app.config.get('LOG_FILE'))
    os.makedirs(log_dir, exist_ok=True)

    formatter = logging.Formatter(
        '%(asctime)s %(levelname)s %(name)s %(message)s'
    )

    file_handler = RotatingFileHandler(
        app.config.get('LOG_FILE'), maxBytes=10_485_760, backupCount=5
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.INFO)

    app.logger.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(400)
    def bad_request(error):
        app.logger.warning('Bad request: %s', error)
        return jsonify({'error': 'Bad request', 'message': str(error)}), 400

    @app.errorhandler(401)
    def unauthorized(error):
        app.logger.warning('Unauthorized access: %s', error)
        return jsonify({'error': 'Unauthorized', 'message': str(error)}), 401

    @app.errorhandler(404)
    def not_found(error):
        app.logger.warning('Not found: %s', error)
        return jsonify({'error': 'Not found', 'message': 'The requested endpoint does not exist.'}), 404

    @app.errorhandler(500)
    def server_error(error):
        app.logger.error('Server error: %s', error)
        return jsonify({'error': 'Server error', 'message': 'An unexpected error occurred.'}), 500


app = create_app()

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'false').lower() in ('1', 'true', 'yes')
    app.run(host='0.0.0.0', port=port, debug=debug)
