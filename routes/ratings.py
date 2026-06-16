from flask import Blueprint
from flask import request
from flask import redirect
from flask import session

from database.neo4j_db import db

ratings_bp = Blueprint(
    "ratings",
    __name__
)

@ratings_bp.route(
    "/rate/<int:movie_id>",
    methods=["POST"]
)
def rate_movie(movie_id):

    if "user" not in session:
        return redirect("/login")

    login = session["user"]

    rating = int(
        request.form["rating"]
    )

    query = """
    MATCH (u:User)
    WHERE u.login = $login

    MATCH (m:Movie)
    WHERE m.id = $movie_id

    MERGE (u)-[r:RATED]->(m)

    SET r.rating = $rating
    """

    db.execute_query(
        query,
        {
            "login": login,
            "movie_id": movie_id,
            "rating": rating
        }
    )

    return redirect(
        f"/movie/{movie_id}"
    )