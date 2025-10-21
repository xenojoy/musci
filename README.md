# 🎵 Discord Music Bot

A simple **Discord Music Bot** built with **Python**, **discord.py**, and **yt_dlp** — plays music directly from YouTube into your voice channel!

---

## 🚀 Features
- ▶️ Play music from YouTube URLs  
- ⏹️ Stop currently playing song  
- 👋 Leave voice channel  
- Super lightweight and easy to run  

---

## 🧰 Requirements

- Python 3.8+
- FFmpeg installed ([Download here](https://ffmpeg.org/download.html))

Install dependencies:
```bash
pip install discord.py yt_dlp asyncio
```

---

## ⚙️ Setup & Run

1. **Clone the repository:**
```bash
git clone https://github.com/YOUR_USERNAME/discord-music-bot.git
cd discord-music-bot
```

2. **Add your Discord bot token**  
   Open `music_bot.py` and replace:
   ```python
   bot.run("YOUR_BOT_TOKEN")
   ```
   with your actual bot token from the [Discord Developer Portal](https://discord.com/developers/applications).

3. **Run the bot:**
```bash
python music_bot.py
```

---

## 🎧 Commands

| Command | Description |
|----------|-------------|
| `!play <url>` | Plays a YouTube song in your voice channel |
| `!stop` | Stops the current song |
| `!leave` | Makes the bot leave the voice channel |

---

## 🧑‍💻 Example Usage
In your Discord server:
```
!play https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

---

## 📜 License
This project is licensed under the **MIT License**.  
Feel free to fork, modify, and improve it!

---

💡 *Created with ❤️ by [YOUR_NAME]*
