from sqlmodel import Session, select
from models import *

def create_user(session: Session, user: User) -> User:
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def get_user_by_id(session: Session, user_id: int) -> Optional[User]:
    return session.get(User, user_id)

def get_user_by_username(session: Session, username: str) -> Optional[User]:
    return session.exec(select(User).where(User.username == username)).first()

def search_tracks(session: Session, query: Optional[str] = None, genre: Optional[str] = None, limit: int = 20):
    stmt = select(Track)
    if query:
        stmt = stmt.where(Track.title.ilike(f"%{query}%"))
    if genre:
        stmt = stmt.where(Track.genre == genre)
    return session.exec(stmt.order_by(Track.play_count.desc()).limit(limit)).all()

def get_artist_tracks(session: Session, artist_id: int):
    return session.exec(select(Track).where(Track.artist_id == artist_id)).all()

def get_user_playlists(session: Session, user_id: int):
    return session.exec(select(Playlist).where(Playlist.user_id == user_id)).all()

def follow_artist(session: Session, user_id: int, artist_id: int):
    link = UserFollowedArtist(user_id=user_id, artist_id=artist_id)
    session.add(link)
    session.commit()

def record_listening(session: Session, user_id: int, track_id: int):
    history = ListeningHistory(user_id=user_id, track_id=track_id)
    session.add(history)
    track = session.get(Track, track_id)
    track.play_count += 1
    session.add(track)
    session.commit()