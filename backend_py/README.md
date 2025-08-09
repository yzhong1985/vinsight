# VInsight Python Backend

Python implementation of the VInsight backend for AI-powered video summarization.

## Features

- **File Watching**: Automatically monitors the uploads directory for new MP4 files
- **Video Processing**: Converts videos to audio and generates thumbnails
- **Speech-to-Text**: Uses OpenAI Whisper for local audio transcription
- **AI Summarization**: Generates summaries using OpenAI API with fallback to local processing
- **REST API**: FastAPI-based REST API for frontend integration
- **Database**: SQLite database for storing video metadata

## Requirements

- Python 3.8+
- FFmpeg (for video processing)
- Required Python packages (see requirements.txt)

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install FFmpeg:**
   - Windows: Download from https://ffmpeg.org/download.html
   - macOS: `brew install ffmpeg`
   - Ubuntu: `sudo apt install ffmpeg`

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your OpenAI API key
   ```

## Usage

### Development
```bash
python main.py
```

### Production
```bash
uvicorn main:app --host 0.0.0.0 --port 3001
```

## API Endpoints

- `GET /health` - Health check
- `GET /api/videos` - Get all videos
- `GET /api/videos/{id}` - Get specific video
- `GET /api/videos/search?q=query` - Search videos
- `GET /api/videos/stats` - Get database statistics
- `DELETE /api/videos/{id}` - Delete video
- `PUT /api/videos/{id}` - Update video metadata

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | 3001 |
| `OPENAI_API_KEY` | OpenAI API key for summarization | Required |
| `WHISPER_MODEL_SIZE` | Whisper model size | tiny |
| `DATABASE_PATH` | SQLite database file | database.sqlite |
| `WATCH_DIRECTORY` | Directory to watch for videos | uploads |
| `PROCESSED_DIRECTORY` | Directory for processed files | processed |

## Architecture

```
backend_py/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
└── src/
    ├── database.py        # Database operations (SQLite)
    ├── file_watcher.py    # File system monitoring
    ├── video_processor.py # Video processing pipeline
    ├── transcription.py   # Whisper speech-to-text
    ├── summarization.py   # AI summarization
    └── routes/
        └── videos.py      # API routes
```

## Whisper Models

| Model | Parameters | VRAM | Speed |
|-------|-----------|------|-------|
| tiny | 39M | ~1GB | ~32x |
| base | 74M | ~1GB | ~16x |
| small | 244M | ~2GB | ~6x |
| medium | 769M | ~5GB | ~2x |
| large | 1550M | ~10GB | 1x |

## Troubleshooting

1. **FFmpeg not found**: Ensure FFmpeg is installed and in your PATH
2. **CUDA errors**: The code forces CPU mode for Whisper to avoid compatibility issues
3. **Permission errors**: Ensure the uploads and processed directories are writable
4. **OpenAI API errors**: Check your API key and rate limits

## Differences from Node.js Backend

- Uses MoviePy instead of fluent-ffmpeg for video processing
- FastAPI instead of Express for the REST API
- Async/await throughout for better performance
- Built-in Whisper integration (no separate Python script)
- Enhanced API with search and statistics endpoints