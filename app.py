from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

LANGUAGES = {
    'Hindi': 'hi',
    'Bengali': 'bn',
    'Gujarati': 'gu',
    'Tamil': 'ta',
    'English': 'en',
    'French': 'fr',
    'Japanese': 'ja',
    'Russian': 'ru',
    'Korean': 'ko'
}

@app.route('/', methods=['GET', 'POST'])
def home():
    translation = ''
    if request.method == 'POST':
        text = request.form['text']
        target_lang = request.form['language']
        translation = GoogleTranslator(target=target_lang).translate(text)
    return render_template('index.html', languages=LANGUAGES, translation=translation)

if __name__ == '__main__':
    app.run(debug=True)
