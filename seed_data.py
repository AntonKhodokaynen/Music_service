from sqlmodel import Session, text
from database import engine
from models import *
from datetime import date

with Session(engine) as session:
    session.exec(text("TRUNCATE TABLE playlist_tracks, track_genres, user_followed_artists, listening_history, subscriptions, playlists, tracks, albums, artists, users, genres RESTART IDENTITY CASCADE;"))
    session.commit()

    genres = ["Pop", "Rock", "Hip-Hop", "Electronic", "R&B", "Latin", "K-Pop", "Indie"]
    for g in genres:
        session.add(Genre(name=g))
    session.commit()

    users = [
        User(username="alice_music", email="alice@example.com", password_hash="xxx", subscription_type="premium"),
        User(username="bob_rocker", email="bob@example.com", password_hash="xxx"),
        User(username="carl_dj", email="carl@example.com", password_hash="xxx", subscription_type="premium"),
    ]
    session.add_all(users)
    session.commit()

    artists = [
        Artist(name="Taylor Swift", debut_year=2006),
        Artist(name="The Weeknd", debut_year=2010),
        Artist(name="Drake", debut_year=2006),
        Artist(name="Bad Bunny", debut_year=2016),
        Artist(name="BTS", debut_year=2013),
        Artist(name="Billie Eilish", debut_year=2015),
        Artist(name="Arctic Monkeys", debut_year=2002),
        Artist(name="Post Malone", debut_year=2015),
    ]
    session.add_all(artists)
    session.commit()

    albums = [
        Album(title="Midnights", artist_id=1, release_date=date(2022, 10, 21)),
        Album(title="Dawn FM", artist_id=2, release_date=date(2022, 1, 7)),
        Album(title="For All The Dogs", artist_id=3, release_date=date(2023, 10, 6)),
        Album(title="Un Verano Sin Ti", artist_id=4, release_date=date(2022, 5, 6)),
    ]
    session.add_all(albums)
    session.commit()

    tracks_data = [
        ("Anti-Hero", 1, 1, 201, "Pop"),
        ("Lavender Haze", 1, 1, 202, "Pop"),
        ("Blinding Lights", 2, 2, 200, "R&B"),
        ("Take My Breath", 2, 2, 218, "Electronic"),
        ("Rich Flex", 3, 3, 239, "Hip-Hop"),
        ("Tití Me Preguntó", 4, 4, 243, "Latin"),
    ]
    for title, album_id, artist_id, dur, genre in tracks_data:
        track = Track(title=title, album_id=album_id, artist_id=artist_id, duration_sec=dur, audio_url=f"https://music.example.com/{title.lower().replace(' ', '_')}.mp3", genre=genre)
        session.add(track)
    session.commit()
