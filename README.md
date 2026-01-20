# Video Trimmer 

A simple Python command-line tool to trim and cut video files with ease.

## Features

-  Trim videos by specifying start and end times
-  Support for multiple time formats (seconds or minutes:seconds)
-  Interactive user-friendly interface
-  Preserves video and audio quality
-  Automatic output file naming
-  Progress tracking during processing

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Bishuthapa/video-trimmer.git
cd video-trimmer
```

2. (Optional) Create a virtual environment:
```bash
python -m venv venv

# On Windows
.\venv\Scripts\activate

# On Mac/Linux
source venv/bin/activate
```

3. Install required dependencies:
```bash
pip install moviepy==1.0.3
```

## Usage

### Interactive Mode (Recommended)

Run the script and follow the prompts:

```bash
python video_trimmer.py
```

**Example interaction:**
```
==================================================
VIDEO TRIMMER
==================================================

Enter input video path: myvideo.mp4
Enter output video path (or press Enter for default): 

Time format:
1. Seconds (e.g., 10.5)
2. Minutes:Seconds (e.g., 1:30)
Choose format (1 or 2): 2

Enter start time: 0:30
Enter end time: 2:15

Loading video: myvideo.mp4
Video duration: 300.00 seconds (5.00 minutes)
Trimming from 30.0s to 135.0s...
Saving to: myvideo_trimmed.mp4
✓ Video trimmed successfully!
```

### Programmatic Usage

You can also import and use the function in your own Python scripts:

```python
from video_trimmer import trim_video

# Trim using seconds
trim_video("input.mp4", "output.mp4", 10, 30)

# Trim using minutes:seconds format
trim_video("input.mp4", "output.mp4", (1, 30), (2, 45))
```

## Input Guidelines

- **Input video path**: Full path to your video file (e.g., `C:\Videos\myvideo.mp4` or `myvideo.mp4` if in the same folder)
- **Output video path**: 
  - Press Enter for automatic naming (adds `_trimmed` to filename)
  - Or provide a full path with filename (e.g., `C:\Videos\output.mp4`)
  - **Important**: Must be a complete file path ending in `.mp4`, not a folder path
- **Time formats**:
  - Seconds: `10.5` (10.5 seconds)
  - Minutes:Seconds: `1:30` (1 minute 30 seconds)

## Supported Video Formats

- MP4
- AVI
- MOV
- MKV
- WebM
- And most other common video formats supported by FFmpeg

## Troubleshooting

**Error: "No module named 'moviepy.editor'"**
```bash
pip uninstall moviepy
pip install moviepy==1.0.3
```

**Error: "Invalid argument" when saving**
- Make sure the output path is a complete file path (e.g., `output.mp4`), not just a folder
- Don't end the output path with `\` or `/`

**Video processing is slow**
- This is normal for high-resolution videos
- The program shows progress bars to track the encoding process

## Dependencies

- [MoviePy](https://zulko.github.io/moviepy/) - Video editing library
- FFmpeg (automatically installed with MoviePy)

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/Bishuthapa/video-trimmer/issues).

## Author

[@Bishuthapa](https://github.com/Bishuthapa)

## Acknowledgments

- Built with [MoviePy](https://zulko.github.io/moviepy/)
- Powered by FFmpeg
