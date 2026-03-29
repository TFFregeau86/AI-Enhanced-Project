# src/recommender.py
from typing import List, Tuple, Callable
from dataclasses import dataclass
import csv
import random

# =========================
# Data Models
# =========================

@dataclass
class Song:
    """Represents a song with audio features and metadata."""
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float
    relaxation: float = 0.5
    popularity: float = 50.0        # 0–100
    decade: str = "Unknown"         # e.g., "2010s"
    mood_tags: str = ""             # e.g., "nostalgic;chill"

@dataclass
class UserProfile:
    """Represents a user's music preferences and listening profile."""
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    target_danceability: float
    target_relaxation: float
    likes_acoustic: bool

# =========================
# Load Songs
# =========================

def load_songs(csv_path: str) -> List[Song]:
    """Load songs from a CSV file into Song objects."""
    songs = []
    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for i, row in enumerate(reader):
            try:
                song = Song(
                    id=int(row.get("id", i)),
                    title=row.get("title", "").strip(),
                    artist=row.get("artist", "").strip(),
                    genre=row.get("genre", "").strip(),
                    mood=row.get("mood", "").strip(),
                    energy=float(row.get("energy", 0.5)),
                    tempo_bpm=float(row.get("tempo_bpm", 120)),
                    valence=float(row.get("valence", 0.5)),
                    danceability=float(row.get("danceability", 0.5)),
                    acousticness=float(row.get("acousticness", 0.5)),
                    relaxation=float(row.get("relaxation", 0.5)),
                    popularity=float(row.get("popularity", 50)),
                    decade=row.get("decade", "Unknown"),
                    mood_tags=row.get("mood_tags", "")
                )
                songs.append(song)
            except ValueError as e:
                print(f"[WARN] Skipping row {i}: {e}")
    return songs

# =========================
# Scoring Strategies
# =========================

def genre_first(user: UserProfile, song: Song) -> Tuple[float, str]:
    """Prioritize genre first, then mood and other features."""
    score, reasons = 0.0, []

    # Genre
    if song.genre.lower() == user.favorite_genre.lower():
        score += 4
        reasons.append("matches your favorite genre")
    else:
        score -= 1

    # Mood
    if song.mood.lower() == user.favorite_mood.lower():
        score += 1
        reasons.append("fits your mood")
    if user.favorite_mood.lower() in song.mood_tags.lower().split(";"):
        score += 1
        reasons.append("matches a detailed mood tag")

    # Energy, danceability, relaxation
    score += max(0, 1 - abs(song.energy - user.target_energy)) * 2
    score += max(0, 1 - abs(song.danceability - user.target_danceability)) * 2
    score += max(0, 1 - abs(song.relaxation - user.target_relaxation)) * 2

    # Acoustic preference
    if user.likes_acoustic:
        score += song.acousticness
        if song.acousticness > 0.6:
            reasons.append("acoustic feel")

    # Tempo
    score += max(0, 1 - abs(song.tempo_bpm - 120)/100)

    # Popularity & decade
    score += song.popularity / 100
    if song.popularity > 75:
        reasons.append("popular track")
    if song.decade == "2010s":
        score += 0.5
        reasons.append("from the 2010s era")

    # Randomness
    score += random.uniform(0, 0.2)

    normalized = round(min(1.0, max(0.0, score / 17.0)), 3)
    explanation = ", ".join(reasons)
    if explanation:
        explanation = explanation[0].upper() + explanation[1:] + "."
    return normalized, explanation

def mood_first(user: UserProfile, song: Song) -> Tuple[float, str]:
    """Prioritize mood first, then genre and other features."""
    score, reasons = 0.0, []

    # Mood
    if song.mood.lower() == user.favorite_mood.lower():
        score += 4
        reasons.append("fits your mood")
    if user.favorite_mood.lower() in song.mood_tags.lower().split(";"):
        score += 1
        reasons.append("matches a detailed mood tag")

    # Genre
    if song.genre.lower() == user.favorite_genre.lower():
        score += 1
        reasons.append("matches your favorite genre")

    # Energy, danceability, relaxation
    score += max(0, 1 - abs(song.energy - user.target_energy)) * 2
    score += max(0, 1 - abs(song.danceability - user.target_danceability)) * 2
    score += max(0, 1 - abs(song.relaxation - user.target_relaxation)) * 2

    # Acoustic
    if user.likes_acoustic:
        score += song.acousticness
        if song.acousticness > 0.6:
            reasons.append("acoustic feel")

    # Tempo
    score += max(0, 1 - abs(song.tempo_bpm - 120)/100)

    # Popularity & decade
    score += song.popularity / 100
    if song.popularity > 75:
        reasons.append("popular track")
    if song.decade == "2010s":
        score += 0.5
        reasons.append("from the 2010s era")

    # Randomness
    score += random.uniform(0, 0.2)

    normalized = round(min(1.0, max(0.0, score / 17.0)), 3)
    explanation = ", ".join(reasons)
    if explanation:
        explanation = explanation[0].upper() + explanation[1:] + "."
    return normalized, explanation

