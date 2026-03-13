from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")

def mainRoute():
    return "<center>Hola</center>";

@app.route("/saludo")
def saludo():
    return "<center>Esto es un saludo</center>";

@app.route('/hello/')
@app.route('/hello/<name>')
def hello(name=None):
    return render_template('hello.html', person=name)
