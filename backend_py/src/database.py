#!/usr/bin/env python3
"""
Database operations module for VInsight
Handles SQLite database operations for video metadata storage
"""

import sqlite3
import asyncio
import aiosqlite
from pathlib import Path
from typing import Dict, List, Optional, Any


DATABASE_PATH = "database.sqlite"


async def init_database():
    """Initialize the SQLite database and create tables"""
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            print("Connected to SQLite database")
            
            # Create videos table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS videos (
                    id TEXT PRIMARY KEY,
                    fileName TEXT NOT NULL,
                    originalPath TEXT NOT NULL,
                    audioPath TEXT,
                    thumbnailPath TEXT,
                    transcript TEXT,
                    summary TEXT,
                    processedAt TEXT,
                    createdAt DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create users table (for future use)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    email TEXT UNIQUE NOT NULL,
                    name TEXT,
                    googleId TEXT UNIQUE,
                    createdAt DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            await db.commit()
            print("Database tables created")
            
    except Exception as error:
        print(f"Database initialization error: {error}")
        raise


async def save_video_data(video_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Save video processing data to database
    
    Args:
        video_data: Dictionary containing video metadata
        
    Returns:
        Dictionary with save result
    """
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            query = """
                INSERT INTO videos 
                (id, fileName, originalPath, audioPath, thumbnailPath, transcript, summary, processedAt)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """
            
            await db.execute(query, (
                video_data["id"],
                video_data["fileName"],
                video_data["originalPath"],
                video_data["audioPath"],
                video_data["thumbnailPath"],
                video_data["transcript"],
                video_data["summary"],
                video_data["processedAt"]
            ))
            
            await db.commit()
            print(f"Video data saved: {video_data['id']}")
            
            return {"id": video_data["id"], "changes": 1}
            
    except Exception as error:
        print(f"Error saving video data: {error}")
        raise


async def get_all_videos() -> List[Dict[str, Any]]:
    """
    Get all videos from database ordered by creation date
    
    Returns:
        List of video records
    """
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            
            async with db.execute("SELECT * FROM videos ORDER BY createdAt DESC") as cursor:
                rows = await cursor.fetchall()
                
                # Convert Row objects to dictionaries
                videos = [dict(row) for row in rows]
                return videos
                
    except Exception as error:
        print(f"Error fetching videos: {error}")
        raise


async def get_video_by_id(video_id: str) -> Optional[Dict[str, Any]]:
    """
    Get a specific video by ID
    
    Args:
        video_id: Video identifier
        
    Returns:
        Video record or None if not found
    """
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            
            async with db.execute("SELECT * FROM videos WHERE id = ?", (video_id,)) as cursor:
                row = await cursor.fetchone()
                
                return dict(row) if row else None
                
    except Exception as error:
        print(f"Error fetching video {video_id}: {error}")
        raise


async def delete_video(video_id: str) -> Dict[str, Any]:
    """
    Delete a video record from database
    
    Args:
        video_id: Video identifier
        
    Returns:
        Dictionary with deletion result
    """
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            cursor = await db.execute("DELETE FROM videos WHERE id = ?", (video_id,))
            await db.commit()
            
            return {"changes": cursor.rowcount}
            
    except Exception as error:
        print(f"Error deleting video {video_id}: {error}")
        raise


async def update_video(video_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
    """
    Update video record with new data
    
    Args:
        video_id: Video identifier
        updates: Dictionary of fields to update
        
    Returns:
        Dictionary with update result
    """
    try:
        if not updates:
            return {"changes": 0}
        
        # Build dynamic UPDATE query
        set_clauses = []
        values = []
        
        for field, value in updates.items():
            if field not in ["id", "createdAt"]:  # Don't allow updating these fields
                set_clauses.append(f"{field} = ?")
                values.append(value)
        
        if not set_clauses:
            return {"changes": 0}
        
        values.append(video_id)  # Add ID for WHERE clause
        
        query = f"UPDATE videos SET {', '.join(set_clauses)} WHERE id = ?"
        
        async with aiosqlite.connect(DATABASE_PATH) as db:
            cursor = await db.execute(query, values)
            await db.commit()
            
            return {"changes": cursor.rowcount}
            
    except Exception as error:
        print(f"Error updating video {video_id}: {error}")
        raise


async def get_database_stats() -> Dict[str, Any]:
    """
    Get database statistics
    
    Returns:
        Dictionary with database statistics
    """
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            # Get video count
            async with db.execute("SELECT COUNT(*) FROM videos") as cursor:
                video_count = (await cursor.fetchone())[0]
            
            # Get database file size
            db_path = Path(DATABASE_PATH)
            db_size = db_path.stat().st_size if db_path.exists() else 0
            
            # Get latest video
            async with db.execute("SELECT createdAt FROM videos ORDER BY createdAt DESC LIMIT 1") as cursor:
                latest_video = await cursor.fetchone()
                latest_date = latest_video[0] if latest_video else None
            
            return {
                "video_count": video_count,
                "database_size_bytes": db_size,
                "database_size_mb": round(db_size / (1024 * 1024), 2),
                "latest_video_date": latest_date
            }
            
    except Exception as error:
        print(f"Error getting database stats: {error}")
        raise


async def search_videos(query: str, limit: int = 50) -> List[Dict[str, Any]]:
    """
    Search videos by filename, transcript, or summary content
    
    Args:
        query: Search query string
        limit: Maximum number of results
        
    Returns:
        List of matching video records
    """
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            db.row_factory = aiosqlite.Row
            
            search_query = f"%{query}%"
            sql = """
                SELECT * FROM videos 
                WHERE fileName LIKE ? 
                   OR transcript LIKE ? 
                   OR summary LIKE ?
                ORDER BY createdAt DESC 
                LIMIT ?
            """
            
            async with db.execute(sql, (search_query, search_query, search_query, limit)) as cursor:
                rows = await cursor.fetchall()
                
                return [dict(row) for row in rows]
                
    except Exception as error:
        print(f"Error searching videos: {error}")
        raise