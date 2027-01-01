# The Adventures of Peach & Potato

A choose-your-own-adventure storybook for young children (about 5–6, tablet first).
A peach and her little sister, a potato, dress up, pick what their castle is made of,
and go on adventures where every choice is a different way of helping someone.

## What is here

| Folder | What it is |
| --- | --- |
| `story/` | The playable story page: 3D scenes, narration, word highlighting, choice cards. Open `story/index.html`. |
| `docs/story-bible.md` | Full stories, page layouts, costumes and build order for all four adventures. |
| `art-test/` | Earlier character and Candy Island art test. |
| `narrator-voices/` | The narrator voice comparison page. |
| `text-draft/` | The first words-only draft of the story. |
| `tools/tts/` | Scripts that recorded the narration with Kokoro TTS (Nicole + Heart blend). |

## Running it

The pages are plain HTML with no build step. Serve the folder and open it in a browser:

```
cd story && python3 -m http.server 8000
```

then visit http://localhost:8000. The page loads three.js from a CDN, so it needs an internet connection.

## Re-recording narration

The scripts in `tools/tts/` need `kokoro-onnx`, `soundfile`, `numpy` and `ffmpeg`, plus the
Kokoro model files `kokoro-v1.0.onnx` and `voices-v1.0.bin` (saved next to the scripts as
`kokoro.onnx` and `voices.bin`). They write mp3 files and a `clips.json` of word timings,
which is pasted into `story/index.html` as `CLIPS`.
