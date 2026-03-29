# 🎵 Music Recommender Simulation

## Project Summary

This version implements a Python CLI-first music recommender simulation.
It scores songs from a small CSV catalog against user profiles based on genre,
mood, energy, danceability, relaxation, and acoustic preference.
The system explains why each song was recommended, allowing easy exploration
of different user tastes.

---

## How The System Works

### 1. Dataset
The system uses a CSV of songs with features such as:  
`genre`, `mood`, `energy`, `tempo_bpm`, `valence`, `danceability`, `acousticness`, `relaxation`.  

- The dataset was expanded to include 5–10 additional songs for diversity.  
- Numerical features are scaled from `0.0–1.0`.  

---

### 2. User Profiles
Each user profile contains preferences such as:  
- Favorite genre and mood  
- Target energy, danceability, relaxation  
- Acoustic preference (`True`/`False`)  

**Example: Chill Lofi**
```text
favorite_genre: lofi
favorite_mood: chill
target_energy: 0.35
target_danceability: 0.35
target_relaxation: 0.9
likes_acoustic: True

### 3. Algorithm Recipe
Each song is scored according to a weighted formula:


Total Score = 3genre_match + 2mood_match
+ 3energy_similarity
+ 2danceability_similarity
+ 2relaxation_similarity
+ 1acoustic_bonus


**Feature Scoring Details:**
- **Genre & Mood:** Exact match = full points, else 0.  
- **Energy, Danceability, Relaxation:** Score decreases linearly as the song value moves away from user preference:  


score_feature = max(0, 1 - |song_value - user_pref|) * weight
- **Acoustic preference:** Adds a bonus if the user likes acoustic and the song is acoustic.

---

### 4. Data Flow
1. Load songs from CSV into memory.  
2. For each song:
   - Compare against the user profile.  
   - Calculate a numeric score based on the algorithm recipe.  
   - Generate an explanation string for why the song was scored that way.  
3. Sort all songs by score (descending).  
4. Return the top K recommendations.

---

### 5. Potential Biases
- Genre is heavily weighted, which might **ignore great songs in other genres** that match mood or energy.  
- Numerical preferences assume linear similarity, which may not reflect subjective “vibe.”  
- Users who like acoustic music may see skewed results if most songs are electric.

---

### 6. Data Flow Visualization (Mermaid.js)

```mermaid
flowchart TD
    A[Load songs.csv] --> B[Iterate through each song]
    B --> C[Compare song to user profile]
    C --> D[Calculate feature scores: genre, mood, energy, danceability, relaxation, acoustic]
    D --> E[Sum weighted scores & create explanation string]
    E --> F[Sort songs by score descending]
    F --> G[Return top K recommendations]

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Experiments You Tried

Reduced genre weight from 3 → 2 to increase recommendation diversity.
Added slight randomness to prevent identical top results.
Tested multiple profiles (Chill Lofi, Intense Rock) to validate scoring logic and explanation output.

---

## Limitations and Risks

Strong bias toward genre matching can ignore songs that match mood or energy but are in a different genre.
Linear scoring may not fully capture subjective “vibe.”
Acoustic preference skews results when catalog is mostly electric.
Small catalog only; no consideration for lyrics, language, or popularity.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Building this system highlighted how even simple weighted scoring produces meaningful recommendations.
Genre bias strongly impacts results, emphasizing the need to balance multiple user preferences.
This simulation illustrates the trade-offs real-world recommenders make, where subjective judgment still matters.


---

## 7. `model_card_template.md`

[**Model Card**](model_card.md) – details the algorithm, intended use, strengths, limitations, and reflection.

