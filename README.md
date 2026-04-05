# EdTech Recommender System (Dynamic Optimized Study Tasks - DOST)

## Project Overview
This project is a production-level intelligent recommender system designed for an EdTech platform specializing in JEE/NEET preparation. The system analyzes student performance data across multiple sessions, identifies trends in accuracy and speed, and recommends the "Next Best Study Step" (DOST).

## Approach to Analysis
The core of the analysis lies in the `AnalyzerService`. We don't just look at the latest score; we perform a deep dive into the following:
- **Accuracy Trends**: Calculating weighted averages across sessions to see if the student is improving.
- **Time Efficiency**: Measuring seconds-per-question to identify "Slow Solvers."
- **Chapter-wise Breakdown**: Identifying specific weak links in the student's foundation.
- **Behavioral Insights**: Detecting patterns like "High Negative Marking" (guessing behavior) or "Skipping Behavior."

## Recommendation Logic Design
The recommendation engine (`RecommenderService`) uses a rule-based intelligence layer mapped to the `dost_config.json`.
1. **Low Accuracy (< 60%)**: Suggests a **Concept Deep Dive** followed by a **Practice Assignment**. This ensures the student doesn't just keep testing their ignorance.
2. **Slow Solving (> 2 mins/q)**: Triggers a **Speed Race** or **Clicking Power** DOST. These are designed to build mental agility and quick recall.
3. **High Negative Marking**: Recommends **Picking Power**. This task focuses on question selection strategy—teaching students when to skip tricky questions to protect their score.
4. **Mastery (> 80% Accuracy)**: Promotes the student to a **Full Practice Test** or increases the difficulty range of the assignments.

## Marks Normalization Strategy
One of the most challenging parts of this project was handling "messy" data. Our `utils/normalizer.py` handles:
- **Fractions**: `68/100` or `18/25`.
- **Absolute Scores**: `+52 -12` (calculating net marks).
- **Percentages**: `34/75 (45.3%)`.
- **Raw Numbers**: Direct numeric inputs.
Everything is converted into a normalized percentage (0–100) to ensure a consistent baseline for the recommendation rules.

## Debugging Process
The `recommender_buggy.py` file had three critical flaws:
1. **ID Normalization**: It failed to handle MongoDB-style `$oid` objects, causing filtering to return empty sets.
2. **Inverted Logic**: It suggested "Speed Race" to students who were already fast, which misses the educational objective of remediation.
3. **Index Safety**: It lacked checks for empty session history, leading to crashes for new students.
**Fix**: We implemented a `clean_id` helper, inverted the time-threshold logic, and added robust list-bounds checking.

## Assumptions
- Time taken in the input JSON is assumed to be in minutes.
- "High negative marking" is defined as more than 30% of total questions being incorrect.
- If a student's history is empty, we default to a **Revision** task for context gathering.

## Improvements for Future
- **Machine Learning**: Moving from rule-based to a collaborative filtering model to suggest DOSTs based on "what helped similar students."
- **Adaptive Difficulty**: Implementing Item Response Theory (IRT) to calculate "True Difficulty" of questions based on global student success rates.
- **Real-time Leaderboard**: Using Redis for sub-millisecond leaderboard updates.

---
*Built with FastAPI, Pandas, and Python 3.10.*
