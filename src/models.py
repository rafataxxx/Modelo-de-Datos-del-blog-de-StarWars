import os
import sys
from sqlalchemy import Column, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy import create_engine
from eralchemy2 import render_er
from datetime import datetime

Base = declarative_base()

# 1. Modelo de Usuario


class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    # Guardará la contraseña (encriptada en el futuro)
    password = Column(String(250), nullable=False)
    firstname = Column(String(50))
    lastname = Column(String(50))
    subscription_date = Column(DateTime, default=datetime.utcnow)

    favorites = relationship('Favorite', backref='user', lazy=True)

# 2. Modelo de Personajes (People / Characters)


class Character(Base):
    __tablename__ = 'character'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    birth_year = Column(String(20))
    gender = Column(String(20))
    height = Column(Integer)
    skin_color = Column(String(50))
    eye_color = Column(String(50))

    favorites = relationship('Favorite', backref='character', lazy=True)

# 3. Modelo de Planetas


class Planet(Base):
    __tablename__ = 'planet'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    climate = Column(String(50))
    terrain = Column(String(50))
    population = Column(String(50))
    diameter = Column(Integer)

    favorites = relationship('Favorite', backref='planet', lazy=True)

# 4. Modelo de Favoritos (La tabla puente/intermedia)


class Favorite(Base):
    __tablename__ = 'favorite'
    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)

    character_id = Column(Integer, ForeignKey('character.id'), nullable=True)
    planet_id = Column(Integer, ForeignKey('planet.id'), nullable=True)


try:
    result = render_er(Base, 'diagram.png')
    print("¡Éxito! Revisa el archivo diagram.png en la raíz de tu proyecto")
except Exception as e:
    print("Hubo un problema generando el diagrama")
    raise e
