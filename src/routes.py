import os  # permite interactuar con las variables de entorno
from flask import Blueprint, request, jsonify
from models import db, Usuario, Tareas   #para tener acceso a las tablas 




api = Blueprint("api", __name__, url_prefix="/api")  #api se va a poner por defecto delante de cada url de las rutas 

#RUTAS USUARIO
@api.route("/usuario", methods= ["POST"])
def crear_usuario():
    data = request.json
    user = Usuario.crear_usuario(nombre=data["nombre"], email=data["email"])
    # se pone data y se abre corchetes con comillas para acceder al nombre y al email, sino no funciona en imsomnia ni postman
    return jsonify([{"nombre": user.nombre, "email": user.email}]), 200

@api.route("/usuarios", methods=["GET"])
def obtener_usuarios():
    usuarios = Usuario.obtener_usuario() # nada mas porque lo tengo hecho en el metodo de crear usuario
    return jsonify(usuarios),200




#RUTAS TAREAS 
@api.route("/tarea/<int:user_id>", methods=["POST"])
def crear_tarea(user_id):
    data = request.json
    tarea = Tareas.crear_tarea(data["nombre_tarea"], user_id)
    return jsonify(tarea)

@api.route("/tareas/<int:user_id>", methods=["GET"])
def obtener_tareas(user_id):
    tareas = Tareas.obtener_tarea(user_id)
    
    return jsonify(tareas)