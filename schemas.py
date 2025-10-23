from pydantic import BaseModel
from datetime import date

class ActorSchema(BaseModel):
    act_fname: str
    act_lname: str
    act_gender: str

class ActorSchema_view(BaseModel):
    act_id: int
    act_fname: str
    act_lname: str
    act_gender: str

class DirectorSchema(BaseModel):
    dir_fname: str
    dir_lname: str

class DirectorSchema_view(BaseModel):
    dir_id: int
    dir_fname: str
    dir_lname: str

class MovieSchema(BaseModel):
    mov_title: str
    mov_year: int
    mov_time: int
    mov_lang: str
    mov_dt_rel: date
    mov_rel_country: str

class MovieSchema_view(BaseModel):
    mov_id: int
    mov_title: str
    mov_year: int
    mov_time: int
    mov_lang: str
    mov_dt_rel: date
    mov_rel_country: str

class MovieCastSchema(BaseModel):
    act_id: int
    mov_id: int
    role: str

class MovieCastSchema_view(BaseModel):
    act_id: int
    mov_id: int
    role: str

class GenresSchema(BaseModel):
    gen_title: str

class GenresSchema_view(BaseModel):
    gen_id: int
    gen_title: str

class MovieGenresSchema(BaseModel):
    mov_id: int
    gen_id: int

class MovieGenresSchema_view(BaseModel):
    mov_id: int
    gen_id: int

class ReviewerSchema(BaseModel):
    rev_name: str

class ReviewerSchema_view(BaseModel):
    rev_id: int
    rev_name: str

class RatingSchema(BaseModel):
    mov_id: int
    rev_id: int
    rev_stars: int
    num_o_ratings: int

class RatingSchema_view(BaseModel):
    mov_id: int
    rev_id: int
    rev_stars: int
    num_o_ratings: int

class MovieDirectionSchema(BaseModel):
    dir_id: int
    mov_id: int

class MovieDirectionSchema_view(BaseModel):
    dir_id: int
    mov_id: int