from sqlalchemy import Column, Integer, String, ForeignKey, Date, CHAR
from sqlalchemy.orm import relationship, DeclarativeBase

class BaseModel(DeclarativeBase):
    pass

class Actor(BaseModel):
    __tablename__ = 'actor'
    act_id = Column(Integer, primary_key=True)
    act_fname = Column(String(20))
    act_lname = Column(String(20))
    act_gender = Column(CHAR(1))
    
    movies = relationship("MovieCast", back_populates="actor")

class Director(BaseModel):
    __tablename__ = 'director'
    dir_id = Column(Integer, primary_key=True)
    dir_fname = Column(String(20))
    dir_lname = Column(String(20))

    movies = relationship("MovieDirection", back_populates="director")

class Reviewer(BaseModel):
    __tablename__ = 'reviewer'
    rev_id = Column(Integer, primary_key=True)
    rev_name = Column(String(30))

    ratings = relationship("Rating", back_populates="reviewer")

class Genres(BaseModel):
    __tablename__ = 'genres'
    gen_id = Column(Integer, primary_key=True)
    gen_title = Column(String(20))

    movies = relationship("MovieGenres", back_populates="genre")

class Movie(BaseModel):
    __tablename__ = 'movie'
    mov_id = Column(Integer, primary_key=True)
    mov_title = Column(String(50))
    mov_year = Column(Integer)
    mov_time = Column(Integer)
    mov_lang = Column(String(50))
    mov_dt_rel = Column(Date)
    mov_rel_country = Column(String(5))

    actors = relationship("MovieCast", back_populates="movie")
    directors = relationship("MovieDirection", back_populates="movie")
    genres = relationship("MovieGenres", back_populates="movie")
    ratings = relationship("Rating", back_populates="movie")

class MovieCast(BaseModel):
    __tablename__ = 'movie_cast'
    act_id = Column(Integer, ForeignKey('actor.act_id'), primary_key=True)
    mov_id = Column(Integer, ForeignKey('movie.mov_id'), primary_key=True)
    role = Column(String(30))

    actor = relationship("Actor", back_populates="movies")
    movie = relationship("Movie", back_populates="actors")

class MovieDirection(BaseModel):
    __tablename__ = 'movie_direction'
    dir_id = Column(Integer, ForeignKey('director.dir_id'), primary_key=True)
    mov_id = Column(Integer, ForeignKey('movie.mov_id'), primary_key=True)

    director = relationship("Director", back_populates="movies")
    movie = relationship("Movie", back_populates="directors")

class MovieGenres(BaseModel):
    __tablename__ = 'movie_genres'
    mov_id = Column(Integer, ForeignKey('movie.mov_id'), primary_key=True)
    gen_id = Column(Integer, ForeignKey('genres.gen_id'), primary_key=True)

    movie = relationship("Movie", back_populates="genres")
    genre = relationship("Genres", back_populates="movies")

class Rating(BaseModel):
    __tablename__ = 'rating'
    mov_id = Column(Integer, ForeignKey('movie.mov_id'), primary_key=True)
    rev_id = Column(Integer, ForeignKey('reviewer.rev_id'), primary_key=True)
    rev_stars = Column(Integer)
    num_o_ratings = Column(Integer)

    movie = relationship("Movie", back_populates="ratings")
    reviewer = relationship("Reviewer", back_populates="ratings")