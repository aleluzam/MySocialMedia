from database import db
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime, timezone
from models.user_models import UserPost


class PostTable(db.Model):
    __tablename__ = "posts"
    
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable = False)
    title = db.Column(db.String(50), nullable = False)
    content = db.Column(db.String(1000), nullable = False)
    created_at = db.Column(db.DateTime, default = lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default = None)
    state = db.Column(db.String(20), default = "public")
    # aqui hay un user imaginario

class PostBase(BaseModel):
    model_config = ConfigDict(from_attributes = True)

    title: str = Field(min_length=5, max_length=100)
    content: str = Field(min_length=10, max_length=1000)
    
    
class PostCreate(PostBase):
    model_config = ConfigDict(from_attributes = True)
    
    
class PostPublic(PostBase):
    model_config = ConfigDict(from_attributes = True)

    created_at: datetime
    user: UserPost
    
