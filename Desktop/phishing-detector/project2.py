import re

def check_url(url):
    score = 0
    reasons = []

    # 1. HTTPS check
    if not url.startswith("https"):
        score += 1
        reasons.append("No HTTPS")

    # 2. URL length check
    if len(url) > 30:
        score += 1
        reasons.append("URL too long")

    # 3. Special characters
    if re.search(r"[@\-]", url):
        score += 1
        reasons.append("Contains suspicious characters (@ or -)")

    # Final result
    if score >= 2:
        return "⚠️ Suspicious URL", reasons
    else:
        return "✅ Safe URL", reasons


# Run program
url = input("Enter URL: ")
result, reasons = check_url(url)

print("\nResult:", result)
print("Reasons:")
for r in reasons:
    print("-", r)
input("Press Enter to exit...")