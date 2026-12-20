# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import string


def mask_token(token):
    """Mask emails and 10-digit phone numbers using slicing."""
    clean = token.strip(".,;!?")
    if "@" in clean and "." in clean.split("@")[-1]:
        local, domain = clean.split("@", 1)
        return local[0] + "*" * (len(local) - 1) + "@" + domain
    digits = "".join(ch for ch in clean if ch.isdigit())
    if len(digits) == 10:
        return digits[:2] + "******" + digits[-2:]
    return token


def text_report(text):
    words = text.split()
    sentences = sum(text.count(c) for c in ".!?")
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    digits = sum(1 for c in text if c.isdigit())
    spaces = text.count(" ")
    special = sum(1 for c in text if c in string.punctuation)

    cleaned = [w.strip(string.punctuation) for w in words]
    palindromes = sorted({w for w in cleaned if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = [w[::-1] for w in words]
    masked = " ".join(mask_token(w) for w in words)

    print("\n------ TEXT REPORT ------")
    print(f"Word count      : {len(words)}")
    print(f"Sentence count  : {max(sentences, 1)}")
    print(f"Uppercase       : {upper}")
    print(f"Lowercase       : {lower}")
    print(f"Digits          : {digits}")
    print(f"Special symbols : {special}")
    print(f"Spaces          : {spaces}")
    print(f"Palindrome words: {palindromes if palindromes else 'None'}")
    print(f"Reversed words  : {' '.join(reversed_words)}")
    print(f"Masked preview  : {masked}")


def password_audit(pw):
    rules = {
        "Length >= 10": len(pw) >= 10,
        "Has uppercase AND lowercase": any(c.isupper() for c in pw) and any(c.islower() for c in pw),
        "Has a digit": any(c.isdigit() for c in pw),
        "Has a symbol": any(c in string.punctuation for c in pw),
        "No spaces": " " not in pw,
    }
    score = 0
    print("\n------ PASSWORD AUDIT ------")
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
        score += ok
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


def main():
    text = input("Enter a paragraph: ")
    pw = input("Enter a candidate password: ")
    text_report(text)
    password_audit(pw)


if __name__ == "__main__":
    main()