"""
Command-line runner for the Music Recommender Simulation
with multiple scoring strategies.
"""

from tabulate import tabulate

from recommender import load_songs, Recommender, UserProfile
from recommender import genre_first, mood_first, energy_focused

def main() -> None:
    # -------------------------
    # Load songs from CSV
    # -------------------------
    songs = load_songs("../data/songs.csv")
    print(f"Loaded songs: {len(songs)}")

    # -------------------------
    # Define user profiles with strategies
    # -------------------------
    profiles = [
        (
            "Chill Lofi",
            UserProfile(
                favorite_genre="lofi",
                favorite_mood="chill",
                target_energy=0.35,
                target_danceability=0.35,
                target_relaxation=0.9,
                likes_acoustic=True,
            ),
            genre_first
        ),
        (
            "High-Energy Pop",
            UserProfile(
                favorite_genre="pop",
                favorite_mood="happy",
                target_energy=0.85,
                target_danceability=0.8,
                target_relaxation=0.3,
                likes_acoustic=False,
            ),
            energy_focused
        ),
        (
            "Deep Intense Rock",
            UserProfile(
                favorite_genre="rock",
                favorite_mood="intense",
                target_energy=0.9,
                target_danceability=0.7,
                target_relaxation=0.2,
                likes_acoustic=False,
            ),
            mood_first
        ),
        (
            "Conflicting Edge Case",
            UserProfile(
                favorite_genre="jazz",
                favorite_mood="sad",
                target_energy=0.9,
                target_danceability=0.2,
                target_relaxation=0.8,
                likes_acoustic=True,
            ),
            genre_first
        ),
    ]

    # -------------------------
    # Generate recommendations
    # -------------------------
    for profile_name, user, strategy in profiles:
        print(f"\n{'='*50}")
        print(f"Top recommendations for {profile_name} listener "
              f"(Strategy: {strategy.__name__})")
        print(f"{'='*50}\n")

        recommender = Recommender(songs, strategy=strategy)
        recommendations = recommender.recommend(user, k=5)

        rows = [
            [idx, song.title, song.artist, song.genre, f"{score:.3f}", reasons or "—"]
            for idx, (song, score, reasons) in enumerate(recommendations, start=1)
        ]
        print(tabulate(
            rows,
            headers=["Rank", "Song", "Artist", "Genre", "Score", "Reasons"],
            tablefmt="outline",
            maxcolwidths=[None, 30, 20, 10, None, 40],
        ))


if __name__ == "__main__":
    main()