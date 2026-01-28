import os
print("✅ settings.py EXECUTED")

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "demo_secret_key")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql://root:password@localhost/workflow_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False