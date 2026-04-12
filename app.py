from flask import Flask, request, render_template

app = Flask(__name__)
messages = []

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        msg = request.form.get('message')
        if msg:
            messages.append(msg)
    return render_template('index.html', messages=messages)

app.run(host='0.0.0.0', port=5000)

