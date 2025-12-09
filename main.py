from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.responses import HTMLResponse
from sqlmodel import Session
from typing import List, Optional
from database import get_session
from models import User, UserRead, TrackRead, PlaylistRead, ListeningHistory
from crud import *

app = FastAPI(title="MusicStream API", version="2.0")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>MusicStream API</h1>
    <p><a href="/docs">Swagger UI</a> • <a href="/redoc">ReDoc</a></p>
    """

@app.post("/users/", response_model=UserRead)
def create_user_endpoint(user: User, session: Session = Depends(get_session)):
    return create_user(session, user)

@app.get("/users/{user_id}", response_model=UserRead)
def get_user(user_id: int, session: Session = Depends(get_session)):
    user = get_user_by_id(session, user_id)
    if not user: raise HTTPException(404, "User not found")
    return user

@app.get("/search", response_model=List[TrackRead])
def search(
    q: Optional[str] = None,
    genre: Optional[str] = None,
    limit: int = Query(20, le=100),
    session: Session = Depends(get_session)
):
    return search_tracks(session, q, genre, limit)

@app.get("/artists/{artist_id}/tracks", response_model=List[TrackRead])
def artist_tracks(artist_id: int, session: Session = Depends(get_session)):
    return get_artist_tracks(session, artist_id)

@app.get("/playlists/user/{user_id}", response_model=List[PlaylistRead])
def user_playlists(user_id: int, session: Session = Depends(get_session)):
    return get_user_playlists(session, user_id)

@app.post("/listen/{track_id}")
def listen_track(track_id: int, user_id: int = Query(...), session: Session = Depends(get_session)):
    record_listening(session, user_id, track_id)
    return {"status": "listened"}

@app.post("/follow/{artist_id}")
def follow_artist_endpoint(artist_id: int, user_id: int = Query(...), session: Session = Depends(get_session)):
    follow_artist(session, user_id, artist_id)
    return {"status": "followed"}