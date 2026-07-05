# Shorts

Generate TikTok/YouTube Shorts from video clips with auto-generated captions.

## What it does

Takes a source video, extracts a time-based clip, reformats it to vertical 9:16 (1080×1920), and burns in captions from Whisper transcription segments. Perfect for creating short-form vertical content.

## Requirements

- **FFmpeg** (with libx264, aac codecs)
- **Python 3.10+**

## Usage

```python
from clipper import make_short

# Define your clip
clip = {
    "title": "Funny moment",
    "start": 120.5,  # seconds
    "end": 145.2,    # seconds
}

# Whisper segments (typically from whisper output)
segments = [
    {"start": 119.0, "end": 125.0, "text": "This is hilarious"},
    {"start": 125.0, "end": 131.0, "text": "I can't believe it"},
    # ...
]

# Generate the short
output_path = make_short(
    source_path="video.mp4",
    clip=clip,
    all_segments=segments,
    output_dir="./shorts_output",
    index=1,
)
print(f"Created: {output_path}")
```

## Output

- **MP4 video** with h.264 codec, optimized for mobile
- **SRT subtitle file** (aligned to the clip timeline)
- Dimensions: 1080×1920 (9:16 vertical, TikTok standard)
- White text with black outline, positioned in lower third

## Parameters

- `source_path`: Path to source video file
- `clip`: Dict with `"title"`, `"start"` (float), `"end"` (float)
- `all_segments`: List of Whisper segments with `"start"`, `"end"`, `"text"`
- `output_dir`: Directory for output files
- `index`: Numeric prefix for filenames (e.g., `01_Funny_moment.mp4`)

## How it works

1. **Timestamps**: Re-bases caption times relative to clip start (so clip time 0.0 = subtitle time 0.0)
2. **Cropping**: Centers a 9:16 crop on the source video, handles any input aspect ratio
3. **Scaling**: Upscales to 1080×1920 for crisp mobile playback
4. **Subtitles**: Burns SRT captions directly into video (no separate file needed for playback)

## Next steps

- Integrate with OpenAI Whisper for automatic transcription
- Batch process multiple clips from a single source
- Add more styling options (font, color, position, animations)
