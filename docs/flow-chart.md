flowchart TD
    A[Load Songs CSV] --> B[For each song in the catalog]
    B --> C[Compare song to User Profile]
    C --> D[Score song based on features]
    D --> E[Store song + score]
    E --> B
    E --> F[After all songs scored]
    F --> G[Sort songs by score descending]
    G --> H[Select Top K songs]
    H --> I[Return ranked recommendations]
    
# Explanation:
///Load Songs CSV (A): The songs are read into memory as dictionaries or Song objects.
///Loop over each song (B): Each song is individually assessed against the user’s preferences.
///Compare to user profile (C): Check genre, mood, energy, danceability, relaxation, and acousticness.
///Score song (D): Apply your scoring logic to calculate a numeric score.
///Store song + score (E): Keep the score alongside the song for ranking.
///Sort songs (G): Once all songs are scored, sort them by descending score.
///Select Top K (H): Pick the highest-ranked songs for the user.
///Return recommendations (I): Output the final list of top suggestions.