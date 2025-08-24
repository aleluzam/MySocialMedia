from database import db 
from flask import request, jsonify, Blueprint
from pydantic import ValidationError
from models.posts_models import PostCreate, PostPublic, PostTable
from dependencies import get_id_from_jwt

posts_bp = Blueprint("posts", __name__, url_prefix="/posts")


@posts_bp.route("/create", methods = ["POST"])
def create_post():
    try:
        get_user_id = get_id_from_jwt()
        data = PostCreate.model_validate(request.get_json())
    
        new_post = PostTable(
            title = data.title,
            content = data.content,
            user_id = get_user_id
        )
        db.session.add(new_post)
        db.session.commit()
        db.session.refresh(new_post)

        return jsonify ({"message": "Post creado satisfactoriamente",
                        "post": PostPublic.model_validate(new_post).model_dump()})
    
    except ValidationError as e:
        db.session.rollback()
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

    
# VER TODOS LOS POSTS
@posts_bp.route("/all", methods = ["GET"])
def get_all_posts():
    try:
        posts = db.session.query(PostTable).all()
    
        return jsonify ([PostPublic.model_validate(post).model_dump() for post in posts])
    
    except ValidationError as e:
        db.session.rollback()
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
