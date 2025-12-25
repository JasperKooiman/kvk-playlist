import json
import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# ==============================
# CONFIG
# ==============================

JSON_FILE = "data/output_top_tracks.json"
PLAYLIST_NAME = "🎶 Kinderen voor Kinderen – Hitster Editie"
PLAYLIST_DESCRIPTION = "Top 250 KvK nummers – gebruikt voor het familiespel"

SCOPE = "playlist-modify-private playlist-modify-public"

# ==============================
# AUTH
# ==============================

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope=SCOPE,
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
        redirect_uri="http://localhost:8888/callback"
    )
)

user_id = sp.me()["id"]

# ==============================
# LOAD TRACKS
# ==============================

with open(JSON_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

tracks = data["tracks"]
track_uris = [f"spotify:track:{t['spotify_track_id']}" for t in tracks]

# ==============================
# CREATE PLAYLIST
# ==============================

playlist = sp.user_playlist_create(
    user=user_id,
    name=PLAYLIST_NAME,
    public=False,
    description=PLAYLIST_DESCRIPTION
)

playlist_id = playlist["id"]

# ==============================
# ADD TRACKS (Spotify max 100 per call)
# ==============================

for i in range(0, len(track_uris), 100):
    sp.playlist_add_items(playlist_id, track_uris[i:i+100])

print("✅ Playlist aangemaakt:", PLAYLIST_NAME)
