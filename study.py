# study_companion_new.py
import os
from openai import OpenAI

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_chatgpt(question):
    """
    Send the user's question to ChatGPT and return the answer.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful study companion for students."},
                {"role": "user", "content": question}
            ],
            max_tokens=500
        )
        answer = response.choices[0].message.content
        return answer
    except Exception as e:
        return f"Error: {e}"

def main():
    print("Welcome to AI Study Companion!")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ")
        if question.lower() in ["exit", "quit"]:
            print("Goodbye! Keep learning! 📚")
            break

        answer = ask_chatgpt(question)
        print(f"AI: {answer}\n")

if __name__ == "__main__":
    main()
