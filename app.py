from flask import Flask, render_template

app = Flask(__name__)

messages = ["Hello", "DevOps Project","Chat app"]

@app.route('/')
def index():
    return render_template('index.html', messages=messages)

app.run(host='0.0.0.0', port=5001)