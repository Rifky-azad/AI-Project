from flask import Flask, render_template, request
from chat import get_response, bot_name

# Initialize the Flask application
app = Flask(__name__)

@app.route("/")
def home():
    """
    Render the home page of the chatbot interface.
    """
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    """
    Get the response from the chatbot for the user's input message.
    
    Returns:
    str: The chatbot's response.
    """
    # Get the message from the user input form
    msg = request.form["msg"]
    # Get the chatbot response for the input message
    response = get_response(msg)
    return response

if __name__ == "__main__":
    # Run the Flask application
    app.run(debug=True)