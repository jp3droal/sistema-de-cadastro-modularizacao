import json
import os

ARQUIVO_DADOS = "contatos.json"

def carregar_dados():
    """Lê o arquivo JSON e retorna a lista de contatos. 
    Se o arquivo não existir, retorna uma lista vazia."""
    if not os.path.exists(ARQUIVO_DADOS):
        return []
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Erro ao carregar o arquivo: {e}")
        return []

def salvar_dados(contatos):
    """Grava a lista de contatos atualizada no arquivo JSON."""
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
            json.dump(contatos, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Erro ao salvar os dados: {e}")