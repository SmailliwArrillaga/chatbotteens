from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq
import os
import uvicorn

app = FastAPI()

class MensajeRequest(BaseModel):
    mensaje: str
    modelo: str

@app.post("/chat")
def chat(request: MensajeRequest):
    cliente = Groq(api_key=os.environ["GROQ_API_KEY"])
    respuesta = cliente.chat.completions.create(
        model=request.modelo,
        messages=[{"role": "user", "content": request.mensaje}],
        stream=False
    )
    return {"respuesta": respuesta.choices[0].message.content}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)