import os
from flask import Flask
from routes.user_routes import user_bp
from routes.admin_routes import admin_bp
from database.db import init_db

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY", "phishdetect-dev-secret-2025")

app.register_blueprint(user_bp)
app.register_blueprint(admin_bp)

with app.app_context():
    init_db()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
