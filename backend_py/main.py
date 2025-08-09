#!/usr/bin/env python3
"""
VInsight Python Backend
Main FastAPI application for video processing and summarization
"""

import os
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

from src.database import init_database
from src.file_watcher import FileWatcher
from src.routes.videos import router as videos_router

# Load environment variables
load_dotenv()

# Global file watcher instance
file_watcher = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    global file_watcher
    
    # Startup
    print("Starting VInsight Python Backend...")
    
    # Initialize database
    await init_database()
    print("Database initialized")
    
    # Create necessary directories
    os.makedirs("uploads", exist_ok=True)
    os.makedirs("processed", exist_ok=True)
    
    # Start file watcher
    file_watcher = FileWatcher("uploads")
    await file_watcher.start()
    print("File watcher started")
    
    yield
    
    # Shutdown
    if file_watcher:
        await file_watcher.stop()
        print("File watcher stopped")

# Create FastAPI app
app = FastAPI(
    title="VInsight Backend",
    description="Video insight generator - AI-powered video summarization",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static file directories
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
app.mount("/processed", StaticFiles(directory="processed"), name="processed")

# Include API routes
app.include_router(videos_router, prefix="/api/videos")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "OK",
        "timestamp": "2025-01-01T00:00:00.000Z",
        "backend": "Python",
        "version": "1.0.0"
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "VInsight Python Backend API"}

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", 3001))
    
    print(f"Starting server on port {port}")
    print(f"Watching for MP4 files in: uploads/")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True,
        log_level="info"
    )