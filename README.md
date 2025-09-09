# 🎶 Discord Spotify Playlist Bot

A simple Discord bot that listens for **Spotify track links** in your server and automatically adds them to a shared Spotify playlist.  

## ✨ Features
- 🎵 Automatically adds any shared Spotify track to the playlist  
- ⏫ Newest song is always added to the **top** of the playlist  
- 🔄 Keeps a **rolling playlist** of the latest 20 songs (oldest are removed)  
- 📜 `!playlist` command shows the current playlist link  
- 🧹 `!clearplaylist` command clears all tracks from the playlist (owner only by default)  

---

## 🚀 Setup & Installation

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/discord-spotify-bot.git
cd discord-spotify-bot
```
### 2. Create a virtual environment (recommended)
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install discord.py spotipy python-dotenv
```

### 4. Create .env
Copy .env.example into a .env file and fill in your values:
```bash
DISCORD_TOKEN=your_discord_token_here
SPOTIPY_CLIENT_ID=your_spotify_client_id_here
SPOTIPY_CLIENT_SECRET=your_spotify_client_secret_here
SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888/callback
SPOTIFY_USERNAME=your_spotify_username_here
SPOTIFY_PLAYLIST_ID=your_playlist_id_here
MAX_SONGS=20
```

### 5. Run the bot
```bash
python bot.py
```

📌 Usage

- Share a Spotify track link in the configured Discord text channel → it’s added to the playlist automatically.
- Use !playlist → get the link to the shared playlist.
- Use !clearplaylist → removes all tracks (restricted to the bot owner unless modified).

🔑 How to Get Tokens
Discord
- Go to Discord Developer Portal
- Create a new application → add a bot user → copy its token

Spotify
- Go to Spotify Developer Dashboard
- Create an app → get Client ID and Secret
- Add a redirect URI: http://127.0.0.1:8888/callback

🛠 Development Notes
- .env is ignored with .gitignore to protect your secrets
- Default playlist size = 20 (can be adjusted with MAX_SONGS in .env)
- Bot is built with:
  * discord.py
  * Spotipy
  * python-dotenv
