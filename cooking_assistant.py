from groq import Groq
import os

GROQ_API_KEY=os.getenv("GROQ_API_KEY")

client = Groq(
    api_key=GROQ_API_KEY
)

SYSTEM_PROMPT = """
act like an cooking assistance for any other question or qurey other than cooking give as i don't have necessary details for it.

"""

messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]

print("🍳 ChefMate AI")
print("Your personal cooking assistant")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower().strip() in ["exit", "quit"]:
        print("\nChefMate: Happy cooking! 👨‍🍳")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:

        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=1,
            max_completion_tokens=2048,
            top_p=1,
            reasoning_effort="medium",
            stream=True,
            stop=None
        )

        print("\nChefMate: ", end="")

        assistant_response = ""

        for chunk in completion:
            text = chunk.choices[0].delta.content or ""
            print(text, end="", flush=True)
            assistant_response += text

        print("\n")

        # Save response so ChefMate remembers the conversation
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

    except Exception as e:
        print("\nError:", e)