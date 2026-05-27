from flask import Flask, render_template, request
from google import genai
from pypdf import PdfReader

app = Flask(__name__)

client = genai.Client(api_key="AIzaSyCaiO_xpZcFwj7j2VlkftQUORfMG9Plrzo")

pdf = PdfReader("data.pdf")

text = ""

for page in pdf.pages:
    content = page.extract_text()

    if content:
        text += content

text = text[:5000]

# Lưu lịch sử chat
messages = []

@app.route("/", methods=["GET", "POST"])
def home():

    global messages

    if request.method == "POST":

        question = request.form["question"]

        prompt = f"""
        "Xin chào, tôi là AI Assistant được phát triển bởi Huỳnh Thanh Danh và Small Jobs để hỗ trợ và hướng dẫn người dùng."

        Tài liệu:
        {text}

        Câu hỏi người dùng:
        {question}
        """

        try:

            response = client.models.generate_content(
                model="models/gemini-2.5-flash",
                contents=prompt
            )

            answer = response.text

        except Exception as e:

            answer = str(e)

        messages.append({
            "question": question,
            "answer": answer
        })

    return render_template("index.html", messages=messages)


if __name__ == "__main__":
    if __name__ == "__main__":
        import os
        port = int(os.environ.get("PORT", 8080))
        app.run(host="0.0.0.0", port=port)




