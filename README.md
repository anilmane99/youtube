# YouTube Video Downloader

A simple, powerful Python script to download YouTube videos and audio with ease.

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## ✨ Features

- 📹 Download videos in multiple quality options (720p, 1080p, 4K, or best available)
- 🎵 Extract audio only as MP3
- 📊 Real-time progress tracking with speed and ETA
- 🎯 Simple command-line interface
- 🔄 Automatic format conversion to MP4
- 📁 Custom output directory support
- ℹ️ Display video information before downloading

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- FFmpeg (for video processing)

### Installation

1. **Clone or download this repository**

```bash
git clone <your-repo-url>
cd youtube
```

2. **Install Python dependencies**

```bash
pip install -r requirements_youtube.txt
```

3. **Install FFmpeg**

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) or use:
```bash
choco install ffmpeg
```

### Basic Usage

**Download a video (best quality):**
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

**Download specific quality:**
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --quality 720p
```

**Download audio only (MP3):**
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --audio-only
```

## 📖 User Guide

### Command Line Options

```
usage: youtube_downloader.py [-h] [--output OUTPUT] [--quality {best,worst,720p,1080p,4k}] [--audio-only] url

positional arguments:
  url                   YouTube video URL

optional arguments:
  -h, --help            show this help message and exit
  --output OUTPUT, -o OUTPUT
                        Output directory (default: downloads)
  --quality {best,worst,720p,1080p,4k}, -q {best,worst,720p,1080p,4k}
                        Video quality (default: best)
  --audio-only, -a      Download audio only (MP3)
```

### Examples

#### 1. Download Best Quality Video

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Output:
```
============================================================
YouTube Video Downloader
============================================================
URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ
Quality: best
Output: downloads/
============================================================

Title: Rick Astley - Never Gonna Give You Up
Duration: 3:33
Uploader: Rick Astley

Downloading...

Progress: 100% | Speed: 5.2MB/s | ETA: 00:00

Download finished, processing...

============================================================
✓ Download completed successfully!
File: Rick Astley - Never Gonna Give You Up.mp4
Size: 45.23 MB
============================================================
```

#### 2. Download 720p Video

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --quality 720p
```

#### 3. Download 1080p Video

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --quality 1080p
```

#### 4. Download 4K Video

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --quality 4k
```

#### 5. Download Audio Only (MP3)

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --audio-only
```

This will download the audio and convert it to MP3 format (192kbps).

#### 6. Custom Output Directory

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --output my_videos
```

Videos will be saved to `my_videos/` instead of the default `downloads/` directory.

#### 7. Combine Options

```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" \
  --quality 1080p \
  --output ~/Videos/YouTube
```

### Quality Options Explained

| Quality | Description | Typical File Size |
|---------|-------------|-------------------|
| `best` | Highest quality available | Varies (usually 1080p or higher) |
| `1080p` | Full HD (1920x1080) | 100-300 MB for 10 min video |
| `720p` | HD (1280x720) | 50-150 MB for 10 min video |
| `worst` | Lowest quality available | Smallest file size |
| `4k` | Ultra HD (3840x2160) | 500MB-2GB for 10 min video |

### Audio Download

When using `--audio-only`, the script will:
1. Download the best audio quality available
2. Convert it to MP3 format
3. Set bitrate to 192kbps
4. Save with `.mp3` extension

## 🔧 Troubleshooting

### Issue: "yt-dlp is not installed"

**Solution:**
```bash
pip install yt-dlp
```

### Issue: Video won't play / "File not compatible"

**Cause:** FFmpeg is not installed or not in PATH

**Solution:**
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
choco install ffmpeg
```

### Issue: "Unsupported URL" or URL parsing errors

**Solution:** Make sure to wrap the URL in quotes:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Issue: Download is very slow

**Possible causes:**
- Your internet connection
- YouTube throttling
- Peak usage times

**Tips:**
- Try downloading at different times
- Check your internet speed
- Consider downloading lower quality

### Issue: "ERROR: Video unavailable"

**Possible causes:**
- Video is private or deleted
- Video is region-restricted
- Age-restricted content

**Solution:**
- Verify the video URL in your browser
- Check if the video is accessible in your region

## 📝 Notes

- Downloaded files are saved in the `downloads/` directory by default
- File names are automatically sanitized to be filesystem-safe
- The script shows video information before downloading
- Progress is displayed in real-time with speed and ETA
- Videos are automatically converted to MP4 format for maximum compatibility

## ⚖️ Legal Notice

This tool is for personal use only. Please respect copyright laws and YouTube's Terms of Service. Only download videos you have permission to download.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🙏 Acknowledgments

- Built with [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- Uses [FFmpeg](https://ffmpeg.org/) for video processing

## 📞 Support

If you encounter any issues or have questions:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review the [User Guide](#-user-guide)
3. Open an issue on GitHub

---

**Happy Downloading! 🎉**
