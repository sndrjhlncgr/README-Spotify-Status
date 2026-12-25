from flask import Flask, Response, redirect, render_template, request
from base64 import b64decode, b64encode
from html import escape
from functools import lru_cache
from io import BytesIO
from dotenv import load_dotenv, find_dotenv
from PIL import Image

load_dotenv(find_dotenv())

import requests, json, os, random, time

SPOTIFY_URL_REFRESH_TOKEN = "https://accounts.spotify.com/api/token"
SPOTIFY_URL_NOW_PLAYING = "https://api.spotify.com/v1/me/player/currently-playing"
SPOTIFY_URL_RECENTLY_PLAY = "https://api.spotify.com/v1/me/player/recently-played?limit=10"

SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_SECRET_ID = os.getenv("SPOTIFY_SECRET_ID")
SPOTIFY_REFRESH_TOKEN = os.getenv("SPOTIFY_REFRESH_TOKEN")

session = requests.Session()
token_cache = {"token": None, "expires": 0}

app = Flask(__name__, template_folder="components")


def getAuth():
    return b64encode(f"{SPOTIFY_CLIENT_ID}:{SPOTIFY_SECRET_ID}".encode()).decode("ascii")


def refreshToken():
    if time.time() >= token_cache["expires"]:
        data = {"grant_type": "refresh_token", "refresh_token": SPOTIFY_REFRESH_TOKEN}
        headers = {"Authorization": f"Basic {getAuth()}"}
        res = session.post(SPOTIFY_URL_REFRESH_TOKEN, data=data, headers=headers).json()
        token_cache.update(token=res["access_token"], expires=time.time() + res["expires_in"] - 60)
    return token_cache["token"]


def recentlyPlayed():
    token = refreshToken()
    headers = {"Authorization": f"Bearer {token}"}
    response = session.get(SPOTIFY_URL_RECENTLY_PLAY, headers=headers)

    if response.status_code == 204:
        return {}

    return response.json()


def nowPlaying():
    token = refreshToken()
    headers = {"Authorization": f"Bearer {token}"}
    response = session.get(SPOTIFY_URL_NOW_PLAYING, headers=headers)

    if response.status_code == 204:
        return {}

    return response.json()


def soundVisualizer(soundBars):
    return "".join(
        f".spectrograph__bar:nth-child({n}) {{animation-duration: {random.randint(400, 900)}ms;"
        f"animation-delay: -{random.randint(0, 900)}ms;}}"
        for n in range(1, soundBars + 1)
    )


@lru_cache(maxsize=32)
def loadImageB64(url):
    response = session.get(url)
    return b64encode(response.content).decode("ascii")


def convertMsToMin(ms):
    seconds = int((ms / 1000) % 60)
    minutes = int((ms / (1000 * 60)) % 60)
    return "%d:%02d" % (minutes, seconds)


def spectrographWidth():
    return 98


def albumColor(albumCover):
    image = Image.open(BytesIO(b64decode(albumCover))).convert("RGB").resize((64, 64))
    colors = sorted(image.quantize(colors=5).convert("RGB").getcolors(), reverse=True)
    # most dominant color dark enough to show on white
    return next(("#%02x%02x%02x" % c for _, c in colors if sum(c) < 540), "#1DB954")


def setSpotifyObject(item, status, progress=None, playing=False):
    soundBars = 41
    soundVisualizerBar = "".join(["<div class='spectrograph__bar'></div>" for i in range(soundBars)])
    soundVisualizerCSS = soundVisualizer(soundBars)
    musicLink = item["album"]["external_urls"]
    musicTime = convertMsToMin(item["duration_ms"])
    explicit = item["explicit"]
    albumCover = loadImageB64(item["album"]["images"][1]["url"])
    artistName = escape(item["artists"][0]["name"])
    songName = escape(item["name"])
    spotifyIcon = loadImageB64("https://storage.googleapis.com/pr-newsroom-wp/1/2018/11/Spotify_Logo_CMYK_White.png")
    viewAnimation = len(item["name"]) > 27
    color = albumColor(albumCover)

    spotifyObject = {
        "spotifyBadgeColor": color,
        "spectrographWidth": spectrographWidth(),
        "soundVisualizerBar": soundVisualizerBar,
        "soundVisualizerCSS": soundVisualizerCSS,
        "artistName": artistName,
        "spotifyIcon": spotifyIcon,
        "viewAnimation": viewAnimation,
        "songName": songName,
        "albumCover": albumCover,
        "barColor": color,
        "explicit": explicit,
        "musicTime": musicTime,
        "musicLink": musicLink,
        "albumName": escape(item["album"]["name"]),
        "status": status,
        "progress": None if progress is None else round(progress * 100 / item["duration_ms"], 2),
        "remaining": item["duration_ms"] - (progress or 0),
        "playing": playing
    }
    return spotifyObject


def makeSVG(data):
    if not data.get("item"):
        recent_plays = recentlyPlayed()
        size_recent_play = len(recent_plays["items"])
        idx = random.randint(0, size_recent_play - 1)
        item = recent_plays["items"][idx]["track"]
        spotifyObject = setSpotifyObject(item, "Recently played")
    else:
        playing = data["is_playing"]
        status = "Now playing" if playing else "Paused"
        spotifyObject = setSpotifyObject(data["item"], status, data["progress_ms"], playing)

    return render_template("spotifyStatus.html.j2", **spotifyObject)


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def catch_all(path):
    data = nowPlaying()

    if "open" in request.args:
        item = data.get("item") or recentlyPlayed()["items"][0]["track"]
        return redirect(item["external_urls"]["spotify"])

    svg = makeSVG(data)

    resp = Response(svg, mimetype="image/svg+xml")
    resp.headers["Cache-Control"] = "s-maxage=10, stale-while-revalidate=30"

    return resp


if __name__ == "__main__":
    app.run(debug=True)