# import random

# # ---------------- INTENTS ----------------
# intents = {
#     "intents": [
#         {
#             "tag": "greeting",
#             "patterns": ["hi", "hello", "hey", "good morning", "good evening"],
#             "responses": ["Hello! Welcome to our support chat.", "Hi there! How can I assist you today?"]
#         },
#         {
#             "tag": "how_are_you",
#             "patterns": ["how are you", "how are you doing", "how you doing", "what's up"],
#             "responses": ["I'm doing great! 😊", "All good here! How can I help you?"]
#         },
#         {
#             "tag": "about_bot",
#             "patterns": ["who are you", "what are you", "what can you do", "How do you Work"],
#             "responses": ["I am a customer support chatbot. I can help you with orders, shipping, and more!"]
#         },
#         {
#             "tag": "thanks",
#             "patterns": ["thanks", "thank you", "thx", "thnx", "thankyouuu!"],
#             "responses": ["You're welcome!", "Happy to help!", "Anytime!"]
#         },
#         {
#             "tag": "goodbye",
#             "patterns": ["bye", "goodbye", "see you", "see yaa"],
#             "responses": ["Goodbye! Have a great day!", "See you soon!"]
#         },
#         {
#             "tag": "order_status",
#             "patterns": ["where is my order", "track my order", "order status", "order update", "order?"],
#             "responses": ["Please enter your order ID (101 - 150)."]
#         }
#     ]
# }

# # ---------------- ORDER DATABASE ----------------
# orders = {}

# statuses = [
#     "📦 Your order has been shipped.",
#     "🚚 Your order is out for delivery.",
#     "✅ Your order has been delivered.",
#     "⏳ Your order is being processed.",
#     "❌ Your order has been cancelled."
# ]

# # Generate order IDs from 101 to 150
# for i in range(101, 151):
#     orders[str(i)] = statuses[i % len(statuses)]

# #RESPONSE FUNCTION 
# def get_simple_response(user_input):
#     for intent in intents["intents"]:
#         for pattern in intent["patterns"]:
#             if pattern in user_input:
#                 return random.choice(intent["responses"])
#     return None

# #CHAT FUNCTION
# def chat():
#     print("Hello! I am your chatbot. Type 'exit' to end the chat.\n")

#     waiting_for_order_id = False

#     while True:
#         user_input = input("You: ").lower()

#         if user_input == "exit":
#             print("Bot: Goodbye! Have a great day!")
#             break

#         # If waiting for order ID
#         if waiting_for_order_id:
#             if user_input in orders:
#                 print("Bot:", orders[user_input])
#             else:
#                 print("Bot: ❗ Invalid order ID. Please enter between 101 and 150.")
#             waiting_for_order_id = False
#             continue

#         # Normal response
#         response = get_simple_response(user_input)

#         if response:
#             print("Bot:", response)

#             # If it's order-related → expect ID next
#             if "order ID" in response:
#                 waiting_for_order_id = True
#         else:
#             print("Bot: 🤖 I'm not sure I understand. Try asking differently.")

# #RUN
# if __name__ == "__main__":
#     chat()





# import random

# # ---------------- ORDER DATABASE ----------------
# orders = {}

# statuses = [
#     "📦 Your order has been shipped.",
#     "🚚 Your order is out for delivery.",
#     "✅ Your order has been delivered.",
#     "⏳ Your order is being processed.",
#     "❌ Your order has been cancelled."
# ]

# # Generate order IDs from 101 to 150
# for i in range(101, 151):
#     orders[str(i)] = statuses[i % len(statuses)]

# # ---------------- SMART INTENT DETECTION ----------------
# def detect_intent(user_input):
#     user_input = user_input.lower()

#     # Help intent
#     if any(word in user_input for word in ["help", "assist", "support", "guide"]):
#         return random.choice([
#             "Sure! I'm here to help 😊 What do you need?",
#             "Of course! Tell me how I can assist you.",
#             "I'm here for you. What do you need help with?"
#     ])

#     # Greeting
#     if any(word in user_input for word in ["hi", "hello", "hey"]):
#         return random.choice([
#             "Hello! Welcome to our support chat.",
#             "Hi there! How can I assist you today?",
#             "Hey! 😊 What can I do for you?"
#         ])

