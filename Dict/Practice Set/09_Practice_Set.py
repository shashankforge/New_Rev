# Question: Can you change the values inside a list which is contained in set s?
# s = {8, 7, 12, "Harry", [1, 2]}
# Answer: No. A list is mutable and unhashable, so Python does not even allow a list inside a set.

if __name__ == "__main__":
    try:
        s = {8, 7, 12, "Harry", [1, 2]}  # type: ignore[var-annotated]
        print(s)
    except TypeError as exc:
        print(f"Cannot create set with a list element: {type(exc).__name__}: {exc}")
        print("Sets only accept hashable (immutable) elements, and sets do not support indexing.")
