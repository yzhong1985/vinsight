#!/usr/bin/env python3
"""
AI text summarization module for VInsight
Uses OpenAI API for generating video summaries from transcripts
"""

import os
import asyncio
import aiohttp
from typing import Optional


async def generate_summary(transcript: str) -> str:
    """
    Generate AI summary from video transcript
    
    Args:
        transcript: Text transcript of the video
        
    Returns:
        AI-generated summary
    """
    try:
        print("Generating summary from transcript...")
        
        # Handle empty or very short transcripts
        if not transcript or len(transcript.strip()) < 10:
            print("Transcript too short, generating basic summary")
            return generate_fallback_summary(transcript)
        
        # Try OpenAI API first
        try:
            print("Attempting OpenAI API call...")
            summary = await _call_openai_api(transcript)
            if summary:
                print("OpenAI API summary generation completed")
                return summary
                
        except Exception as api_error:
            print(f"OpenAI API error, falling back to local summary: {api_error}")
            
        # Fall back to local summary
        return generate_fallback_summary(transcript)
        
    except Exception as error:
        print(f"Summary generation error: {error}")
        return generate_fallback_summary(transcript)


async def _call_openai_api(transcript: str) -> Optional[str]:
    """
    Call OpenAI API to generate summary
    
    Args:
        transcript: Text transcript
        
    Returns:
        AI-generated summary or None if failed
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise Exception("OPENAI_API_KEY not found in environment variables")
    
    url = "https://api.openai.com/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "model": "gpt-3.5-turbo",
        "messages": [
            {
                "role": "system",
                "content": """You are a helpful assistant that creates concise, informative summaries of video transcripts. 
Your summaries should:
- Capture the main topics and key points
- Be well-structured with clear sections
- Include important details but remain concise
- Use bullet points or paragraphs as appropriate
- Be between 200-500 words depending on content length"""
            },
            {
                "role": "user",
                "content": f"Please create a summary of this video transcript:\n\n{transcript}"
            }
        ],
        "max_tokens": 1000,
        "temperature": 0.3
    }
    
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return data["choices"][0]["message"]["content"]
            else:
                error_text = await response.text()
                raise Exception(f"API responded with status {response.status}: {error_text}")


def generate_fallback_summary(transcript: str) -> str:
    """
    Generate a basic local summary when AI API is unavailable
    
    Args:
        transcript: Text transcript
        
    Returns:
        Basic summary
    """
    if not transcript or len(transcript.strip()) == 0:
        return """## Video Summary

**Status:** No speech detected in this video.

**Content Type:** This appears to be a video without spoken content, possibly containing:
- Background music or sound effects
- Visual content without narration
- Silent or instrumental content

**Note:** The video was successfully processed, but no transcribable speech was found."""

    # Simple local summarization for fallback
    sentences = [s.strip() for s in transcript.split('.') if len(s.strip()) > 0]
    words = transcript.split()
    word_count = len(words)
    duration = max(1, word_count // 150)  # Rough estimate: 150 words per minute
    
    # Get first few sentences for basic summary
    preview_sentences = sentences[:3]
    key_points = sentences[:5]
    
    return f"""## Video Summary

**Duration:** Approximately {duration} minute{'s' if duration != 1 else ''}
**Word Count:** {word_count} words

**Content:** {'. '.join(preview_sentences)}.

**Key Points:**
{chr(10).join([f'- {s}' for s in key_points[:5]])}

*Note: This is a basic summary generated locally. For enhanced AI-powered summaries, ensure your OpenAI API key is configured.*"""


async def generate_summary_with_claude(transcript: str) -> str:
    """
    Alternative function for using Claude API (Anthropic)
    
    Args:
        transcript: Text transcript
        
    Returns:
        AI-generated summary
    """
    # This would require the Anthropic Claude API
    # For now, using OpenAI as it's more commonly available
    raise NotImplementedError("Claude API integration not implemented yet")


def get_summary_stats(summary: str) -> dict:
    """
    Get statistics about a generated summary
    
    Args:
        summary: Generated summary text
        
    Returns:
        Dictionary with summary statistics
    """
    words = summary.split()
    sentences = [s for s in summary.split('.') if s.strip()]
    
    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "character_count": len(summary),
        "estimated_reading_time": max(1, len(words) // 200)  # ~200 words per minute
    }