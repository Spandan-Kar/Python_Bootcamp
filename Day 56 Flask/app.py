from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/products')
def show_products():
    return ' Macbook Pro M4\n Samsung Galaxy S24 Ultra\n Acer Predator 16\n Logitech Keyboard & Mouse\n Sony 10W Speakers\n Samsung 24" UHD Monitor'

if __name__ == '__main__':
    app.run(debug=True)