
#==============================TASK 4 BASIC CHATBOT================================
import random
import time


# =============================RESPONSES===========================================

RESPONSES = {
    # Greetings
    ("hello", "hi", "hey", "howdy", "hiya", "greetings"): [
        "Hi there! How can I help you today?",
        "Hello! Great to see you!",
        "Hey! What's on your mind?",
    ],

    # How are you
    ("how are you", "how r u", "how are u", "how do you do",
     "are you okay", "you okay", "how's it going"): [
        "I'm doing great, thanks for asking!",
        "All good here! I'm just a bot, but I'm feeling fantastic! ",
        "I'm wonderful — ready to chat!",
    ],

    # What is your name
    ("what is your name", "what's your name", "who are you",
     "your name", "name please"): [
        "I'm CodeBot  — your friendly Python chatbot!",
        "People call me CodeBot. Nice to meet you! ",
    ],

    # What can you do
    ("what can you do", "help", "what do you do", "capabilities",
     "commands", "options"): [
        "I can chat with you! Try asking me:\n"
        "   • 'hello'\n"
        "   • 'how are you'\n"
        "   • 'tell me a joke'\n"
        "   • 'what time is it'\n"
        "   • 'bye'",
    ],

    # Time
    ("time", "what time", "current time", "what's the time"): [
        "__TIME__",   
    ],

    # Date
    ("date", "today's date", "what day", "what is today"): [
        "__DATE__",  
    ],

    # Jokes
    ("joke", "tell me a joke", "funny", "make me laugh", "something funny"): [
        "Why do Python programmers prefer dark mode? Because light attracts bugs! ",
        "Why did the programmer quit his job? He didn't get arrays! ",
        "How many programmers does it take to change a lightbulb?\nNone — that's a hardware problem!",
        "I told a joke about infinite loops. And I told a joke about infinite loops. ",
    ],

    # Python
    ("python", "about python", "python language"): [
        "Python is my favourite language! Simple syntax, powerful libraries — what's not to love?",
        "Python was created by Guido van Rossum in 1991. It's now the most popular programming language!",
    ],

    # CodeAlpha
    ("codealpha", "code alpha", "internship", "company"): [
        "CodeAlpha is a leading software development company. This chatbot was built during their Python internship!",
    ],

    # Thanks
    ("thanks", "thank you", "thx", "ty", "thank u"): [
        "You're welcome! ",
        "Glad I could help!",
        "Anytime! That's what I'm here for ",
    ],

    # Feeling sad
    ("sad", "unhappy", "upset", "depressed", "feeling down", "bad day"): [
        "I'm sorry to hear that. Remember: every storm runs out of rain. You've got this!",
        "Sending you good vibes! Things will get better.",
    ],

    # Feeling happy
    ("happy", "great", "awesome", "amazing", "fantastic", "wonderful"): [
        "That's wonderful to hear! Keep that energy!",
        "Yay! Happiness is contagious — you just made me smile too!",
    ],

    # Goodbye
    ("bye", "goodbye", "exit", "quit", "see you", "cya", "farewell", "later"): [
        "Goodbye!  Come back anytime!",
        "See you later! It was nice chatting!",
        "Farewell! Keep coding!",
    ],
}


def get_current_time() -> str:
    return time.strftime("It's currently %I:%M %p ")


def get_current_date() -> str:
    return time.strftime("Today is %A, %B %d, %Y ")


def find_response(user_input: str) -> str:
    cleaned = user_input.lower().strip()

    for keywords, replies in RESPONSES.items():
        for keyword in keywords:
            if keyword in cleaned:
                reply = random.choice(replies)
                # Handle dynamic tokens
                if reply == "__TIME__":
                    return get_current_time()
                if reply == "__DATE__":
                    return get_current_date()
                return reply

    # Default fallback responses
    fallbacks = [
        f"Hmm, I'm not sure how to respond to '{user_input}'. Try asking something else!",
        "I didn't quite understand that. Type 'help' to see what I can do!",
        "Interesting! But I'm still learning. Ask me something else?",
    ]
    return random.choice(fallbacks)


def is_goodbye(user_input: str) -> bool:
    farewell_words = ("bye", "goodbye", "exit", "quit", "cya", "farewell", "later")
    cleaned = user_input.lower().strip()
    return any(word in cleaned for word in farewell_words)


def typing_effect(text: str, delay: float = 0.015):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def chat():
    print("\n" + "═" * 54)
    print("            CODEBOT — Python Chatbot  ")
    print("          CodeAlpha Python Internship")
    print("═" * 54)

    typing_effect("\n  CodeBot: Hello! I'm CodeBot ")
    typing_effect("  CodeBot: Type 'help' to see what I can do.")
    typing_effect("  CodeBot: Type 'bye' to exit.\n")

    while True:
        print("─" * 54)
        user_input = input("  You     : ").strip()

        if not user_input:
            typing_effect("  CodeBot : Please type something! ")
            continue

        response = find_response(user_input)
        print()
        for line in response.split("\n"):
            typing_effect(f"  CodeBot : {line}")
        print()

        if is_goodbye(user_input):
            break

    print("═" * 54 + "\n")


if __name__ == "__main__":
    chat()
