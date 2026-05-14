from flask import Flask, render_template
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'

@app.route('/')
def home():

    images = os.listdir(UPLOAD_FOLDER)

    images.sort(reverse=True)

    return render_template('index.html', images=images)

if __name__ == '__main__':
    app.run(debug=True)