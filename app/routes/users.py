from flask import Blueprint, request, jsonify
from models.user_models import UserTable, UserPublic
from database import db
from pydantic import ValidationError


users_bp = Blueprint("users", __name__, url_prefix = "/admin")

@users_bp.route("/all_users", methods = ["GET"])
def get_all_users():
    try:
        
        users = db.session.query(UserTable).all()
        if not users:
            return jsonify ({"message": "No hay usuarios actualmente"})
        
        users_public = [UserPublic.model_validate(user) for user in users]
        
        return jsonify ([user.model_dump() for user in users_public])
    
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
                                        
        
    
    