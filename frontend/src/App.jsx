import { useState } from 'react';
import { Loader2, Play, RefreshCw } from 'lucide-react';
import { mockCandidates } from './sample_data';
import './index.css';

const API_URL = 'http://127.0.0.1:8000';

function App() {
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const handleRunRanker = async () => {
    setLoading(true);
    setError(null);
    setResults(null);
    
    try {
      const response = await fetch(`${API_URL}/rank`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          candidates: mockCandidates,
          top_n: 10
        })
      });
      
      if (!response.ok) {
        throw new Error(`API Error: ${response.statusText}`);
      }
      
      const data = await response.json();
      setResults(data);
    } catch (err) {
      console.error(err);
      setError("Failed to connect to backend. Ensure FastAPI is running on port 8000.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <header className="header">
        <div className="brand">
          <div className="brand-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect>
              <line x1="8" y1="21" x2="16" y2="21"></line>
              <line x1="12" y1="17" x2="12" y2="21"></line>
            </svg>
          </div>
          <h2>Redrob Engine</h2>
          <span className="badge">v1.0.0</span>
        </div>
      </header>

      {!results && !loading && (
        <section className="hero animate-fade-in">
          <h1>Intelligent Candidate Discovery</h1>
          <p>
            Evaluate profiles against the Senior AI Engineer requirements using a custom local TF-IDF, BM25, and rules-based ranking pipeline. No API keys required.
          </p>
          
          <div style={{ marginTop: '1rem', display: 'flex', gap: '1rem' }}>
            <button className="btn-primary" onClick={handleRunRanker}>
              <Play size={16} />
              Run Evaluation
            </button>
          </div>
          {error && <p style={{ color: '#ef4444', marginTop: '1rem', fontSize: '0.875rem' }}>{error}</p>}
        </section>
      )}

      {loading && (
        <div className="loading-state animate-fade-in">
          <Loader2 className="spinner" size={32} />
          <div className="loading-text">Computing hybrid scores across 6 dimensions...</div>
        </div>
      )}

      {results && !loading && (
        <main className="animate-fade-in">
          <div className="results-header">
            <div>
              <h2>Ranked Results</h2>
              <div className="results-meta">
                Evaluated {results.total_candidates} profiles in {results.processing_time_seconds}s
              </div>
            </div>
            <button className="btn-secondary" onClick={() => setResults(null)}>
              <RefreshCw size={14} style={{ display: 'inline', marginRight: '6px', verticalAlign: '-2px' }}/>
              Reset
            </button>
          </div>

          <div className="candidate-list">
            {results.results.map((rc, idx) => {
              const mockOriginal = mockCandidates.find(c => c.candidate_id === rc.candidate_id);
              
              return (
                <div key={rc.candidate_id} className={`candidate-card animate-fade-in delay-${(idx % 3) + 1} rank-${rc.rank}`}>
                  <div className="rank-indicator">
                    <span className="rank-number">{rc.rank}</span>
                  </div>
                  
                  <div className="card-content">
                    <div className="card-top">
                      <div>
                        <h3 className="candidate-name">{mockOriginal?.profile?.headline || rc.candidate_id}</h3>
                        <div className="candidate-role">
                          {mockOriginal?.profile?.current_title} at {mockOriginal?.profile?.current_company}
                        </div>
                      </div>
                      <div className="score-box">
                        <div className="score-value">{(rc.score * 100).toFixed(1)}%</div>
                        <div className="score-label">Match</div>
                      </div>
                    </div>

                    <div className="tags">
                      {mockOriginal?.skills?.map((s, i) => (
                        <span key={i} className="tag">{s.name}</span>
                      ))}
                    </div>

                    <div className="reasoning-box">
                      {rc.reasoning}
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </main>
      )}
    </>
  );
}

export default App;
