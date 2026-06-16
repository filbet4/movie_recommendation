from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session

from database.neo4j_db import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        login = request.form["login"]
        password = request.form["password"]

        query = """
        CREATE (u:User {
            login:$login,
            password:$password
        })
        """

        db.execute_query(
            query,
            {
                "login": login,
                "password": password
            }
        )

        return redirect("/login")

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        login = request.form["login"]
        password = request.form["password"]

        query = """
        MATCH (u:User)
        WHERE u.login=$login
        AND u.password=$password
        RETURN u
        """

        result = db.execute_query(
            query,
            {
                "login": login,
                "password": password
            }
        )

        if result:
            session["user"] = login
            return redirect("/")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():

    session.clear()

    return redirect("/login")