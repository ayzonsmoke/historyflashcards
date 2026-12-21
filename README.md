# History Flashcards\n\n[Open the live deck](https://ayzonsmoke.github.io/historyflashcards/)\n\nStudy due cards, practise with eight-question quizzes or track progress by topic. Open flashcards.html directly for offline use.

# A-Level History Flashcards — Streamlit Deployment

Interactive flashcards for **The State of the Economy, 1906–1914** (AQA A-Level History, Chapter 2).

## File structure
- `streamlit_app.py` — the Streamlit entrypoint (embeds the flashcard UI in an iframe)
- `flashcards.html` — the self-contained flashcard app (no external dependencies)
- `.streamlit/config.toml` — theme + server config
- `requirements.txt` — pins `streamlit`

## Run locally (optional)
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```
Then open http://localhost:8501

## Deploy to the public URL (Streamlit Community Cloud)
Streamlit's free "Community Cloud" hosts any GitHub repo for a live URL.

1. **Create a GitHub repo** (e.g. `a-level-flashcards`). Push all the files in this folder to it:
   ```
   streamlit_app.py
   flashcards.html
   requirements.txt
   .streamlit/config.toml
   ```
   (Commit the `.streamlit` folder too — it's not a hidden file that gets skipped.)

2. Go to **https://share.streamlit.io** → **New app**.

3. Sign in with your GitHub account and select the repo.
   - **Main Python file:** `streamlit_app.py`
   - **Streamlit version:** use the default (or the one in `requirements.txt`)

4. Click **Deploy**. Within a minute you'll get a public link:
   ```
   https://<username>-<repo>-<hash>.streamlit.app
   ```
   That link is public — anyone with it can open the flashcards in a browser.

5. (Optional) In **App settings** you can set a custom subdomain and add a description.

## Notes
- **No API keys or secrets needed** — the app is static HTML served through an iframe.
- Each viewer's "Known / Review" progress is stored in their own browser's `localStorage`, so it is not shared between users.
- If you later want a single editable source of cards, the card data lives in the `CARDS` array near the top of `flashcards.html`.