```markdown
# 🎧 Model Card - Music Recommender Simulation

## 1. Model Name

Give your recommender a name, for example:

> VibeFinder 1.0

---

## 2. Intended Use

This model recommends 3–5 songs from a small CSV catalog based on a user’s preferred genre, mood, and target energy, danceability, and relaxation.

It is intended for classroom learning and experimentation, not for production use or real users.

---

## 3. How It Works (Short Explanation)

The recommender scores each song based on how well it matches the user’s preferences:

Features considered: genre, mood, energy, danceability, relaxation, acousticness.
User input: favorite genre and mood, target energy, danceability, relaxation, and acoustic preference.
Scoring: Each song gets points for matching genre and mood, closeness to target energy/danceability/relaxation, and acoustic preference. A small random factor ensures diversity. Songs are ranked by their total score, and the top results are returned with explanations for why they were chosen.

---

## 4. Data

Number of songs: 22 in data/songs.csv.
Modifications: Added extra songs for diversity.
Genres/Moods represented: lofi, rock, pop, chill, intense, etc.
Taste reflected: Mostly generic preferences aimed at demonstrating scoring logic; not tied to any real users.

---

## 5. Strengths

Provides transparent explanations for each recommendation.
Works well for small catalogs with clearly defined user profiles.
Easy to experiment with weights, energy, or mood adjustments.
Simple, understandable scoring system.

---

## 6. Limitations and Bias

I tested the recommender system using several user profiles, including “Chill Lofi,” “High-Energy Pop,” “Deep Intense Rock,” and a conflicting edge-case profile with mixed preferences.

For the “Chill Lofi” profile, the recommendations were highly accurate, consistently returning lofi-style tracks with matching mood and acoustic qualities. However, the results were very similar to each other, showing a lack of diversity and suggesting a potential filter bubble effect.

The “High-Energy Pop” and “Deep Intense Rock” profiles produced mostly relevant top results, but some unexpected songs appeared lower in the rankings. Notably, the song “Gym Hero” appeared in both profiles despite not matching the rock genre. This suggests that features like energy and danceability may be weighted too strongly, allowing high-energy songs to rank well even when genre alignment is weak.

The conflicting edge-case profile revealed a limitation in the scoring logic. When given contradictory preferences, the system defaulted to certain features (such as acoustic or genre) rather than balancing all inputs effectively. As a result, the recommendations did not fully reflect the intended high-energy aspect of the profile.

Overall, the system performs well for clear and consistent preferences but struggles with diversity, feature balance, and conflicting inputs.

---

## 7. Evaluation

I tested the recommender system using several user profiles, including “Chill Lofi,” “High-Energy Pop,” “Deep Intense Rock,” and a conflicting edge-case profile with mixed preferences.

For the “Chill Lofi” profile, the system produced highly accurate results, consistently recommending songs that matched the user’s preferred genre, mood, and acoustic qualities. However, the recommendations were very similar to each other, indicating limited diversity and a potential filter bubble effect.

For the “High-Energy Pop” and “Deep Intense Rock” profiles, the system showed clear improvement after adjusting the scoring logic. Songs that matched the user’s preferred genre ranked significantly higher, while mismatched songs received noticeably lower scores. For example, the track “Gym Hero” previously appeared across multiple profiles with relatively high rankings, but after introducing a stronger genre penalty, it dropped in rank for non-matching genres. This demonstrates better alignment between recommendations and user preferences.

The updated scoring also created a clearer separation between strong and weak matches. In the “Deep Intense Rock” profile, the top two songs scored around 0.80, while lower-ranked songs dropped sharply, making the ranking more interpretable and meaningful.

However, the system still struggles with conflicting preferences. In the edge-case profile, where user inputs included contradictory features, the recommender defaulted to certain attributes (such as genre or acoustic qualities) while ignoring others like energy. This suggests the model does not effectively balance competing signals.

Overall, the system performs well for clear and consistent preferences and improved significantly after tuning feature weights, but it still has limitations in handling conflicting inputs and maintaining diversity.

---

## 8. Future Work

Add support for multiple users or group recommendations.
Introduce diversity weighting so less popular genres aren’t ignored.
Include additional song features like tempo ranges or lyric sentiment.
Integrate larger datasets or connect to streaming APIs.

---

## 9. Personal Reflection

This project showed me how small changes in scoring weights can have a big impact on recommendations. Adjusting features like energy and genre completely changed which songs appeared at the top.

I was surprised that a simple rule-based system could still feel like a real recommender. In many cases, the results matched my expectations, especially for clear user profiles.

I also learned that bias can easily appear in systems like this. For example, high-energy songs were initially recommended too often across different profiles. Fixing this required carefully balancing the scoring logic.

If I continued this project, I would focus on improving how the system handles more complex and conflicting preferences and adding more data to make the recommendations more realistic.
