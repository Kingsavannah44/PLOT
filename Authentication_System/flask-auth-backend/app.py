from flask import Flask
from config import Config
from models import db, bcrypt
from routes import auth
from flask_jwt_extended import JWTManager

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
JWTManager(app)

app.register_blueprint(auth, url_prefix='/auth')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)