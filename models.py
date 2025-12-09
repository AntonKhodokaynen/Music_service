from typing import List, Optional
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
import enum

class SubscriptionType(str, enum.Enum):
    free = "free"
    premium = "premium"
    family = "family"

class AlbumType(str, enum.Enum):
    album = "album"
    single = "single"
    compilation = "compilation"

class PlaylistTrack(SQLModel, table=True):
    playlist_id: Optional[int] = Field(default=None, foreign_key="playlist.id", primary_key=True)
    track_id: Optional[int] = Field(default=None, foreign_key="track.id", primary_key=True)
    position: int
    added_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

class UserFollowedArtist(SQLModel, table=True):
    user_id: Optional[int] = Field(default=None, foreign_key="user.id", primary_key=True)
    artist_id: Optional[int] = Field(default=None, foreign_key="artist.id", primary_key=True)
    followed_at: Optional[datetime] = Field(default_factory=datetime.utcnow)

class TrackGenre(SQLModel, table=True):
    track_id: Optional[int] = Field(default=None, foreign_key="track.id", primary_key=True)
    genre_id: Optional[int] = Field(default=None, foreign_key="genre.id", primary_key=True)

class Genre(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True, index=True)
    tracks: List["Track"] = Relationship(back_populates="genres", link_model=TrackGenre)

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    email: str = Field(unique=True, index=True)
    password_hash: str
    subscription_type: SubscriptionType = Field(default=SubscriptionType.free)
    registration_date: Optional[datetime] = Field(default_factory=datetime.utcnow)
    is_active: bool = True
    last_login: Optional[datetime] = None

    playlists: List["Playlist"] = Relationship(back_populates="user")
    subscription: Optional["Subscription"] = Relationship(back_populates="user")
    followed_artists: List["Artist"] = Relationship(back_populates="followers", link_model=UserFollowedArtist)
    listening_history: List["ListeningHistory"] = Relationship(back_populates="user")

class Artist(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    bio: Optional[str] = None
    debut_year: Optional[int] = None
    cover_image_url: Optional[str] = None
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    albums: List["Album"] = Relationship(back_populates="artist")
    tracks: List["Track"] = Relationship(back_populates="artist")
    followers: List["User"] = Relationship(back_populates="followed_artists", link_model=UserFollowedArtist)

class Album(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    artist_id: Optional[int] = Field(default=None, foreign_key="artist.id")
    release_date: Optional[datetime] = None
    cover_url: Optional[str] = None
    album_type: AlbumType = Field(default=AlbumType.album)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    artist: Optional["Artist"] = Relationship(back_populates="albums")
    tracks: List["Track"] = Relationship(back_populates="album")

class Track(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    album_id: Optional[int] = Field(default=None, foreign_key="album.id")
    artist_id: Optional[int] = Field(default=None, foreign_key="artist.id")
    duration_sec: int
    track_number: Optional[int] = None
    disc_number: int = 1
    genre: Optional[str] = None
    audio_url: str
    lyrics: Optional[str] = None
    play_count: int = Field(default=0)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    album: Optional["Album"] = Relationship(back_populates="tracks")
    artist: Optional["Artist"] = Relationship(back_populates="tracks")
    playlists: List["Playlist"] = Relationship(back_populates="tracks", link_model=PlaylistTrack)
    listening_history: List["ListeningHistory"] = Relationship(back_populates="track")
    genres: List["Genre"] = Relationship(back_populates="tracks", link_model=TrackGenre)

class Playlist(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")
    title: str
    description: Optional[str] = None
    is_public: bool = False
    cover_url: Optional[str] = None
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    user: Optional["User"] = Relationship(back_populates="playlists")
    tracks: List["Track"] = Relationship(back_populates="playlists", link_model=PlaylistTrack)

class Subscription(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="user.id", unique=True)
    type: str
    price_monthly: Optional[float] = None
    start_date: datetime
    end_date: Optional[datetime] = None
    payment_method: Optional[str] = None
    is_active: bool = True
    user: Optional["User"] = Relationship(back_populates="subscription")

class ListeningHistory(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")
    track_id: Optional[int] = Field(default=None, foreign_key="track.id")
    listened_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    user: Optional["User"] = Relationship(back_populates="listening_history")
    track: Optional["Track"] = Relationship(back_populates="listening_history")

class UserRead(SQLModel):
    id: int
    username: str
    email: str
    subscription_type: SubscriptionType
    registration_date: datetime
    is_active: bool
    class Config: from_attributes = True

class TrackRead(SQLModel):
    id: int
    title: str
    artist_id: int
    album_id: Optional[int]
    duration_sec: int
    genre: Optional[str]
    play_count: int
    audio_url: str
    class Config: from_attributes = True

class PlaylistRead(SQLModel):
    id: int
    title: str
    user_id: int
    is_public: bool
    tracks: List[TrackRead] = []
    class Config: from_attributes = True