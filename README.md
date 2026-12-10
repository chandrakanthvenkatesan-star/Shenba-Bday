
# Shenbaga Devi — Birthday Surprise 💗

A romantic Flask birthday microsite from Chandrakanth, for **25 December 2026**.
It includes five surprise stages, balloon popping, a candle-blow interaction, cake slicing, romantic motion effects, a photo gallery, background instrumental audio, and a reply form backed by SQLite.

## Run on Windows

1. Install Python 3.10+ from https://www.python.org/downloads/ (tick **Add Python to PATH**).
2. Extract this ZIP.
3. Double-click `run_windows.bat`, or open a terminal in this folder and run:

   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   ```

4. Open http://127.0.0.1:5000 in your browser.

## Add your own photographs

- On the website, use **Add our photos** to upload JPG, PNG, WEBP or GIF images (max 12 MB each).
- Uploaded images are stored in `uploads/`. Keep this folder when moving the project.
- The included gallery starts with elegant remote sample photographs. Replace them with personal photos for the most meaningful result.

## Music

The site includes an original, locally generated soft ambient instrumental loop at `static/audio/romantic-instrumental.wav`.
Tap **Play our song** to start it. Browsers require a user gesture before audio can play.

## Share the birthday link

The app is configured for link-based access without a password. For a public shareable link, deploy the folder to a Python-friendly host such as Render or Railway, then share the deployed HTTPS URL.
Running on `127.0.0.1` is local to your computer and is **not** accessible to another person. Do not share your computer's private/local address as if it were public.

## Reply storage and privacy

Replies are saved in `replies.db` on the server where the app runs. WhatsApp sharing opens a pre-filled WhatsApp message; it does not send automatically. Anyone who can access the public link can use the page. Do not put sensitive information in the reply field. The `/api/replies` endpoint is a simple review endpoint; remove or protect it before deploying publicly if you do not want saved replies readable by visitors.

## Personalisation

Edit `templates/index.html` to change the message, compliments, or letter. Add photos through the page. The sender and recipient names/date are already set as requested.
