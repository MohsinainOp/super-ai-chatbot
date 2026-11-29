# 🤖 Super AI — Customizable Business Chatbot Template

A lightweight, beginner-friendly, and easily customizable Python chatbot template designed for businesses. Any brand or company can quickly edit the response dictionary to build a personalized virtual assistant for customer FAQs, business introductions, and basic support—with zero external libraries required.

---

## ✨ Key Features
* 100% Pure Python: Runs using built-in Python features—no `pip install` or API keys needed.
* Plug-and-Play Customization: Change the bot's name, business info, and Q&A pairs in seconds.
* Case-Insensitive Matching: Automatically handles uppercase, lowercase, and accidental extra spaces in user messages.
* Fast & Lightweight: Instant terminal-based responses with minimal setup.

---

## 🚀 Getting Started

### Prerequisites
Make sure you have Python 3.x installed on your system. You can download it from [python.org](https://python.org).

### Installation & Running
1. Clone the repository:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project folder:
   ```bash
   cd super-ai-chatbot
   ```
3. Run the chatbot:
   ```bash
   python main.py
   ```

---

## 🛠️ How to Customize for Your Business

You don't need advanced coding skills to adapt this chatbot for your own brand. Open `main.py` and follow these two simple steps:

### 1. Update Your Business Details & Q&A
Locate the `responses` dictionary inside `main.py` and replace the sample text with your own business FAQs:

```python
responses = {
    "hye": "Hello! Welcome to [Your Business Name]. How can I help you today?",
    "what is your business name?": "We are [Your Business Name], helping clients achieve [Your Goal].",
    "what services do you offer?": "We provide [Service 1], [Service 2], and [Service 3].",
    "what are your working hours?": "We are open Monday to Saturday, 9:00 AM to 6:00 PM.",
    "how can i contact you?": "You can reach us at support@yourbusiness.com or call +92-300-0000000."
}
```
> 💡 Tip: Always write the questions (keys) on the left side in all lowercase so the chatbot matches user inputs accurately!

### 2. Change the Chatbot's Name
Search for `"Super Ai"` in `main.py` and replace it with your own assistant's name (e.g., `"Wafa Assistant"` or `"Support Bot"`).

---

## 💻 Example Usage

```text
Welcome to your Super Ai
You can ask me anything and I will try to help you. 
Type 'bye' to exit from the chatbot.

You: hye
Super Ai: Hello! How can I assist you today?
You: What is your business name?
Super Ai: Our business name is Wafa & CO. We help businesses to grow and reach their goals. We provide a wide range of services to help you succeed in your business endeavors.
You: bye
Super Ai: Goodbye! Have a great day!
```

---

## 🗺️ Future Roadmap
* [ ] Add keyword-based smart matching (so exact sentences aren't required)
* [ ] Load business FAQs from an external JSON or CSV file
* [ ] Add a clean web/GUI interface

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to fork this repository and submit a pull request.

## 📄 License
This project is licensed under the MIT License — free to use and modify for personal or commercial projects.
