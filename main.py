import utils.http_session
import utils.transport
import utils.session
from fastapi import FastAPI

app = FastAPI()

@app.get("/registerUser")
def main():
    return "Hello fast api"