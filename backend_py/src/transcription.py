#!/usr/bin/env python3
"""
Audio transcription module for VInsight
Uses OpenAI's Whisper model for speech-to-text conversion
"""

import os
import asyncio
from pathlib import Path
import whisper
import torch


async def transcribe_audio(audio_path: str, model_size: str = "tiny") -> str:
    """
    Transcribe audio file using local Whisper model
    
    Args:
        audio_path: Path to the audio file
        model_size: Whisper model size (tiny, base, small, medium, large)
        
    Returns:
        Transcription text
    """
    try:
        print(f"Transcribing audio: {audio_path}")
        
        # Check if audio file exists
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        # Get file size for logging
        file_size = os.path.getsize(audio_path) / (1024 * 1024)  # MB
        print(f"Audio file size: {file_size:.2f} MB")
        
        # Run transcription in thread to avoid blocking
        transcript = await _run_whisper_transcription(audio_path, model_size)
        
        print("Transcription completed")
        print(f"Transcript length: {len(transcript)} characters")
        
        return transcript
        
    except Exception as error:
        print(f"Transcription error: {error}")
        raise Exception(f"Failed to transcribe audio: {str(error)}")


async def _run_whisper_transcription(audio_path: str, model_size: str) -> str:
    """
    Run Whisper transcription in a separate thread
    
    Args:
        audio_path: Path to audio file
        model_size: Whisper model size
        
    Returns:
        Transcription text
    """
    def _transcribe():
        """Synchronous transcription function to run in thread"""
        try:
            print(f"Loading Whisper model: {model_size} (CPU mode)")
            
            # Force CPU usage to avoid CUDA compatibility issues
            torch.cuda.is_available = lambda: False
            
            # Load the Whisper model
            model = whisper.load_model(model_size)
            
            print(f"Transcribing: {audio_path}")
            
            # Transcribe the audio
            result = model.transcribe(audio_path)
            
            # Extract the text
            transcript = result["text"].strip()
            
            print(f"Transcription completed. Length: {len(transcript)} characters")
            
            return transcript
            
        except Exception as e:
            print(f"Transcription error: {str(e)}")
            raise
    
    # Run in thread to avoid blocking the event loop
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, _transcribe)


def get_available_models():
    """
    Get list of available Whisper models
    
    Returns:
        List of available model names
    """
    return ["tiny", "base", "small", "medium", "large"]


def get_model_info(model_size: str) -> dict:
    """
    Get information about a specific Whisper model
    
    Args:
        model_size: Model size name
        
    Returns:
        Dictionary with model information
    """
    model_info = {
        "tiny": {
            "parameters": "39M",
            "vram": "~1GB",
            "relative_speed": "~32x"
        },
        "base": {
            "parameters": "74M", 
            "vram": "~1GB",
            "relative_speed": "~16x"
        },
        "small": {
            "parameters": "244M",
            "vram": "~2GB", 
            "relative_speed": "~6x"
        },
        "medium": {
            "parameters": "769M",
            "vram": "~5GB",
            "relative_speed": "~2x"
        },
        "large": {
            "parameters": "1550M",
            "vram": "~10GB",
            "relative_speed": "1x"
        }
    }
    
    return model_info.get(model_size, {})