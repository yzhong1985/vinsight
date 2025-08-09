import React from 'react';
import './VideoTile.css';

const VideoTile = ({ video, onClick }) => {
  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getThumbnailUrl = (thumbnailPath) => {
    return `http://localhost:3001/${thumbnailPath}`;
  };

  const truncateText = (text, maxLength = 150) => {
    if (!text) return 'No summary available';
    return text.length > maxLength ? text.substring(0, maxLength) + '...' : text;
  };

  return (
    <div className="video-tile" onClick={onClick}>
      <div className="video-thumbnail">
        {video.thumbnailPath ? (
          <img 
            src={getThumbnailUrl(video.thumbnailPath)} 
            alt={video.fileName}
            onError={(e) => {
              e.target.style.display = 'none';
              e.target.nextSibling.style.display = 'flex';
            }}
          />
        ) : null}
        <div className="thumbnail-placeholder">
          <span>📹</span>
        </div>
        <div className="play-overlay">
          <div className="play-button">▶</div>
        </div>
      </div>
      
      <div className="video-info">
        <h3 className="video-title">{video.fileName}</h3>
        <p className="video-summary">{truncateText(video.summary)}</p>
        <div className="video-meta">
          <span className="video-date">
            {video.processedAt ? formatDate(video.processedAt) : formatDate(video.createdAt)}
          </span>
        </div>
      </div>
    </div>
  );
};

export default VideoTile;