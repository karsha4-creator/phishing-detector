from flask import Flask, render_template, request
import re
import socket

app = Flask(__name__)

def check_url(url):
    score = 0
    reasons = []

    if not url.startswith("https"):
        score += 1
        reasons.append("No HTTPS")

    if len(url) > 30:
        score += 1
        reasons.append("URL too long")

    if re.search(r"[@\-]", url):
        score += 1
        reasons.append("Contains suspicious characters")

    if url.count('.') > 3:
        score += 1
        reasons.append("Too many dots")

    try:
        domain = url.split("//")[-1].split("/")[0]
        socket.inet_aton(domain)
        score += 1
        reasons.append("Uses IP address")
    except:
        pass

    if score >= 2:
        return "⚠️ Suspicious URL", reasons
    else:
        return "✅ Safe URL", reasons


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    reasons = []

    if request.method == "POST":
        url = request.form["url"]
        result, reasons = check_url(url)

    return render_template("index.html", result=result, reasons=reasons)


if __name__ == "__main__":
    app.run(debug=True)