#     # How are you
#     if any(phrase in user_input for phrase in ["how are you", "how you doing", "what's up"]):
#         return random.choice([
#             "I'm doing great! 😊",
#             "All good here! How can I help you?"
#         ])

#     # About bot
#     if any(phrase in user_input for phrase in ["who are you", "what are you", "what can you do", "how do you work"]):
#         return "I am a customer support chatbot. I can help you with orders, shipping, and more!"

#     # Thanks
#     if "thank" in user_input:
#         return random.choice(["You're welcome!", "Happy to help!", "Anytime!"])

#     # Goodbye
#     if any(word in user_input for word in ["bye", "goodbye", "see you"]):
#         return random.choice(["Goodbye! Have a great day!", "See you soon!"])

#     # 🔥 SMART ORDER DETECTION
#     if any(word in user_input for word in ["order", "parcel", "package"]):
#         if any(word in user_input for word in ["track", "status", "where", "know", "check"]):
#             return "Please enter your order ID (101 - 150)."

#     return None


# # ---------------- CHAT FUNCTION ----------------
# def chat():
#     print("Hello! I am your chatbot. Type 'exit' to end the chat.\n")

#     waiting_for_order_id = False

#     while True:
#         user_input = input("You: ").lower()

#         if user_input == "exit":
#             print("Bot: Goodbye! Have a great day!")
#             break

#         # If waiting for order ID
#         if waiting_for_order_id:
#             if user_input in orders:
#                 print("Bot:", orders[user_input])
#             else:
#                 print("Bot: ❗ Invalid order ID. Please enter between 101 and 150.")
#             waiting_for_order_id = False
#             continue

#         # Detect intent
#         response = detect_intent(user_input)

#         if response:
#             print("Bot:", response)

#             # If order-related → expect ID next
#             if "order ID" in response:
#                 waiting_for_order_id = True
#         else:
#             print("Bot: 🤖 I'm not sure I understand. Try asking differently.")


# # ---------------- RUN ----------------
# if __name__ == "__main__":
#     chat()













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

for i in range(101, 151):
    orders[str(i)] = statuses[i % len(statuses)]


# ---------------- SENTIMENT DETECTION ----------------
def is_negative(user_input):
    negative_words = [
        "angry", "frustrated", "frustrating", "terrible", "useless",
        "worst", "horrible", "awful", "annoyed", "stupid",
        "hate", "ridiculous", "disappointed", "unacceptable"
    ]
    return any(word in user_input for word in negative_words)


# ---------------- DID YOU MEAN ----------------
def did_you_mean(user_input):
    topics = ["order", "track", "return", "refund", "cancel", "shipping",
              "payment", "account", "password", "complaint", "help"]
    words = user_input.split()
    suggestions = set()

    for word in words:
        matches = get_close_matches(word, topics, n=2, cutoff=0.6)
        suggestions.update(matches)
        for topic in topics:
            if word in topic:
                suggestions.add(topic)

    if suggestions:
        return f"🤔 Did you mean: {', '.join(list(suggestions)[:3])}? Type 'help' to see all options."
    return random.choice([
        "🤖 I'm not sure I understand. Try asking differently.",
        "🤖 I didn't catch that. Type 'help' to see what I can do.",
        "🤖 Hmm, could you rephrase that? Type 'help' for options."
    ])


