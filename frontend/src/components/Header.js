import React from 'react';
import './Header.css';

const Header = ({ onRefresh }) => {
  return (
    <header className="header">
      <div className="header-content">
        <h1 className="logo">Vinsight</h1>
        <p className="tagline">AI-Powered Video Summarization</p>
        
        <div className="header-actions">
          <button 
            className="refresh-btn"
            onClick={onRefresh}
            title="Refresh videos"
          >
            ↻ Refresh
          </button>
        </div>
      </div>
    </header>
  );
};

export default Header;