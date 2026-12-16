<br>

<div align="center">
<h1 >Spotify Status (README)</h1>
<p align="center">View what you listen at spotify.</p>
</div> 


<p align="center">
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/issues"><img alt="GitHub issues" src="https://img.shields.io/github/issues/sndrjhlncgr/README-Spotify-Status"></a>
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/network"><img alt="GitHub forks" src="https://img.shields.io/github/forks/sndrjhlncgr/README-Spotify-Status"></a>
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/sndrjhlncgr/README-Spotify-Status"></a>
   <a href="https://github.com/sndrjhlncgr/README-Spotify-Status/blob/master/LICENSE"><img alt="GitHub license" src="https://img.shields.io/github/license/sndrjhlncgr/README-Spotify-Status"></a>
<p align="center">

![Image of Sandro Cagara](https://i.ibb.co/Tmjxnhs/README-Spotify-Status-v2.jpg)
<p align="center">
   <h3>Demo</h3>
   <img src="https://readme-spotify-status-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="500" />
<p align="center">

## Step 1: Create a Spotify App

1. Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard) and log in.
2. Click **Create app**, give it a name and description, and add the following under **Redirect URIs**:

   ```text
   http://127.0.0.1:8000/callback
   ```

3. Save your settings, then open **Settings** to copy your **Client ID** and **Client Secret**.

## Step 2: Get Your Refresh Token

1. Paste your **Client ID** into the link below and open it in your browser:

   ```text
   https://accounts.spotify.com/authorize?client_id=YOUR_CLIENT_ID&response_type=code&scope=user-read-currently-playing%20user-read-recently-played&redirect_uri=http%3A%2F%2F127.0.0.1%3A8000%2Fcallback
   ```

2. Click **Agree**. Your browser will redirect to a URL like `http://127.0.0.1:8000/callback?code=...`. Copy the long `code` value from the address bar.
3. Run this command in your terminal (replace `YOUR_CLIENT_ID`, `YOUR_CLIENT_SECRET`, and `YOUR_CODE`):

   ```sh
   curl -X POST "https://accounts.spotify.com/api/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -u "YOUR_CLIENT_ID:YOUR_CLIENT_SECRET" \
     -d "grant_type=authorization_code&code=YOUR_CODE&redirect_uri=http://127.0.0.1:8000/callback"
   ```

4. Copy the `"refresh_token"` value from the response.

## Step 3: Deploy to Vercel

1. **Fork** this repository to your GitHub account.
2. Sign in to [Vercel](https://vercel.com/) and import your forked repository.
3. Set the **Framework Preset** to `Other`.
4. Open **Environment Variables** and add the following (make sure there are no extra spaces):
   * `SPOTIFY_CLIENT_ID` — Your Spotify Client ID
   * `SPOTIFY_SECRET_ID` — Your Spotify Client Secret
   * `SPOTIFY_REFRESH_TOKEN` — The refresh token from Step 2
   * `SPOTIFY_BAR_COLOR` — Hex color code for the equalizer bars (e.g., `1db954`)
   * `SPOTIFY_BADGE_COLOR` — Hex color code for the badge background (e.g., `121212`)
5. Click **Deploy** and copy your live Vercel domain (e.g., `your-app.vercel.app`).

## Step 4: Add the Badge to Your GitHub README

Copy one of the snippets below into your profile `README.md`, replacing `YOUR_VERCEL_DOMAIN` and `YOUR_GITHUB_URL`:

### Small

<img src="https://readme-spotify-status-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="350" />

```markdown
[<img src="https://YOUR_VERCEL_DOMAIN/api/run-spotify-status" alt="Spotify Status" width="350" />](YOUR_GITHUB_URL)
```

### Medium

<img src="https://readme-spotify-status-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="400" />

```markdown
[<img src="https://YOUR_VERCEL_DOMAIN/api/run-spotify-status" alt="Spotify Status" width="400" />](YOUR_GITHUB_URL)
```

### Large

<img src="https://readme-spotify-status-rho.vercel.app/api/run-spotify-status.py" alt="s4nx Playing Now" width="500" />

```markdown
[<img src="https://YOUR_VERCEL_DOMAIN/api/run-spotify-status" alt="Spotify Status" width="500" />](YOUR_GITHUB_URL)
```

## Contributing

Contributions and pull requests are welcome!

## License

Copyright (c) 2020 Sandro Cagara | MIT License