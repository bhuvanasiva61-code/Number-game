from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Generate a random number when the server starts
secret_number = random.randint(1, 100)

@app.route("/", methods=["GET", "POST"])
def home():
    global secret_number
    message = ""

    if request.method == "POST":
        try:
            user = int(request.form["guess"])

            if user == secret_number:
                message = "🎉 Correct! You guessed the number."
                secret_number = random.randint(1, 100)  # New game

            elif user > secret_number:
                message = "📈 Too Large"

            else:
                message = "📉 Too Small"

        except ValueError:
            message = "Please enter a valid number."

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)