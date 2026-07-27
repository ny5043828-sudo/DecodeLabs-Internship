# DecodeLabs-Internship
# Project 1: Rule-Based AI Chatbot 🤖

## Overview
This project is the foundation phase of the DecodeLabs Industrial Training Kit (Batch 2026). It is a Python-based chatbot that relies entirely on strict Control Flow and `if-else` logic to simulate human interaction. 

Instead of utilizing deep learning or natural language processing, this system demonstrates the foundational **Input-Process-Output (IPO) model**. It uses discrete mapping (exact match lookups) to link specific input keys to hardcoded values, proving that a continuous digital loop can be controlled through pure programmatic decision-making.

## Features
* **Continuous Digital Loop:** The program runs in a continuous feedback loop until a specific exit command is triggered.
* **Exact Match Intent Recognition:** Uses discrete `if-else` decision trees to process exact user inputs.
* **Core Commands:** Handles basic greetings, system queries, and multiple variations of exit commands.
* **Nested Logic:** Includes multi-step conditions (e.g., querying about specific project phases) to demonstrate deeper control flow.
* **Input Sanitization:** Normalizes raw data by stripping whitespace and converting text to lowercase before processing the logic skeleton.

## Prerequisites
* Python 3.x installed on your machine.
* A code editor (VS Code is highly recommended for managing and running this workspace).

## How to Run
1. Create a new directory for your AI training projects.
2. Open the project folder in VS Code.
3. Create a new file named `chatbot.py` and paste the project code into it.
4. Open your integrated terminal and execute the script:
   ```bash
   python chatbot.py
