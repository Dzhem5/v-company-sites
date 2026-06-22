from flask import Flask, render_template_string, request, session
import random
import pyjokes
from translate import Translator

app = Flask(__name__)
app.secret_secret_key = 'krumovgrad2026'

HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🎲 Number Guessing Game</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  color: #fff;
}
.container {
  background: rgba(255,255,255,0.08);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.15);
  border-radius: 20px;
  padding: 40px;
  max-width: 480px;
  width: 90%;
  text-align: center;
}
h1 { font-size: 1.8em; margin-bottom: 8px; }
.subtitle { color: #aaa; margin-bottom: 30px; font-size: 0.95em; }
input[type=number] {
  width: 120px;
  padding: 12px;
  font-size: 1.4em;
  border-radius: 10px;
  border: 2px solid #6c63ff;
  background: rgba(255,255,255,0.1);
  color: #fff;
  text-align: center;
  outline: none;
}
input[type=number]:focus { border-color: #ff6584; }
.btn {
  margin-top: 18px;
  padding: 12px 36px;
  font-size: 1.1em;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  background: linear-gradient(135deg, #6c63ff, #ff6584);
  color: #fff;
  font-weight: bold;
  transition: transform 0.2s, box-shadow 0.2s;
}
.btn:hover { transform: scale(1.05); box-shadow: 0 4px 20px rgba(108,99,255,0.4); }
.result { margin-top: 24px; padding: 18px; border-radius: 12px; font-size: 1.05em; line-height: 1.6; }
.success { background: rgba(0,200,100,0.15); border: 1px solid rgba(0,200,100,0.3); }
.fail { background: rgba(255,80,80,0.12); border: 1px solid rgba(255,80,80,0.3); }
.joke-box {
  margin-top: 14px;
  padding: 14px;
  background: rgba(255,255,255,0.06);
  border-radius: 10px;
  font-style: italic;
  font-size: 0.92em;
  color: #ccc;
}
.joke-label { color: #ff6584; font-weight: bold; font-style: normal; }
.attempts { color: #888; margin-top: 10px; font-size: 0.85em; }
.new-game { margin-top: 16px; display: inline-block; color: #6c63ff; text-decoration: underline; cursor: pointer; }
</style>
</head>
<body>
<div class="container">
  <h1>🎲 Number Guessing Game</h1>
  <p class="subtitle">I'm thinking of a number from 1 to 10. Can you guess it?</p>

  {% if not result %}
  <form method="POST">
    <input type="number" name="guess" min="1" max="10" required placeholder="?"><br>
    <button class="btn" type="submit">Guess!</button>
  </form>
  <p class="attempts">Attempts: {{ attempts }}</p>
  {% endif %}

  {% if result %}
    {% if result == 'win' %}
    <div class="result success">
      🎉 <strong>Correct!</strong> The number was <strong>{{ number }}</strong>.<br>
      You got it in {{ attempts }} attempt{{ 's' if attempts > 1 else '' }}!
    </div>
    {% else %}
    <div class="result fail">
      ❌ <strong>Wrong!</strong> The number was <strong>{{ number }}</strong>.<br>
      Here's a joke to make you feel better:
      <div class="joke-box">
        <span class="joke-label">🇬🇧 English:</span><br>{{ joke_en }}<br><br>
        <span class="joke-label">🇧🇬 Bulgarian:</span><br>{{ joke_bg }}
      </div>
    </div>
    {% endif %}
    <a class="new-game" href="/">🔄 Play Again</a>
  {% endif %}
</div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def game():
    result = None
    number = None
    joke_en = ''
    joke_bg = ''
    attempts = session.get('attempts', 0)

    if 'number' not in session:
        session['number'] = random.randint(1, 10)

    if request.method == 'POST':
        guess = int(request.form['guess'])
        number = session['number']
        attempts += 1
        session['attempts'] = attempts

        if guess == number:
            result = 'win'
            session.pop('number', None)
            session.pop('attempts', None)
        else:
            result = 'fail'
            joke_en = pyjokes.get_joke(language='en', category='all')
            try:
                translator = Translator(to_lang="bg")
                joke_bg = translator.translate(joke_en)
            except:
                joke_bg = "(Translation failed — but the English joke is still funny!)"

    return render_template_string(HTML,
        result=result,
        number=number,
        joke_en=joke_en,
        joke_bg=joke_bg,
        attempts=attempts)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
