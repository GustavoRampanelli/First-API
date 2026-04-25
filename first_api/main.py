from fastapi import FastAPI

# Aqui a gente inicializa a nossa API
app = FastAPI()

# Criamos a nossa primeira Rota (Endpoint)
@app.get("/")
def raiz():
    return {"mensagem": "Fala meu bom! Minha primeira API tá on!"}

# Vamos criar mais uma rota para simular dados
@app.get("/usuarios/{usuario_id}")
def pegar_usuario(usuario_id: int):
    return {"usuario_id": usuario_id, "nome": "Dev Misterioso", "status": "Estudando APIs"}