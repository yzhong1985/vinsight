import React from 'react';
import VideoTile from './VideoTile';
import './VideoGrid.css';

const VideoGrid = ({ videos, onVideoClick }) => {
  return (
    <div className="video-grid">
      {videos.map((video) => (
        <VideoTile 
          key={video.id} 
          video={video} 
          onClick={() => onVideoClick(video)}
        />
      ))}
    </div>
  );
};

export default VideoGrid;