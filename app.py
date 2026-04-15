from flask import Flask, request
from playlist_logic import generate_playlist
from flask import render_template, redirect
from flask import session
import sqlite3

app = Flask(__name__)
app.secret_key = "pia_secret"

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/auth/<mode>", methods=["GET", "POST"])
def auth(mode):
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if mode == "login":
            conn = sqlite3.connect("playlist.db")
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id FROM users WHERE username=? AND password=?",
                (username, password)
            )
            user = cursor.fetchone()
            conn.close()

            if user:
                session["user_id"] = user[0]
                return redirect("/mood")
            else:
                return "Invalid login!"

        elif mode == "signup":
            email = request.form.get("email")

            if not username or not password or not email:
                return "Please fill all fields"

            conn = sqlite3.connect("playlist.db")
            cursor = conn.cursor()
            try:
                cursor.execute(
                    "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                    (username, email, password)
                )
                conn.commit()
                user_id = cursor.lastrowid
                conn.close()
                session["user_id"] = user_id
                return redirect("/mood")
            except Exception as e:
                conn.close()
                return "Username or email already exists: " + str(e)

    return render_template("auth.html", mode=mode)

@app.route("/mood")
def mood():
    return render_template("mood.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
 
        conn = sqlite3.connect("playlist.db")
        cursor = conn.cursor()
 
        try:
            cursor.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, password)
            )
            conn.commit()
            user_id = cursor.lastrowid
            conn.close()
            session["user_id"] = user_id
            return redirect("/mood")
        except Exception as e:
            conn.close()
            print("Signup error:", e)
            return "Signup failed: " + str(e)
 
    return render_template("signup.html")



@app.route("/like", methods=["POST"])
def like_song():
    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]
    song_id = request.form.get("song_id")
    situation = request.form.get("situation")
    time_tag = request.form.get("time_tag")
    show_all = request.form.get("show_all", "false")

    conn = sqlite3.connect("playlist.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id FROM user_song_interactions
        WHERE user_id=? AND song_id=?
    """, (user_id, song_id))
    existing = cursor.fetchone()

    if existing:
        # Each like press = liked stays true + replay_count increments
        # This means the more you like a song, the higher its replay score
        cursor.execute("""
            UPDATE user_song_interactions
            SET liked=1, replay_count = replay_count + 1
            WHERE user_id=? AND song_id=?
        """, (user_id, song_id))
    else:
        # First like: replay_count starts at 1
        cursor.execute("""
            INSERT INTO user_song_interactions (user_id, song_id, liked, replay_count)
            VALUES (?, ?, 1, 1)
        """, (user_id, song_id))

    conn.commit()
    conn.close()

    return redirect(f"/playlist?situation={situation}&time={time_tag}&show_all={show_all}")


def get_liked_ids_for_user(user_id):
    """Returns {song_id: like_count} dict sorted by like_count DESC."""
    conn = sqlite3.connect("playlist.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT song_id, replay_count FROM user_song_interactions
        WHERE user_id=? AND liked=1
        ORDER BY replay_count DESC
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()
    # liked_ids: ordered list of song_ids (most liked first)
    # like_counts: dict of song_id -> how many times liked
    liked_ids = [row[0] for row in rows]
    like_counts = {row[0]: row[1] for row in rows}
    return liked_ids, like_counts


@app.route("/playlist", methods=["GET", "POST"])
def playlist():
    if "user_id" not in session:
        return redirect("/")

    if request.method == "GET":
        situation = request.args.get("situation", "study")
        time_tag = request.args.get("time", "night")
        show_all = request.args.get("show_all", "false") == "true"
        search = ""
    else:
        search = request.form.get("search", "").lower()

        keyword_map = {
            "walking": "gym",
            "running": "gym",
            "workout": "gym",
            "gym": "gym",
            "study": "study",
            "focus": "study",
            "exam": "study",
            "party": "getting_ready",
            "date": "getting_ready",
            "ready": "getting_ready",
            "getting ready": "getting_ready"
        }

        situation = None
        for key in keyword_map:
            if key in search:
                situation = keyword_map[key]
                break

        if situation:
            time_tag = "any"
        else:
            situation = request.form.get("situation", "study")
            time_tag = request.form.get("time", "night")
        show_all = False

    user_id = session["user_id"]

    liked_ids, like_counts = get_liked_ids_for_user(user_id)

    songs = generate_playlist(
        user_id=user_id,
        situation=situation,
        time_tag=time_tag
    )

    # Liked songs first, sorted directly by like_count DESC so cross-playlist
    # songs in liked_ids don't mess up the ordering
    liked_songs = [s for s in songs if s[0] in like_counts]
    liked_songs.sort(key=lambda s: like_counts[s[0]], reverse=True)
    other_songs = [s for s in songs if s[0] not in like_counts]
    songs_sorted = liked_songs + other_songs

    display_name = search.split()[0] if search else situation

    return render_template(
        "result.html",
        songs=songs_sorted,
        situation=situation,
        time_tag=time_tag,
        display_name=display_name,
        liked_ids=liked_ids,
        like_counts=like_counts,
        show_all=show_all
    )


if __name__ == "__main__":
    app.run(debug=True)