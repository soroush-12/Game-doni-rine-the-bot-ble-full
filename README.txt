DINORINE + BALE BOT - RENDER DEPLOY

1) Put these files in a GitHub repository:
   app.py, requirements.txt, render.yaml
2) In Render choose New + Blueprint and connect that repository.
3) When Render asks for BALE_BOT_TOKEN, paste a NEW token generated from Bale's bot manager.
   Do not use the token previously shared in chat; revoke it first.
4) Deploy. Render automatically provides RENDER_EXTERNAL_URL; app.py uses it as PUBLIC_GAME_URL.
5) Wait until the service is Live. Open https://YOUR-SERVICE.onrender.com/health and expect JSON with ok=true.
6) In Bale, send /start to your bot and try the game button.

Notes:
- The service uses one Gunicorn worker because the included SQLite connection is shared in-process.
- The free Render filesystem is ephemeral; leaderboard data can reset after restarts/redeploys.
- This bundle is configured for a first deployment test. Do not publish your bot token in GitHub or chat.
