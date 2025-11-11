from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Bem-vindo à API da Biblioteca!"

if __name__ == "__main__":
    app.run(debug=True)
