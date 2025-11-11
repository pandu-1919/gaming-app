from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', message="Guess a number between 1 and 10!")

@app.route('/guess', methods=['POST'])
def guess():
    number = random.randint(1, 10)
    user_guess = int(request.form.get('guess'))
    if user_guess == number:
        result = f"🎉 You guessed it! The number was {number}."
    else:
        result = f"❌ Wrong guess! The number was {number}."
    return render_template('index.html', message=result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
