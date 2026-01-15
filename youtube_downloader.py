#!/usr/bin/env python3
"""
YouTube Video Downloader
Downloads videos from YouTube using yt-dlp
"""

import os
import sys
from pathlib import Path


def download_video(url, output_path="downloads", quality="best"):
    """
    Download a YouTube video
    
    Args:
        url: YouTube video URL
        output_path: Directory to save the video (default: downloads)
        quality: Video quality - 'best', 'worst', '720p', '1080p', etc.
    """
    try:
        import yt_dlp
    except ImportError:
        print("Error: yt-dlp is not installed.")
        print("Install it with: pip install yt-dlp")
        sys.exit(1)
    
    # Clean up URL - remove escape characters
    url = url.replace('\\', '')
    
    # Create output directory if it doesn't exist
    Path(output_path).mkdir(parents=True, exist_ok=True)
    
    # Configure download options
    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'progress_hooks': [progress_hook],
        'merge_output_format': 'mp4',
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'prefer_ffmpeg': True,
        'keepvideo': False,
        'nocheckcertificate': True,
    }
    
    # Adjust format based on quality preference
    if quality == 'best':
        # Download best single file format (no merging needed)
        ydl_opts['format'] = 'best[ext=mp4]/best'
    elif quality == 'worst':
        ydl_opts['format'] = 'worst[ext=mp4]/worst'
    elif quality == '720p':
        ydl_opts['format'] = 'best[height<=720][ext=mp4]/best[height<=720]'
    elif quality == '1080p':
        ydl_opts['format'] = 'best[height<=1080][ext=mp4]/best[height<=1080]'
    elif quality == '4k':
        ydl_opts['format'] = 'best[height<=2160][ext=mp4]/best[height<=2160]'
    
    print(f"\n{'='*60}")
    print(f"YouTube Video Downloader")
    print(f"{'='*60}")
    print(f"URL: {url}")
    print(f"Quality: {quality}")
    print(f"Output: {output_path}/")
    print(f"{'='*60}\n")
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Get video info
            info = ydl.extract_info(url, download=False)
            print(f"Title: {info.get('title', 'Unknown')}")
            print(f"Duration: {info.get('duration', 0) // 60}:{info.get('duration', 0) % 60:02d}")
            print(f"Uploader: {info.get('uploader', 'Unknown')}\n")
            
            # Download the video
            print("Downloading...\n")
            ydl.download([url])
            
            # Verify the download
            downloaded_file = Path(output_path) / f"{info.get('title', 'video')}.mp4"
            if downloaded_file.exists():
                file_size = downloaded_file.stat().st_size / (1024 * 1024)  # MB
                print(f"\n{'='*60}")
                print(f"✓ Download completed successfully!")
                print(f"File: {downloaded_file.name}")
                print(f"Size: {file_size:.2f} MB")
                print(f"{'='*60}\n")
            else:
                print(f"\n⚠ Warning: Could not verify downloaded file")
                print(f"Check the {output_path}/ directory\n")
            
    except Exception as e:
        print(f"\n✗ Error downloading video: {str(e)}\n")
        sys.exit(1)


def progress_hook(d):
    """Display download progress"""
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', 'N/A')
        speed = d.get('_speed_str', 'N/A')
        eta = d.get('_eta_str', 'N/A')
        print(f"\rProgress: {percent} | Speed: {speed} | ETA: {eta}", end='', flush=True)
    elif d['status'] == 'finished':
        print(f"\n\nDownload finished, processing...")


def download_audio_only(url, output_path="downloads"):
    """
    Download only audio from YouTube video (MP3)
    
    Args:
        url: YouTube video URL
        output_path: Directory to save the audio (default: downloads)
    """
    try:
        import yt_dlp
    except ImportError:
        print("Error: yt-dlp is not installed.")
        print("Install it with: pip install yt-dlp")
        sys.exit(1)
    
    # Clean up URL - remove escape characters
    url = url.replace('\\', '')
    
    # Create output directory if it doesn't exist
    Path(output_path).mkdir(parents=True, exist_ok=True)
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'progress_hooks': [progress_hook],
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    
    print(f"\n{'='*60}")
    print(f"YouTube Audio Downloader")
    print(f"{'='*60}")
    print(f"URL: {url}")
    print(f"Format: MP3")
    print(f"Output: {output_path}/")
    print(f"{'='*60}\n")
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            print(f"Title: {info.get('title', 'Unknown')}")
            print(f"Duration: {info.get('duration', 0) // 60}:{info.get('duration', 0) % 60:02d}\n")
            
            print("Downloading audio...\n")
            ydl.download([url])
            
            print(f"\n{'='*60}")
            print(f"✓ Audio download completed successfully!")
            print(f"{'='*60}\n")
            
    except Exception as e:
        print(f"\n✗ Error downloading audio: {str(e)}\n")
        sys.exit(1)


def main():
    """Main function with CLI interface"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Download YouTube videos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Download best quality video
  python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
  
  # Download 720p video
  python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --quality 720p
  
  # Download audio only (MP3)
  python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --audio-only
  
  # Custom output directory
  python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --output my_videos
        """
    )
    
    parser.add_argument('url', help='YouTube video URL')
    parser.add_argument('--output', '-o', default='downloads',
                       help='Output directory (default: downloads)')
    parser.add_argument('--quality', '-q', 
                       choices=['best', 'worst', '720p', '1080p', '4k'],
                       default='best',
                       help='Video quality (default: best)')
    parser.add_argument('--audio-only', '-a', action='store_true',
                       help='Download audio only (MP3)')
    
    args = parser.parse_args()
    
    if args.audio_only:
        download_audio_only(args.url, args.output)
    else:
        download_video(args.url, args.output, args.quality)


if __name__ == '__main__':
    main()
