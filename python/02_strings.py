"""Module 02: strings, indexing, slicing and formatting."""
message = "Python makes data work reproducible."
print(message.lower())
print(message.upper())
print(message.replace("data", "software"))
print(message[0:6])
print(message.split())

language = "Python"
version = 3.12
print(f"{language} {version:.2f}")

# Strings are immutable: methods return new strings.
