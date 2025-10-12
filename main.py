import tiktoken

encoder = tiktoken.encoding_for_model("gpt-5-nano")

text = "Hey There! My name is Tanay Vaswani"

tokens = encoder.encode(text=text)

print(f"""
    Tokens: {tokens}
""")  # Tokens: [25216, 3274, 0, 3673, 1308, 382, 30431, 356, 52444, 100777]

decoded_text = encoder.decode(tokens=tokens)

print(f"""
    Decoded Text: {decoded_text}
""")  # Decoded Text: Hey There! My name is Tanay Vaswani
