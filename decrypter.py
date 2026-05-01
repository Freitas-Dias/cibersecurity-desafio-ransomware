"""
decrypter.py — Simulador de Recuperação de Arquivos
====================================================
AVISO: Este script foi desenvolvido EXCLUSIVAMENTE para fins educacionais,
como parte de um desafio de Cybersecurity da DIO. NÃO utilize em sistemas
reais ou sem autorização explícita do proprietário dos dados.

Autor: Ricardo (Desafio DIO — Cybersecurity)
Algoritmo: Descriptografia simétrica via Fernet (AES-128-CBC + HMAC-SHA256)
"""

import os
import sys
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken


# --------------------------------------------------------------------------- #
#  CONFIGURAÇÕES (devem espelhar as do encrypter.py)
# --------------------------------------------------------------------------- #
KEY_FILENAME     = "ransomware.key"
ENCRYPTED_SUFFIX = ".encrypted"


# --------------------------------------------------------------------------- #
#  CARREGAMENTO DA CHAVE
# --------------------------------------------------------------------------- #
def load_key(key_path: str = KEY_FILENAME) -> bytes:
    """Lê a chave Fernet salva em disco."""
    path = Path(key_path)
    if not path.exists():
        print(f"[ERRO] Arquivo de chave não encontrado: {key_path}")
        print("       Certifique-se de que o arquivo foi gerado pelo encrypter.py")
        sys.exit(1)

    with open(path, "rb") as f:
        key = f.read().strip()

    print(f"[+] Chave carregada de: {key_path}\n")
    return key


# --------------------------------------------------------------------------- #
#  DESCRIPTOGRAFIA DE UM ÚNICO ARQUIVO
# --------------------------------------------------------------------------- #
def decrypt_file(filepath: Path, fernet: Fernet) -> None:
    """Lê o arquivo criptografado, descriptografa e restaura o original."""
    try:
        with open(filepath, "rb") as f:
            encrypted_data = f.read()

        original_data = fernet.decrypt(encrypted_data)

        # Remove o sufixo '.encrypted' para restaurar o nome original
        original_path = filepath.with_suffix("")  # remove .encrypted
        with open(original_path, "wb") as f:
            f.write(original_data)

        # Remove o arquivo criptografado após restauração bem-sucedida
        os.remove(filepath)

        print(f"  [✓] Restaurado: {filepath.name}  →  {original_path.name}")

    except InvalidToken:
        print(f"  [✗] Chave inválida para: {filepath.name} — arquivo ignorado.")
    except PermissionError:
        print(f"  [✗] Sem permissão para acessar: {filepath}")
    except Exception as e:
        print(f"  [✗] Erro ao processar {filepath}: {e}")


# --------------------------------------------------------------------------- #
#  VARREDURA E DESCRIPTOGRAFIA DO DIRETÓRIO ALVO
# --------------------------------------------------------------------------- #
def decrypt_directory(target_dir: str = ".", key_path: str = KEY_FILENAME) -> None:
    """Varre o diretório alvo e descriptografa todos os arquivos '.encrypted'."""
    target_path = Path(target_dir).resolve()

    if not target_path.is_dir():
        print(f"[ERRO] Diretório não encontrado: {target_path}")
        sys.exit(1)

    print(f"[*] Diretório alvo : {target_path}")
    print(f"[*] Sufixo buscado : *{ENCRYPTED_SUFFIX}\n")

    key    = load_key(key_path)
    fernet = Fernet(key)

    files_found     = 0
    files_decrypted = 0

    for file in target_path.rglob(f"*{ENCRYPTED_SUFFIX}"):
        if file.is_file():
            files_found += 1
            decrypt_file(file, fernet)
            files_decrypted += 1

    print(f"\n{'='*55}")
    print(f"  Arquivos encontrados   : {files_found}")
    print(f"  Arquivos restaurados   : {files_decrypted}")
    print(f"{'='*55}")

    if files_decrypted > 0:
        print("\n  🔓 Arquivos restaurados com sucesso!\n")
    elif files_found == 0:
        print("\n  Nenhum arquivo criptografado encontrado no diretório.\n")
    else:
        print("\n  Alguns arquivos não puderam ser restaurados. Verifique a chave.\n")


# --------------------------------------------------------------------------- #
#  PONTO DE ENTRADA
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    print("=" * 55)
    print("  SIMULADOR DE RECUPERAÇÃO — Fins Educacionais")
    print("  DIO | Desafio Cybersecurity")
    print("=" * 55 + "\n")

    # Uso: python decrypter.py [diretório] [arquivo_de_chave]
    target   = sys.argv[1] if len(sys.argv) > 1 else "."
    key_file = sys.argv[2] if len(sys.argv) > 2 else KEY_FILENAME

    decrypt_directory(target, key_file)
