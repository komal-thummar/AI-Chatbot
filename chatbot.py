
import random
import re
from datetime import datetime

try:
    from nltk.tokenize import wordpunct_tokenize
except ImportError:
    wordpunct_tokenize = None


class AIChatbot:
    """A simple rule-based chatbot using basic NLP."""

    STOP_WORDS = {
        "a", "an", "the", "is", "are", "am", "i", "you", "me", "my",
        "your", "to", "of", "in", "on", "for", "please", "can", "could",
        "would", "what", "how", "do", "does", "it", "this", "that"
    }

    def __init__(self, name="Nova"):
        self.name = name
        self.user_name = None
        self.history_file = "chat_history.txt"

        self.intents = {
            "greeting": {
                "keywords": {"hello", "hi", "hey", "goodmorning", "goodafternoon"},
                "responses": [
                    "Hello! How can I help you?",
                    "Hi there! What would you like to talk about?",
                    "Hey! Nice to chat with you."
                ]
            },
            "goodbye": {
                "keywords": {"bye", "goodbye", "exit", "quit", "see"},
                "responses": ["Goodbye! Have a great day.", "See you soon!"]
            },
            "thanks": {
                "keywords": {"thanks", "thank", "thx", "appreciate"},
                "responses": ["You're welcome!", "Happy to help!", "Anytime!"]
            },
            "name": {
                "keywords": {"name", "called"},
                "responses": ["I'm Nova, your simple AI chatbot."]
            },
            "help": {
                "keywords": {"help", "support", "options"},
                "responses": [
                    "You can greet me, ask my name, ask for the time, "
                    "tell me your name, or ask a simple question."
                ]
            },
            "time": {
                "keywords": {"time", "clock"},
                "responses": []
            },
            "date": {
                "keywords": {"date", "today", "day"},
                "responses": []
            },
            "feeling": {
                "keywords": {"how", "feeling", "doing", "well"},
                "responses": ["I'm doing well, thanks for asking! How are you?"]
            },
            "creator": {
                "keywords": {"creator", "created", "made", "developer"},
                "responses": ["I was created as a beginner Python NLP project."]
            }
        }

    def preprocess(self, message):
        """Tokenize, lowercase and remove common stop words."""
        if not isinstance(message, str):
            raise TypeError("Message must be a string.")

        if wordpunct_tokenize:
            tokens = wordpunct_tokenize(message.lower())
        else:
            tokens = re.findall(r"[a-zA-Z']+", message.lower())

        return [
            token for token in tokens
            if token.isalpha() and token not in self.STOP_WORDS
        ]

    def detect_intent(self, message):
        """Find the intent with the highest keyword overlap."""
        tokens = set(self.preprocess(message))

        if not tokens:
            return "unknown"

        best_intent = "unknown"
        best_score = 0

        for intent, details in self.intents.items():
            score = len(tokens.intersection(details["keywords"]))

            if score > best_score:
                best_intent = intent
                best_score = score

        return best_intent

    # FILE HANDLING
    def save_message(self, speaker, message):
        """Save chat messages to a text file."""
        try:
            with open(self.history_file, "a", encoding="utf-8") as file:
                file.write(f"{speaker}: {message}\n")

        except OSError as error:
            print("Error saving chat history:", error)

    # CHATBOT RESPONSE
    def respond(self, message):
        """Return a response for the user's message."""

        if not isinstance(message, str):
            return "Please enter a text message."

        message = message.strip()

        if not message:
            return "Please type something so I can respond."

        name_match = re.search(
            r"\b(?:my name is|i am|i'm|call me)\s+([A-Za-z]+)",
            message,
            flags=re.IGNORECASE
        )

        if name_match:
            self.user_name = name_match.group(1).capitalize()
            return f"Nice to meet you, {self.user_name}!"

        intent = self.detect_intent(message)

        if intent == "time":
            return f"The current time is {datetime.now().strftime('%I:%M %p')}."

        if intent == "date":
            return f"Today's date is {datetime.now().strftime('%d %B %Y')}."

        if intent == "greeting":
            greeting = random.choice(self.intents[intent]["responses"])

            if self.user_name:
                return f"{greeting} {self.user_name}!"

            return greeting

        if intent in self.intents:
            return random.choice(self.intents[intent]["responses"])

        return (
            "I'm still learning. I can respond to greetings, thanks, "
            "your name, time, date, and help requests."
        )

    # CHAT FUNCTION
    def chat(self):
        """Start the interactive chat session."""

        print("=" * 50)
        print(f"                 {self.name} CHATBOT")
        print("=" * 50)
        print("Type 'help' to see what I can do.")
        print("Type 'bye' to end the conversation.\n")

        while True:
            try:
                message = input("You: ").strip()

            except (EOFError, KeyboardInterrupt):
                print(f"\n{self.name}: Goodbye!")
                break

            self.save_message("You", message)

            response = self.respond(message)

            print(f"{self.name}: {response}")

            self.save_message(self.name, response)

            if self.detect_intent(message) == "goodbye":
                break


if __name__ == "__main__":
    AIChatbot().chat()
