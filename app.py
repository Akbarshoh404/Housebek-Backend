from flask import Flask
from config import Config
import logging
from extensions import mongo, bcrypt

logging.basicConfig(level=logging.INFO)

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize Mongo & Bcrypt
    mongo.init_app(app)
    bcrypt.init_app(app)

    # Test connection
    with app.app_context():
        try:
            mongo.db.command('ping')
            app.logger.info("MongoDB connected to: %s", mongo.db.name)

            client = mongo.cx
            db_name = mongo.db.name
            if db_name not in client.list_database_names():
                app.logger.info(f"Database {db_name} does not exist. It will be created on first write.")

            if 'users' not in mongo.db.list_collection_names():
                mongo.db.create_collection('users')
                app.logger.info("Created 'users' collection in %s", db_name)

        except Exception as e:
            app.logger.error(f"MongoDB connection failed: {str(e)}")
            raise

    # ✅ Import blueprints AFTER mongo is initialized
    from routes.users import users_bp
    from routes.properties import properties_bp
    from routes.messages import messages_bp
    from routes.chats import chats_bp

    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(properties_bp, url_prefix='/api/properties')
    app.register_blueprint(messages_bp, url_prefix='/api/messages')
    app.register_blueprint(chats_bp, url_prefix='/api/chats')

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
