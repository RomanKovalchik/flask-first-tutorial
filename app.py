from flask import Flask, request
from flask import render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def submit():
    name=""
    email=""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

    return render_template('index.html', name=name, email=email)
