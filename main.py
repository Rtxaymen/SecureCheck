
import getpass
import math
import string


COMMON_PASSWORDS = {
    "password", "password123", "12345678",
    "123456789", "qwerty123", "admin",
    "letmein", "welcome", "iloveyou",
    "abc123", "00000000"
}


def detect_sequences(password):
    sequences = [
        "0123456789",
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop"
    ]

    value = password.lower()

    for sequence in sequences:
        for i in range(len(sequence) - 3):
            pattern = sequence[i:i + 4]

            if pattern in value or pattern[::-1] in value:
                return True

    return False


def analyze_password(password):
    suggestions = []
    score = 0

    length = len(password)
    lower = any(c.islower() for c in password)
    upper = any(c.isupper() for c in password)
    digits = any(c.isdigit() for c in password)
    symbols = any(c in string.punctuation for c in password)

    common = password.lower() in COMMON_PASSWORDS
    repeated = len(password) >= 4 and len(set(password)) == 1
    sequence = detect_sequences(password)

    if common:
        suggestions.append("Avoid common passwords.")

    if length < 12:
        suggestions.append("Use at least 12 characters.")

    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1

    if length >= 16:
        score += 1

    if lower:
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if upper:
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if digits:
        score += 1
    else:
        suggestions.append("Add numbers.")

    if symbols:
        score += 1
    else:
        suggestions.append("Add special characters.")

    if repeated:
        score -= 2
        suggestions.append("Avoid repeating the same character.")

    if sequence:
        score -= 2
        suggestions.append("Avoid predictable sequences.")

    # Rough theoretical entropy estimate
    pool = 0

    if lower:
        pool += 26
    if upper:
        pool += 26
    if digits:
        pool += 10
    if symbols:
        pool += len(string.punctuation)

    entropy = 0

    if pool > 0:
        entropy = length * math.log2(pool)

    if common or repeated or sequence:
        entropy *= 0.5

    if common or repeated or length < 8:
        strength = "Weak"
    elif score >= 7 and length >= 12:
        strength = "Strong"
    elif score >= 4:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, suggestions, entropy


def main():
    print("=" * 40)
    print("       SECURECHECK v2.0")
    print("    Password Security Analyzer")
    print("=" * 40)

    password = getpass.getpass("\nEnter a test password: ")

    if not password:
        print("Error: Password cannot be empty.")
        return

    strength, suggestions, entropy = analyze_password(password)

    print("\n" + "-" * 40)
    print(f"Strength: {strength}")
    print(f"Estimated theoretical entropy: {entropy:.1f} bits")

    print("\nSuggestions:")

    if suggestions:
        for item in suggestions:
            print(f" [!] {item}")
    else:
        print(" [OK] No basic issues detected.")

    print("\nPassword is not stored or transmitted.")
    print("Note: This is a heuristic educational tool.")
    print("-" * 40)


if __name__ == "__main__":
    main()
