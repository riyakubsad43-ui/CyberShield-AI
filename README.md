# Cyber Shield – Cyber Safety Chatbot

A simple, responsive, rule-based cyber safety chatbot built with **Python**, **Flask**, **HTML**, **CSS**, and **JavaScript**. It works completely offline without any paid APIs or API keys.

## Features

- Clean, modern **Cyber Shield** theme (blue, white, and dark navy)
- Responsive layout for both desktop and mobile screens
- Covers 8 key cyber safety topics:
  - Cybercrime & reporting
  - Online scams
  - Phishing attacks
  - Password safety
  - UPI and payment fraud
  - Social media security
  - Hacking awareness
  - Online privacy
- Quick-topic suggested question buttons
- Clear Chat button to reset the conversation
- Input validation and JSON error handling

## Project Structure

```text
Cyber chatbot/
├── app.py
├── chatbot.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## How to Run in VS Code

1. **Open the project folder** in VS Code (`File` -> `Open Folder...` -> select `Cyber chatbot`).
2. **Open the integrated terminal** (`Ctrl + ~` or `Terminal` -> `New Terminal`).
3. **Create a virtual environment** (recommended):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   *(If you use Anaconda, you can use your Anaconda Python interpreter directly.)*
4. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
5. **Run the Flask application**:
   ```powershell
   python app.py
   ```
6. **Open in browser**: Go to `http://127.0.0.1:5000` in your web browser.
