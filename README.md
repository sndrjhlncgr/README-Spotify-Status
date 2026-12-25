<br>

<div align="center">
<h1>Spotify Status (README)</h1>
<p align="center">View what you listen at spotify.</p>
</div>

<p align="center">
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/issues"><img alt="GitHub issues" src="https://img.shields.io/github/issues/sndrjhlncgr/README-Spotify-Status"></a>
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/network"><img alt="GitHub forks" src="https://img.shields.io/github/forks/sndrjhlncgr/README-Spotify-Status"></a>
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/sndrjhlncgr/README-Spotify-Status"></a>
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/blob/master/LICENSE"><img alt="GitHub license" src="https://img.shields.io/github/license/sndrjhlncgr/README-Spotify-Status"></a>
</p>

![Image of Sandro Cagara](https://i.ibb.co/Tmjxnhs/README-Spotify-Status-v2.jpg)

<p align="center">
   <h3>Demo</h3>
   <img src="https://github-spotify-readme-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="500" />
</p>

<!--
## Manual Setup (Alternative `curl` Method)

* Open the authorize link in your browser (replace `{SPOTIFY_CLIENT_ID}` with your Client ID):

```text
https://accounts.spotify.com/authorize?client_id={SPOTIFY_CLIENT_ID}&response_type=code&scope=user-read-currently-playing%20user-read-recently-played&redirect_uri=http%3A%2F%2F127.0.0.1%3A8000%2Fcallback
```

* Log in and approve access, then copy the `code` value from `http://127.0.0.1:8000/callback?code={YOUR_CODE}`.
* Exchange the code for a refresh token using `curl`:

```sh
curl -X POST "https://accounts.spotify.com/api/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -u "{SPOTIFY_CLIENT_ID}:{SPOTIFY_CLIENT_SECRET}" \
  -d "grant_type=authorization_code&code={YOUR_CODE}&redirect_uri=http://127.0.0.1:8000/callback"
```

* Copy the `"refresh_token"` value from the JSON response.
-->

## Features

- Blurred album cover background with matching accent colors
- Now playing, Paused and Recently played states
- Progress bar, duration and album name
- Spinning disc and animated visualizer

## Setup Guide

### Step 1: Fork & Deploy to Vercel
1. Fork [README-Spotify-Status](https://github.com/sndrjhlncgr/README-Spotify-Status).
2. Register or log in to [Vercel](https://vercel.com/) and create a project linked to your forked repository (set Framework Preset to **Other**).
3. Deploy the project so you have your live Vercel URL (e.g., `https://<your-vercel-domain>.vercel.app/`).

### Step 2: Create a Spotify App
1. Open the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard) and click **Create app**.
2. Copy your **Client ID** and **Client Secret**.
3. Open your app's **Settings** -> **Redirect URIs**, add `http://127.0.0.1:8000/callback`, and click **Save**.

### Step 3: Authorize & Generate Refresh Token
1. Open your deployed Vercel URL (`https://<your-vercel-domain>.vercel.app/`) to load the built-in **Spotify Status Setup** page.
2. Paste your **Spotify Client ID** and **Spotify Client Secret** into the form and click **Open Spotify Authorize URL**.
3. Log in to Spotify and approve access.
4. When your browser redirects to `http://127.0.0.1:8000/callback?code=...`, copy the full URL from the address bar (or just the `code` value).
5. Paste it into the **Callback URL or Authorization code** field and click **Generate Refresh Token**.
6. Click **Copy Token** to copy your `SPOTIFY_REFRESH_TOKEN`.

### Step 4: Add Environment Variables in Vercel & Redeploy
1. Go to your Vercel project -> **Settings** -> **Environment Variables** and add (avoid white spaces):
   * `SPOTIFY_CLIENT_ID`
   * `SPOTIFY_SECRET_ID`
   * `SPOTIFY_REFRESH_TOKEN`
2. Redeploy your Vercel project to apply the variables.

## Put This in Your README.md

### Small

<img src="https://github-spotify-readme-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="350" />

```markdown
[<img src="https://{DOMAIN_OF_YOUR_VERCEL_APP}/api/run-spotify-status" alt="Spotify Status" width="350" />](LINK_TO_YOUR_ACCOUNT)
```

### Medium

<img src="https://github-spotify-readme-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="400" />

```markdown
[<img src="https://{DOMAIN_OF_YOUR_VERCEL_APP}/api/run-spotify-status" alt="Spotify Status" width="400" />](LINK_TO_YOUR_ACCOUNT)
```

### Large

<img src="https://github-spotify-readme-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="500" />

```markdown
[<img src="https://{DOMAIN_OF_YOUR_VERCEL_APP}/api/run-spotify-status" alt="Spotify Status" width="500" />](LINK_TO_YOUR_ACCOUNT)
```

### Open the current track on click

Add `?open` to the link so a click opens the track on Spotify:

```markdown
[<img src="https://{DOMAIN_OF_YOUR_VERCEL_APP}/api/run-spotify-status" alt="Spotify Status" width="400" />](https://{DOMAIN_OF_YOUR_VERCEL_APP}/api/run-spotify-status?open)
```

## Contribution

Feel free to contribute; PRs are welcome :)

## License

Copyright (c) 2020 Sandro Cagara | Spotify Status
