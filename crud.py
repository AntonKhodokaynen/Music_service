from sqlmodel import Session, select
from models import User, Track, Playlist, PlaylistTrack, Subscription, ListeningHistory
from typing import Optional


def create_user(session: Session, user: User) -> User:
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def get_user_by_id(session: Session, user_id: int) -> Optional[User]:
    return session.get(User, user_id)

def get_user_by_username(session: Session, username: str) -> Optional[User]:
    return session.exec(select(User).where(User.username == username)).first()

def update_user(session: Session, user_id: int, update_data: dict) -> Optional[User]:
    user = session.get(User, user_id)
    if not user:
        return None
    for key, value in update_data.items():
        if hasattr(user, key):
            setattr(user, key, value)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def delete_user(session: Session, user_id: int) -> bool:
    user = session.get(User, user_id)
    if not user:
        return False
    session.delete(user)
    session.commit()
    return True

def create_playlist(session: Session, playlist: Playlist) -> Playlist:
    session.add(playlist)
    session.commit()
    session.refresh(playlist)
    return playlist

def get_playlist(session: Session, playlist_id: int) -> Optional[Playlist]:
    return session.get(Playlist, playlist_id)

def update_playlist(session: Session, playlist_id: int, update_data: dict) -> Optional[Playlist]:
    playlist = session.get(Playlist, playlist_id)
    if not playlist:
        return None
    for key, value in update_data.items():
        if hasattr(playlist, key):
            setattr(playlist, key, value)
    session.add(playlist)
    session.commit()
    session.refresh(playlist)
    return playlist

def delete_playlist(session: Session, playlist_id: int) -> bool:
    playlist = session.get(Playlist, playlist_id)
    if not playlist:
        return False
    session.delete(playlist)
    session.commit()
    return True

def remove_track_from_playlist(session: Session, playlist_id: int, track_id: int) -> bool:
    link = session.exec(
        select(PlaylistTrack).where(
            PlaylistTrack.playlist_id == playlist_id,
            PlaylistTrack.track_id == track_id
        )
    ).first()
    if not link:
        return False
    session.delete(link)
    session.commit()
    return True

def search_tracks(session: Session, query: Optional[str] = None, genre: Optional[str] = None, limit: int = 20):
    stmt = select(Track)
    if query:
        stmt = stmt.where(Track.title.ilike(f"%{query}%"))
    if genre:
        stmt = stmt.where(Track.genre == genre)
    return session.exec(stmt.order_by(Track.play_count.desc()).limit(limit)).all()

def record_listening(session: Session, user_id: int, track_id: int):
    history = ListeningHistory(user_id=user_id, track_id=track_id)
    session.add(history)
    track = session.get(Track, track_id)
    if track:
        track.play_count += 1
        session.add(track)
    session.commit()