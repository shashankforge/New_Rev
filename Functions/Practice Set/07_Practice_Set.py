def remove_and_strip(items: list[str], word: str) -> list[str]:
    """Remove exact matches of word from items and strip word characters from remaining items."""
    result: list[str] = []
    for item in items:
        cleaned = item.strip()
        if cleaned != word:
            result.append(cleaned.strip(word))
    return result


if __name__ == "__main__":
    raw_items = input("Enter words separated by commas: ")
    items = [part.strip() for part in raw_items.split(",") if part.strip()]
    word = input("Enter word to remove and strip: ").strip()
    print(f"Updated list: {remove_and_strip(items, word)}")
