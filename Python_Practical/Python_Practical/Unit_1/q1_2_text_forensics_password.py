"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.2 - Text Forensics & Password Policy Auditor
"""

import re
import string


def mask_sensitive_data(text: str) -> str:
    # Mask email addresses
    def mask_email(match):
        email = match.group(0)
        local, domain = email.split("@")
        if len(local) <= 2:
            masked_local = "*" * len(local)
        else:
            masked_local = local[0] + "*" * (len(local) - 2) + local[-1]
        return f"{masked_local}@{domain}"

    text = re.sub(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", mask_email, text)
    # Mask 10-digit phone numbers
    text = re.sub(r"\b\d{6}(\d{4})\b", r"******\1", text)
    return text


def analyze_paragraph(paragraph: str) -> None:
    words_raw = paragraph.split()
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    uppercase = sum(1 for c in paragraph if c.isupper())
    lowercase = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    special = sum(1 for c in paragraph if not c.isalnum() and not c.isspace())

    cleaned_words = [w.strip(string.punctuation) for w in words_raw if w.strip(string.punctuation)]
    palindrome_words = [w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in cleaned_words]

    print("\n--- Text Forensics Report ---")
    print(f"Word Count       : {len(cleaned_words)}")
    print(f"Sentence Count   : {len(sentences)}")
    print(f"Character Stats  : Upper={uppercase}, Lower={lowercase}, Digits={digits}, Spaces={spaces}, Special={special}")
    print(f"Palindrome Words : {palindrome_words if palindrome_words else 'None'}")
    print(f"Reversed Words   : {' '.join(reversed_words)}")
    print(f"Masked Preview   : {mask_sensitive_data(paragraph)}")


def audit_password(password: str) -> None:
    rules = {
        "Length >= 10": len(password) >= 10,
        "Contains Uppercase & Lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains Digit": any(c.isdigit() for c in password),
        "Contains Special Symbol": any(c in string.punctuation for c in password),
        "No Spaces": not any(c.isspace() for c in password),
    }

    score = sum(rules.values())
    print("\n--- Password Policy Audit ---")
    for rule, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {rule}")
    print(f"Strength Score: {score}/5")


def main():
    paragraph = input("Enter a multi-word paragraph (may include email/phone): ").strip()
    password = input("Enter a candidate password to audit: ")

    analyze_paragraph(paragraph)
    audit_password(password)


if __name__ == "__main__":
    main()
