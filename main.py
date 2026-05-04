from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials

app = FastAPI()

security = HTTPBasic()

USERS = {
    "roukia": "secret123",
    "student": "haslo123"
}

@app.get("/me")
def login(credentials: HTTPBasicCredentials = Depends(security)):
    password = USERS.get(credentials.username)
    
    if password != credentials.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    
    return {"logged_in_as": credentials.username}