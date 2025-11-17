# HTTP : Hyper Text Transfer Protocol
# HTTP request methods : GET and POST
# Works as request and response between a client and server
# GET : it gets displayed on the url
# POST : does not get displayed

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/form/login', methods=['post'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username == 'Spandan' and password == 'anika555':
        return 'Welcome %s'%username
    else:
        return 'Invalid password'




if __name__ == '__main__':
    app.run(debug=True)