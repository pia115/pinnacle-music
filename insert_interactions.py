import sqlite3

conn = sqlite3.connect("playlist.db")
cursor = conn.cursor()

# Clear old interactions (safe for testing)
cursor.execute("DELETE FROM user_song_interactions")

interactions = [
    # user_id, song_id, liked, replay_count
    (1, 127, 1, 5),   # Fix You – strongly preferred
    (2, 132, 1, 3),   # Cherry Wine
    (3, 135, 0, 4),   # River – replayed but not liked
]

cursor.executemany("""
INSERT INTO user_song_interactions (user_id, song_id, liked, replay_count)
VALUES (?, ?, ?, ?)
""", interactions)

conn.commit()
conn.close()

print("User interactions inserted!")
