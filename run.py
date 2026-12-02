"""Ponto de entrada: python run.py  →  http://localhost:5000"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    print("\n  UdiCapas Gestão rodando em: http://localhost:5000")
    print("  Login: gerente@udicapas.com  |  senha: udicapas123\n")
    app.run(host="127.0.0.1", port=5000, debug=False)
