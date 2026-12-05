from flask import Flask, jsonify, render_template, request

from rag import answer_question

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/ask")
def ask():
    data = request.get_json(silent=True)
    question = data.get("question") if isinstance(data, dict) else None
    if not isinstance(question, str) or not question.strip():
        return jsonify(error="Enter a question."), 400

    try:
        answer, sources = answer_question(question.strip())
    except Exception:
        app.logger.exception("Question answering failed")
        return jsonify(error="Could not answer. Check the Flask terminal for details."), 502

    return jsonify(answer=answer, sources=sources)


if __name__ == "__main__":
    app.run(port=5000)
