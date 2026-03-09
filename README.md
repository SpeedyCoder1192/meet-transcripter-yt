# Subtitles Exporter for Google Meet

A (hopefully) clean way to rip subtitles from a Google Meet call and turn them into an .srt file.

## What it does (mostly)
- It waits 0.35s for the speaker to finish their sentence before writing to the SRT file. No duplicate/weird stuttered lines.
- I made this to work with YouTube, but it's an SRT file, so...
- Uses my wonderful theme which you can see on my [website](https://speedycoder1192.qzz.io) :D

## Get it Running

1. **Clone the repo:**
git clone https://github.com/SpeedyCoder1192/meet-transcripter-yt.git
cd meet-transcripter-yt

2. **Dependencies:**
```bash
pip install flask flask-socketio playwright
playwright install chromium
```

3. **Start it:**
```bash
python app.py
```
Head over to http://localhost:5000.

## 📝 Quick Note
Make sure you actually click the [CC] button in the Meet window once it pops up. If the captions aren't on the screen, the script can't see them!