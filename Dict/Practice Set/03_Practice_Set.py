# Question: Can we have a set with 18 (int) and '18' (str) as values in it?
# Answer: Yes, because 18 (int) and '18' (str) are different types and not equal in Python.

s = {18, "18"}

if __name__ == "__main__":
    assert len(s) == 2
    print("Set:", s)
    print("Length:", len(s))
    print("Yes, a set can contain both 18 (int) and '18' (str) as distinct elements.")
