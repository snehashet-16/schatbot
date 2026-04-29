from flask import Flask, request

app = Flask(__name__)

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hi" in user_input or "hello" in user_input:
        return "Hello! How can I help you?"

    elif "name" in user_input:
        return "I am a simple chatbot."

    elif "time" in user_input:
        from datetime import datetime
        return "Time: " + datetime.now().strftime("%H:%M:%S")

    elif "bye" in user_input:
        return "Goodbye!"

    else:
        return "I didn't understand."

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        user_input = request.form.get("user_input")
        response = chatbot_response(user_input)

    return f"""
    <html>
    <head>
        <title>Chatbot</title>

        <script>
            function changeColor() {{
                let colors = ["#ffcccc", "#ccffcc", "#ccccff", "#ffffcc", "#ffd9b3"];
                let randomColor = colors[Math.floor(Math.random() * colors.length)];
                document.body.style.backgroundColor = randomColor;
            }}
        </script>

    </head>

    <body style="text-align:center; font-family:Arial;">
        <h2>🤖 Simple Chatbot</h2>

        <button onclick="changeColor()">🎨 Change Background</button>

        <br><br>

        <form method="POST">
            <input type="text" name="user_input" placeholder="Type here..." required>
            <button type="submit">Send</button>
        </form>

        <h3>{response}</h3>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)