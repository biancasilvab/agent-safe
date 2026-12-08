import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


_ALGORITMO_HASH = "pbkdf2_sha256"
_ITERACOES_HASH = 600_000
_TAMANHO_SALT = 16
_TAMANHO_HASH = hashlib.sha256().digest_size


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 para salvar na coluna usuarios.password."""
    if not isinstance(senha, str):
        raise TypeError("A senha precisa ser uma string.")

    salt = secrets.token_bytes(_TAMANHO_SALT)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_HASH
    )
    return f"{_ALGORITMO_HASH}${_ITERACOES_HASH}${salt.hex()}${derivado.hex()}"


def _senha_confere(senha, hash_salvo):
    if not isinstance(senha, str) or not isinstance(hash_salvo, str):
        return False

    try:
        algoritmo, iteracoes, salt_hex, hash_hex = hash_salvo.split("$")
        salt = bytes.fromhex(salt_hex)
        hash_esperado = bytes.fromhex(hash_hex)
    except (ValueError, TypeError):
        return False

    if (
        algoritmo != _ALGORITMO_HASH
        or iteracoes != str(_ITERACOES_HASH)
        or len(salt) != _TAMANHO_SALT
        or len(hash_esperado) != _TAMANHO_HASH
    ):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_HASH
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado!"

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()

    if resultado and _senha_confere(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado!"
