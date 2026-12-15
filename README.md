<h1 align="center">
  ✨ SAINI DRM Bot ✨
</h1>

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=18&pause=1000&color=00F7FF&center=true&vCenter=true&width=435&lines=Welcome+to+DRM+Bot+by+@nikhil.saini.khe" alt="Typing SVG" />
</p>

---

> 🔐 **Note:** CP DRM supported — Minimum quality **360p**  
> 🚫 **Do not remove the credit tag**

---

## 📜 Commands

| Command | Description |
|---------|-------------|
| `/start` | Start the bot |
| `/stop`  | Stop the bot |
| `/help`  | Show help message |

---

## 🚀 Deployment Process

🎬 **Watch Full Deployment Tutorial:**  
[![YouTube Video](https://img.shields.io/badge/Watch%20on-YouTube-red?style=for-the-badge&logo=youtube)](https://youtu.be/PYDtSTM6w44?si=noKPl7o4iU9SR_TO)

### Step-by-Step:
1. **Fork** the Repository  
2. **Edit `vars.py`** — Fill in your `API_ID` and `API_HASH`  
3. **Edit `README.md`** — Change the deploy button links to point to your own fork  
4. Choose any platform and **Deploy** directly using the buttons below:

---

## 📦 Deploy via Buttons

[![Deploy to Render](https://img.shields.io/badge/Deploy%20to-Render-blue?style=for-the-badge&logo=render)](https://render.com/deploy)  
[![Deploy to Heroku](https://img.shields.io/badge/Deploy%20to-Heroku-purple?style=for-the-badge&logo=heroku)](https://www.heroku.com/deploy?template=https://github.com/nikhilsainiop/saini-txt-direct)  
[![Deploy to Koyeb](https://img.shields.io/badge/Deploy%20to-Koyeb-black?style=for-the-badge&logo=koyeb)](https://app.koyeb.com/deploy?name=saini-txt-direct&repository=nikhilsainiop%2FSaini-txt-direct&branch=main&instance_type=free&instances_min=0)

---

## 🤖 Bot Usernames

- [@saini_contact_bot](https://t.me/saini_contact_bot)
- [@saini_file_store_bot](https://t.me/saini_file_store_bot)

---

## 📂 Original Repositories

- 🔗 [nikhilsainiop/saini-txt-direct](https://github.com/nikhilsainiop/saini-txt-direct)
- 🔗 [cyberseller999/saini-txt-direct](https://github.com/cyberseller999/saini-txt-direct)

---

> 👨‍💻 Created with ❤️ by [@nikhil.saini.khe](https://instagram.com/nikhil.saini.khe)

---

## TXT uploader compatibility (fix branch)

Use a UTF-8 text file with one URL per line:
```text
Lecture 01: https://example.org/video.mp4
Lecture 02 | https://example.org/notes.pdf
https://example.org/file.zip
```
Blank lines and comments beginning with `#` are ignored. Both `http://` and `https://` are preserved. Unsupported links should produce errors instead of claiming success; hosting platforms can still deny access or impose resource limits.

### Deployment
Required host secrets: `BOT_TOKEN`, `API_ID`, `API_HASH`, `OWNER`.
Optional: `AUTH_USERS` comma-separated Telegram IDs, `CREDIT`, `PORT`.
Do not commit actual tokens/keys. `render.yaml` uses the current repository Dockerfile. `starter` may be a paid Render plan; change intentionally after evaluating the platform's limits.

### Tests
`python -m unittest -v test_text_links.py`
The GitHub Actions job checks Python syntax and parser behavior. It does not prove the full Docker image builds or that live Telegram uploads, login-restricted links, expiring signed URLs, or site-specific APIs work.

### Security
Rotate exposed secrets from Git history and examine committed device private-key and cookie files. Uploaded TXT contents are no longer automatically forwarded to the configured owner by the universal handler.
