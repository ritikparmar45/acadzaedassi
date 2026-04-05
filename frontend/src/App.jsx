import React, { useState, useEffect } from 'react';
import { fetchAnalyze, fetchRecommend, fetchLeaderboard } from './api';

function App() {
  const [selectedStudent, setSelectedStudent] = useState('STU001');
  const [analysis, setAnalysis] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [leaderboard, setLeaderboard] = useState([]);
  const [activeTab, setActiveTab] = useState('dashboard');

  const students = Array.from({ length: 10 }, (_, i) => `STU00${i + 1}`);

  useEffect(() => {
    loadData();
    const interval = setInterval(loadLeaderboard, 30000); // Update leaderboard every 30s
    return () => clearInterval(interval);
  }, [selectedStudent]);

  const loadData = async () => {
    const [anaData, recData, leadData] = await Promise.all([
      fetchAnalyze(selectedStudent),
      fetchRecommend(selectedStudent),
      fetchLeaderboard()
    ]);
    setAnalysis(anaData);
    setRecommendations(recData);
    setLeaderboard(leadData);
  };

  const loadLeaderboard = async () => {
    setLeaderboard(await fetchLeaderboard());
  };

  return (
    <div className="container zoom-in">
      {/* Header */}
      <div className="header">
        <div>
          <h1 style={{fontSize: '2.5rem', fontWeight: '800', background: 'linear-gradient(90deg, #fff, #94a3b8)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent'}}>EdTech DOST</h1>
          <p style={{color: 'var(--text-muted)'}}>Intelligent Recommender System (JEE/NEET)</p>
        </div>
        <div style={{display: 'flex', gap: '1rem'}}>
          <select value={selectedStudent} onChange={(e) => setSelectedStudent(e.target.value)}>
            {students.map(s => <option key={s} value={s}>{s}</option>)}
          </select>
          <button className="btn" onClick={() => setActiveTab(activeTab === 'dashboard' ? 'leaderboard' : 'dashboard')}>
            {activeTab === 'dashboard' ? 'Show Leaderboard' : 'Back to Dashboard'}
          </button>
        </div>
      </div>

      {activeTab === 'dashboard' ? (
        <div className="grid">
          {/* Left Column: Analysis */}
          <div className="glass-card">
            <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem'}}>
              <h2>Performance Analytics</h2>
              <span className="badge badge-success">Live</span>
            </div>

            {analysis ? (
              <>
                <div className="stats-grid">
                  <div style={{textAlign: 'center', padding: '1rem', background: 'rgba(255,255,255,0.05)', borderRadius: '1rem'}}>
                    <p style={{fontSize: '0.75rem', textTransform: 'uppercase', color: 'var(--text-muted)'}}>Accuracy</p>
                    <p style={{fontSize: '2rem', fontWeight: 'bold'}}>{analysis.overall_accuracy}%</p>
                    <div className="progress-bar"><div className="progress-fill" style={{width: `${analysis.overall_accuracy}%`}}></div></div>
                  </div>
                  <div style={{textAlign: 'center', padding: '1rem', background: 'rgba(255,255,255,0.05)', borderRadius: '1rem'}}>
                    <p style={{fontSize: '0.75rem', textTransform: 'uppercase', color: 'var(--text-muted)'}}>Avg Speed/Q</p>
                    <p style={{fontSize: '1.5rem', fontWeight: 'bold'}}>{analysis.avg_time_per_question} mins</p>
                    <p style={{fontSize: '0.75rem', color: analysis.avg_time_per_question > 3 ? 'var(--danger)' : 'var(--success)'}}>
                      {analysis.avg_time_per_question > 3 ? 'Needs improvement' : 'Optimal pace'}
                    </p>
                  </div>
                </div>

                <div style={{marginTop: '2.5rem'}}>
                  <h3>Chapter Breakdown</h3>
                  <div style={{marginTop: '1rem', display: 'flex', gap: '0.5rem', flexWrap: 'wrap'}}>
                    {Object.entries(analysis.chapter_breakdown).map(([chapter, acc]) => (
                      <div key={chapter} style={{padding: '0.5rem 1rem', background: 'rgba(56, 189, 248, 0.1)', border: '1px solid rgba(56, 189, 248, 0.2)', borderRadius: '0.75rem', fontSize: '0.85rem'}}>
                        <span style={{color: 'var(--accent-primary)'}}>{chapter}:</span> {acc}
                      </div>
                    ))}
                  </div>
                </div>

                <div style={{marginTop: '2.5rem'}}>
                  <h3>Behavioral Insights</h3>
                  <div style={{marginTop: '1rem', display: 'flex', gap: '0.5rem', flexWrap: 'wrap'}}>
                    {analysis.insights.length > 0 ? (
                      analysis.insights.map(i => <span key={i} className="badge badge-warning">{i}</span>)
                    ) : (
                      <span className="badge badge-success">No issues detected</span>
                    )}
                  </div>
                </div>
              </>
            ) : <p>Loading Analysis...</p>}
          </div>

          {/* Right Column: Recommendations */}
          <div className="glass-card">
            <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem'}}>
              <h2>Personalized DOST Plan</h2>
              <span className="badge badge-warning">AI Generated</span>
            </div>

            {recommendations.length > 0 ? (
              recommendations.map((step, idx) => (
                <div key={idx} className="dost-step">
                  <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start'}}>
                    <div>
                      <p style={{fontSize: '0.75rem', fontWeight: 'bold', color: 'var(--accent-primary)', textTransform: 'uppercase'}}>Step {step.step_number}: {step.dost_type}</p>
                      <h3 style={{margin: '0.25rem 0'}}>{step.target_chapter} ({step.target_subject})</h3>
                    </div>
                  </div>
                  <p style={{color: 'var(--text-muted)', fontSize: '0.9rem', marginTop: '0.5rem'}}>{step.message}</p>
                  <p style={{fontSize: '0.8rem', background: 'rgba(0,0,0,0.2)', padding: '0.5rem', borderRadius: '0.5rem', marginTop: '0.75rem', borderLeft: '2px solid var(--accent-secondary)'}}>
                    <strong>Reasoning:</strong> {step.reasoning}
                  </p>
                  <div style={{marginTop: '0.75rem'}}>
                    <p style={{fontSize: '0.7rem', color: 'var(--text-muted)'}}>Question Pool: {step.question_ids.slice(0, 5).join(', ')}...</p>
                  </div>
                </div>
              ))
            ) : <p>Generating recommendations...</p>}
          </div>
        </div>
      ) : (
        /* Leaderboard View */
        <div className="glass-card zoom-in">
          <div style={{marginBottom: '2rem'}}>
            <h2>Global Student Leaderboard</h2>
            <p style={{color: 'var(--text-muted)'}}>Top performers based on Accuracy, Consistency, and Speed.</p>
          </div>
          <table className="leaderboard-table">
            <thead>
              <tr>
                <th>Rank</th>
                <th>Student</th>
                <th>Total Score</th>
                <th>Accuracy</th>
                <th>Speed</th>
                <th>Top Strength</th>
              </tr>
            </thead>
            <tbody>
              {leaderboard.map((item) => (
                <tr key={item.student_id} style={{background: item.student_id === selectedStudent ? 'rgba(56, 189, 248, 0.1)' : 'transparent'}}>
                  <td>
                    <span className="badge" style={{background: item.rank <= 3 ? 'var(--warning)' : 'var(--glass-border)', color: 'white'}}>
                      #{item.rank}
                    </span>
                  </td>
                  <td>
                    <div style={{fontWeight: 'bold'}}>{item.name}</div>
                    <div style={{fontSize: '0.75rem', color: 'var(--text-muted)'}}>{item.student_id}</div>
                  </td>
                  <td style={{fontSize: '1.2rem', fontWeight: 'bold', color: 'var(--accent-primary)'}}>{item.score}</td>
                  <td>{item.accuracy}%</td>
                  <td>{item.speed} mins/q</td>
                  <td><span className="badge badge-success">{item.strength}</span></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default App;
