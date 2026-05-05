import random
from difflib import get_close_matches

# ---------------- ORDER DATABASE ----------------
orders = {}

statuses = [
    "📦 Your order has been shipped.",
    "🚚 Your order is out for delivery.",
    "✅ Your order has been delivered.",
    "⏳ Your order is being processed.",
    "❌ Your order has been cancelled."
]

# Generate order IDs from 101 to 150
for i in range(101, 151):
    orders[str(i)] = statuses[i % len(statuses)]

# ---------------- SMART INTENT DETECTION ----------------
def detect_intent(user_input):
    user_input = user_input.lower()

    # Sentiment detection
    negative_words = ["angry", "frustrated", "terrible", "useless", "worst", "horrible", "annoyed", "disappointed"]
    if any(word in user_input for word in negative_words):
        return "😔 I'm sorry you're feeling this way! I want to help. Could you describe your issue?"

    # Help intent
    if any(word in user_input for word in ["help", "assist", "support", "guide"]):
        return random.choice([
            "Sure! I'm here to help 😊 What do you need?",
            "Of course! Tell me how I can assist you.",
            "I'm here for you. What do you need help with?"
        ])

    # Greeting
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return random.choice([
            "Hello! Welcome to our support chat.",
            "Hi there! How can I assist you today?",
            "Hey! 😊 What can I do for you?"
        ])

    # How are you
    if any(phrase in user_input for phrase in ["how are you", "how you doing", "what's up"]):
        return random.choice([
            "I'm doing great! 😊",
            "All good here! How can I help you?"
        ])

    # About bot
    if any(phrase in user_input for phrase in ["who are you", "what are you", "what can you do", "how do you work"]):
        return "I am a customer support chatbot. I can help you with orders, shipping, and more!"

    # Thanks
    if "thank" in user_input:
        return random.choice(["You're welcome!", "Happy to help!", "Anytime!"])

    # Goodbye
    if any(word in user_input for word in ["bye", "goodbye", "see you"]):
        return random.choice(["Goodbye! Have a great day!", "See you soon!"])

    # 🔥 SMART ORDER DETECTION
    if any(word in user_input for word in ["order", "parcel", "package"]):
        if any(word in user_input for word in ["track", "status", "where", "know", "check"]):
            return "Please enter your order ID (101 - 150)."

    return None


# ---------------- DID YOU MEAN ----------------
def did_you_mean(user_input):
    topics = ["order", "track", "help", "return", "refund", "shipping", "cancel", "payment"]
    hits = set()
    for word in user_input.split():
        hits.update(get_close_matches(word, topics, n=2, cutoff=0.6))
        hits.update(t for t in topics if word in t)
    if hits:
        return f"🤔 Did you mean: {', '.join(list(hits)[:3])}? Type 'help' if you need assistance."
    return "🤖 I'm not sure I understand. Try asking differently."


# ---------------- CHAT FUNCTION ----------------
def chat():
    print("Hello! I am your chatbot. Type 'exit' to end the chat.\n")

    waiting_for_order_id = False

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("Bot: Goodbye! Have a great day!")
            break

        # If waiting for order ID
        if waiting_for_order_id:
            if user_input in orders:
                print("Bot:", orders[user_input])
            else:
                print("Bot: ❗ Invalid order ID. Please enter between 101 and 150.")
            waiting_for_order_id = False
            continue

        # Detect intent
        response = detect_intent(user_input)

        if response:
            print("Bot:", response)

            # If order-related → expect ID next
            if "order ID" in response:
                waiting_for_order_id = True
        else:
            print("Bot:", did_you_mean(user_input))


# ---------------- RUN ----------------
if __name__ == "__main__":
    chat()