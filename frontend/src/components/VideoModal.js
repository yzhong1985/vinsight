import React, { useEffect } from 'react';
import './VideoModal.css';

const VideoModal = ({ video, onClose }) => {
  useEffect(() => {
    const handleEscape = (e) => {
      if (e.key === 'Escape') {
        onClose();
      }
    };
    
    document.addEventListener('keydown', handleEscape);
    document.body.style.overflow = 'hidden';
    
    return () => {
      document.removeEventListener('keydown', handleEscape);
      document.body.style.overflow = 'unset';
    };
  }, [onClose]);

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getThumbnailUrl = (thumbnailPath) => {
    return `http://localhost:3001/${thumbnailPath}`;
  };

  const handleBackdropClick = (e) => {
    if (e.target === e.currentTarget) {
      onClose();
    }
  };

  return (
    <div className="modal-backdrop" onClick={handleBackdropClick}>
      <div className="modal-content">
        <div className="modal-header">
          <h2>{video.fileName}</h2>
          <button className="close-button" onClick={onClose}>
            ×
          </button>
        </div>
        
        <div className="modal-body">
          <div className="video-thumbnail-large">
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
            <div className="thumbnail-placeholder-large">
              <span>📹</span>
            </div>
          </div>
          
          <div className="video-details">
            <div className="detail-section">
              <h3>Summary</h3>
              <div className="summary-content">
                {video.summary || 'No summary available'}
              </div>
            </div>
            
            {video.transcript && (
              <div className="detail-section">
                <h3>Full Transcript</h3>
                <div className="transcript-content">
                  {video.transcript}
                </div>
              </div>
            )}
            
            <div className="detail-section">
              <h3>Details</h3>
              <div className="metadata">
                <div className="meta-item">
                  <span className="meta-label">Processed:</span>
                  <span className="meta-value">
                    {video.processedAt ? formatDate(video.processedAt) : 'N/A'}
                  </span>
                </div>
                <div className="meta-item">
                  <span className="meta-label">File:</span>
                  <span className="meta-value">{video.fileName}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default VideoModal;