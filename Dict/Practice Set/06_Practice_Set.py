def collect_favorite_languages(count: int = 4) -> dict[str, str]:
    """Create an empty dictionary and collect favorite languages for `count` friends."""
    favorite_languages: dict[str, str] = {}
    for i in range(1, count + 1):
        name = input(f"Enter friend {i} name: ").strip()
        language = input(f"Enter {name}'s favorite language: ").strip()
        favorite_languages[name] = language
    return favorite_languages


if __name__ == "__main__":
    languages = collect_favorite_languages(4)
    print("Favorite languages:", languages)
