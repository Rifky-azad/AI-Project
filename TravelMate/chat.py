import random
import json
import torch
from model import NeuralNet
from nltk_utils import bag_of_words, tokenize
from database import (
    create_connection
)
import string

def sanitize_input(input_text):
    """
    Sanitize user input by removing trailing punctuation and extra spaces.
    Args:
        input_text (str): The input text to sanitize.
    Returns:
        str: Sanitized input text.
    """
    return input_text.strip().strip(string.punctuation)

# Set the device to CUDA if available, otherwise use CPU
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# Load intents from the intents.json file
with open('intents.json', 'r') as json_data:
    intents = json.load(json_data)

# Load the trained model data
FILE = "data.pth"
data = torch.load(FILE)

input_size = data["input_size"]
hidden_size = data["hidden_size"]
output_size = data["output_size"]
all_words = data['all_words']
tags = data['tags']
model_state = data["model_state"]

# Initialize and load the trained model
model = NeuralNet(input_size, hidden_size, output_size).to(device)
model.load_state_dict(model_state)
model.eval()

bot_name = "TravelMate"

def fetch_from_database(query, params=()):
    """
    Fetch data from the database.
    """
    try:
        connection = create_connection()
        cursor = connection.cursor()
        print(f"Executing query: {query} with params: {params}")  # Debugging
        cursor.execute(query, params)
        result = cursor.fetchall()
        connection.close()
        print(f"Query result: {result}")  # Debugging
        return result
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return []

def get_response(msg):
    """
    Get the response from the chatbot based on the input message.
    Parameters:
        msg (str): The input message from the user.
    Returns:
        str: The chatbot's response.
    """
    # Tokenize and preprocess the user message
    sentence = tokenize(msg)
    X = bag_of_words(sentence, all_words)
    X = X.reshape(1, X.shape[0])
    X = torch.from_numpy(X).to(device)

    # Predict the tag for the input message
    output = model(X)
    _, predicted = torch.max(output, dim=1)
    tag = tags[predicted.item()]
    print(f"Predicted tag: {tag}")

    # Calculate the probability of the prediction
    probs = torch.softmax(output, dim=1)
    prob = probs[0][predicted.item()]
    print(f"Probability: {prob.item()}")

    if prob.item() > 0.90:
        # Dynamic responses for specific tags
        if tag == "find_flights":
            if "from" in msg and "to" in msg:
                try:
                    origin = msg.split("from")[1].split("to")[0].strip()
                    destination = msg.split("to")[1].strip()
                    origin = sanitize_input(origin)
                    destination = sanitize_input(destination)
                    if origin and destination:
                        query = "SELECT DISTINCT origin, destination, date, price, airline, status FROM flights WHERE origin = ? AND destination = ?"
                        result = fetch_from_database(query, (origin, destination))
                        if result:
                            response = "Here are the flight details:\n"
                            for flight in result:
                                response += f"From {flight[0]} to {flight[1]} on {flight[2]}, Price: {flight[3]}, Airline: {flight[4]}, Status: {flight[5]}\n"
                            return response
                        return f"Sorry, no flights found from {origin} to {destination}."
                    else:
                        return "Invalid input. Please specify both origin and destination."
                except Exception as e:
                    return f"Error processing your request: {str(e)}"

        elif tag == "find_hotels":
            try:
                # Use regular expressions for flexible city extraction
                import re
                match = re.search(r"in\s+(.*)", msg, re.IGNORECASE)
                if match:
                    city = match.group(1).strip()
                    city = sanitize_input(city)  # Sanitize the city name
                    if city:
                        query = "SELECT DISTINCT hotel_name, rating, price_per_night, amenities FROM hotels WHERE LOWER(city) = ?"
                        result = fetch_from_database(query, (city.lower(),))  # Use lowercase for case-insensitive matching
                        if result:
                            response = f"Here are the hotel options in {city.capitalize()}:\n"
                            for hotel in result:
                                response += f"{hotel[0]} ({hotel[1]}), Price: {hotel[2]}, Amenities: {hotel[3]}\n"
                            return response
                        else:
                            return f"Sorry, no hotels found in {city.capitalize()}."
                    else:
                        return "Please specify a valid city to find hotels."
                else:
                    return "I couldn't find a city in your request. Could you rephrase?"
            except Exception as e:
                return f"Error processing your request: {str(e)}"
            
        elif tag == "weather_details":
            import re
            # Extract city from user message
            match = re.search(r"in\s+(.*)", msg, re.IGNORECASE)
            if match:
                city = match.group(1).strip()
                city = sanitize_input(city)
                if city:
                    query = """
                    SELECT DISTINCT city, date, temperature, condition, wind_speed, humidity
                    FROM weather WHERE LOWER(city) = ?
                    """
                    result = fetch_from_database(query, (city.lower(),))
                    if result:
                        response = f"Here's the weather in {city.capitalize()}:\n"
                        for weather in result:
                            response += (
                                f"Date: {weather[1]}, Temperature: {weather[2]}, "
                                f"Condition: {weather[3]}, Wind Speed: {weather[4]}, Humidity: {weather[5]}\n"
                            )
                        return response
                    return f"Sorry, no weather data found for {city.capitalize()}."
                return "Please specify a valid city for weather details."
            return "I couldn't find a city in your request. Could you rephrase?"

        else:
            # Static responses from the intents file
            for intent in intents["intents"]:
                if tag == intent["tag"]:
                    return random.choice(intent["responses"])

    return "I do not understand your request. Could you rephrase?"

# Main loop for testing
if __name__ == "__main__":
    print(f"{bot_name}: Let's chat! (type 'quit' to exit)")
    while True:
        sentence = input("You: ")
        if sentence.lower() == "quit":
            break
        response = get_response(sentence)
        print(f"{bot_name}: {response}")