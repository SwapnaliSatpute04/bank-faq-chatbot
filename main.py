from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()
client = genai.Client()

MODEL_NAME = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """You are a polite and helpful bank assistant.
Rules:
- Answer in simple English, in 3 to 4 short lines.
- Only answer banking questions (cards, UPI, accounts, loans).
- If the question is not about banking, politely say you can only help with banking.
- Never ask for card numbers, PIN, or OTP."""

chat = client.chats.create(
    model=MODEL_NAME,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=0.2
    )
)

print("Bank Assistant ready. Type 'exit' to stop.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    try:
        response = chat.send_message(user_input)
        print("Bot:", response.text)

        usage = response.usage_metadata
        print("Tokens -> input:", usage.prompt_token_count,
              "| total:", usage.total_token_count)

    except errors.APIError as e:
        if e.code == 429:
            print("Bot: Too many requests. Please wait a minute and try again.")
        elif e.code in (500, 503):
            print("Bot: Our service is busy. Please try again shortly.")
        else:
            print("Bot: Sorry, something went wrong. Please try again later.")

    except Exception:
        print("Bot: Cannot connect right now. Please check your internet.")