def energy_focused(user: UserProfile, song: Song) -> Tuple[float, str]:
    """Prioritize energy and danceability, then genre/mood."""
    score, reasons = 0.0, []

    # Energy & Danceability
    energy_score = max(0, 1 - abs(song.energy - user.target_energy)) * 3
    dance_score = max(0, 1 - abs(song.danceability - user.target_danceability)) * 3
    score += energy_score + dance_score
    if energy_score > 2.0:
        reasons.append("high energy match")
    if dance_score > 2.0:
        reasons.append("danceable")

    # Mood & Genre
    if song.mood.lower() == user.favorite_mood.lower():
        score += 1
        reasons.append("fits your mood")
    if user.favorite_mood.lower() in song.mood_tags.lower().split(";"):
        score += 1
        reasons.append("matches a detailed mood tag")
    if song.genre.lower() == user.favorite_genre.lower():
        score += 1
        reasons.append("matches your favorite genre")

    # Relaxation & Acoustic
    score += max(0, 1 - abs(song.relaxation - user.target_relaxation)) * 1.5
    if user.likes_acoustic:
        score += song.acousticness
        if song.acousticness > 0.6:
            reasons.append("acoustic feel")

    # Tempo, popularity, decade
    score += max(0, 1 - abs(song.tempo_bpm - 120)/100)
    score += song.popularity / 100
    if song.popularity > 75:
        reasons.append("popular track")
    if song.decade == "2010s":
        score += 0.5
        reasons.append("from the 2010s era")

    # Randomness
    score += random.uniform(0, 0.2)

    normalized = round(min(1.0, max(0.0, score / 17.0)), 3)
    explanation = ", ".join(reasons)
    if explanation:
        explanation = explanation[0].upper() + explanation[1:] + "."
    return normalized, explanation

# =========================
# Recommender Class
# =========================

class Recommender:
    """Recommender system with selectable scoring strategy and diversity penalties."""
    def __init__(self, songs: List[Song], strategy: Callable = genre_first):
        self.songs = songs
        self.strategy = strategy

    def score_song(self, user: UserProfile, song: Song) -> Tuple[float, str]:
        return self.strategy(user, song)

    def recommend(
        self,
        user: UserProfile,
        k: int = 5,
        artist_penalty: float = 0.8,
        genre_penalty: float = 0.9,
    ) -> List[Tuple[Song, float, str]]:
        """
        Return top-k songs using greedy diversity-aware selection.
        Penalizes duplicate artists and over-represented genres to improve diversity.
        """
        # Compute base scores
        candidates: List[Tuple[Song, float, str]] = [
            (song, *self.score_song(user, song)) for song in self.songs
        ]
        selected: List[Tuple[Song, float, str]] = []
        seen_artists: dict[str, int] = {}
        seen_genres: dict[str, int] = {}

        for _ in range(min(k, len(candidates))):
            best_song, best_score, best_reason = None, -1.0, ""

            for song, base_score, reason in candidates:
                score = base_score
                if seen_artists.get(song.artist, 0) > 0:
                    score *= artist_penalty
                if seen_genres.get(song.genre, 0) > 0:
                    score *= genre_penalty
                if score > best_score:
                    best_score, best_song, best_reason = score, song, reason

            if best_song is None:
                break

            selected.append((best_song, round(best_score, 3), best_reason))
            seen_artists[best_song.artist] = seen_artists.get(best_song.artist, 0) + 1
            seen_genres[best_song.genre] = seen_genres.get(best_song.genre, 0) + 1
            candidates = [(s, sc, r) for s, sc, r in candidates if s is not best_song]

        return selected