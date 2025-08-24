from database import db
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime, timezone

class UserTable(db.Model):
    __tablename__ = "users"
    
    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)  
    password_hash = db.Column(db.String(1000), nullable=False)  
    name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    mobile = db.Column(db.String(25), nullable=True)  
    mail = db.Column(db.String(150), unique = True, nullable = False)  
    created_at = db.Column(db.DateTime, default = lambda: datetime.now(timezone.utc))
    posts = db.relationship("PostTable", lazy = 'joined', backref = "user")

class UserBase(BaseModel):
    model_config = ConfigDict(from_attributes = True)

    username: str = Field(min_length=5, max_length=25)
    name: str = Field(min_length=5, max_length=50)
    last_name: str = Field(min_length=5, max_length=100)
    mobile: str = Field(min_length=5, max_length=25)
    mail: str = Field(min_length=10, max_length=50)
    
class UserPublic(UserBase):
    model_config = ConfigDict(from_attributes = True)

    created_at: datetime        

class UserPost(BaseModel):
    model_config = ConfigDict(from_attributes = True)
    
    username: str = Field(min_length=5, max_length=25)
    name: str = Field(min_length=5, max_length=50)
    last_name: str = Field(min_length=5, max_length=100)
 
         
class UserCreate(UserBase):
    model_config = ConfigDict(from_attributes = True)
    
    password: str = Field(min_length=8, max_length=50)
    

class UserLogin(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    username: str
    password: str
    
    