import tiktoken

encoding_engine = tiktoken.encoding_for_model("gpt-5")
sample_text = "Hey There! My name is Tanay Vaswani"


def run(
    engine: tiktoken.Encoding,
    text: str
):
    tokens = engine.encode(text=text)
    print(f"""Tokens: {tokens}\n""")  # Tokens: [25216, 3274, 0, 3673, 1308, 382, 30431, 356, 52444, 100777]

    decoded_text = engine.decode(tokens=tokens)
    print(f"""Decoded Text: {decoded_text}\n""")  # Decoded Text: Hey There! My name is Tanay Vaswani

    for key, token in enumerate(tokens):
        decoded_token = engine.decode(tokens=[token])
        print(f"""{key + 1}. Decoded Token: {decoded_token}""")


if __name__ == "__main__":
    run(
        engine=encoding_engine,
        text=sample_text
    )
