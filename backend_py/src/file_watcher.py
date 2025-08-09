#!/usr/bin/env python3
"""
File watcher module for VInsight
Monitors directory for new MP4 files and triggers video processing
"""

import os
import asyncio
from pathlib import Path
from typing import Optional

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent, FileModifiedEvent

from .video_processor import process_video


class VideoFileHandler(FileSystemEventHandler):
    """Handler for video file system events"""
    
    def __init__(self, file_watcher):
        self.file_watcher = file_watcher
        super().__init__()
    
    def on_created(self, event):
        """Handle file creation events"""
        if not event.is_directory:
            asyncio.create_task(self._handle_new_file(event.src_path))
    
    def on_modified(self, event):
        """Handle file modification events"""
        if not event.is_directory:
            asyncio.create_task(self._handle_file_change(event.src_path))
    
    async def _handle_new_file(self, file_path: str):
        """Handle new file creation"""
        ext = Path(file_path).suffix.lower()
        
        if ext == '.mp4':
            print(f"New MP4 detected: {file_path}")
            try:
                await process_video(file_path)
                print(f"Successfully processed: {file_path}")
            except Exception as error:
                print(f"Failed to process {file_path}: {error}")
    
    async def _handle_file_change(self, file_path: str):
        """Handle file modification"""
        ext = Path(file_path).suffix.lower()
        if ext == '.mp4':
            print(f"MP4 file changed: {file_path}")


class FileWatcher:
    """File system watcher for monitoring video files"""
    
    def __init__(self, watch_path: str = "uploads"):
        self.watch_path = watch_path
        self.observer: Optional[Observer] = None
        self.handler: Optional[VideoFileHandler] = None
    
    async def start(self):
        """Start watching for file changes"""
        print(f"Starting file watcher for: {self.watch_path}")
        
        # Create watch directory if it doesn't exist
        os.makedirs(self.watch_path, exist_ok=True)
        
        # Set up watchdog observer
        self.observer = Observer()
        self.handler = VideoFileHandler(self)
        
        self.observer.schedule(
            self.handler,
            self.watch_path,
            recursive=False
        )
        
        # Start observer
        self.observer.start()
        print("File watcher ready")
        
        # Process existing MP4 files on startup
        await self._process_existing_files()
    
    async def stop(self):
        """Stop watching for file changes"""
        if self.observer:
            self.observer.stop()
            self.observer.join()
            print("File watcher stopped")
    
    async def _process_existing_files(self):
        """Process any existing MP4 files in the watch directory"""
        try:
            watch_dir = Path(self.watch_path)
            if not watch_dir.exists():
                return
                
            mp4_files = list(watch_dir.glob("*.mp4"))
            
            if mp4_files:
                print(f"Found {len(mp4_files)} existing MP4 files to process")
                
                for mp4_file in mp4_files:
                    try:
                        print(f"Processing existing file: {mp4_file}")
                        await process_video(str(mp4_file))
                        print(f"Successfully processed existing file: {mp4_file}")
                    except Exception as error:
                        print(f"Failed to process existing file {mp4_file}: {error}")
            else:
                print("No existing MP4 files found")
                
        except Exception as error:
            print(f"Error processing existing files: {error}")
    
    def is_running(self) -> bool:
        """Check if the file watcher is currently running"""
        return self.observer is not None and self.observer.is_alive()
    
    def get_watch_path(self) -> str:
        """Get the current watch path"""
        return self.watch_path
    
    def get_status(self) -> dict:
        """Get file watcher status information"""
        return {
            "running": self.is_running(),
            "watch_path": self.watch_path,
            "observer_alive": self.observer.is_alive() if self.observer else False
        }