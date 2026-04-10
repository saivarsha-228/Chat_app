from flask import Flask, render_template, redirect

app = Flask(__name__)

messages = ["A - 'Hello' ", "B - 'DevOps Project'", "C -'Chat app'"]

@app.route('/')
def index():
    return render_template('index.html', messages=messages)

@app.route('/delete/<int:i>')
def delete(i):
    if i < len(messages):
        messages.pop(i)
    return redirect('/')

app.run(host='0.0.0.0', port=5002)