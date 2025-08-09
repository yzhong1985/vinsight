#!/usr/bin/env python3
"""
Video API routes for VInsight
FastAPI routes for video management and retrieval
"""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from ..database import (
    get_all_videos,
    get_video_by_id,
    delete_video,
    update_video,
    search_videos,
    get_database_stats
)


# Pydantic models for request/response
class VideoResponse(BaseModel):
    id: str
    fileName: str
    originalPath: str
    audioPath: Optional[str] = None
    thumbnailPath: Optional[str] = None
    transcript: Optional[str] = None
    summary: Optional[str] = None
    processedAt: Optional[str] = None
    createdAt: Optional[str] = None


class VideoUpdate(BaseModel):
    fileName: Optional[str] = None
    transcript: Optional[str] = None
    summary: Optional[str] = None


class DeleteResponse(BaseModel):
    message: str


class StatsResponse(BaseModel):
    video_count: int
    database_size_bytes: int
    database_size_mb: float
    latest_video_date: Optional[str] = None


# Create router
router = APIRouter()


@router.get("/", response_model=List[VideoResponse])
async def get_videos():
    """Get all videos"""
    try:
        videos = await get_all_videos()
        return videos
    except Exception as error:
        print(f"Error fetching videos: {error}")
        raise HTTPException(status_code=500, detail="Failed to fetch videos")


@router.get("/stats", response_model=StatsResponse)
async def get_stats():
    """Get database statistics"""
    try:
        stats = await get_database_stats()
        return stats
    except Exception as error:
        print(f"Error fetching stats: {error}")
        raise HTTPException(status_code=500, detail="Failed to fetch statistics")


@router.get("/search", response_model=List[VideoResponse])
async def search_videos_endpoint(
    q: str = Query(..., description="Search query"),
    limit: int = Query(50, ge=1, le=100, description="Maximum number of results")
):
    """Search videos by content"""
    try:
        videos = await search_videos(q, limit)
        return videos
    except Exception as error:
        print(f"Error searching videos: {error}")
        raise HTTPException(status_code=500, detail="Failed to search videos")


@router.get("/{video_id}", response_model=VideoResponse)
async def get_video(video_id: str):
    """Get specific video by ID"""
    try:
        video = await get_video_by_id(video_id)
        if not video:
            raise HTTPException(status_code=404, detail="Video not found")
        return video
    except HTTPException:
        raise
    except Exception as error:
        print(f"Error fetching video: {error}")
        raise HTTPException(status_code=500, detail="Failed to fetch video")


@router.put("/{video_id}", response_model=dict)
async def update_video_endpoint(video_id: str, updates: VideoUpdate):
    """Update video metadata"""
    try:
        # Convert Pydantic model to dict, excluding None values
        update_data = updates.dict(exclude_unset=True)
        
        if not update_data:
            raise HTTPException(status_code=400, detail="No updates provided")
        
        result = await update_video(video_id, update_data)
        
        if result["changes"] == 0:
            raise HTTPException(status_code=404, detail="Video not found")
        
        return {"message": "Video updated successfully", "changes": result["changes"]}
        
    except HTTPException:
        raise
    except Exception as error:
        print(f"Error updating video: {error}")
        raise HTTPException(status_code=500, detail="Failed to update video")


@router.delete("/{video_id}", response_model=DeleteResponse)
async def delete_video_endpoint(video_id: str):
    """Delete video"""
    try:
        result = await delete_video(video_id)
        
        if result["changes"] == 0:
            raise HTTPException(status_code=404, detail="Video not found")
        
        return DeleteResponse(message="Video deleted successfully")
        
    except HTTPException:
        raise
    except Exception as error:
        print(f"Error deleting video: {error}")
        raise HTTPException(status_code=500, detail="Failed to delete video")