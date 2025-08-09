# Vinsight - AI-Powered Video Summarization

Vinsight automatically processes MP4 videos to generate AI-powered summaries using advanced speech recognition and natural language processing.

## Features

- **Automatic Video Processing**: Drop MP4 files into the uploads folder and they're automatically processed
- **Audio Extraction**: Uses FFmpeg to extract audio from video files
- **Speech-to-Text**: Leverages OpenAI's Whisper for accurate transcription
- **AI Summarization**: Generates intelligent summaries using GPT models
- **Thumbnail Generation**: Creates video thumbnails for easy identification
- **Web Interface**: Clean, responsive React frontend for viewing videos and summaries
- **Real-time Processing**: File watcher automatically detects new videos

## Project Structure

```
vinsight/
├── backend/                 # Node.js/Express backend
│   ├── src/
│   │   ├── index.js        # Main server file
│   │   ├── fileWatcher.js  # Monitors uploads folder
│   │   ├── videoProcessor.js # Core video processing logic
│   │   ├── transcription.js # Whisper integration
│   │   ├── summarization.js # AI summarization
│   │   ├── database.js     # SQLite database operations
│   │   └── routes/         # API endpoints
│   ├── uploads/            # Drop MP4 files here
│   ├── processed/          # Generated thumbnails and audio files
│   └── package.json
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── services/       # API calls
│   │   └── App.js
│   └── package.json
└── package.json           # Root package.json with workspaces
```

## Prerequisites

1. **Node.js** (v18 or higher)
2. **FFmpeg** - Install from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
   - Windows: Download and add to PATH
   - macOS: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`
3. **OpenAI API Key** - Get one from [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)

## Setup Instructions

### 1. Install Dependencies

```bash
# Install all dependencies for both backend and frontend
npm run install:all
```

### 2. Configure Environment

```bash
# Copy the environment template
cd backend
cp .env.example .env

# Edit .env and add your OpenAI API key
OPENAI_API_KEY=your_actual_api_key_here
```

### 3. Start the Application

```bash
# From the root directory, start both backend and frontend
npm run dev
```

This will start:
- Backend server on http://localhost:3001
- Frontend React app on http://localhost:3000

### 4. Process Videos

1. Copy MP4 files to `backend/uploads/` folder
2. The file watcher will automatically detect and process them
3. View the results in the web interface at http://localhost:3000

## How It Works

1. **File Detection**: The file watcher monitors the `uploads/` folder for new MP4 files
2. **Audio Extraction**: FFmpeg extracts audio in WAV format (16kHz, mono)
3. **Thumbnail Generation**: FFmpeg creates a thumbnail from the 10% timestamp
4. **Transcription**: OpenAI Whisper converts audio to text
5. **Summarization**: GPT-3.5-turbo generates an intelligent summary
6. **Storage**: All data is stored in SQLite database
7. **Display**: React frontend shows video tiles with thumbnails and summaries

## API Endpoints

- `GET /api/videos` - List all processed videos
- `GET /api/videos/:id` - Get specific video details
- `DELETE /api/videos/:id` - Delete a video record
- `GET /health` - Health check endpoint

## Development

### Backend Development
```bash
cd backend
npm run dev  # Starts with nodemon for auto-restart
```

### Frontend Development
```bash
cd frontend
npm run dev  # Starts React development server
```

## Troubleshooting

### FFmpeg Not Found
- Ensure FFmpeg is installed and accessible in your PATH
- Test with: `ffmpeg -version`

### OpenAI API Errors
- Verify your API key is correct and has sufficient credits
- Check the `.env` file configuration

### File Processing Issues
- Check backend console logs for detailed error messages
- Ensure MP4 files are valid and not corrupted
- Verify the `uploads/` and `processed/` directories exist

## Future Enhancements

- Google OAuth authentication
- Video player integration
- Batch processing interface
- Multiple AI model support (Claude, Gemini)
- Video format support beyond MP4
- Advanced summary customization

## Dependencies

### Backend
- express - Web framework
- chokidar - File system watcher
- fluent-ffmpeg - FFmpeg wrapper
- openai - OpenAI API client
- sqlite3 - Database
- multer, cors, dotenv - Utilities

### Frontend
- react - UI framework
- axios - HTTP client
- react-router-dom - Routing

## License

MIT License - see LICENSE file for details.