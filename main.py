from fastapi import FastAPI, Depends, HTTPException, Query, Body
from fastapi.responses import HTMLResponse
from sqlmodel import Session
from typing import List, Optional, Dict
from database import get_session
from models import User, UserRead, TrackRead, Playlist, PlaylistRead, ListeningHistory
from crud import *

app = FastAPI(title="MusicStream API", version="2.1")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>MusicStream API</h1>
    <p><a href="/docs">Swagger UI</a> • <a href="/redoc">ReDoc</a></p>
    """

# === USERS ===
@app.post("/users/", response_model=UserRead, status_code=201)
def create_user_endpoint(user: User, session: Session = Depends(get_session)):
    return create_user(session, user)

@app.get("/users/{user_id}", response_model=UserRead)
def get_user_endpoint(user_id: int, session: Session = Depends(get_session)):
    user = get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(404, "Пользователь не найден")
    return user

@app.put("/users/{user_id}", response_model=UserRead)
def update_user_endpoint(user_id: int, update_data: Dict = Body(...), session: Session = Depends(get_session)):
    user = update_user(session, user_id, update_data)
    if not user:
        raise HTTPException(404, "Пользователь не найден")
    return user

@app.delete("/users/{user_id}", status_code=204)
def delete_user_endpoint(user_id: int, session: Session = Depends(get_session)):
    if not delete_user(session, user_id):
        raise HTTPException(404, "Пользователь не найден")
    return None

# === PLAYLISTS ===
@app.post("/playlists/", response_model=PlaylistRead, status_code=201)
def create_playlist_endpoint(playlist: Playlist, session: Session = Depends(get_session)):
    return create_playlist(session, playlist)

@app.get("/playlists/{playlist_id}", response_model=PlaylistRead)
def get_playlist_endpoint(playlist_id: int, session: Session = Depends(get_session)):
    playlist = get_playlist(session, playlist_id)
    if not playlist:
        raise HTTPException(404, "Плейлист не найден")
    return playlist

@app.put("/playlists/{playlist_id}", response_model=PlaylistRead)
def update_playlist_endpoint(playlist_id: int, update_data: Dict = Body(...), session: Session = Depends(get_session)):
    playlist = update_playlist(session, playlist_id, update_data)
    if not playlist:
        raise HTTPException(404, "Плейлист не найден")
    return playlist

@app.delete("/playlists/{playlist_id}", status_code=204)
def delete_playlist_endpoint(playlist_id: int, session: Session = Depends(get_session)):
    if not delete_playlist(session, playlist_id):
        raise HTTPException(404, "Плейлист не найден")
    return None

@app.delete("/playlists/{playlist_id}/tracks/{track_id}", status_code=204)
def remove_track_endpoint(playlist_id: int, track_id: int, session: Session = Depends(get_session)):
    if not remove_track_from_playlist(session, playlist_id, track_id):
        raise HTTPException(404, "Трек не найден в плейлисте")
    return None

@app.get("/search", response_model=List[TrackRead])
def search_endpoint(q: Optional[str] = None, genre: Optional[str] = None, limit: int = Query(20, le=100), session: Session = Depends(get_session)):
    return search_tracks(session, q, genre, limit)

@app.post("/listen/{track_id}")
def listen_track_endpoint(track_id: int, user_id: int = Query(...), session: Session = Depends(get_session)):
    record_listening(session, user_id, track_id)
    return {"status": "прослушано"}