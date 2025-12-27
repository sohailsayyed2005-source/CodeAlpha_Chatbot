from colorama import Fore, init
import time
import os
from groq import Groq

# Initialize colorama
init(autoreset=True)

# -------------------------------------
# Typing animation function
# -------------------------------------
def bot_say(msg, delay=0.02):
    print(Fore.CYAN + "Bot:", end=" ", flush=True)
    for ch in msg:
        print(Fore.CYAN + ch, end="", flush=True)
        time.sleep(delay)
    print()

# -------------------------------------
# AI Function - Groq API
# -------------------------------------
def ai_reply(message, model_name):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not set. Please set it as an environment variable.")

    client = Groq(api_key=api_key)

    try:
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": message}],
            model=model_name,
        )
        # Updated for new Groq client: use .content instead of ["content"]
        return chat_completion.choices[0].message.content
    except Exception as e:
        raise RuntimeError(f"Groq API error: {e}")

# -------------------------------------
# MAIN CHATBOT
# -------------------------------------
def main():
    # ✅ Use a valid model your key can access
    model_name = "openai/gpt-oss-120b"

    bot_say("Hello! I'm your upgraded CodeAlpha AI Chatbot 🤖")
    bot_say("Ask me anything! Type 'bye' to exit.")
    
    user_name = None
    ai_questions_answered = 0  # Scoreboard

    while True:
        user = input(Fore.GREEN + "You: ").strip().lower()

        if user == "":
            continue

        # Exit condition
        if "bye" in user:
            bot_say(f"Goodbye! You asked {ai_questions_answered} AI questions. Have a nice day 😊")
            break

        # Rule-based responses first
        if "my name is" in user:
            user_name = user.replace("my name is", "").strip().title()
            bot_say(f"Nice to meet you, {user_name}! 🌟")
            continue

        if "hello" in user or "hi" in user:
            if user_name:
                bot_say(f"Hello {user_name}! How can I help you today?")
            else:
                bot_say("Hi there! How can I help you?")
            continue

        if "how are you" in user:
            bot_say("I'm doing great, thanks for asking! 😊")
            continue

        if "your name" in user:
            bot_say("I'm CodeAlpha AI Chatbot 🤖 — powered by Python & Groq!")
            continue

        if "who created you" in user:
            bot_say("I was created as part of a CodeAlpha internship project 💻")
            continue

        if "what can you do" in user:
            bot_say("I can chat with you, remember your name, and now use real AI to answer questions!")
            continue

        if "thank" in user:
            bot_say("You're welcome! 😊")
            continue

        # -------------------------------------
        # AI FALLBACK FOR SMART RESPONSES
        # -------------------------------------
        bot_say("Let me think...")

        try:
            response = ai_reply(user, model_name)
            bot_say(response)
            ai_questions_answered += 1
        except ValueError as ve:
            bot_say(f"Error ⚠: {ve}")
        except RuntimeError as re:
            bot_say(f"AI service error ⚠. Details: {re}")
        except Exception as e:
            bot_say(f"Unexpected error ⚠: {e}")

# Run program
if __name__ == "__main__":
    main()
