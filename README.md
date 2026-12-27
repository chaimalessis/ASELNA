# Tunisian Archive

A working web application for exploring Tunisian surnames, documented places, public history and business connections. It includes a searchable directory, source links and an optional AI question feature.

## 1. What the project does

- Search by Latin or Arabic surname, spelling variant or city.
- Open a record to see its known public associations and citations.
- Ask a question about the selected record. Without an API key, the app displays the available sourced facts locally.
- Explore business associations through named public figures and companies.

The starter directory now uses the 10-name ASLNA surname research workbook. It preserves spelling variants, linguistic notes, historical and geographic accounts, migration notes, verification status, and source limitations. These research leads have different evidence levels; family-reported and secondary-source accounts are labeled and are not presented as proven lineage. A birthplace or shared surname does not establish the ancestry of everyone who bears it.

## 2. Architecture

Browser → HTTP API → Python backend → SQLite database

The backend can also send the selected public record and question to the OpenAI API. The key stays on the server. No key is required for browsing or local lookup.

| Location | Responsibility |
| --- | --- |
| frontend/index.html | Page structure |
| frontend/style.css | Responsive visual design |
| frontend/app.js | Search, profile display and API requests |
| backend/app.py | HTTP routes and server |
| backend/database.py | SQLite schema, queries and initialization |
| data/aslna_surname_research.json | Imported ASLNA research dataset used to initialize the archive |
| scripts/import_aslna_dataset.py | Converts the supplied workbook into the portable JSON dataset |
| backend/llm.py | Optional LLM request and local fallback |
| data/atlas.sqlite3 | Database created at first startup |
| tests/ | Automated checks |

## 3. Run locally

Install Python 3.10 or newer. No third-party Python packages are required.

1. Open PowerShell in this project folder.
2. Check Python with python --version.
3. Start the server with python -m backend.app.
4. Open http://127.0.0.1:8000 in your browser.
5. Press Ctrl+C in the terminal to stop the server.

On Windows, use py -m backend.app if the Python launcher is available and python is not recognized.

The dataset version migration replaces the previous surname records once. The previous SQLite database is backed up as `data/atlas.before_aslna.sqlite3`.

## 4. Enable the LLM

The **Add a name** page at /discover searches Wikipedia and
asks Ollama to draft a record. For rare names, provide an HTTPS source link
and a short excerpt from the original source. The web-search link opens a
manual search. Review each claim and city before saving.
The archive stores approved claims and source links in SQLite. Generated
drafts can contain mistakes, and matching surnames do not establish lineage.

### Free local AI with Ollama

1. Install Ollama for Windows from https://ollama.com/download/windows .
2. Open PowerShell and run `ollama pull qwen3:4b-instruct` to download the model. The download is several GB and needs enough memory to run.
3. Keep Ollama running. Start the Atlas server with `python -m backend.app` if it is not already running.
4. Open http://127.0.0.1:8000 and click **Use free local AI (Ollama)**.
5. Select a surname and click **Ask**.

Local inference uses your computer's resources and requires no OpenAI key or API credits. It can be slower on machines with limited memory. The app connects to Ollama at 127.0.0.1:11434. To use another installed local model, set OLLAMA_MODEL before starting Atlas.

### OpenAI API

You can also connect directly in the local application. Start the server, open
http://127.0.0.1:8000, paste your key in the password field and select
**Verify and connect**. The app checks access with OpenAI and keeps the key
in the server process until it stops. It is not saved to the database.
Only use this feature on your own trusted computer.

To verify your key locally without displaying it, use PowerShell in the project folder.

~~~powershell
$env:OPENAI_API_KEY = [System.Net.NetworkCredential]::new("", (Read-Host "Paste your API key" -AsSecureString)).Password
python -m backend.verify_key
python -m backend.app
~~~

The verification command requests model metadata and does not generate text. A successful check confirms authentication and access to that metadata. An Ask request in the app tests actual generation and may incur charges. Keep the key private.

Create an API key at https://platform.openai.com/api-keys and ensure API billing is configured. API usage is billed separately from ChatGPT subscriptions. In the same PowerShell window, set the environment variable before starting the server. If the server is already running, stop it with Ctrl+C first.

~~~powershell
$env:OPENAI_API_KEY = "your-api-key"
$env:OPENAI_MODEL = "gpt-4.1-mini"
python -m backend.app
~~~

Open the website, select a profile and press Ask. The banner shows whether a key is configured. This checks presence only, so the first request verifies that the key and model work. The model can be changed to one available to your account that supports Chat Completions. Requests may incur API charges. The application sends the selected record and question to OpenAI when you press Ask. Avoid entering private information. Never commit keys to the repository. Remove the variable with Remove-Item Env:OPENAI_API_KEY.

## 5. API endpoints

| Method | Route | Result |
| --- | --- | --- |
| GET | /api/surnames?q=Monastir | Matching records |
| GET | /api/surnames/1 | One record by database ID |
| POST | /api/ask | Answer for a selected record |

Example request body for POST /api/ask

~~~json
{"id": 1, "question": "What is documented about this name?"}
~~~

The response contains mode and answer. Mode is local or llm. Invalid input returns 400, unknown records return 404 and an unavailable LLM returns 502.

## 6. Database design

The surnames table stores the display name, Arabic spelling, research status, linguistic origin, historical origin, Tunisian geographic associations, ancestry notes, migration history, and source-reliability notes. Aliases and places each reference a surname ID. Claims and source entries retain citations and their evidence limitations.

Places in this prototype describe associations with documented individuals. They do not establish a surname's geographic origin. Claims should identify the person and the evidence. A production version should model people, places, companies, relationships and citations separately, with dates and evidence status.

## 7. Build and extend step by step

1. Review `data/aslna_surname_research.json` and its linked source notes. To re-import the workbook, run `python scripts/import_aslna_dataset.py` from the project folder.
2. Update the dataset version in that JSON file when intentionally importing a changed base dataset. Database initialization applies each version once and keeps later user-added records.
3. Inspect GET /api/surnames in the browser to understand the JSON response.
4. Follow the request function in frontend/app.js to see how the page loads records.
5. Read backend/llm.py to see how the selected record is sent as context. The prompt requests evidence-based answers, but model output can still be wrong. Verify claims against the linked sources.
6. Add a reviewed company table and person-to-company relationships if you need company filters. Record dates and source URLs for each relationship.
7. For public deployment, replace the development server with a production server, add authentication for editing, rate limits, request logging and tests. Consider PostgreSQL for concurrent use.

For development, keep the SQLite backup before intentionally changing or replacing the archive dataset.

## 8. Verify

~~~powershell
python -m unittest discover -s tests -v
~~~

The tests use a temporary database and do not call the external LLM.

## Sources

Starter claims link to the Habib Bourguiba Foundation, Larousse, Webmanagercenter, an AFD study and other public sources. Each claim includes its own source link. The dataset does not assert complete genealogies.
