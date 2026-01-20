"""
Video Trimmer - Cut and trim video files
Requires: pip install moviepy
"""

from moviepy.editor import VideoFileClip
import os


def trim_video(input_path, output_path, start_time, end_time):
    """
    Trim a video file between start and end times.
    
    Args:
        input_path (str): Path to input video file
        output_path (str): Path to save trimmed video
        start_time (float): Start time in seconds (or tuple (min, sec))
        end_time (float): End time in seconds (or tuple (min, sec))
    """
    try:
        # Load the video
        print(f"Loading video: {input_path}")
        video = VideoFileClip(input_path)
        
        # Get video duration
        duration = video.duration
        print(f"Video duration: {duration:.2f} seconds ({duration/60:.2f} minutes)")
        
        # Convert time tuples to seconds if needed
        if isinstance(start_time, tuple):
            start_time = start_time[0] * 60 + start_time[1]
        if isinstance(end_time, tuple):
            end_time = end_time[0] * 60 + end_time[1]
        
        # Validate times
        if start_time < 0 or end_time > duration or start_time >= end_time:
            raise ValueError(f"Invalid time range. Must be 0 <= start < end <= {duration}")
        
        # Trim the video
        print(f"Trimming from {start_time}s to {end_time}s...")
        trimmed = video.subclip(start_time, end_time)
        
        # Write the result
        print(f"Saving to: {output_path}")
        trimmed.write_videofile(
            output_path,
            codec='libx264',
            audio_codec='aac',
            temp_audiofile='temp-audio.m4a',
            remove_temp=True
        )
        
        # Close the clips
        video.close()
        trimmed.close()
        
        print("✓ Video trimmed successfully!")
        
    except Exception as e:
        print(f"✗ Error: {e}")


def interactive_trim():
    """Interactive mode for trimming videos."""
    print("=" * 50)
    print("VIDEO TRIMMER")
    print("=" * 50)
    
    # Get input file
    input_path = input("\nEnter input video path: ").strip().strip('"').strip("'")
    
    if not os.path.exists(input_path):
        print("✗ Error: Input file not found!")
        return
    
    # Get output file
    output_path = input("Enter output video path (or press Enter for default): ").strip().strip('"').strip("'")
    
    if not output_path:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_trimmed{ext}"
    
    # Get time format preference
    print("\nTime format:")
    print("1. Seconds (e.g., 10.5)")
    print("2. Minutes:Seconds (e.g., 1:30)")
    choice = input("Choose format (1 or 2): ").strip()
    
    # Get start time
    start_input = input("\nEnter start time: ").strip()
    if choice == "2" and ":" in start_input:
        m, s = map(float, start_input.split(":"))
        start_time = (m, s)
    else:
        start_time = float(start_input)
    
    # Get end time
    end_input = input("Enter end time: ").strip()
    if choice == "2" and ":" in end_input:
        m, s = map(float, end_input.split(":"))
        end_time = (m, s)
    else:
        end_time = float(end_input)
    
    # Trim the video
    trim_video(input_path, output_path, start_time, end_time)


if __name__ == "__main__":
    # Example usage (commented out - uncomment to use directly)
    # trim_video("input.mp4", "output.mp4", 10, 30)  # Trim from 10s to 30s
    # trim_video("input.mp4", "output.mp4", (1, 30), (2, 45))  # From 1:30 to 2:45
    
    # Run interactive mode
    interactive_trim()