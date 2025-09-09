import os
import re
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import discord
from discord.ext import commands

# Load environment variables
load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
SPOTIPY_CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID")
SPOTIPY_CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")
SPOTIPY_REDIRECT_URI = os.getenv("SPOTIPY_REDIRECT_URI")
SPOTIFY_USERNAME = os.getenv("SPOTIFY_USERNAME")
SPOTIFY_PLAYLIST_ID = os.getenv("SPOTIFY_PLAYLIST_ID")
ADMIN_DISCORD_USER_ID = os.getenv("ADMIN_DISCORD_USER_ID")
MAX_SONGS = int(os.getenv("MAX_SONGS", 20))

# Initialize Spotify client
scope = "playlist-modify-private playlist-modify-public"
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET,
    redirect_uri=SPOTIPY_REDIRECT_URI,
    scope=scope,
    username=SPOTIFY_USERNAME
))

# Initialize Discord bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Regex to match Spotify track links
SPOTIFY_TRACK_REGEX = r"(https?://open\.spotify\.com/track/[\w\d]+)"

@bot.event
async def on_ready():
    print(f"{bot.user} is online and ready!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # Find all Spotify track links in the message
    matches = re.findall(SPOTIFY_TRACK_REGEX, message.content)
    for track_url in matches:
        track_id = track_url.split("/track/")[1].split("?")[0]

        # Fetch current playlist tracks
        playlist_tracks = sp.playlist_items(SPOTIFY_PLAYLIST_ID)['items']
        track_ids_in_playlist = [item['track']['id'] for item in playlist_tracks]

        # Check for duplicates
        if track_id in track_ids_in_playlist:
            await message.channel.send(f"That song is already in the playlist 🎧")
            continue

        # Add new track at the top
        sp.playlist_add_items(SPOTIFY_PLAYLIST_ID, [track_id], position=0)
        await message.channel.send(f"Added to playlist ✅ {track_url}")

        # Trim playlist if it exceeds MAX_SONGS
        playlist_tracks = sp.playlist_items(SPOTIFY_PLAYLIST_ID)['items']
        while len(playlist_tracks) > MAX_SONGS:
            oldest_track_id = playlist_tracks[-1]['track']['id']
            sp.playlist_remove_all_occurrences_of_items(SPOTIFY_PLAYLIST_ID, [oldest_track_id])
            playlist_tracks.pop()

    # Process commands (like !playlist)
    await bot.process_commands(message)

@bot.command(name="playlist")
async def show_playlist(ctx):
    playlist_tracks = sp.playlist_items(SPOTIFY_PLAYLIST_ID)['items']
    if not playlist_tracks:
        await ctx.send("Playlist is currently empty.")
        return

    message_lines = []
    for item in playlist_tracks:
        track = item['track']
        track_name = track['name']
        artists = ", ".join([artist['name'] for artist in track['artists']])
        track_url = track['external_urls']['spotify']
        message_lines.append(f"{track_name} - {artists} ({track_url})")

    await ctx.send("\n".join(message_lines))

@bot.command(name="clearplaylist")
async def clear_playlist(ctx):
    # Optional: restrict to the bot owner or specific user
    if ctx.author.id != ADMIN_DISCORD_USER_ID:
        await ctx.send("You do not have permission to clear the playlist.")
        return

    playlist_tracks = sp.playlist_items(SPOTIFY_PLAYLIST_ID)['items']
    if not playlist_tracks:
        await ctx.send("Playlist is already empty.")
        return

    # Remove all tracks
    track_ids = [item['track']['id'] for item in playlist_tracks]
    sp.playlist_remove_all_occurrences_of_items(SPOTIFY_PLAYLIST_ID, track_ids)
    await ctx.send("Playlist cleared ✅")


# Run the bot
bot.run(DISCORD_TOKEN)
