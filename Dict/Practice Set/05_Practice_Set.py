# Question: s = {} -> What is the type of 's'?
# Answer: <class 'dict'>. Empty curly braces create a dictionary; use set() for an empty set.

s = {}

if __name__ == "__main__":
    assert isinstance(s, dict)
    print("Type of s:", type(s))
