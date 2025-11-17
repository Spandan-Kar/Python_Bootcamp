from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return '<h1 style="text-align:center">Good evening, Mr Kar</h1>'\
            '<p>This is my paragraph </p>'\
            '<img src=https://media1.tenor.com/m/tONDhozt8XgAAAAC/himejima-gyomei.gif>'

@app.route("/bye")
def bye():
    return 'Bye! Sir'

@app.route('/username/<name>/<int:number>')
def user(name, number):
    return f"Hello {name}, you are {number} years old!"

if __name__ == '__main__':
    app.run(debug=True)