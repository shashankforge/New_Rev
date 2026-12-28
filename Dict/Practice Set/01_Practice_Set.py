words = {
    "madad": "Help",
    "kursi": "Chair",
    "billi": "Cat",
    "paani": "Water",
    "kitab": "Book",
}

if __name__ == "__main__":
    print("Available Hindi words:", ", ".join(words.keys()))
    word = input("Enter the Hindi word you want meaning of: ").strip().lower()
    translation = words.get(word)
    if translation is not None:
        print(f"English translation of '{word}': {translation}")
    else:
        print(f"Sorry, '{word}' was not found in the dictionary.")
