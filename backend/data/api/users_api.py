import flask
from flask import Blueprint, make_response, jsonify, request

from backend.data import db_session
from backend.data.models.users import User

blueprint = Blueprint("users_api", __name__, template_folder="templates")


@blueprint.route("/api/users")
def get_users():
    db_sess = db_session.create_session()
    jobs = db_sess.query(User).all()
    return flask.jsonify(
        {
            "users": [
                {
                    "id": item.id,
                    "surname": item.surname,
                    "name": item.name,
                    "age": item.age,
                    "position": item.position,
                    "speciality": item.speciality,
                    "address": item.address,
                    "email": item.email,
                    "hashed_password": item.hashed_password,
                    "modified_date": item.modified_date,
                    "city_from": item.city_from,
                }
                for item in jobs
            ]
        }
    )


@blueprint.route("/api/users/<int:user_id>", methods=["GET"])
def get_one_user(user_id):
    db_sess = db_session.create_session()
    users = db_sess.get(User, user_id)
    if not users:
        return make_response(jsonify({"error": "Not found"}), 404)
    return flask.jsonify(
        {
            "users": {
                "id": users.id,
                "surname": users.surname,
                "name": users.name,
                "age": users.age,
                "position": users.position,
                "speciality": users.speciality,
                "address": users.address,
                "email": users.email,
                "hashed_password": users.hashed_password,
                "modified_date": users.modified_date,
                "city_from": users.city_from,
            }
        }
    )


@blueprint.route("/api/users", methods=["POST"])
def create_job():
    if not request.json:
        return make_response(jsonify({"error": "Empty request"}), 400)
    elif not all(
        key in request.json
        for key in [
            "surname",
            "name",
            "age",
            "position",
            "speciality",
            "address",
            "email",
            "hashed_password",
            "city_from",
        ]
    ):
        return make_response(jsonify({"error": "Bad request"}), 400)

    db_sess = db_session.create_session()
    user = User(
        surname=request.json["surname"],
        name=request.json["name"],
        age=request.json["age"],
        position=request.json["position"],
        speciality=request.json["speciality"],
        address=request.json["address"],
        email=request.json["email"],
        hashed_password=request.json["hashed_password"],
        city_from=request.json["city_from"],
    )
    db_sess.add(user)
    db_sess.commit()
    return jsonify({"id": user.id})


@blueprint.route("/api/users/<int:user_id>", methods=["POST"])
def editing_user(user_id):

    db_sess = db_session.create_session()
    user = db_sess.get(User, user_id)

    if "name" in request.json:
        user.name = request.json["name"]
    if "surname" in request.json:
        user.surname = request.json["surname"]
    if "age" in request.json:
        user.age = request.json["age"]
    if "position" in request.json:
        user.position = request.json["position"]
    if "speciality" in request.json:
        user.speciality = request.json["speciality"]
    if "address" in request.json:
        user.address = request.json["address"]
    if "email" in request.json:
        user.email = request.json["email"]
    if "hashed_password" in request.json:
        user.hashed_password = request.json["hashed_password"]
    if "city_from" in request.json:
        user.city_from = request.json["city_from"]
    db_sess.commit()
    return jsonify({"id": user.id})


@blueprint.route("/api/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    db_sess = db_session.create_session()
    user = db_sess.get(User, user_id)
    if not user:
        return make_response(jsonify({"error": "Bad request"}), 404)
    db_sess.delete(user)
    db_sess.commit()
    return make_response(jsonify({"success": f"User {user_id} deleted"}), 200)