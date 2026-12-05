# UOL AI Assignment 03 — RAG Question Answering

This Flask chatbot answers questions from three sample AI course notes in `data/`. The notes cover search, intelligent agents, and machine learning.

## 1. Open the project in VS Code

Extract the ZIP. In VS Code, open the extracted `rag-assignment` folder. In Terminal → New Terminal, run the following in Windows PowerShell using Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

## 2. Set up Astra DB and Groq

1. In the [Astra portal](https://astra.datastax.com), create a Serverless (vector) database named `rag_assignment`. Wait until it is Active.
2. Copy the API Endpoint from Database Details and generate an application token with read and write access. In Data Explorer, create the `course_docs` collection in the database's default namespace. Use your own vectors with **384 dimensions** and **cosine** similarity.
3. Create an API key in the [Groq console](https://console.groq.com/keys).
4. Open the local `.env` in VS Code and replace the three example values. Keep this file private. The submitted project should include `.env.example`.

## 3. Ingest the notes and start Flask

```powershell
.\.venv\Scripts\python.exe ingest.py
.\.venv\Scripts\python.exe app.py
```

The embedding model downloads on its first use. Ingestion writes the chunk text, source filename and 384-number vector to Astra DB. It uses the source filename and chunk number as the record ID, so re-running ingestion with the same files updates the same records. The included files yield three records. While Flask is running, open http://127.0.0.1:5000.

## 4. Try these questions

| Question | Expected result |
| --- | --- |
| What data structure does BFS use? | A first-in, first-out queue |
| What does PEAS stand for? | Performance measure, Environment, Actuators, and Sensors |
| What type of value does regression predict? | A numerical value |
| What is the capital of Canada? | The information is missing from the notes |

The page lists the filenames of retrieved chunks. A retrieved source can be irrelevant to the final answer because the search returns the three closest chunks.

## 5. Prepare the submission

Capture Astra Data Explorer showing the records in `course_docs`. Capture the chatbot results for the three course questions and the unrelated question. Put the images in a `screenshots/` folder. Submit a ZIP containing the source, the three TXT files, the requirements, this README, `.env.example`, `.gitignore`, and your screenshots. Keep `.env`, `.venv/`, and `__pycache__/` outside the submission ZIP.

## Explain the flow in your viva

- `ingest.py` divides text into windows of up to 150 words with 20 overlapping words between neighboring windows. Overlap helps preserve ideas that cross a chunk boundary.
- `all-MiniLM-L6-v2` converts each chunk and each question into a 384-dimensional embedding. Astra DB uses cosine similarity to retrieve the top three chunks.
- `rag.py` sends those chunks and the question to Groq's `openai/gpt-oss-120b` model. The prompt tells the model to rely on the context and report missing information.
- `app.py` serves the page at `GET /`. JavaScript posts the question as JSON to `POST /ask` and displays the answer and retrieved sources as plain text.
