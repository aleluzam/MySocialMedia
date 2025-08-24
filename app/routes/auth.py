from flask import jsonify, request, Blueprint
from database import db
from models.user_models import UserCreate, UserTable, UserPublic, UserLogin
from werkzeug.security import generate_password_hash, check_password_hash
from pydantic import ValidationError
from datetime import datetime, timezone, timedelta
import jwt
import os
from dotenv import load_dotenv
from dependencies import get_id_from_jwt

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

# REGISTRARSE
@auth_bp.route("/register", methods = ["POST"])
def register_user():
    try:
        data = UserCreate.model_validate(request.get_json())
        
        
        validate_username = db.session.query(UserTable).filter(UserTable.username == data.username).first()
        if validate_username:
            return jsonify ({"message": "El username ya existe"}), 400
        
        password_hashed = generate_password_hash(data.password)
        
        new_user = UserTable(
            username = data.username,
            name = data.name,
            last_name = data.last_name,
            mobile = data.mobile,
            mail = data.mail,
            password_hash = password_hashed
        )
        
        db.session.add(new_user)
        db.session.commit()
        db.session.refresh(new_user)
        
        return jsonify ({"message": "Usuario creado satisfactoriamente",
                         "user": UserPublic.model_validate(new_user).model_dump()}), 201
        
    except ValidationError as e:
        return jsonify({
            "error": "Datos inválidos",
            "details": [{"field": err['loc'][0], "message": err['msg']} 
                       for err in e.errors()]
        }), 400
            
    except Exception as e:
        db.session.rollback()  
        return jsonify({
            "error": "Error interno del servidor",
            "details": str(e)
        }), 500
        

# LOGIN
@auth_bp.route("/login", methods = ["POST"])
def login():
    try:
        data = UserLogin.model_validate(request.get_json())
    
        check_username = db.session.query(UserTable).filter(UserTable.username == data.username).first()
        if not check_username:
            return jsonify ({"error": f"El usuario {data.username} no existe"}), 400
    
        verify_password = check_password_hash(check_username.password_hash, data.password)
        if not verify_password:
            return jsonify ({"error": "Contraseña incorrecta"}), 400
        
        if check_username and verify_password:
            
            payload = {
                "username": check_username.username,
                "user_id": check_username.user_id,
                "exp": datetime.now(timezone.utc) + timedelta(hours=24)
            }
        
            token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
            
            return jsonify ({"message": "Se ha logueado satisfactoriamente",
                             "jwt": token,
                             "user": {
                                 "username": check_username.username
                             }})
            
    except ValidationError as e:
        return jsonify({
            "error": "Datos inválidos",
            "details": [{"field": err['loc'][0], "message": err['msg']} 
                       for err in e.errors()]
        }), 400
            
    except Exception as e:
        return jsonify({
            "error": "Error interno del servidor",
            "details": str(e)
        }), 500
    
    
    


    
    