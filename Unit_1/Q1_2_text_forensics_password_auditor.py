# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

import re
from collections import Counter

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\\b\\w+\\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

print("\\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in paragraph))
print("Lowercase:", sum(c.islower() for c in paragraph))
print("Digits:", sum(c.isdigit() for c in paragraph))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
print("Spaces:", paragraph.count(" "))
palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
print("Palindrome words:", palindromes or "None")
print("Reversed words:", [w[::-1] for w in words])
masked = re.sub(r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+)", r"\\1***\\2", paragraph)
masked = re.sub(r"\\b(\\d{2})\\d+(\\d{2})\\b", r"\\1******\\2", masked)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
print("\\nPassword score:", sum(rules), "/ 5")
for i, rule in enumerate(rules, 1):
    print(f"Rule {i}: {'PASS' if rule else 'FAIL'}")
