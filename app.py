from flask import Flask, render_template, request
from pypdf import PdfReader
import ollama
import os

app = Flask(__name__)

UPLOAD_FOLDER = "data"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

stored_text = ""

@app.route("/", methods=["GET", "POST"])
def home():

    global stored_text

    if request.method == "POST":

        pdf = request.files["pdf"]

        if pdf.filename == "":
            return "No file selected"

        filepath = os.path.join(UPLOAD_FOLDER, pdf.filename)

        pdf.save(filepath)

        try:

            reader = PdfReader(filepath)

            text = ""

            for page in reader.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted + "\n"

            stored_text = text[:1000]

            return render_template("result.html")

        except Exception as e:
            return f"PDF Error: {str(e)}"

    return render_template("index.html")


@app.route("/results")
def results():
    return render_template("result.html")


@app.route("/summary", methods=["GET", "POST"])
def summary():

    global stored_text

    response = ollama.chat(
        model="phi3",
        messages=[
            {
                "role": "user",
                "content": f"Summarize in 5 bullet points:\n{stored_text}"
            }
        ]
    )

    return f"""
<!DOCTYPE html>
<html>
<head>
<title>AI Summary</title>

<style>
body {{
    background: #0b1326;
    color: white;
    font-family: Arial, sans-serif;
    padding: 40px;
}}

.card {{
    max-width: 900px;
    margin: auto;
    background: #171f33;
    padding: 30px;
    border-radius: 20px;
}}

pre {{
    white-space: pre-wrap;
    font-size: 16px;
    line-height: 1.6;
}}

.btn {{
    display: inline-block;
    margin-top: 20px;
    padding: 12px 20px;
    background: #4f46e5;
    color: white;
    text-decoration: none;
    border-radius: 10px;
}}
</style>

</head>

<body>

<div class="card">

<h1>📄 AI Summary</h1>

<hr>

<pre>{response['message']['content']}</pre>

<a class="btn" href="/results">⬅ Back to Dashboard</a>

</div>

</body>
</html>
"""


@app.route("/quiz", methods=["GET", "POST"])
def quiz():

    global stored_text

    response = ollama.chat(
        model="phi3",
        messages=[
            {
                "role": "user",
                "content": f"Generate 5 quiz questions:\n{stored_text}"
            }
        ]
    )

    return f"""
<!DOCTYPE html>
<html>

<head>
<title>AI Quiz</title>

<style>

body {{
    background: #0b1326;
    color: white;
    font-family: Arial, sans-serif;
    padding: 40px;
}}

.card {{
    max-width: 900px;
    margin: auto;
    background: #171f33;
    padding: 30px;
    border-radius: 20px;
}}

pre {{
    white-space: pre-wrap;
    font-size: 16px;
    line-height: 1.6;
}}

.btn {{
    display: inline-block;
    margin-top: 20px;
    padding: 12px 20px;
    background: #4f46e5;
    color: white;
    text-decoration: none;
    border-radius: 10px;
}}

</style>

</head>

<body>

<div class="card">

<h1>📝 AI Quiz Generator</h1>

<hr>

<pre>{response['message']['content']}</pre>

<a class="btn" href="/results">⬅ Back to Dashboard</a>

</div>

</body>

</html>
"""


@app.route("/flashcards", methods=["GET", "POST"])
def flashcards():

    global stored_text

    response = ollama.chat(
        model="phi3",
        messages=[
            {
                "role": "user",
                "content": f"Generate 5 flashcards in Q/A format:\n{stored_text}"
            }
        ]
    )

    return f"""
<!DOCTYPE html>
<html>

<head>
<title>AI Flashcards</title>

<style>

body {{
    background: #0b1326;
    color: white;
    font-family: Arial, sans-serif;
    padding: 40px;
}}

.card {{
    max-width: 900px;
    margin: auto;
    background: #171f33;
    padding: 30px;
    border-radius: 20px;
}}

pre {{
    white-space: pre-wrap;
    font-size: 16px;
    line-height: 1.6;
}}

.btn {{
    display: inline-block;
    margin-top: 20px;
    padding: 12px 20px;
    background: #4f46e5;
    color: white;
    text-decoration: none;
    border-radius: 10px;
}}

</style>

</head>

<body>

<div class="card">

<h1>📚 AI Flashcards</h1>

<hr>

<pre>{response['message']['content']}</pre>

<a class="btn" href="/results">⬅ Back to Dashboard</a>

</div>

</body>

</html>
"""
@app.route("/ask", methods=["POST"])
def ask():

    global stored_text

    question = request.form["question"]

    response = ollama.chat(
        model="phi3",
        messages=[
            {
                "role": "user",
                "content": f"""
                PDF Content:

                {stored_text}

                Question:
                {question}

                Answer based only on the PDF.
                """
            }
        ]
    )

    return f"""
<!DOCTYPE html>
<html>
<head>
<title>StudyGenie AI Tutor</title>

<style>

body {{
    background:#0b1326;
    color:white;
    font-family:Arial,sans-serif;
    padding:40px;
}}

.card {{
    max-width:1000px;
    margin:auto;
    background:#171f33;
    padding:35px;
    border-radius:20px;
}}

.question {{
    background:#222a3d;
    padding:18px;
    border-radius:12px;
    margin-bottom:25px;
}}

.answer {{
    background:#0f172a;
    padding:20px;
    border-radius:12px;
    border-left:5px solid #4f46e5;
}}

.btn {{
    display:inline-block;
    margin-top:25px;
    padding:12px 20px;
    background:#4f46e5;
    color:white;
    text-decoration:none;
    border-radius:10px;
}}

pre {{
    white-space:pre-wrap;
    font-size:16px;
    line-height:1.8;
}}

</style>
</head>

<body>

<div class="card">

<h1>🤖 StudyGenie AI Tutor</h1>

<h3>Your Question</h3>

<div class="question">
{question}
</div>

<h3>AI Answer</h3>

<div class="answer">
<pre>{response['message']['content']}</pre>
</div>

<a class="btn" href="/results">⬅ Back to Dashboard</a>

</div>

</body>
</html>
"""
if __name__ == "__main__":
    app.run(debug=True)