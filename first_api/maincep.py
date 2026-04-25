from fastapi import FastAPI, HTTPException # <-  HTTPException aqui
import requests
from fastapi import FastAPI
import requests # <- Importamos a nova biblioteca aqui!

app = FastAPI()

# --- Nossas rotas antigas continuam aqui ---
@app.get("/")
def raiz():
    return {"mensagem": "Fala meu bom! Minha primeira API tá on!"}

@app.get("/usuarios/{usuario_id}")
def pegar_usuario(usuario_id: int):
    return {"usuario_id": usuario_id, "nome": "Dev Misterioso", "status": "Estudando APIs"}

# --- NOSSA NOVA ROTA DE CONSUMO ---
@app.get("/endereco/{cep}")
def consultar_endereco(cep: str):
    # --- 1. VALIDAÇÃO DO NOSSO LADO (Erro 400 - Bad Request) ---
    # Verifica se o CEP tem exatamente 8 caracteres e se são só números
    if len(cep) != 8 or not cep.isdigit():
        raise HTTPException(
            status_code=400, 
            detail="CEP inválido. Digite exatamente 8 números, sem traços."
        )

    url_externa = f"https://viacep.com.br/ws/{cep}/json/"
    
    # --- 2. TRATAMENTO DE CONEXÃO (Erro 503 - Service Unavailable) ---
    # O bloco "try/except" tenta executar o código. Se der erro de conexão, ele captura.
    try:
        resposta = requests.get(url_externa)
    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503, 
            detail="A API do ViaCEP está indisponível no momento. Tente novamente mais tarde."
        )
    
    dados_do_endereco = resposta.json()
    
    # --- 3. VALIDAÇÃO DA RESPOSTA DO VIACEP (Erro 404 - Not Found) ---
    # Se o CEP for formato válido mas não existir, o ViaCEP devolve {"erro": "true"}
    if "erro" in dados_do_endereco:
        raise HTTPException(
            status_code=404, 
            detail="Poxa, não encontramos nenhum endereço com este CEP."
        )
        
    # Se passou por todas as barreiras acima, é sucesso!
    dados_do_endereco["mensagem_da_nossa_api"] = "Dados consumidos com sucesso, meu bom!"
    return dados_do_endereco