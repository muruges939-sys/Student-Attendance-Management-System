
from app import create_app
from werkzeug.security import check_password_hash
from db import query_one

app = create_app()

with app.app_context():

    username = input("Enter username: ")
    password = input("Enter password: ")

    user = query_one(
        "SELECT username, password_hash, role FROM users WHERE username = %s",
        (username,)
    )

    if user:
        if check_password_hash(user["password_hash"], password):
            print("PASSWORD MATCH")
            print("Role:", user["role"])
        else:
            print("PASSWORD DOES NOT MATCH")
    else:
        print("USER NOT FOUND")
