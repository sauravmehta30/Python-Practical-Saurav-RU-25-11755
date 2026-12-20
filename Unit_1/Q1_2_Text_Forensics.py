
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 1
# Question: 1.2

text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = text.split()
sentences = sum(text.count(x) for x in ".!?")

upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n--- TEXT FORENSICS REPORT ---")
print("Word Count:", len(words))
print("Sentence Count:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

palindrome = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
reversed_words = [w[::-1] for w in words]

print("Palindrome Words:", palindrome)
print("Reversed Words:", reversed_words)

print("\nMasked Preview:")
print(text[:3] + "*" * max(0, len(text) - 3))

score = 0
rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]

for rule in rules:
    if rule:
        score += 1

print("\n--- PASSWORD AUDIT ---")
print("Length >= 10:", rules[0])
print("Mixed Case:", rules[1])
print("Contains Digit:", rules[2])
print("Contains Symbol:", rules[3])
print("No Spaces:", rules[4])
print("Password Strength:", score, "/ 5")
