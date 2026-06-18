from flask import Blueprint, request
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username == "admin" and password == "admin123":
        token = create_access_token(
            identity="rahul"
        )
        return {
            "access_token": token
        },200
    return {
        "message":"Invalid Credentials"
    },401