# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

Give your model a short, descriptive name.  
Example: **VibeMatch 1.0**

---

## 2. Intended Use  

This model recommends 3–5 songs from a small CSV catalog based on a user’s preferences, including genre, mood, energy, danceability, relaxation, and acoustic preference.

It assumes users can describe their music taste using these features. The system is intended for classroom learning and experimentation, not for real users or production environments.

---

## 3. How the Model Works  

The recommender scores each song by comparing it to a user profile.

It looks at features such as genre, mood, energy, danceability, relaxation, tempo, and acousticness. Songs receive points for matching the user’s favorite genre and mood. It also calculates how close a song’s energy, danceability, and relaxation are to the user’s target values.

If a song does not match the user’s preferred genre, a penalty is applied to reduce its score. A small amount of randomness is added to avoid identical rankings.

During development, I adjusted the scoring by reducing the influence of energy and increasing the penalty for genre mismatches. I also added a final scaling step to lower scores for songs outside the preferred genre, which improved recommendation accuracy.

---

## 4. Data  

The dataset contains 22 songs stored in songs.csv.

Each song includes features such as genre, mood, energy, tempo, valence, danceability, acousticness, and relaxation. I added additional songs to increase diversity, but the dataset is still small and limited.

It does not include important aspects of music like lyrics, language, or popularity, which means the recommendations are simplified and not fully realistic.

---

## 5. Strengths  

The system works well for users with clear and consistent preferences. For example, the “Chill Lofi” profile consistently received recommendations that matched the expected genre and vibe.

The scoring system is transparent and easy to understand, and the explanation output helps show why each song was recommended.

After adjusting the weights, the model improved its ability to rank genre-matching songs higher and create a clear separation between strong and weak matches. 

---

## 6. Limitations and Bias 

The system shows a strong bias toward genre matching, which can cause it to ignore songs that match other features like mood or energy.

It can also over-prioritize certain features. During testing, high-energy songs appeared across multiple user profiles even when the genre did not match, showing that energy can dominate the scoring if not balanced properly.

The model tends to create a filter bubble for users with specific preferences, returning very similar songs with limited diversity.

It does not handle conflicting preferences well. When a user profile includes mixed or contradictory inputs, the system tends to favor one feature (such as genre or acousticness) instead of balancing all preferences.

Finally, the small dataset limits diversity and may bias results toward the most common genres in the catalog.

---

## 7. Evaluation  

I tested the recommender using several user profiles, including “Chill Lofi,” “High-Energy Pop,” “Deep Intense Rock,” and a conflicting edge-case profile.

I examined the top 5 recommendations for each profile and checked whether they matched the expected genre and vibe. One key issue I found was that a high-energy song appeared across multiple profiles, even when it did not match the genre.

To test the system further, I modified the scoring by increasing the importance of energy. This caused high-energy songs to dominate the results. After adding a stronger penalty for genre mismatches and adjusting weights, the recommendations became more accurate and better aligned with user preferences.

The updated system also created a clearer gap between top-ranked songs and lower-ranked ones, making the results easier to interpret.

---

## 8. Future Work  

Expand the dataset to include more songs and genres
Add features like lyrics, popularity, or user listening history
Improve handling of conflicting preferences
Increase diversity in recommendations to avoid repetition

---

## 9. Personal Reflection  

This project showed me how small changes in scoring weights can have a big impact on recommendations. Adjusting features like energy and genre completely changed which songs appeared at the top.

I was surprised that a simple rule-based system could still feel like a real recommender. In many cases, the results matched my expectations, especially for clear user profiles.

I also learned that bias can easily appear in systems like this. For example, high-energy songs were initially recommended too often across different profiles. Fixing this required carefully balancing the scoring logic.

If I continued this project, I would focus on improving how the system handles more complex and conflicting preferences and adding more data to make the recommendations more realistic.
