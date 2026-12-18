# Name: __________  Roll No: __________  Unit: 1  Question: 1.2
text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = text.split()
sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = sum(ch.isupper() for ch in text)
lower = sum(ch.islower() for ch in text)
digits = sum(ch.isdigit() for ch in text)
spaces = text.count(" ")
special = sum(not ch.isalnum() and not ch.isspace() for ch in text)

print("\n--- TEXT REPORT ---")
print("Words:", len(words))
print("Sentences:", len(sentences))
print("Uppercase:", upper, "Lowercase:", lower)
print("Digits:", digits, "Special symbols:", special, "Spaces:", spaces)
print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()])
print("Reversed words:", [w[::-1] for w in words])

# Mask email/phone-like content in the preview
masked = []
for w in words:
    if "@" in w:
        masked.append(w[:2] + "***" + w[w.find("@"):])
    elif w.isdigit() and len(w) >= 7:
        masked.append("*" * (len(w) - 3) + w[-3:])
    else:
        masked.append(w)
print("Masked preview:", " ".join(masked))

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
print("\nPassword score:", sum(rules), "/ 5")
labels = ["At least 10 characters", "Mixed uppercase/lowercase",
          "Contains a digit", "Contains a symbol", "No spaces"]
for label, passed in zip(labels, rules):
    print(("PASS: " if passed else "FAIL: ") + label)
