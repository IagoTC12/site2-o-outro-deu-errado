import random
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return '<a href="/profile">Profile</a>'

@app.route("/profile")
def profile():
    return '<h1>Olá, você está em outra página :D!</h1><a href="/caraoucoroa">cara ou coroa legau</a>'

@app.route("/caraoucoroa") 
def caraoucoroa():
     opções_list = ["cara", "coroa"]
     return f'<p>{random.choice(opções_list)}</p>'

app.run(debug=True)
