import dotenv 
import os 

# Meio inútil, mas ajuda na organização xD

def load_token(x: str) -> str | None:
    dotenv.load_dotenv()
    return os.getenv(x)

Token = load_token("Token")

def get_prefix():
    return "="

Prefix = get_prefix()
