# YouTube Video Downloader
intern id:-CITS2715
## 📌 Overview

**YouTube Video Downloader** is a Python application that makes it easy for anyone to download videos or audio from YouTube. Whether you want to save a full video or just extract the audio as an MP3 file, this tool handles it all with a simple, beginner-friendly interface.

### What This Project Does
- Downloads YouTube videos in the best available quality
- Extracts audio from videos and saves as MP3 files
- Validates YouTube URLs before processing
- Shows video information (title, channel, duration) before downloading
- Saves files to your Downloads folder (or a custom location)
- Handles errors gracefully with helpful messages

---

## ✨ Features

- ✅ **Simple URL Input** - Just paste a YouTube link, that's it!
- ✅ **Download Options** - Choose between video or audio (MP3)
- ✅ **Video Preview** - See video title, channel, and duration before downloading
- ✅ **Custom Output** - Save to your Downloads folder or specify a custom location
- ✅ **Beginner-Friendly** - Clear prompts and helpful error messages
- ✅ **Error Handling** - Gracefully handles invalid URLs and network issues
- ✅ **Progress Tracking** - See download progress in real-time

---

## 🛠️ Technologies Used

- **Python** - Programming language
- **yt-dlp** - Downloads YouTube content
- **FFmpeg** - Converts audio to MP3 format
- **pathlib** - Handles file paths across different operating systems

---

## 📂 Project Structure

```
YouTube Video Downloader/
│
├── main.py                 # Main application code
├── requirements.txt        # List of dependencies to install
├── .gitignore             # Files to ignore in Git
└── README.md              # This file
```

