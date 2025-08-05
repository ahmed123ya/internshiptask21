from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

MEMORY_FILE = "memory.json"

# Load memory if exists
if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as f:
        memory = json.load(f)
else:
    memory = {}

def save_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f)

def process_message(user_input):
    global memory
    user_input_lower = user_input.lower()

    # Reset memory
    if any(word in user_input_lower for word in ["reset", "forget", "clear memory"]):
        memory.clear()
        save_memory()
        return "I’ve cleared all the information I remembered about you."

    # Learn Name
    if "my name is" in user_input_lower:
        name = user_input.split("is")[-1].strip().capitalize()
        memory["name"] = name
        save_memory()
        return f"Nice to meet you, {name}!"

    # Learn Favorite Color
    if "my favorite color is" in user_input_lower:
        color = user_input.split("is")[-1].strip()
        memory["color"] = color
        save_memory()
        return f"Got it! I’ll remember that your favorite color is {color}."

    # Learn Favorite Food
    if "my favorite food is" in user_input_lower:
        food = user_input.split("is")[-1].strip()
        memory["food"] = food
        save_memory()
        return f"Yum! I’ll remember that your favorite food is {food}."

    # Learn Location
    if "i live in" in user_input_lower:
        location = user_input.split("in")[-1].strip()
        memory["location"] = location
        save_memory()
        return f"Thanks! I’ll remember that you live in {location}."

    # Recall information
    if "what is my name" in user_input_lower and "name" in memory:
        return f"You told me earlier that your name is {memory['name']}."
    if "what is my favorite color" in user_input_lower and "color" in memory:
        return f"You told me earlier that your favorite color is {memory['color']}."
    if "what is my favorite food" in user_input_lower and "food" in memory:
        return f"You told me earlier that your favorite food is {memory['food']}."
    if "where do i live" in user_input_lower and "location" in memory:
        return f"You told me earlier that you live in {memory['location']}."

    # Generic responses
    if "hello" in user_input_lower or "hi" in user_input_lower:
        if "name" in memory:
            return f"Hello again, {memory['name']}! How can I help you today?"
        else:
            return "Hello! What’s your name?"

    return "I’m not sure about that, but I’m learning more every time we talk!"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_input = request.form["msg"]
    bot_reply = process_message(user_input)
    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
