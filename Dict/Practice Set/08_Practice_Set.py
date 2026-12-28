# Question: If languages of two friends are same, what will happen to the program in problem 6?
# Answer: Nothing changes; dictionary values can be duplicated as long as the keys (names) are unique.

favorite_languages: dict[str, str] = {}
entries = [
    ("Harry", "Python"),
    ("Rohan", "Python"),  # Same value as Harry, different key
    ("Shashank", "C++"),
    ("Pintu", "Java"),
]

for name, language in entries:
    favorite_languages[name] = language

if __name__ == "__main__":
    assert len(favorite_languages) == 4
    assert favorite_languages["Harry"] == favorite_languages["Rohan"] == "Python"
    print("Resulting dictionary:", favorite_languages)
    print("Length:", len(favorite_languages))
    print("Both friends are kept because dictionary values do not have to be unique.")
