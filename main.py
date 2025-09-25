import os
import kagglehub
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import AutoModelForCausalLM, GemmaTokenizer
from dotenv import load_dotenv

load_dotenv()

# --- Configuração Inicial ---
# Define o caminho para o token da API Kaggle
# Isso garante que o kagglehub encontre suas credenciais.
os.environ["KAGGLE_USERNAME"] = os.getenv("KAGGLE_USERNAME")
os.environ["KAGGLE_KEY"] = os.getenv("KAGGLE_KEY")

# --- Modelo Pydantic para o Request Body ---
# Define a estrutura de dados esperada no corpo da requisição POST
class PromptRequest(BaseModel):
    prompt: str
    max_length: int = 64 # Valor padrão para o comprimento máximo

# --- Inicialização da Aplicação FastAPI ---
app = FastAPI(
    title="Kaggle LLM API",
    description="Uma API para interagir com modelos de linguagem do Kaggle Hub."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Carregamento do Modelo LLM ---
# Baixa e carrega o modelo. Isso pode levar algum tempo na primeira execução.
print("Carregando o modelo Gemma do Kaggle Hub...")
MODEL_PATH = kagglehub.model_download("google/vaultgemma/transformers/1b")
tokenizer = GemmaTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(MODEL_PATH, device_map="auto", dtype="auto")
print("Modelo carregado com sucesso.")

system_prompt = (
    "Você é um assistente prestativo e direto. "
    "Responda à pergunta do usuário de forma clara e objetiva."
)

# --- Definição do Endpoint da API ---
@app.post("/generate", summary="Gera texto a partir de um prompt")
async def generate_text(request: PromptRequest):
    try:
        print("Gerando texto para o prompt:", request.prompt)

        final_prompt = f"{system_prompt}\n\nPERGUNTA: {request.prompt}\nRESPOSTA:"

        inputs = tokenizer(final_prompt, return_tensors="pt").to(model.device)

        output = model.generate(
            **inputs,
            max_length=request.max_length,
            eos_token_id=tokenizer.eos_token_id,
            do_sample=True,
            top_p=0.95,
            temperature=0.8,
        )

        generated_text = tokenizer.decode(output[0], skip_special_tokens=True)

        return {"generated_text": generated_text}
    except Exception as e:
        return {"error": str(e)}
    
@app.get("/", summary="Verifica o status da API")
def read_root():
    return {"status": "API online e pronta para usar."}