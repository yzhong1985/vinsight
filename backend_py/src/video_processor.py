#!/usr/bin/env python3
"""
Video processing module for VInsight
Handles video to audio conversion, transcription, and summarization
"""

import os
import uuid
import asyncio
from pathlib import Path
from typing import Dict, Any
from datetime import datetime

from moviepy.editor import VideoFileClip
from PIL import Image

from .transcription import transcribe_audio
from .summarization import generate_summary
from .database import save_video_data


async def process_video(video_path: str) -> Dict[str, Any]:
    """
    Process a video file through the complete pipeline:
    1. Extract audio
    2. Generate thumbnail
    3. Transcribe audio to text
    4. Generate AI summary
    5. Save to database
    
    Args:
        video_path: Path to the video file
        
    Returns:
        Dictionary containing processed video data
    """
    video_id = str(uuid.uuid4())
    file_name = Path(video_path).stem
    audio_path = f"processed/{video_id}_audio.mp3"
    thumbnail_path = f"processed/{video_id}_thumbnail.jpg"
    
    print(f"Processing video: {video_path}")
    
    try:
        # Step 1: Extract audio using MoviePy
        print("Extracting audio...")
        await extract_audio(video_path, audio_path)
        
        # Step 2: Generate thumbnail
        print("Generating thumbnail...")
        await generate_thumbnail(video_path, thumbnail_path)
        
        # Step 3: Transcribe audio to text
        print("Transcribing audio...")
        transcript = await transcribe_audio(audio_path)
        
        # Step 4: Generate summary
        print("Generating summary...")
        summary = await generate_summary(transcript)
        
        # Step 5: Save to database
        video_data = {
            "id": video_id,
            "fileName": file_name,
            "originalPath": video_path,
            "audioPath": audio_path,
            "thumbnailPath": thumbnail_path,
            "transcript": transcript,
            "summary": summary,
            "processedAt": datetime.now().isoformat()
        }
        
        await save_video_data(video_data)
        
        # Clean up audio file (optional - keep for debugging)
        # os.remove(audio_path)
        
        print(f"Video processing completed: {video_id}")
        return video_data
        
    except Exception as error:
        print(f"Error processing video {video_path}: {error}")
        raise error


async def extract_audio(video_path: str, audio_path: str) -> None:
    """
    Extract audio from video file using MoviePy
    
    Args:
        video_path: Path to input video file
        audio_path: Path for output audio file
    """
    def _extract():
        """Synchronous extraction function to run in thread"""
        try:
            # Load video clip
            video_clip = VideoFileClip(video_path)
            
            # Extract audio
            audio_clip = video_clip.audio
            
            # Save audio with optimized settings for transcription
            audio_clip.write_audiofile(
                audio_path,
                codec='mp3',
                bitrate='32k',  # Low bitrate for transcription
                verbose=False,
                logger=None
            )
            
            # Clean up
            audio_clip.close()
            video_clip.close()
            
            print("Audio extraction completed")
            
        except Exception as e:
            print(f"Audio extraction error: {e}")
            raise
    
    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, _extract)


async def generate_thumbnail(video_path: str, thumbnail_path: str) -> None:
    """
    Generate thumbnail from video file
    
    Args:
        video_path: Path to input video file
        thumbnail_path: Path for output thumbnail file
    """
    def _generate():
        """Synchronous thumbnail generation function to run in thread"""
        try:
            # Load video clip
            video_clip = VideoFileClip(video_path)
            
            # Get frame at 10% of video duration
            duration = video_clip.duration
            frame_time = duration * 0.1
            
            # Extract frame
            frame = video_clip.get_frame(frame_time)
            
            # Convert to PIL Image and resize
            image = Image.fromarray(frame)
            image = image.resize((320, 240), Image.Resampling.LANCZOS)
            
            # Save thumbnail
            image.save(thumbnail_path, "JPEG", quality=85)
            
            # Clean up
            video_clip.close()
            
            print("Thumbnail generation completed")
            
        except Exception as e:
            print(f"Thumbnail generation error: {e}")
            raise
    
    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, _generate)