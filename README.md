# Python AI Tutor

## About the Project

I created this project to help students who are new to
Python programming. The tutor can answer questions,
explain concepts, help fix code, and give students
practice problems. I used Llama 3.2 through Ollama
and Streamlit to create the web interface.

## Features

- Explains Python concepts
- Provides code examples
- Helps students fix errors
- Creates practice problems
- Gives feedback on answers
- Detects what the student is asking
- Displays previous messages
- Tracks token usage and response time

## Tools Used

- Python
- Llama 3.2 (3B)
- Ollama
- Streamlit
- VS Code

## Setup

1. Install Python and Ollama.

2. Download the model:

   ollama pull llama3.2:3b

3. Create a virtual environment:

   python3 -m venv venv

4. Activate the virtual environment:

   source venv/bin/activate

5. Install the required packages:

   pip install -r requirements.txt

## How to Run

Make sure Ollama is running before starting the program.

To run the website:

    python3 -m streamlit run app.py

To run the tutor in the terminal:

    python3 main.py

## Files

- main.py - Contains the AI logic and tutoring functions.
- app.py - Contains the web interface.
- requirements.txt - Lists the packages needed.
- README.md - Explains the project and how to run it.

## Cost

I decided to run Llama 3.2 locally through Ollama
because it does not require a paid API.