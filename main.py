import tiktoken

encoder = tiktoken.encoding_for_model("gpt-5")

text = "Hey There! My name is Tanay Vaswani"

tokens = encoder.encode(text=text)
print(f"""Tokens: {tokens}\n""")  # Tokens: [25216, 3274, 0, 3673, 1308, 382, 30431, 356, 52444, 100777]

decoded_text = encoder.decode(tokens=tokens)
print(f"""Decoded Text: {decoded_text}\n""")  # Decoded Text: Hey There! My name is Tanay Vaswani

for key, token in enumerate(tokens):
    decoded_token = encoder.decode(tokens=[token])
    print(f"""{key + 1}. Decoded Token: {decoded_token}""")