import os

from flask import Flask, render_template
from routes import register_blueprints

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-me")

# register all blueprints
register_blueprints(app)

@app.get("/")
def home():
    return render_template("landing.html")

if __name__ == "__main__":
    app.run(debug=True)
