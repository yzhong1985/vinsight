#!/usr/bin/env python3
"""
Startup script for VInsight Python Backend
Handles environment setup and graceful startup
"""

import os
import sys
import uvicorn
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are available"""
    try:
        import fastapi
        import whisper
        import moviepy
        import watchdog
        import aiosqlite
        print("✓ All required dependencies found")
        return True
    except ImportError as e:
        print(f"✗ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_ffmpeg():
    """Check if FFmpeg is available"""
    try:
        from moviepy.config import check
        check()
        print("✓ FFmpeg found")
        return True
    except Exception:
        print("✗ FFmpeg not found")
        print("Please install FFmpeg:")
        print("  Windows: Download from https://ffmpeg.org/")
        print("  macOS: brew install ffmpeg")
        print("  Ubuntu: sudo apt install ffmpeg")
        return False

def setup_directories():
    """Create necessary directories"""
    directories = ["uploads", "processed"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Directory ready: {directory}")

def check_env_vars():
    """Check environment variables"""
    required_vars = []
    optional_vars = ["OPENAI_API_KEY", "PORT", "WHISPER_MODEL_SIZE"]
    
    missing_required = [var for var in required_vars if not os.getenv(var)]
    
    if missing_required:
        print(f"✗ Missing required environment variables: {missing_required}")
        return False
    
    for var in optional_vars:
        value = os.getenv(var)
        if value:
            print(f"✓ {var} = {value}")
        else:
            print(f"• {var} not set (using default)")
    
    return True

def main():
    """Main startup function"""
    print("🚀 Starting VInsight Python Backend")
    print("=" * 40)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check FFmpeg
    if not check_ffmpeg():
        print("⚠️ Warning: FFmpeg not found. Video processing may fail.")
    
    # Setup directories
    setup_directories()
    
    # Check environment variables
    if not check_env_vars():
        print("⚠️ Warning: Some environment variables are missing")
    
    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv()
        print("✓ Environment variables loaded")
    except ImportError:
        print("• python-dotenv not available, skipping .env file")
    
    print("=" * 40)
    
    # Start the server
    port = int(os.getenv("PORT", 3001))
    
    print(f"🎬 Starting VInsight Backend on port {port}")
    print(f"📁 Watching for MP4 files in: uploads/")
    print(f"🔗 API documentation: http://localhost:{port}/docs")
    print("=" * 40)
    
    try:
        uvicorn.run(
            "main:app",
            host="0.0.0.0",
            port=port,
            reload=True,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n👋 Shutting down VInsight Backend")
    except Exception as e:
        print(f"✗ Failed to start server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()