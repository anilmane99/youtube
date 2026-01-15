# YouTube Downloader - Complete User Guide

## Table of Contents

1. [Getting Started](#getting-started)
2. [Installation Guide](#installation-guide)
3. [Basic Usage](#basic-usage)
4. [Advanced Usage](#advanced-usage)
5. [Understanding Quality Options](#understanding-quality-options)
6. [Audio Downloads](#audio-downloads)
7. [Tips & Best Practices](#tips--best-practices)
8. [Troubleshooting](#troubleshooting)
9. [FAQ](#faq)

---

## Getting Started

### What You Need

Before you begin, make sure you have:

- ✅ Python 3.10 or higher installed
- ✅ Internet connection
- ✅ FFmpeg installed (for video processing)
- ✅ Basic command line knowledge

### What This Tool Does

This YouTube downloader allows you to:

- Download YouTube videos in various quality levels
- Extract audio from videos as MP3 files
- Save videos to custom directories
- See download progress in real-time
- Get video information before downloading

---

## Installation Guide

### Step 1: Install Python

**Check if Python is installed:**
```bash
python3 --version
```

If you see `Python 3.10.x` or higher, you're good to go!

**If not installed:**
- **macOS:** `brew install python3`
- **Ubuntu/Debian:** `sudo apt install python3`
- **Windows:** Download from [python.org](https://www.python.org/downloads/)

### Step 2: Install FFmpeg

FFmpeg is required for processing videos.

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows (using Chocolatey):**
```bash
choco install ffmpeg
```

**Windows (manual):**
1. Download from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to your PATH

**Verify installation:**
```bash
ffmpeg -version
```

### Step 3: Install Python Dependencies

Navigate to the youtube directory and run:

```bash
pip install -r requirements_youtube.txt
```

Or install directly:
```bash
pip install yt-dlp
```

### Step 4: Test Installation

Run this command to verify everything works:

```bash
python youtube_downloader.py --help
```

You should see the help message with all available options.

---

## Basic Usage

### Your First Download

Let's download a video! Copy any YouTube video URL and run:

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

**Example:**
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

### What Happens Next?

1. **Video Information Display:**
   ```
   Title: Rick Astley - Never Gonna Give You Up
   Duration: 3:33
   Uploader: Rick Astley
   ```

2. **Download Progress:**
   ```
   Progress: 45% | Speed: 5.2MB/s | ETA: 00:15
   ```

3. **Completion:**
   ```
   ✓ Download completed successfully!
   File: Rick Astley - Never Gonna Give You Up.mp4
   Size: 45.23 MB
   ```

4. **Find Your Video:**
   - Look in the `downloads/` folder
   - The file will be named after the video title

---

## Advanced Usage

### Choosing Video Quality

#### Best Quality (Default)
Downloads the highest quality available:
```bash
python youtube_downloader.py "URL"
```

#### 720p HD
Good balance between quality and file size:
```bash
python youtube_downloader.py "URL" --quality 720p
```

#### 1080p Full HD
High quality, larger file size:
```bash
python youtube_downloader.py "URL" --quality 1080p
```

#### 4K Ultra HD
Maximum quality, very large files:
```bash
python youtube_downloader.py "URL" --quality 4k
```

#### Lowest Quality
Smallest file size:
```bash
python youtube_downloader.py "URL" --quality worst
```

### Custom Output Directory

Save videos to a specific folder:

```bash
python youtube_downloader.py "URL" --output ~/Videos/YouTube
```

**Examples:**
```bash
# Save to Desktop
python youtube_downloader.py "URL" --output ~/Desktop/Videos

# Save to external drive
python youtube_downloader.py "URL" --output /Volumes/MyDrive/Videos

# Create organized folders
python youtube_downloader.py "URL" --output downloads/music_videos
```

### Download Audio Only

Extract audio as MP3:

```bash
python youtube_downloader.py "URL" --audio-only
```

**Audio specifications:**
- Format: MP3
- Bitrate: 192kbps
- Quality: High

### Combining Options

You can combine multiple options:

```bash
python youtube_downloader.py "URL" \
  --quality 1080p \
  --output ~/Videos/Tutorials
```

```bash
python youtube_downloader.py "URL" \
  --audio-only \
  --output ~/Music/YouTube
```

---

## Understanding Quality Options

### Quality Comparison Table

| Quality | Resolution | Bitrate | File Size (10 min) | Best For |
|---------|-----------|---------|-------------------|----------|
| 4K | 3840x2160 | ~50 Mbps | 2-4 GB | Large screens, archiving |
| 1080p | 1920x1080 | ~8 Mbps | 300-600 MB | Most viewing, good quality |
| 720p | 1280x720 | ~5 Mbps | 150-300 MB | Mobile, saving space |
| worst | Varies | ~1 Mbps | 50-100 MB | Slow connections |

### Which Quality Should I Choose?

**Choose 4K if:**
- You have a 4K display
- You want maximum quality
- Storage space isn't a concern
- You have fast internet

**Choose 1080p if:**
- You want great quality
- You have a Full HD display
- You have decent storage space
- Standard use case

**Choose 720p if:**
- You're watching on mobile
- You want to save storage space
- You have limited bandwidth
- You're downloading many videos

**Choose worst if:**
- You have very slow internet
- Storage is extremely limited
- Quality doesn't matter

---

## Audio Downloads

### Basic Audio Download

```bash
python youtube_downloader.py "URL" --audio-only
```

### Audio Quality

The script automatically:
- Selects the best audio quality available
- Converts to MP3 format
- Sets bitrate to 192kbps (high quality)
- Removes video data

### Use Cases for Audio Downloads

- **Music:** Download songs to listen offline
- **Podcasts:** Save podcast episodes
- **Audiobooks:** Download educational content
- **Lectures:** Save audio from educational videos

### Audio File Sizes

Typical MP3 file sizes (192kbps):
- 3 minute song: ~5 MB
- 10 minute video: ~15 MB
- 1 hour lecture: ~90 MB

---

## Tips & Best Practices

### 1. Always Use Quotes Around URLs

❌ **Wrong:**
```bash
python youtube_downloader.py https://www.youtube.com/watch?v=VIDEO_ID
```

✅ **Correct:**
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### 2. Organize Your Downloads

Create folders for different types of content:

```bash
# Music videos
python youtube_downloader.py "URL" --output downloads/music

# Tutorials
python youtube_downloader.py "URL" --output downloads/tutorials

# Entertainment
python youtube_downloader.py "URL" --output downloads/entertainment
```

### 3. Check Available Space

Before downloading 4K videos, check your disk space:

```bash
# macOS/Linux
df -h

# Windows
dir
```

### 4. Download During Off-Peak Hours

For faster downloads:
- Early morning (2-6 AM)
- Late night (11 PM - 2 AM)
- Avoid peak hours (6-10 PM)

### 5. Use Appropriate Quality

Don't download 4K if you'll watch on a phone:
- Phone: 720p is plenty
- Laptop: 1080p is ideal
- 4K TV: Go for 4K

### 6. Batch Downloads

Create a script for multiple downloads:

```bash
#!/bin/bash
# download_list.sh

python youtube_downloader.py "URL1" --quality 1080p
python youtube_downloader.py "URL2" --quality 1080p
python youtube_downloader.py "URL3" --quality 1080p
```

Run with:
```bash
bash download_list.sh
```

---

## Troubleshooting

### Problem: "yt-dlp is not installed"

**Solution:**
```bash
pip install yt-dlp
```

If that doesn't work:
```bash
pip3 install yt-dlp
```

Or with user flag:
```bash
pip install --user yt-dlp
```

### Problem: Video Won't Play

**Symptoms:**
- File downloads but won't open
- "File not compatible" error
- QuickTime Player can't open it

**Cause:** FFmpeg is not installed

**Solution:**
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Verify
ffmpeg -version
```

### Problem: "Unsupported URL"

**Cause:** URL is malformed or escaped incorrectly

**Solution:**
1. Copy URL directly from browser
2. Wrap in quotes: `"URL"`
3. Remove any backslashes

**Example:**
```bash
# Wrong
python youtube_downloader.py https://www.youtube.com/watch\?v\=VIDEO_ID

# Correct
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Problem: Download is Very Slow

**Possible causes:**
- Slow internet connection
- YouTube throttling
- Peak usage times
- ISP throttling

**Solutions:**
1. Try lower quality: `--quality 720p`
2. Download at different time
3. Check internet speed: [fast.com](https://fast.com)
4. Restart router

### Problem: "Video Unavailable"

**Possible causes:**
- Video is private
- Video is deleted
- Region restrictions
- Age restrictions

**Solutions:**
1. Check if video plays in browser
2. Try with VPN if region-restricted
3. Verify URL is correct

### Problem: Permission Denied

**Cause:** No write permission to output directory

**Solution:**
```bash
# Create directory with proper permissions
mkdir -p downloads
chmod 755 downloads

# Or use a different directory
python youtube_downloader.py "URL" --output ~/Downloads
```

### Problem: Python Version Error

**Cause:** Python version is too old (< 3.10)

**Solution:**
```bash
# Check version
python3 --version

# Update Python
# macOS
brew upgrade python3

# Ubuntu/Debian
sudo apt update
sudo apt upgrade python3
```

---

## FAQ

### Q: Is this legal?

**A:** Downloading videos for personal use is generally acceptable, but you should:
- Respect copyright laws
- Follow YouTube's Terms of Service
- Only download content you have permission to download
- Not redistribute downloaded content

### Q: Can I download entire playlists?

**A:** The current version downloads single videos. For playlists, you would need to download each video individually or modify the script.

### Q: What's the maximum video length I can download?

**A:** There's no hard limit, but very long videos (>2 hours) in 4K can be several GB in size.

### Q: Can I download age-restricted videos?

**A:** Age-restricted videos may require authentication, which this basic script doesn't support.

### Q: Why is the file size different from what YouTube shows?

**A:** YouTube's displayed size is approximate. Actual size depends on:
- Chosen quality
- Video codec
- Audio codec
- Compression settings

### Q: Can I pause and resume downloads?

**A:** The current version doesn't support resume. If interrupted, you'll need to restart the download.

### Q: Does this work with other video sites?

**A:** yt-dlp supports many sites, but this script is optimized for YouTube. It may work with other sites but isn't guaranteed.

### Q: How do I update the script?

**A:** Update yt-dlp to get the latest features:
```bash
pip install --upgrade yt-dlp
```

### Q: Can I download private videos?

**A:** No, you need to be logged in to access private videos, which this script doesn't support.

### Q: What if the video has subtitles?

**A:** The current version doesn't download subtitles. You can modify the script to include them if needed.

---

## Need More Help?

If you're still having issues:

1. **Check the main README:** See [README.md](README.md)
2. **Review error messages:** They often contain helpful information
3. **Update dependencies:** `pip install --upgrade yt-dlp`
4. **Check FFmpeg:** `ffmpeg -version`
5. **Open an issue:** Report bugs on GitHub

---

**Happy Downloading! 🎉**

*Last updated: January 2026*
