import sqlite3

conn = sqlite3.connect("playlist.db")
cursor = conn.cursor()
cursor.execute("DELETE FROM songs")

songs = [
    # ---------------- GYM ----------------
    ("Stronger", "Kanye West", "Hip-Hop", "high", "fast", "gym", "morning"),
    ("Titanium", "David Guetta", "EDM", "high", "fast", "gym", "evening"),
    ("Lose Yourself", "Eminem", "Hip-Hop", "high", "fast", "gym", "night"),
    ("wont bite", "doja cat", "pop", "high", "fast", "gym", "morning"),
    ("i get lonely", "drake", "R&B", "high", "fast", "gym", "morning"),
    ("ring ring ring", "tyler the creator", "hip-hop", "high", "fast", "gym", "evening"),
    ("the kiss-skit", "eminem", "hip hop", "high", "fast", "gym", "night"),
    ("new person same old mistakes", "tame impala", "EDM", "high", "fast", "gym", "morning"),
    ("prove it", "21 savage", "Hip-Hop", "high", "fast", "gym", "morning"),
    ("the night is still young", "nicki minaj", "EDM", "high", "fast", "gym", "evening"),
    ("kevin's heart", "J. cole", "hip-hop", "high", "fast", "gym", "night"),
    ("wendy", "shotgun willy", "hip-hop", "high", "fast", "gym", "night"),
    ("She", "Tyler, The Creator", "Hip-Hop", "medium", "slow", "gym", "morning"),
    ("See You Again", "Tyler, The Creator", "Hip-Hop", "high", "medium", "gym", "morning"),
    ("BEST INTEREST", "Tyler, The Creator", "Hip-Hop", "high", "medium", "gym", "morning"),
    ("Alright", "Kendrick Lamar", "Hip-Hop", "high", "fast", "gym", "morning"),
    ("Sugar On My Tongue", "Tyler, The Creator", "Hip-Hop", "medium", "medium", "gym", "morning"),
    ("WUSYANAME", "Tyler, The Creator", "Hip-Hop", "medium", "slow", "gym", "evening"),
    ("n.h.i.e.", "21 Savage", "Hip-Hop", "high", "medium", "gym", "evening"),
    ("HUMBLE.", "Kendrick Lamar", "Hip-Hop", "high", "fast", "gym", "evening"),
    ("Let Me Calm Down", "Nicki Minaj", "Hip-Hop", "high", "medium", "gym", "evening"),
    ("Famous", "Kanye West", "Hip-Hop", "high", "medium", "gym", "evening"),
    ("I KNOW ?", "Travis Scott", "Hip-Hop", "high", "medium", "gym", "night"),
    ("MY EYES", "Travis Scott", "Hip-Hop", "high", "fast", "gym", "night"),
    ("Superman", "Eminem", "Hip-Hop", "high", "medium", "gym", "night"),
    ("Runnin", "21 Savage", "Hip-Hop", "high", "fast", "gym", "night"),
    ("Forever", "Drake", "Hip-Hop", "high", "fast", "gym", "night"),

    # ---------------- GETTING READY ----------------
    ("Summer's over", "Jordana,TV girl", "indie pop", "high", "fast", "getting_ready", "evening"),
    ("All i really want is you", "The Marias", "Indie", "high", "moderate", "getting_ready", "morning"),
    ("Into You", "Ariana Grande", "Pop", "medium", "fast", "getting_ready", "night"),
    ("7 rings", "Ariana Grande", "Pop", "medium", "moderate", "getting_ready", "evening"),
    ("Run the World", "Beyonce", "Pop", "high", "fast", "getting_ready", "morning"),
    ("Cry about it!", "Kali Ulchis", "Pop", "high", "moderate", "getting_ready", "morning"),
    ("Material Girl", "Madonna", "Pop", "high", "fast", "getting_ready", "morning"),
    ("Vogue", "Madonna", "Pop", "medium", "moderate", "getting_ready", "evening"),
    ("Make up", "Ariana Grande", "Pop", "medium", "fast", "getting_ready", "evening"),
    ("moments", "Jhene Aiko", "R&B", "medium", "moderate", "getting_ready", "night"),
    ("love to dream", "Doja Cat", "Pop", "medium", "moderate", "getting_ready", "morning"),
    ("Cool Girl", "Tove Lo", "Pop", "medium", "moderate", "getting_ready", "evening"),
    ("Sweet to Dream", "Jordana, TV Girl", "Indie Pop", "medium", "moderate", "getting_ready", "morning"),
    ("Breeze!", "Kali Uchis", "R&B/Pop", "high", "moderate", "getting_ready", "morning"),
    ("Hot Girl Summer", "Megan Thee Stallion", "Hip-Hop", "high", "fast", "getting_ready", "morning"),
    ("Hey, Mickey!", "Baby Tate", "Pop", "high", "fast", "getting_ready", "morning"),
    ("Jump the Turnstile", "Jordana, TV Girl", "Indie Pop", "medium", "moderate", "getting_ready", "morning"),
    ("Silk Lingerie", "Kali Uchis", "R&B", "medium", "moderate", "getting_ready", "evening"),
    ("Side To Side", "Ariana Grande", "Pop", "high", "moderate", "getting_ready", "evening"),
    ("Moral Conscience", "Kali Uchis", "R&B", "medium", "moderate", "getting_ready", "evening"),
    ("Better Than Me", "Doja Cat", "R&B/Pop", "medium", "moderate", "getting_ready", "evening"),
    ("Moves", "Suki Waterhouse", "Indie Pop", "medium", "moderate", "getting_ready", "evening"),
    ("Tonight", "Summer Walker", "R&B", "medium", "moderate", "getting_ready", "night"),
    ("Escapism.", "RAYE", "Pop/R&B", "high", "fast", "getting_ready", "night"),
    ("Drunk Dialing...LODT", "Summer Walker", "R&B", "medium", "moderate", "getting_ready", "night"),
    ("Rules", "Doja Cat", "Hip-Hop/Pop", "high", "fast", "getting_ready", "night"),
    ("Haunted", "Beyoncé", "Pop/Electronic", "medium", "moderate", "getting_ready", "night"),


    # ---------------- STUDY / CHILL ----------------
    ("Caroline", "Sombr", "Indie", "low", "slow", "study", "night"),
    ("Male Fantasy", "Billie Eilish", "Indie", "low", "slow", "study", "evening"),
    ("Streetcar", "Daniel Caesar", "R&B", "low", "slow", "study", "night"),
    ("Loose", "Daniel Caesar", "R&B", "low", "slow", "study", "evening"),
    ("Ur so pretty", "Wasia project", "Indie", "low", "slow", "study", "evening"),
    ("Sadness as a gift", "Adrianne Lenker", "Indie", "low", "slow", "study", "night"),
    ("Funeral", "Phoebe Bridgers", "Indie", "low", "slow", "study", "evening"),
    ("Cherry Wine", "Hozier", "Indie", "low", "slow", "study", "night"),
    ("Fade Into You", "Mazzy Star", "Indie", "low", "slow", "study", "night"),
    ("Moon Song", "Phoebe Bridgers", "Indie", "low", "slow", "study", "evening"),
    ("Lemon Boy", "Cavetown", "Indie", "low", "slow", "study", "morning"),
    ("I'll Make Cereal", "Cavetown", "Indie", "low", "slow", "study", "morning"),
    ("Home", "Mac DeMarco", "Indie", "low", "slow", "study", "morning"),
    ("To Get Better", "Wasia Project", "Indie", "low", "slow", "study", "morning"),
    ("Regent's Park", "Bruno Major", "Pop/Indie", "low", "slow", "study", "morning"),
    ("Secret For The Mad", "dodie", "Indie", "low", "slow", "study", "morning"),
    ("Japanese Denim", "Daniel Caesar", "R&B", "low", "slow", "study", "morning"),
    ("To Learn", "Leith Ross", "Indie", "low", "slow", "study", "evening"),
    ("My Lover Is Sleeping", "Wasia Project", "Indie", "low", "slow", "study", "evening"),
    ("Strawberry Blond", "Mitski", "Indie", "low", "slow", "study", "evening"),
    ("Emily I'm Sorry", "boygenius", "Indie", "low", "slow", "study", "evening"),
    ("I Bet on Losing Dogs", "Mitski", "Indie", "low", "slow", "study", "evening"),
    ("Pink in the Night", "Mitski", "Indie", "low", "slow", "study", "night"),
    ("Two Slow Dancers", "Mitski", "Indie", "low", "slow", "study", "night"),
    ("dragon eyes", "Adrianne Lenker", "Indie", "low", "slow", "study", "night"),
    ("To Let A Good Thing Die", "Bruno Major", "Pop/Indie", "low", "slow", "study", "night"),
    ("I Love Me After You", "Mitski", "Indie", "low", "slow", "study", "night"),
]

cursor.executemany("""
INSERT INTO songs (title, artist, genre, energy_level, tempo, situation, time_tag)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", songs)

conn.commit()
conn.close()

print("Sample songs inserted successfully!")
