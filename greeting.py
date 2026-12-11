def greet(name):
    name = name.strip() or "friend"
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("world"))
