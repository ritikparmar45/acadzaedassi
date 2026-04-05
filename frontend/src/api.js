const BASE_URL = 'http://localhost:8000';

export async function fetchAnalyze(studentId) {
  try {
    const response = await fetch(`${BASE_URL}/analyze/${studentId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' }
    });
    if (!response.ok) throw new Error('Analysis failed');
    return await response.json();
  } catch (error) {
    console.error(error);
    return null;
  }
}

export async function fetchRecommend(studentId) {
  try {
    const response = await fetch(`${BASE_URL}/recommend/${studentId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' }
    });
    if (!response.ok) throw new Error('Recommendation failed');
    const data = await response.json();
    return data.recommendations;
  } catch (error) {
    console.error(error);
    return [];
  }
}

export async function fetchLeaderboard() {
  try {
    const response = await fetch(`${BASE_URL}/leaderboard`);
    if (!response.ok) throw new Error('Leaderboard failed');
    return await response.json();
  } catch (error) {
    console.error(error);
    return [];
  }
}
