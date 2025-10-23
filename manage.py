from fastapi import FastAPI, HTTPException
import uvicorn
from sql import engine, Sessionlocal
from models import (BaseModel, Actor, Director, Reviewer, Genres, Movie, 
                    MovieCast, MovieDirection, MovieGenres, Rating)
from schemas import (ActorSchema, DirectorSchema, ReviewerSchema, GenresSchema,
                     MovieSchema, MovieCastSchema, MovieDirectionSchema, 
                     MovieGenresSchema, RatingSchema)

app = FastAPI()

@app.post("/add-actor")
def add_actor(data: ActorSchema):
    session = Sessionlocal()
    actor = Actor(act_fname=data.act_fname, act_lname=data.act_lname, act_gender=data.act_gender)
    session.add(actor)
    session.commit()
    session.refresh(actor)
    session.close()
    return f'Actor created successfully'

@app.post("/add-director")
def add_director(data: DirectorSchema):
    session = Sessionlocal()
    director = Director(dir_fname=data.dir_fname, dir_lname=data.dir_lname)
    session.add(director)
    session.commit()
    session.refresh(director)
    session.close()
    return f'Director created successfully'

@app.post("/add-movie")
def add_movie(data: MovieSchema):
    session = Sessionlocal()
    movie = Movie(**data.dict())
    session.add(movie)
    session.commit()
    session.refresh(movie)
    session.close()
    return f'Movie created successfully'

@app.get("/actors")
def get_all_actors():
    session = Sessionlocal()
    actors = session.query(Actor).all()
    session.close()
    return actors


@app.get("/directors")
def get_all_directors():
    session = Sessionlocal()
    directors = session.query(Director).all()
    session.close()
    return directors


@app.get("/movies")
def get_all_movies():
    session = Sessionlocal()
    movies = session.query(Movie).all()
    session.close()
    return movies

@app.put("/update-actor/{actor_id}")
def update_actor(actor_id: int, data: ActorSchema):
    session = Sessionlocal()
    actor = session.query(Actor).filter(Actor.act_id == actor_id).first()
    if not actor:
        session.close()
        raise HTTPException(status_code=404, detail="Actor not found")
    actor.act_fname = data.act_fname
    actor.act_lname = data.act_lname
    actor.act_gender = data.act_gender
    session.commit()
    session.refresh(actor)
    session.close()
    return f"Actor updated successfully"

@app.put("/update-director/{director_id}")
def update_director(director_id: int, data: DirectorSchema):
    session = Sessionlocal()
    director = session.query(Director).filter(Director.dir_id == director_id).first()
    if not director:
        session.close()
        raise HTTPException(status_code=404, detail="Director not found")
    director.dir_fname = data.dir_fname
    director.dir_lname = data.dir_lname
    session.commit()
    session.refresh(director)
    session.close()
    return f"Director updated successfully"


@app.put("/update-movie/{movie_id}")
def update_movie(movie_id: int, data: MovieSchema):
    session = Sessionlocal()
    movie = session.query(Movie).filter(Movie.mov_id == movie_id).first()
    if not movie:
        session.close()
        raise HTTPException(status_code=404, detail="Movie not found")
    for field, value in data.dict().items():
        setattr(movie, field, value)
    session.commit()
    session.refresh(movie)
    session.close()
    return f"Movie updated successfully"

@app.delete("/delete-actor/{actor_id}")
def delete_actor(actor_id: int):
    session = Sessionlocal()
    actor = session.query(Actor).filter(Actor.act_id == actor_id).first()
    if not actor:
        session.close()
        raise HTTPException(status_code=404, detail="Actor not found")
    session.delete(actor)
    session.commit()
    session.close()
    return f"Actor deleted successfully"


@app.delete("/delete-director/{director_id}")
def delete_director(director_id: int):
    session = Sessionlocal()
    director = session.query(Director).filter(Director.dir_id == director_id).first()
    if not director:
        session.close()
        raise HTTPException(status_code=404, detail="Director not found")
    session.delete(director)
    session.commit()
    session.close()
    return f"Director deleted successfully"



