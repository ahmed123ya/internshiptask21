# 🤖 Context-Aware Chatbot with Persistent Memory (Task 21)

## 📌 Overview
This chatbot is built with **Flask** and a modern **HTML/CSS/JavaScript UI**.  
It remembers user information like **name, favorite color, favorite food, and location** across sessions using a persistent `memory.json` file.  

It also supports:
- **Voice input** (speak to the bot)
- **Voice output** (bot speaks replies)
- **Dark mode chat UI**
- **Typing indicator**
- **Reset/forget command** to clear memory

---

## 🛠 Features
1. **Persistent Memory**
   - Stores details in `memory.json`
   - Remembers information even after restart

2. **Voice Input & Output**
   - 🎤 Click the mic button to talk
   - 🔊 Bot speaks replies

3. **Modern Web UI**
   - Dark theme with chat bubbles
   - Smooth scrolling to latest messages
   - Typing indicator

4. **Commands**
   - `My name is <name>` → Saves name
   - `My favorite color is <color>` → Saves favorite color
   - `My favorite food is <food>` → Saves favorite food
   - `I live in <location>` → Saves location
   - `What is my name?` → Recalls saved name
   - `What is my favorite color?` → Recalls saved color
   - `Where do I live?` → Recalls saved location
   - `reset` / `forget` → Clears memory

---

## 📂 Project Structure
📁 internshiptask21
┣app.py # Flask backend
┣memory.json # Stores persistent memory
┣📁templates
┃┗ index.html # Chat UI
┣📁static
┃┗ style.css # UI styles
┣README.md # Documentation

## Install Dependencies
pip install flask

## Run the Chatbot
python app.py
Then open:

http://127.0.0.1:5000


##z Data Storage
All remembered facts are stored in memory.json like:

{
    "name": "Ahmed",
    "color": "blue",
    "food": "biryani",
    "location": "Karachi"
}