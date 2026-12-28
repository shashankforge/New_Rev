# Question: If the names of 2 friends are same, what will happen to the program in problem 6?
# Answer: Dictionary keys must be unique, so the later entry overwrites the earlier value for that name.

favorite_languages: dict[str, str] = {}
entries = [
    ("Harry", "Python"),
    ("Rohan", "C++"),
    ("Harry", "Java"),  # Duplicate key overwrites "Python"
    ("Shashank", "JavaScript"),
]

for name, language in entries:
    favorite_languages[name] = language

if __name__ == "__main__":
    assert favorite_languages == {"Harry": "Java", "Rohan": "C++", "Shashank": "JavaScript"}
    assert len(favorite_languages) == 3
    print("Resulting dictionary:", favorite_languages)
    print("Length:", len(favorite_languages))
    print("The duplicate key 'Harry' was overwritten with the latest value ('Java').")
