import React from 'react';

const MovieCard = ({ movie }) => {
  return (
    <div className="movie-card">
      <div className="movie-placeholder">
        {movie.posterUrl ? (
          <img src={movie.posterUrl} alt={movie.title} onError={(e) => e.target.style.display = 'none'} />
        ) : (
          <span>🎬</span>
        )}
      </div>
      <div className="movie-info">
        <h3 className="movie-title">{movie.title}</h3>
        <div className="movie-meta">
          <span>{movie.year}</span>
          <span>{movie.director}</span>
        </div>
        <p className="movie-desc">{movie.description}</p>
      </div>
    </div>
  );
};

export default MovieCard;