@app.delete("/delete-movie/{movie_id}")
def delete_movie(movie_id: int):
    session = Sessionlocal()
    movie = session.query(Movie).filter(Movie.mov_id == movie_id).first()
    if not movie:
        session.close()
        raise HTTPException(status_code=404, detail="Movie not found")
    session.delete(movie)
    session.commit()
    session.close()
    return f"Movie deleted successfully"

@app.post("/add-reviewer")
def add_reviewer(data: ReviewerSchema):
    session = Sessionlocal()
    reviewer = Reviewer(**data.dict())
    session.add(reviewer)
    session.commit()
    session.refresh(reviewer)
    session.close()
    return f'Reviewer created successfully'

@app.get("/reviewers")
def get_all_reviewers():
    session = Sessionlocal()
    reviewers = session.query(Reviewer).all()
    session.close()
    return reviewers

@app.put("/update-reviewer/{reviewer_id}")
def update_reviewer(reviewer_id: int, data: ReviewerSchema):
    session = Sessionlocal()
    reviewer = session.query(Reviewer).filter(Reviewer.rev_id == reviewer_id).first()
    if not reviewer:
        session.close()
        raise HTTPException(status_code=404, detail="Reviewer not found")
    reviewer.rev_name = data.rev_name
    session.commit()
    session.refresh(reviewer)
    session.close()
    return f"Reviewer updated successfully"

@app.delete("/delete-reviewer/{reviewer_id}")
def delete_reviewer(reviewer_id: int):
    session = Sessionlocal()
    reviewer = session.query(Reviewer).filter(Reviewer.rev_id == reviewer_id).first()
    if not reviewer:
        session.close()
        raise HTTPException(status_code=404, detail="Reviewer not found")
    session.delete(reviewer)
    session.commit()
    session.close()
    return f"Reviewer deleted successfully"

@app.post("/add-genre")
def add_genre(data: GenresSchema):
    session = Sessionlocal()
    genre = Genres(**data.dict())
    session.add(genre)
    session.commit()
    session.refresh(genre)
    session.close()
    return f'Genre created successfully'

@app.get("/genres")
def get_all_genres():
    session = Sessionlocal()
    genres = session.query(Genres).all()
    session.close()
    return genres

@app.put("/update-genre/{genre_id}")
def update_genre(genre_id: int, data: GenresSchema):
    session = Sessionlocal()
    genre = session.query(Genres).filter(Genres.gen_id == genre_id).first()
    if not genre:
        session.close()
        raise HTTPException(status_code=404, detail="Genre not found")
    genre.gen_title = data.gen_title
    session.commit()
    session.refresh(genre)
    session.close()
    return f"Genre updated successfully"

@app.delete("/delete-genre/{genre_id}")
def delete_genre(genre_id: int):
    session = Sessionlocal()
    genre = session.query(Genres).filter(Genres.gen_id == genre_id).first()
    if not genre:
        session.close()
        raise HTTPException(status_code=404, detail="Genre not found")
    session.delete(genre)
    session.commit()
    session.close()
    return f"Genre deleted successfully"

@app.post("/add-movie-cast")
def add_movie_cast(data: MovieCastSchema):
    session = Sessionlocal()
    movie_cast = MovieCast(**data.dict())
    session.add(movie_cast)
    session.commit()
    session.refresh(movie_cast)
    session.close()
    return f'Movie cast created successfully'

@app.get("/movie-casts")
def get_all_movie_casts():
    session = Sessionlocal()
    movie_casts = session.query(MovieCast).all()
    session.close()
    return movie_casts

@app.put("/update-movie-cast/{actor_id}/{movie_id}")
def update_movie_cast(actor_id: int, movie_id: int, data: MovieCastSchema):
    session = Sessionlocal()
    movie_cast = session.query(MovieCast).filter(MovieCast.act_id == actor_id, MovieCast.mov_id == movie_id).first()
    if not movie_cast:
        session.close()
        raise HTTPException(status_code=404, detail="Movie cast not found")
    movie_cast.role = data.role
    session.commit()
    session.refresh(movie_cast)
    session.close()
    return f"Movie cast updated successfully"

