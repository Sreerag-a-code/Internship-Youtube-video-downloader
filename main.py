"""
YouTube Video Downloader - A beginner-friendly tool to download videos and audio from YouTube.

This script helps you download YouTube content in either video or audio format.
It handles all the complex operations while keeping the user experience simple.
"""

import os
from pathlib import Path
from urllib.parse import urlparse
import yt_dlp


def is_valid_youtube_url(url):
    """
    Validate if the entered URL is a valid YouTube URL.
    
    Args:
        url (str): The URL to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    # Check if the URL contains YouTube domain names
    if "youtube.com" in url or "youtu.be" in url:
        return True
    return False


def get_video_info(url):
    """
    Extract information about the YouTube video without downloading it.
    This helps show the user what they're about to download.
    
    Args:
        url (str): The YouTube URL
        
    Returns:
        dict: Information about the video (title, duration, etc.)
        
    Raises:
        Exception: If the video cannot be accessed
    """
    try:
        # Configure yt-dlp to just extract information
        ydl_opts = {
            'quiet': True,  # Don't print debug messages
            'no_warnings': True,  # Don't show warnings
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                'title': info.get('title', 'Unknown Title'),
                'duration': info.get('duration', 0),
                'uploader': info.get('uploader', 'Unknown Channel'),
            }
    except Exception as e:
        raise Exception(f"Could not access video. Error: {str(e)}")


def format_duration(seconds):
    """
    Convert seconds to a readable format (MM:SS or HH:MM:SS).
    
    Args:
        seconds (int): Duration in seconds
        
    Returns:
        str: Formatted duration
    """
    if seconds == 0:
        return "Unknown"
    
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    if hours > 0:
        return f"{hours}h {minutes}m {secs}s"
    else:
        return f"{minutes}m {secs}s"


def get_download_folder():
    """
    Ask the user where to save the downloaded file.
    If they don't specify, use the default Downloads folder.
    
    Returns:
        Path: The path where files will be saved
    """
    # Get the user's home directory
    home = Path.home()
    default_folder = home / "Downloads" / "YouTube Downloads"
    
    print(f"\nDefault download folder: {default_folder}")
    print("Press Enter to use the default folder, or type a custom path:")
    
    user_input = input(">>> ").strip()
    
    if user_input:
        # User provided a custom path
        custom_folder = Path(user_input)
        try:
            # Create the folder if it doesn't exist
            custom_folder.mkdir(parents=True, exist_ok=True)
            print(f"✓ Using folder: {custom_folder}")
            return custom_folder
        except Exception as e:
            print(f"✗ Could not access that folder: {e}")
            print(f"✓ Using default folder instead: {default_folder}")
    
    # Create default folder if it doesn't exist
    default_folder.mkdir(parents=True, exist_ok=True)
    return default_folder


def download_video(url, output_folder):
    """
    Download the YouTube video in the best quality available.
    
    Args:
        url (str): The YouTube URL
        output_folder (Path): Where to save the video
    """
    try:
        # Configure yt-dlp for video download
        ydl_opts = {
            'format': 'best',  # Get the best available format
            'outtmpl': str(output_folder / '%(title)s.%(ext)s'),  # File naming template
            'quiet': False,  # Show progress
            'no_warnings': False,
        }
        
        print("\n⏳ Downloading video (this may take a while)...")
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        print("\n✓ Video downloaded successfully!")
        
    except Exception as e:
        print(f"\n✗ Download failed: {str(e)}")


def download_audio(url, output_folder):
    """
    Download the YouTube video as an MP3 audio file.
    This extracts just the audio and converts it to MP3 format.
    
    Args:
        url (str): The YouTube URL
        output_folder (Path): Where to save the audio file
    """
    try:
        # Configure yt-dlp for audio download
        ydl_opts = {
            'format': 'bestaudio/best',  # Get the best audio available
            'postprocessors': [
                {
                    'key': 'FFmpegExtractAudio',
                    'audio_format': 'mp3',  # Convert to MP3
                    'audio_quality': '192',  # Quality in kbps
                    'preferffmpeg': True,
                }
            ],
            'outtmpl': str(output_folder / '%(title)s'),  # File naming template
            'quiet': False,  # Show progress
            'no_warnings': False,
        }
        
        print("\n⏳ Downloading audio (this may take a while)...")
        print("   (Note: First time use will need to download FFmpeg)")
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        print("\n✓ Audio downloaded successfully as MP3!")
        
    except Exception as e:
        print(f"\n✗ Download failed: {str(e)}")
        print("   Make sure FFmpeg is installed on your system.")


def display_welcome():
    """Display a welcome message and instructions."""
    print("\n" + "=" * 60)
    print("🎥 YouTube VIDEO DOWNLOADER")
    print("=" * 60)
    print("Download videos or audio from YouTube with ease!")
    print("=" * 60 + "\n")


def display_video_info(info):
    """Display information about the video to the user."""
    print(f"\n📺 Video Information:")
    print(f"   Title: {info['title']}")
    print(f"   Channel: {info['uploader']}")
    print(f"   Duration: {format_duration(info['duration'])}\n")


def get_download_choice():
    """
    Ask user whether they want to download video or audio.
    
    Returns:
        str: Either 'video' or 'audio'
    """
    print("What would you like to download?")
    print("1. Video (with audio)")
    print("2. Audio only (MP3 file)")
    
    while True:
        choice = input("\nEnter 1 or 2: ").strip()
        if choice == "1":
            return "video"
        elif choice == "2":
            return "audio"
        else:
            print("✗ Invalid choice. Please enter 1 or 2.")


def main():
    """
    Main function that runs the entire application.
    This is the entry point where everything comes together.
    """
    display_welcome()
    
    try:
        # Step 1: Get YouTube URL from user
        print("Paste a YouTube URL (or type 'quit' to exit):")
        url = input(">>> ").strip()
        
        # Allow user to exit
        if url.lower() == 'quit':
            print("\nGoodbye! 👋")
            return
        
        # Step 2: Validate the URL
        if not is_valid_youtube_url(url):
            print("✗ That doesn't look like a valid YouTube URL.")
            print("   Please make sure it contains 'youtube.com' or 'youtu.be'")
            return
        
        # Step 3: Get video information
        print("\n⏳ Fetching video information...")
        info = get_video_info(url)
        display_video_info(info)
        
        # Step 4: Ask what to download
        download_type = get_download_choice()
        
        # Step 5: Get output folder
        output_folder = get_download_folder()
        
        # Step 6: Download
        if download_type == "video":
            download_video(url, output_folder)
        else:
            download_audio(url, output_folder)
        
        print(f"\n✓ Files saved to: {output_folder}")
        print("\nThank you for using YouTube Video Downloader! 🎉\n")
        
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\n⚠ Download cancelled by user.")
    except Exception as e:
        print(f"\n✗ An error occurred: {str(e)}")
        print("   Please try again or check the URL.")


if __name__ == "__main__":
    # This ensures the main function only runs when you run this file directly
    main()
