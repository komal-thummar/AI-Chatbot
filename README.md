# AI Chatbot (Basic NLP)

A beginner-friendly command-line chatbot built with Python. It uses NLTK tokenization and simple keyword-based intent detection to understand and respond to common messages.

## Features

- Greeting, goodbye and thank-you responses
- Simple intent detection using keyword matching
- NLP preprocessing: lowercase text, tokenize words and remove common stop words
- Remembers the user's name during the chat
- Responds with current time and date
- Helpful fallback for messages it does not understand
- Handles empty input and keyboard interruption
- Unit tests using Python's `unittest`

## Requirements

- Python 3.11 or newer
- NLTK

## Installation

Open a terminal in this project folder and run:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the chatbot

```bash
python chatbot.py
```

No NLTK data download is needed because this project uses NLTK's `wordpunct_tokenize`, which works without downloading extra corpora.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Example conversation

```text
==================================================
                 Nova CHATBOT
==================================================
Type 'help' to see what I can do.
Type 'bye' to end the conversation.

You: hello
Nova: Hi there! What would you like to talk about?

You: my name is Komal
Nova: Nice to meet you, Komal!

You: what is your name
Nova: I'm Nova, your simple AI chatbot.

You: thanks
Nova: You're welcome!

You: bye
Nova: Goodbye! Have a great day.
```

Responses can vary because some are selected randomly.

## Project structure

```text
AI_Chatbot/
├── chatbot.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_chatbot.py
```

## How basic NLP is used

1. **Tokenization:** NLTK splits the message into word and punctuation tokens.
2. **Normalization:** Tokens are converted to lowercase.
3. **Stop-word removal:** Common words such as "the", "is" and "you" are removed.
4. **Intent detection:** Remaining words are compared with keyword groups.
5. **Response generation:** The chatbot selects a response for the detected intent.

This is an educational, rule-based chatbot, not a large language model. It does not learn from conversations or understand every sentence.

## Submission checklist

- [ ] Install the requirement.
- [ ] Run the chatbot and try different messages.
- [ ] Run the unit tests.
- [ ] Take screenshots of the terminal conversation.
- [ ] Push the complete project to a public GitHub repository.
- [ ] Submit the repository link and screenshots/demo as required.
