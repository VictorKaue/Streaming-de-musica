from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os

app = FastAPI()
app.mount("/hls", StaticFiles(directory="musicas/output_hls/"), name="hls")

# 1. Configuração do CORS (Obrigatório para o iOS/tvOS não rejeitarem a conexão)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite que seu iPhone/Apple TV acesse a API
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Boa prática: Construir o caminho absoluto para evitar erros dependendo de onde disparar o terminal
DIRETORIO_ATUAL = os.path.dirname(os.path.abspath(__file__))
PASTA_MUSICAS = os.path.join(DIRETORIO_ATUAL, "musicas", "output_hls")

# Monta o endpoint do streaming baseado na pasta estática
app.mount("/hls", StaticFiles(directory=PASTA_MUSICAS), name="hls")

@app.get("/")
async def hlsSenderMusic():
    return {
        "status": "Online",
        "endpoint": "/hls/stream_0.m3u8",
        "message": "Para tocar no iOS, use o IP da sua máquina seguido de /hls/master.m3u8"
    }


if __name__ == "__main__":
    # uvicorn.run(app, host="127.0.0.1", port=8000)
    uvicorn.run(app, host="0.0.0.0", port=8000)
