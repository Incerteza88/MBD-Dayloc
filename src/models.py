from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()


# USUARIO #
class Usuario(db.Model):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)

    # Relación: un usuario puede tener muchas tareas por eso es una list
    tareas: Mapped[list["Tareas"]] = relationship("Tareas", back_populates="usuario")   

    def serialize(self):  # serialize es la transformacion para que lo pueda leer json
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "tareas": [tarea.serialize() for tarea in self.tareas]
        }
    
    #  MÉTODO PARA CREAR USUARIO
    @classmethod
    def crear_usuario(cls, nombre: str, email: str):
        nuevo_usuario = cls(nombre=nombre, email=email)
        db.session.add(nuevo_usuario)
        db.session.commit()
        return nuevo_usuario
    
    #  MÉTODO PARA OBTENER USUARIOS
    @classmethod
    def obtener_usuario(cls, nombre: str = None, email: str = None):
        query = cls.query
        if nombre:
            query = query.filter_by(nombre=nombre)
        if email:
            query = query.filter_by(email=email)
        usuarios = query.all()
        return [usuario.serialize() for usuario in usuarios]



# TAREAS 
class Tareas(db.Model):
    __tablename__ = "tareas"    

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre_tarea: Mapped[str] = mapped_column(String(120))

    # Clave foránea: cada tarea pertenece a un usuario
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    
    # Relación inversa
    usuario: Mapped["Usuario"] = relationship("Usuario", back_populates="tareas")

    def serialize(self):
        return {
            "id": self.id,
            "nombre_tarea": self.nombre_tarea,
            "usuario_id": self.usuario_id
        }

 #  MÉTODO PARA CREAR TAREA 
    @classmethod
    def crear_tarea(cls, nombre_tarea: str, usuario_id: int):
        nueva_tarea = cls(nombre_tarea=nombre_tarea, usuario_id=usuario_id)
        db.session.add(nueva_tarea)
        db.session.commit()
        return nueva_tarea.serialize()
    

    #  MÉTODO PARA OBTENER TAREAS
    @classmethod
    def obtener_tarea(cls, nombre_tarea: str = None, usuario_id: int = None):
        query = cls.query
        if nombre_tarea:
            query = query.filter_by(nombre_tarea=nombre_tarea)
        if usuario_id:
            query = query.filter_by(usuario_id=usuario_id)
        tareas = query.all()
        return [tarea.serialize() for tarea in tareas]
