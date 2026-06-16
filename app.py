from flask import Flask
from config import SECRET_KEY

from routes.auth import auth_bp
from routes.movies import movies_bp
from routes.ratings import ratings_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY

app.register_blueprint(auth_bp)
app.register_blueprint(movies_bp)
app.register_blueprint(ratings_bp)

if __name__ == "__main__":
    app.run(debug=True)