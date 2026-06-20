from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""

    if request.method == 'POST':
        user_text = request.form.get('text')
        source_lang = request.form.get('source')
        target_lang = request.form.get('target')

        try:
            result = GoogleTranslator(
                source=source_lang,
                target=target_lang
            ).translate(user_text)
        except Exception:
            result = "Translation Error"

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)