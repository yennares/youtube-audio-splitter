# YouTube Audio Splitter

Python toolkit to download audio from YouTube videos as MP3 and automatically split multi-song videos into individual tracks using silence detection. Perfect for extracting individual songs from YouTube music compilations, jukeboxes, and playlists.

## Features

- **Download YouTube Audio** (`ytmp3.py`)
  - Convert YouTube videos to MP3 format
  - High-quality audio extraction (192kbps)
  - Automatic filename based on video title

- **Split Audio Files** (`splitmp3.py`)
  - Automatically detect silence between songs
  - Split large MP3 files into individual tracks
  - Fast processing using FFmpeg
  - Generate unique filenames for each track

## Requirements

- Python 3.6+
- FFmpeg (must be installed and accessible in PATH)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yennares/youtube-audio-splitter.git
cd youtube-audio-splitter
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required Python packages:
```bash
pip install -r requirements.txt
```

4. Install FFmpeg:
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`

## Usage

### Step 1: Download YouTube Audio

Run the `ytmp3.py` script to download audio from a YouTube video:

```bash
python ytmp3.py
```

You'll be prompted to enter a YouTube video URL:
```
Enter YouTube video URL: https://www.youtube.com/watch?v=example
```

The script will download the audio and save it as an MP3 file with the video's title.

### Step 2: Split Audio into Individual Songs

Run the `splitmp3.py` script to split the downloaded MP3 file:

```bash
python splitmp3.py
```

You'll be prompted to enter the path to the MP3 file:
```
Enter path to MP3 file: VideoTitle.mp3
```

The script will:
1. Detect silence segments in the audio
2. Split the file at silence points
3. Save individual songs to the `output_songs/` directory

## How It Works

### Audio Download
- Uses `yt-dlp` to extract the best available audio from YouTube videos
- Converts to MP3 format at 192kbps quality
- Preserves original video title as filename

### Audio Splitting
- Uses FFmpeg's `silencedetect` filter to identify quiet sections
- Default settings: `-30dB` noise threshold, `1` second minimum silence duration
- Splits audio at detected silence points using `pydub`
- Generates unique filenames with UUID to avoid conflicts

## Customization

You can adjust the silence detection parameters in `splitmp3.py` (line 13):

```python
"-af", "silencedetect=noise=-30dB:d=1",
```

- `noise=-30dB`: Adjust threshold (lower = more sensitive)
- `d=1`: Minimum silence duration in seconds

## Output

- Downloaded MP3 files are saved in the current directory
- Split songs are saved in `output_songs/` directory with names like `song_1_a3b4c5d6.mp3`

## Limitations

- Silence detection may not work perfectly for all audio files
- Results depend on audio quality and silence between songs
- Manual adjustment of silence parameters may be needed for optimal results

## License

MIT License - feel free to use and modify as needed.

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - YouTube download functionality
- [pydub](https://github.com/jiaaro/pydub) - Audio manipulation
- [FFmpeg](https://ffmpeg.org/) - Audio processing and silence detection
