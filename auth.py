"""Autenticación contra Marfeel (newsroom.bi): obtiene, guarda y renueva el token."""
import json
import os
from pathlib import Path

import requests

BASE_DIR = Path(__file__).parent
ENV_FILE = BASE_DIR / ".env"
TOKEN_FILE = BASE_DIR / "token.json"
SIGNIN_URL = "https://api.newsroom.bi/api/user/signin"


def _cargar_env(ruta=ENV_FILE):
    """Carga variables KEY=VALUE desde .env si existe, sin sobrescribir el entorno."""
    if not ruta.exists():
        return
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        k, v = linea.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        if k and k not in os.environ:
            os.environ[k] = v


def leer_credenciales():
    _cargar_env()
    correo = os.environ.get("MARFEEL_EMAIL")
    clave = os.environ.get("MARFEEL_PASSWORD")
    if not correo or not clave:
        raise RuntimeError(
            "Faltan MARFEEL_EMAIL o MARFEEL_PASSWORD. "
            "Copia .env.example a .env y define tus credenciales de Marfeel."
        )
    return correo, clave


def _extraer_token(data):
    """Busca el token en la respuesta sin asumir el nombre exacto del campo."""
    if isinstance(data, dict):
        for k in ("token", "accessToken", "access_token", "jwt", "idToken"):
            if isinstance(data.get(k), str):
                return data[k]
        for v in data.values():
            t = _extraer_token(v)
            if t:
                return t
    return None


def autenticar():
    """Hace POST al signin, guarda y devuelve un token nuevo."""
    correo, clave = leer_credenciales()
    r = requests.post(SIGNIN_URL, json={"email": correo, "password": clave}, timeout=30)
    r.raise_for_status()
    token = _extraer_token(r.json())
    if not token:
        raise RuntimeError(f"El signin respondió sin token. Campos: {list(r.json())}")
    TOKEN_FILE.write_text(json.dumps({"token": token}), encoding="utf-8")
    return token


def obtener_token(forzar=False):
    """Devuelve el token guardado, o uno nuevo si no existe o forzar=True."""
    if not forzar and TOKEN_FILE.exists():
        try:
            return json.loads(TOKEN_FILE.read_text(encoding="utf-8"))["token"]
        except (ValueError, KeyError):
            pass
    return autenticar()


if __name__ == "__main__":
    t = obtener_token(forzar=True)
    print(f"OK: token obtenido y guardado en token.json (longitud {len(t)})")
