"""
Example usage of clipper.py

Shows how to define clips and segments, then generate shorts.
"""
from clipper import make_short


def main():
    # Path to your source video
    source_video = "input_video.mp4"
    
    # Define multiple clips to extract
    clips = [
        {
            "title": "Funny moment",
            "start": 45.2,
            "end": 68.5,
        },
        {
            "title": "Tutorial snippet",
            "start": 120.0,
            "end": 155.3,
        },
    ]
    
    # Transcription segments from Whisper or similar
    # These should span the entire source video
    segments = [
        {"start": 44.0, "end": 50.5, "text": "Did you see what happened?"},
        {"start": 50.5, "end": 56.2, "text": "That was absolutely wild!"},
        {"start": 56.2, "end": 62.8, "text": "I can't believe it worked"},
        {"start": 62.8, "end": 69.0, "text": "This is going viral for sure"},
        # ... more segments ...
    ]
    
    # Generate a short for each clip
    output_dir = "./output_shorts"
    for index, clip in enumerate(clips, start=1):
        print(f"Generating short {index}/{len(clips)}: {clip['title']}")
        output_path = make_short(
            source_path=source_video,
            clip=clip,
            all_segments=segments,
            output_dir=output_dir,
            index=index,
        )
        print(f"  ✓ Created: {output_path}")


if __name__ == "__main__":
    main()
