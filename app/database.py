from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()


def get_mysql_uri():
    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    host = os.getenv('DB_HOST')
    port = os.getenv('DB_PORT', '3306')
    db_name = os.getenv('DB_NAME')
    
    return f"mysql+pymysql://{user}:{password}@{host}:{port}/{db_name}"
    