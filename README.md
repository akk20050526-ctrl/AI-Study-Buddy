# AI Study Buddy

A local study app built with Streamlit, Ollama and SQLite. Ask questions about a topic, turn a page of lecture notes into a revision sheet, then use quiz results to decide what to review next.

## Try a study session

1. Open **AI Tutor** and ask how a primary key differs from a foreign key.
2. In **Quiz Generator**, enter `DBMS keys`, choose a difficulty and answer three questions. Review the explanations after submitting.
3. Open **Adaptive Learning** to check your accuracy. Topics below 70% are flagged for revision. You can request a plan for up to five weak topics.
4. Use **Flashcard Generator** to practise recall or **Study Planner** to schedule revision around your available days and hours.

**PDF Intelligence** also lets you select a page, ask a question, simplify a passage or generate short notes to download as a PDF.

## Run locally on Windows

Install Python 3.13 and Ollama. Download or clone this repository, then open PowerShell in the folder containing `main.py`. Start Ollama and run the following commands for first-time setup.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen2.5:1.5b
```

Launch the app with Ollama running.

```powershell
.\.venv\Scripts\python.exe -m streamlit run main.py
```

Open the local URL printed in the terminal. Press Ctrl+C to stop Streamlit. After setup, the downloaded model can run locally without a paid API key.

## How it works

| File | Responsibility |
| --- | --- |
| main.py | Navigation, tutor chat, PDF extraction and quizzes |
| progress.py | SQLite quiz records, topic accuracy and revision suggestions |
| flashcards.py | Card generation and review |
| planner.py | Study plans and Markdown downloads |
| pdf_export.py | PDF creation with PyMuPDF |
| style.css and .streamlit/config.toml | Layout and theme |

## Data and limitations

- Quiz results are stored in `study_progress.db` on the computer running the app. Keep the database, its temporary files and any secrets out of version control.
- The dashboard groups attempts by topic. Overall accuracy equals total correct answers divided by total questions.
- PDF analysis uses the first 2,500 characters of the selected page. Image-only scans need text recognition first.
- Generated answers and quiz keys can contain mistakes. Check important details against your course material.
- This version is designed for one local user. Publishing the source code on GitHub does not host the running app.
