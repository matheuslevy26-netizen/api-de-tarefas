from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import secrets, os

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

app = FastAPI()

USER = os.getenv("USER")
SENHA = os.getenv("SENHA")

security = HTTPBasic()

class Tarefa_db(Base):
    __tablename__ = "tarefas"
    nome = Column(String, primary_key=True)
    descricao = Column(String, index=True)
    concluida = Column(Boolean)

class Tarefa(BaseModel):
    nome: str
    descricao: str
    concluida: bool = False

Base.metadata.create_all(bind=engine)

def sessao_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def autenticar_usuario(credentials: HTTPBasicCredentials = Depends(security)):
    usuario_correto = secrets.compare_digest(credentials.username, USER)
    SENHA_correta = secrets.compare_digest(credentials.password, SENHA)
    if not (usuario_correto and SENHA_correta):
        raise HTTPException(status_code=401,detail="Usuário ou SENHA incorretos" )

@app.post("/adicionar")
def criar_tarefa(tarefa: Tarefa, db: Session = Depends(sessao_db), credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    tarefa_db = db.query(Tarefa_db).filter(Tarefa_db.nome == tarefa.nome).first()
    if tarefa_db:
        raise HTTPException(status_code=400, detail="Esta tarefa já existe.")
    nova_tarefa = Tarefa_db(nome=tarefa.nome, descricao=tarefa.descricao, concluida=tarefa.concluida)
    db.add(nova_tarefa)
    db.commit()
    db.refresh(nova_tarefa)
    return {"message": "Tarefa adicionada com sucesso."}

@app.get("/listar")
def listar_tarefas(page: int = 1, size: int = 10, db: Session = Depends(sessao_db), ordem_nome: bool = False, ordem_desc: bool = False, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    if page < 1 or size < 1 or (ordem_nome and ordem_desc):
        raise HTTPException(status_code=400, detail="Parâmetros inválidos.")
    tarefa_db = db.query(Tarefa_db).offset((page - 1) * size).limit(size).all()
    lista = []
    for tarefa in tarefa_db:
        status = "Concluída" if tarefa.concluida else "Em andamento"
        lista.append({"nome": tarefa.nome,
                    "descricao": tarefa.descricao,
                    "status": status})
    return lista

@app.put("/marcar_concluida")
def marcar_concluida(nome: str, db: Session = Depends(sessao_db), credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    tarefa_db = db.query(Tarefa_db).filter(Tarefa_db.nome == nome).first()
    if not tarefa_db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
    tarefa_db.concluida = True
    db.commit()
    db.refresh(tarefa_db)
    return {"message": "A tarefa foi marcada como concluida."}

@app.delete("/excluir")
def excluir_tarefa(nome: str, db: Session = Depends(sessao_db), credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    tarefa_db = db.query(Tarefa_db).filter(Tarefa_db.nome == nome).first()
    if not tarefa_db:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
    db.delete(tarefa_db)
    db.commit()
    return {"message": "A tarefa foi excluida com sucesso."}