**What each file does:**
- `main.py` - Contains all the code for the downloader
- `requirements.txt` - Lists the Python packages needed (yt-dlp)
- `.gitignore` - Tells Git which files to ignore (like __pycache__, .DS_Store, etc.)
- `README.md` - Documentation (what you're reading now)

---

## 💻 Installation

### Prerequisites
Before you start, make sure you have:
- **Python 3.7 or higher** - [Download here](https://www.python.org/downloads/)
- **FFmpeg** - Needed for MP3 conversion (see below)

### Step 1: Install FFmpeg

#### Windows:
1. Download FFmpeg from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract the zip file
3. Add FFmpeg to your system PATH:
   - Right-click "This PC" → Properties
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Under "System variables", click "Path" → Edit
   - Click "New" and paste the path to FFmpeg's `bin` folder
   - Click OK

Or use a package manager:
```bash
# Using Chocolatey (if installed)
choco install ffmpeg

# Using Winget
winget install FFmpeg
```

#### macOS:
```bash
# Using Homebrew
brew install ffmpeg
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt-get install ffmpeg
```

### Step 2: Clone or Download This Project

#### Option A: Clone using Git (if you have Git installed)
```bash
git clone https://github.com/YOUR_USERNAME/youtube-video-downloader.git
cd youtube-video-downloader
```

#### Option B: Download as ZIP
1. Click the green "Code" button on GitHub
2. Click "Download ZIP"
3. Extract the ZIP file
4. Open a terminal/command prompt in that folder

### Step 3: Install Python Dependencies

```bash
# Install the required Python packages
pip install -r requirements.txt
```

That's it! You're ready to use the downloader.

---

## 🚀 How to Run

### On Windows:
```bash
python main.py
```

### On macOS/Linux:
```bash
python3 main.py
```

### What Happens Next:
1. The program will show a welcome message
2. Paste a YouTube URL (like: https://www.youtube.com/watch?v=dQw4w9WgXcQ)
3. The program will fetch the video information
4. Choose whether you want the video or audio
5. Choose where to save it (or press Enter for default)
6. The download starts!

---

## 📋 Example Usage

```
============================================================
🎥 YouTube VIDEO DOWNLOADER
============================================================
Download videos or audio from YouTube with ease!
============================================================

Paste a YouTube URL (or type 'quit' to exit):
>>> https://www.youtube.com/watch?v=dQw4w9WgXcQ

⏳ Fetching video information...

📺 Video Information:
   Title: Rick Astley - Never Gonna Give You Up
   Channel: Rick Astley
   Duration: 3m 32s

What would you like to download?
1. Video (with audio)
2. Audio only (MP3 file)

Enter 1 or 2: 2

Default download folder: C:\Users\YourName\Downloads\YouTube Downloads
Press Enter to use the default folder, or type a custom path:
>>>

⏳ Downloading audio (this may take a while)...
   (Note: First time use will need to download FFmpeg)

✓ Audio downloaded successfully as MP3!

✓ Files saved to: C:\Users\YourName\Downloads\YouTube Downloads

Thank you for using YouTube Video Downloader! 🎉
```

---

## 📚 Understanding the Code

### Main Components:

1. **`is_valid_youtube_url(url)`** - Checks if the URL is from YouTube
2. **`get_video_info(url)`** - Gets video title, channel, duration without downloading
3. **`display_video_info(info)`** - Shows the information in a nice format
4. **`get_download_choice()`** - Asks user if they want video or audio
5. **`get_download_folder()`** - Asks user where to save files
6. **`download_video(url, folder)`** - Downloads the full video
7. **`download_audio(url, folder)`** - Extracts audio and converts to MP3
8. **`main()`** - Brings everything together

Each function has a specific job, making the code easy to understand and modify.

---

## ⚙️ Important Notes

### About yt-dlp
- **yt-dlp** is a maintained fork of youtube-dl that works reliably with YouTube's frequent updates
- It automatically handles YouTube's changes so you don't have to update constantly
- It's open-source and free to use

### About FFmpeg
- **FFmpeg** is required to convert audio to MP3 format
- If you skip FFmpeg installation, video downloads will still work, but audio-to-MP3 conversion will fail
- Download instructions are provided above for Windows, macOS, and Linux

### Why These Tools?
- **yt-dlp** - Best tool for YouTube downloads; actively maintained
- **FFmpeg** - Industry standard for audio/video conversion
- **pathlib** - Makes file paths work correctly on Windows, macOS, and Linux
- **Python** - Simple, beginner-friendly, cross-platform

### Troubleshooting

**Q: "FFmpeg not found" error**
A: You haven't installed FFmpeg yet. See the installation section above.

**Q: "Invalid YouTube URL"**
A: Make sure the URL contains `youtube.com` or `youtu.be`. Short URLs like `https://youtu.be/VIDEO_ID` work fine.

**Q: Download is very slow**
A: This is normal! YouTube videos can be large. It depends on:
   - Your internet speed
   - Video quality/resolution
   - Your disk speed

**Q: Can I download from other websites?**
A: yt-dlp supports 1000+ websites! Try it with Vimeo, TikTok, Instagram, etc. Just replace the YouTube URL.

---

## 🌟 Future Scope

Here are ideas to expand this project:

### Easy Additions:
- [ ] Add batch downloading (download multiple videos at once)
- [ ] Let users choose video quality (720p, 1080p, etc.)
- [ ] Add a log file that tracks all downloads
- [ ] Add option to download subtitles along with video

### Medium Difficulty:
- [ ] Create a simple GUI with Tkinter (Python's built-in GUI library)
- [ ] Add a download history/manager
- [ ] Implement playlist downloading
- [ ] Add pause/resume functionality

### Advanced Features:
- [ ] Create a web interface with Flask
- [ ] Add a database to track downloads
- [ ] Create a desktop app (using PyQt5)
- [ ] Build a REST API for other applications to use

---

## 📝 License

This project is open source and available for anyone to use and modify. No special license required.

---

## 🤝 Contributing

This is a beginner project, so contributions are welcome! If you want to:
- Add features
- Fix bugs
- Improve documentation
- Add support for more languages

Feel free to fork and submit pull requests!

---

## 👨‍💻 About This Project

This project was created as a learning resource for beginners. It demonstrates:
- How to structure a Python project
- How to use third-party libraries (yt-dlp)
- How to handle errors gracefully
- How to create a command-line user interface
- How to prepare a project for GitHub
- Best practices in code organization and documentation

Perfect for beginners who want to build something practical and real-world!

---

## ❓ FAQ

**Q: Is this legal?**
A: Yes! Downloading videos for personal use is legal in most countries. Always respect copyright and terms of service.

**Q: Can I use this commercially?**
A: This tool is for personal, non-commercial use. Always check the video's usage rights.

**Q: What formats can I download?**
A: Video downloads come in MP4 format. Audio downloads are in MP3 format. Both are widely compatible.

**Q: Can I modify this code?**
A: Absolutely! That's the whole point. Modify, experiment, and learn!

**Q: How do I update yt-dlp?**
A: YouTube frequently changes their website, and yt-dlp is regularly updated to keep working. To update:
```bash
pip install --upgrade yt-dlp
```

---

## 🎓 Learning Resources

Want to learn more? Check out these resources:

- **Python Basics**: [Python.org Tutorials](https://docs.python.org/3/tutorial/)
- **Git & GitHub**: [GitHub Learning Lab](https://lab.github.com/)
- **File Handling**: [Python pathlib Documentation](https://docs.python.org/3/library/pathlib.html)
- **Command Line**: [Command Line Basics](https://www.codecademy.com/learn/learn-the-command-line)

---

**Happy downloading! 🎥🎵**

---

*Last Updated: June 2026*
*Maintained by: Your Name*
