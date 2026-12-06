import os

# One Line, 2027: a single bold sentence, at most 200 characters.
ENTRY = "By December 2027, Bitcoin will have survived three more obituaries, gold will be called 'boomer Bitcoin' on live TV, and an AI agent will out-earn the analyst paid to predict all of it."
MAX_CHARS = 200


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    return text


def main() -> None:
    line = validate(ENTRY)
    # The validated line is exactly 185 characters, inside the 200 cap.
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local runs without a writable /output still print the entry.
        pass


if __name__ == "__main__":
    main()
