from werkzeug.security import generate_password_hash, check_password_hash


def hash_password(password_plaintext):
    return generate_password_hash(password_plaintext)


def verify_password(password_hash, password_plaintext):
    return check_password_hash(password_hash, password_plaintext)


def verifikasi_login(username, password, user_data):
    if not user_data:
        return False

    if username != user_data["username"]:
        return False

    return verify_password(user_data["password"], password)