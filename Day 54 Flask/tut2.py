from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def hello():
    return render_template('index1.html')

@app.route('/angela')
def resume():
    return render_template('angela_cv.html')

if __name__ == '__main__':
    app.run(debug=True)