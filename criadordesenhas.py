import random
import string
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
Base = declarative_base()
engine = create_engine('sqlite:///usuarios.db', echo=False)
Session = sessionmaker(bind=engine)
session = Session()
class Usuario(Base):
    __tablename__ = 'usuarios'
    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    senha = Column(String, nullable=False)
Base.metadata.create_all(engine)

print("\\\\OLA SEJA BEM-VINDO")
usuario_nome = input("digite o nome do usuario")
numero = input("digite o tamanho da sua senha") 
while True:
 if numero.isdigit():
    numero_int = int(numero)
    senha = random.choices(string.ascii_letters + string.digits, k=numero_int)
    print("segue a senha",senha)
    novo_usuario = Usuario(nome=usuario_nome, senha=''.join(senha))
    session.add(novo_usuario)
    session.commit()
    print("\n✅ Usuário salvo com sucesso no banco de dados.")
    cond = input("deseja continuar(s ou n)")
    if cond == "s":
      print("\n📋 Lista de usuários cadastrados:")
      usuarios = session.query(Usuario).all()
    for u in usuarios:
     print(f"ID: {u.id} | Nome: {u.nome} | Senha: {u.senha}")
    else:
      print("processo encerrado")
    break
 else:
    print("digite apenas numeros")
    numero = input("digite o tamanho da sua senha novamente")
    

