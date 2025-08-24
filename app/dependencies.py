from database import db
from flask import request, jsonify
from dotenv import load_dotenv
import jwt
import os

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")

def get_id_from_jwt():
    
    auth_header = request.headers.get('Authorization')
    if not auth_header:
        return None
    
    try:
        token = auth_header.split(" ")[1]
        payload = jwt.decode(token, SECRET_KEY, algorithms="HS256")
        user_id = payload["user_id"]
        return user_id
    except:
        return None
    
    