# Question: What will be the length of s after adding 20, 20.0, and '20'?
# Answer: 2, because in Python 20 == 20.0 (same value and hash), whereas '20' is a str.

s: set[int | float | str] = set()
s.add(20)
s.add(20.0)
s.add("20")

if __name__ == "__main__":
    assert len(s) == 2
    print("Set:", s)
    print("Length of s:", len(s))