@app.delete("/delete-movie-cast/{actor_id}/{movie_id}")
def delete_movie_cast(actor_id: int, movie_id: int):
    session = Sessionlocal()
    movie_cast = session.query(MovieCast).filter(MovieCast.act_id == actor_id, MovieCast.mov_id == movie_id).first()
    if not movie_cast:
        session.close()
        raise HTTPException(status_code=404, detail="Movie cast not found")
    session.delete(movie_cast)
    session.commit()
    session.close()
    return f"Movie cast deleted successfully"

@app.post("/add-movie-direction")
def add_movie_direction(data: MovieDirectionSchema):
    session = Sessionlocal()
    movie_direction = MovieDirection(**data.dict())
    session.add(movie_direction)
    session.commit()
    session.refresh(movie_direction)
    session.close()
    return f'Movie direction created successfully'

@app.get("/movie-directions")
def get_all_movie_directions():
    session = Sessionlocal()
    movie_directions = session.query(MovieDirection).all()
    session.close()
    return movie_directions

@app.delete("/delete-movie-direction/{director_id}/{movie_id}")
def delete_movie_direction(director_id: int, movie_id: int):
    session = Sessionlocal()
    movie_direction = session.query(MovieDirection).filter(MovieDirection.dir_id == director_id, MovieDirection.mov_id == movie_id).first()
    if not movie_direction:
        session.close()
        raise HTTPException(status_code=404, detail="Movie direction not found")
    session.delete(movie_direction)
    session.commit()
    session.close()
    return f"Movie direction deleted successfully"

@app.post("/add-movie-genre")
def add_movie_genre(data: MovieGenresSchema):
    session = Sessionlocal()
    movie_genre = MovieGenres(**data.dict())
    session.add(movie_genre)
    session.commit()
    session.refresh(movie_genre)
    session.close()
    return f'Movie genre created successfully'

@app.get("/movie-genres")
def get_all_movie_genres():
    session = Sessionlocal()
    movie_genres = session.query(MovieGenres).all()
    session.close()
    return movie_genres

@app.delete("/delete-movie-genre/{movie_id}/{genre_id}")
def delete_movie_genre(movie_id: int, genre_id: int):
    session = Sessionlocal()
    movie_genre = session.query(MovieGenres).filter(MovieGenres.mov_id == movie_id, MovieGenres.gen_id == genre_id).first()
    if not movie_genre:
        session.close()
        raise HTTPException(status_code=404, detail="Movie genre not found")
    session.delete(movie_genre)
    session.commit()
    session.close()
    return f"Movie genre deleted successfully"

@app.post("/add-rating")
def add_rating(data: RatingSchema):
    session = Sessionlocal()
    rating = Rating(**data.dict())
    session.add(rating)
    session.commit()
    session.refresh(rating)
    session.close()
    return f'Rating created successfully'

@app.get("/ratings")
def get_all_ratings():
    session = Sessionlocal()
    ratings = session.query(Rating).all()
    session.close()
    return ratings

@app.put("/update-rating/{movie_id}/{reviewer_id}")
def update_rating(movie_id: int, reviewer_id: int, data: RatingSchema):
    session = Sessionlocal()
    rating = session.query(Rating).filter(Rating.mov_id == movie_id, Rating.rev_id == reviewer_id).first()
    if not rating:
        session.close()
        raise HTTPException(status_code=404, detail="Rating not found")
    rating.rev_stars = data.rev_stars
    rating.num_o_ratings = data.num_o_ratings
    session.commit()
    session.refresh(rating)
    session.close()
    return f"Rating updated successfully"

@app.delete("/delete-rating/{movie_id}/{reviewer_id}")
def delete_rating(movie_id: int, reviewer_id: int):
    session = Sessionlocal()
    rating = session.query(Rating).filter(Rating.mov_id == movie_id, Rating.rev_id == reviewer_id).first()
    if not rating:
        session.close()
        raise HTTPException(status_code=404, detail="Rating not found")
    session.delete(rating)
    session.commit()
    session.close()
    return f"Rating deleted successfully"

if __name__ == "__main__":
    BaseModel.metadata.create_all(bind=engine)
    uvicorn.run("manage:app", host='127.0.0.1', port=8000, reload=True)