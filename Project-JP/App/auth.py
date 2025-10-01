from App import login_manager, db
from App.models.usuarios import Usuario
from flask_login import login_user, logout_user, login_required, current_user
from flask import Blueprint, request, redirect
from werkzeug.security import check_password_hash


auth = Blueprint("auth", __name__)

@auth.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    senha = request.form.get("senha")
    usuario = Usuario.query.filter_by(email=email).first()
    
    if usuario and check_password_hash(usuario.senha_hash, senha):
        login_user(usuario)
        return {"success": True}
    else:
        return {"success": False, "message": "Email ou senha incorretos"}

@auth.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/")

@auth.route("/check_login")
def check_login():
    return {"logged_in": current_user.is_authenticated}

@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))



