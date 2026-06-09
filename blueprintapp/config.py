#blueprintapp/config.py
class Config:

    SECRET_KEY = "mi-clave-super-secreta"

    SQLALCHEMY_DATABASE_URI = "sqlite:///inv_ventas.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False