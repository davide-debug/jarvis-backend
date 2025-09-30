from fastapi import FastAPI

# Crea l'app FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Jarvis backend attivo 🚀"}

# Puoi aggiungere qui gli altri router, es. trascrizioni ecc.
# from routers import trascrizioni
# app.include_router(trascrizioni.router)
