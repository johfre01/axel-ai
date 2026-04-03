import anthropic


def main():
    client = anthropic.Anthropic()
    messages = []

    print("Chatbot redo! Skriv /reset för att rensa konversationen, /quit för att avsluta.")

    while True:
        user_input = input("\nYou: ")

        if user_input.strip() == "/quit":
            print("Hejdå!")
            break

        if user_input.strip() == "/reset":
            messages = []
            print("Konversationen har rensats.")
            continue

        messages.append({"role": "user", "content": user_input})

        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=messages,
        )

        assistant_text = response.content[0].text
        messages.append({"role": "assistant", "content": assistant_text})

        print(f"\nAssistant: {assistant_text}")


if __name__ == "__main__":
    main()
