def greet(name):
    # Trim whitespace and add punctuation
    name = name.strip()
    message = "Hello, " + name + "!"
    print(message)

greet("Alice")
greet("Bob ")