# ---------------- SMART INTENT DETECTION ----------------
def detect_intent(user_input):
    user_input = user_input.lower()

    # Sentiment check
    if is_negative(user_input):
        return ("😔 I'm really sorry you're feeling this way! "
                "I want to make this right. Could you describe the issue? "
                "Or type 'contact support' to speak with a human agent.")

    # Help / Menu
    if any(word in user_input for word in ["help", "assist", "guide", "menu", "options"]):
        return ("📋 Here's what I can help with:\n"
                "  • Track / check order\n"
                "  • Cancel an order\n"
                "  • Returns & refunds\n"
                "  • Payment & billing\n"
                "  • Account & password\n"
                "  • Shipping info\n"
                "  • Register a complaint\n"
                "Just type what you need! 😊")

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
        return "I am a customer support chatbot. I can help you with orders, shipping, returns, and more!"

    # Thanks
    if "thank" in user_input:
        return random.choice(["You're welcome!", "Happy to help!", "Anytime!"])

    # Goodbye
    if any(word in user_input for word in ["bye", "goodbye", "see you"]):
        return random.choice(["Goodbye! Have a great day!", "See you soon!"])

    # Order tracking
    if any(word in user_input for word in ["order", "parcel", "package"]):
        if any(word in user_input for word in ["track", "status", "where", "know", "check"]):
            return "Please enter your order ID (101 - 150)."

    # Cancel order
    if "cancel" in user_input and any(word in user_input for word in ["order", "purchase"]):
        return ("❌ To cancel your order, share your order ID.\n"
                "Note: Orders already shipped cannot be cancelled.")

    # Returns
    if any(word in user_input for word in ["return", "exchange", "send back"]):
        return ("🔄 Returns are accepted within 30 days of delivery.\n"
                "Item must be unused and in original packaging.\n"
                "Refunds are processed in 5–7 business days.")

    # Refund
    if any(word in user_input for word in ["refund", "money back"]):
        return ("💰 Refunds are initiated once the returned item is received.\n"
                "It takes 5–7 business days to reflect in your account.")

    # Payment
    if any(word in user_input for word in ["payment", "pay", "billing", "charged", "invoice"]):
        if any(word in user_input for word in ["failed", "issue", "problem", "error"]):
            return ("💳 Payment issue? Try:\n"
                    "  1. Check your card details.\n"
                    "  2. Ensure sufficient balance.\n"
                    "  3. Try a different payment method.")
        if any(word in user_input for word in ["twice", "double", "overcharged"]):
            return "⚠️ Duplicate charge? Share your order ID and we'll reverse it within 2–3 business days."
        return "💳 For payment queries, type 'contact support' or describe your issue."

    # Account / Password
    if any(word in user_input for word in ["account", "login", "password", "profile"]):
        if any(word in user_input for word in ["forgot", "reset", "lost"]):
            return ("🔑 To reset your password:\n"
                    "  1. Go to the login page.\n"
                    "  2. Click 'Forgot Password'.\n"
                    "  3. Enter your registered email for the reset link.")
        return ("👤 Account help:\n"
                "  • Login issues → clear cache or try incognito.\n"
                "  • Password reset → type 'forgot password'.\n"
                "  • Update profile → go to Account Settings.")

    # Shipping
    if any(word in user_input for word in ["shipping", "delivery", "how long", "arrive"]):
        return ("🚚 Shipping Info:\n"
                "  • Standard delivery: 5–7 business days.\n"
                "  • Express delivery: 1–2 business days.\n"
                "  • Free shipping on orders above ₹499.")

    # Complaint
    if any(word in user_input for word in ["complaint", "damaged", "broken", "missing", "wrong item"]):
        return ("😔 Sorry to hear that!\n"
                "  • Damaged / wrong item → share your order ID + photo.\n"
                "  • Missing item → we'll investigate within 48 hours.\n"
                "  Type 'contact support' to escalate.")

    # Contact / Business hours
    if any(word in user_input for word in ["contact", "hours", "timing", "phone", "email support"]):
        return ("📞 Support hours: Mon–Sat, 9 AM – 8 PM\n"
                "  Email: support@ourshop.com\n"
                "  Phone: 1800-XXX-XXXX (toll-free)")

    return None


# ---------------- CHAT FUNCTION ----------------
def chat():
    print("Hello! I am your chatbot. Type 'exit' to end the chat.\n")

    waiting_for_order_id = False
    fail_count = 0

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
            fail_count = 0

            # If order-related → expect ID next
            if "order ID" in response:
                waiting_for_order_id = True

        else:
            fail_count += 1

            # Auto-escalate after 3 failed attempts
            if fail_count >= 3:
                print("Bot: 🙋 I've been unable to help. Would you like me to connect you to a human agent? (yes / no)")
                answer = input("You: ").lower()
                if any(w in answer for w in ["yes", "yeah", "sure", "ok"]):
                    print("Bot: ✅ Connecting to a live agent... (~2–3 min wait)")
                else:
                    print("Bot: No problem! Try rephrasing your question. 😊")
                fail_count = 0
            else:
                print("Bot:", did_you_mean(user_input))


# ---------------- RUN ----------------
if __name__ == "__main__":
    chat()