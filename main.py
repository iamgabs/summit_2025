from flask import Flask
from app.api.v1.routes import blueprint as api_v1_blueprint

app = Flask(__name__)
app.register_blueprint(api_v1_blueprint)

if __name__ == '__main__':
    app.run(debug=True)
