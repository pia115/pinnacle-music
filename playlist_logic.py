import sqlite3

def connect_db():
    return sqlite3.connect("playlist.db")

def get_songs_by_context(situation, time_tag):
    conn = connect_db()
    cursor = conn.cursor()

    if time_tag is None or time_tag == "any":
        cursor.execute("""
            SELECT id, title, artist, genre , situation, time_tag
            FROM songs
            WHERE situation = ?
        """, (situation,))
    else:
        cursor.execute("""
            SELECT id, title, artist, genre , situation, time_tag
            FROM songs
            WHERE situation = ? AND time_tag = ?
        """, (situation, time_tag))

    songs = cursor.fetchall()
    conn.close()

    return songs

def get_user_preferences(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT song_id, liked, replay_count
        FROM user_song_interactions
        WHERE user_id = ?
    """, (user_id,))

    preferences = cursor.fetchall()
    conn.close()

    return preferences

def calculate_song_scores(songs, preferences):
    scores = {}

    for song in songs:
        song_id = song[0]
        scores[song_id] = 0

    for pref in preferences:
        song_id, liked, replay_count = pref

        if song_id in scores:
            if liked:
                scores[song_id] += 5
            scores[song_id] += replay_count

    return scores

def generate_playlist(user_id, situation, time_tag):
    import sqlite3
    import random

    conn = sqlite3.connect("playlist.db")
    cursor = conn.cursor()

    all_songs = get_songs_by_context(situation, time_tag)

    preferences = get_user_preferences(user_id)

    if not all_songs:
        all_songs = get_songs_by_context(situation, "any")

    scores = calculate_song_scores(all_songs, preferences)

    scored_songs = []

    for song in all_songs:
        song_id = song[0]
        score = scores.get(song_id, 0)

    # keep your context boost (IMPORTANT)
        if song[4] == situation:
            score += 3

        if time_tag == "any" or song[5] == time_tag:
            score += 2

        scored_songs.append((song, score))

    # 🔥 THIS IS THE MOST IMPORTANT LINE
    scored_songs.sort(key=lambda x: x[1], reverse=True)

    # Add randomness
    final = [s[0] for s in scored_songs[:27]]

    conn.close()
    return final

def update_replay(user_id, song_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT replay_count FROM user_song_interactions
        WHERE user_id=? AND song_id=?
    """, (user_id, song_id))

    row = cursor.fetchone()

    if row:
        cursor.execute("""
            UPDATE user_song_interactions
            SET replay_count = replay_count + 1
            WHERE user_id=? AND song_id=?
        """, (user_id, song_id))
    else:
        cursor.execute("""
            INSERT INTO user_song_interactions (user_id, song_id, replay_count)
            VALUES (?, ?, 1)
        """, (user_id, song_id))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    playlist = generate_playlist(
        user_id=1,
        situation="study",
        time_tag="night"
    )

    print("Generated playlist:")
    for song in playlist:
        print(song)
    
