from flask import Blueprint
from flask import render_template

from database.neo4j_db import db

movies_bp = Blueprint("movies", __name__)

@movies_bp.route("/")
def home():

    query = """
    MATCH (m:Movie)
    RETURN m
    ORDER BY m.title
    """

    result = db.execute_query(query)

    movies = []

    for row in result:

        movie = row["m"]

        movies.append({
            "id": movie["id"],
            "title": movie["title"],
            "year": movie["year"],
            "description": movie["description"]
        })

    return render_template(
        "index.html",
        movies=movies
    )


@movies_bp.route("/movie/<int:movie_id>")
def movie_details(movie_id):

    query = """
    MATCH (m:Movie)
    WHERE m.id = $movie_id
    RETURN m
    """

    result = db.execute_query(
        query,
        {
            "movie_id": movie_id
        }
    )

    if not result:
        return "Movie not found"

    movie = result[0]["m"]

    return render_template(
        "movie_details.html",
        movie=movie
    )