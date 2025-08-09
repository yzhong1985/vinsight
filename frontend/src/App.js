import React, { useState, useEffect } from 'react';
import './App.css';
import VideoGrid from './components/VideoGrid';
import VideoModal from './components/VideoModal';
import Header from './components/Header';
import { fetchVideos } from './services/api';

function App() {
  const [videos, setVideos] = useState([]);
  const [selectedVideo, setSelectedVideo] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadVideos();
  }, []);

  const loadVideos = async () => {
    try {
      setLoading(true);
      const videosData = await fetchVideos();
      setVideos(videosData);
      setError(null);
    } catch (err) {
      setError('Failed to load videos');
      console.error('Error loading videos:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleVideoClick = (video) => {
    setSelectedVideo(video);
  };

  const handleCloseModal = () => {
    setSelectedVideo(null);
  };

  const handleRefresh = () => {
    loadVideos();
  };

  return (
    <div className="App">
      <Header onRefresh={handleRefresh} />
      
      <main className="main-content">
        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Loading videos...</p>
          </div>
        )}
        
        {error && (
          <div className="error">
            <p>{error}</p>
            <button onClick={loadVideos}>Retry</button>
          </div>
        )}
        
        {!loading && !error && (
          <>
            {videos.length === 0 ? (
              <div className="empty-state">
                <h2>No videos found</h2>
                <p>Add MP4 files to the backend/uploads folder to get started</p>
              </div>
            ) : (
              <VideoGrid videos={videos} onVideoClick={handleVideoClick} />
            )}
          </>
        )}
      </main>
      
      {selectedVideo && (
        <VideoModal 
          video={selectedVideo} 
          onClose={handleCloseModal} 
        />
      )}
    </div>
  );
}

export default App;