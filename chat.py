from brain import get_reply


def main():
    print("Type a message and press Enter. Type 'quit' to stop.")
    previous_id = None
    while True:
        text = input("You: ")
        if text.strip().lower() == "quit":
            break
        if not text.strip():
            continue

        reply, previous_id = get_reply(text.strip(), previous_id)
        if reply is None:
            continue

        print(f"AI ({len(reply)} characters): {reply}")


if __name__ == "__main__":
    main()