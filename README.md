# JARVIS Season 01 — Viral Facts & Knowledge

This project creates original bilingual Bangla + English animated explainer Shorts.
The visual style is original 2D vector animation: a talking guide character, changing
backgrounds, scene titles, bilingual captions and voice narration. It does not copy
the reference video's characters, branding, script or artwork.

## Important workflow
1. GitHub Actions runs daily at 6:00 PM Bangladesh time, or manually.
2. It reads science/news RSS feeds, asks Groq to draft a five-scene bilingual episode,
   creates Bangla + English voice, then renders an MP4.
3. The preview is saved as a GitHub Actions artifact. Review it and check every source.
4. Upload is a separate manually started workflow. It waits for approval through the
   GitHub Environment named `youtube-approval`, then uploads as **private**.
5. Change privacy to public only after reviewing the video in YouTube Studio.

AI-generated claims can still be wrong. RSS headlines are discovery inputs, not proof.
Check the linked sources before approving upload.

## Termux setup
```bash
pkg update -y && pkg upgrade -y
pkg install -y git nodejs-lts python ffmpeg
git clone https://github.com/mahedulislam980230-art/JARVIS-Season-01.git
cd JARVIS-Season-01
npm install
pip install -r requirements.txt
```
Termux is used to edit/manage the project. Rendering is configured on GitHub's Linux
runner because Remotion/Chromium rendering can be unreliable on Android Termux.

## GitHub setup
- Add `GROQ_API_KEY` under Settings → Secrets and variables → Actions → New repository secret.
- Optional repository variable `LLM_MODEL`: `llama-3.3-70b-versatile`.
- Enable Actions, then run **JARVIS Season 01 - Generate Preview**.
- The schedule is 12:00 UTC = 6:00 PM Bangladesh time. GitHub scheduled jobs can be delayed.

## Approval gate and YouTube
Create a GitHub Environment called `youtube-approval` under Settings → Environments.
Enable required reviewers if that feature is available on your repository/plan.
Add environment secrets `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, and `YT_REFRESH_TOKEN`.
The upload workflow is manual and uploads privately. You must first configure YouTube
Data API OAuth credentials and a refresh token. Never commit secrets to this repository.

## Current limitations
- This is a runnable starter engine, not a guarantee of unlimited free API usage.
- Groq rate limits and model availability can change.
- The current character is vector-based and animated; it is a first production baseline,
  not studio-grade frame-by-frame character animation.
- Source collection is RSS-based. Review sources and facts before approving publication.
- No upload occurs during the generation workflow.
