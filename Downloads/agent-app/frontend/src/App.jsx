import React, { useState } from 'react';
import { useLazyQuery, gql } from '@apollo/client';
import MovieCard from './components/MovieCard';
import { Search } from 'lucide-react';

const SEARCH_MOVIES = gql`
  query SearchMovies($query: String!) {
    searchMovies(query: $query) {
        title
        year
        description
        director
        posterUrl
    }
  }
`;

function App() {
  const [searchTerm, setSearchTerm] = useState('');
  const [searchMovies, { loading, error, data }] = useLazyQuery(SEARCH_MOVIES);

  const handleSearch = (e) => {
    if (e.key === 'Enter' && searchTerm.trim()) {
      searchMovies({ variables: { query: searchTerm } });
    }
  };

  return (
    <div className="app">
      <header>
        <div className="logo">NETSEARCH</div>
        <div className="search-container">
          <input
            type="text"
            className="search-input"
            placeholder="Search movies with AI (e.g. 'Scary movies from the 80s')..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            onKeyDown={handleSearch}
          />
        </div>
      </header>

      <main className="container">
        {loading && <div className="loading">Asking the AI...</div>}
        {error && <div className="error">Something went wrong. Try again.</div>}
        
        {data && data.searchMovies && (
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '20px', padding: '20px' }}>
            {data.searchMovies.map((movie, index) => (
              <MovieCard key={index} movie={movie} />
            ))}
          </div>
        )}

        {!loading && !data && (
            <div style={{textAlign: 'center', color: '#666', marginTop: '100px'}}>
                <h2>Start searching to see magic happen.</h2>
            </div>
        )}
      </main>
    </div>
  );
}

export default App;
