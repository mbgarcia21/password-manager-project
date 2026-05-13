from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"

def generate_key():
    # Genera una clave secreta para cifrar y descifrar datos
    return Fernet.generate_key()

def load_key():
    # Si no existe el archivo de clave, se crea uno nuevo
    if not os.path.exists(KEY_FILE):
        key = generate_key()
        with open(KEY_FILE, "wb") as file:
            file.write(key)

    # Lee la clave desde el archivo
    with open(KEY_FILE, "rb") as file:
        return file.read()

def encrypt_text(text):
    # Carga la clave secreta
    key = load_key()

    # Crea el objeto Fernet usando la clave
    fernet = Fernet(key)

    # Cifra el texto recibido
    encrypted_text = fernet.encrypt(text.encode())

    # Devuelve el texto cifrado en formato string
    return encrypted_text.decode()

def decrypt_text(encrypted_text):
    # Carga la clave secreta
    key = load_key()

    # Crea el objeto Fernet usando la clave
    fernet = Fernet(key)

    # Descifra el texto recibido
    decrypted_text = fernet.decrypt(encrypted_text.encode())

    # Devuelve el texto descifrado
    return decrypted_text.decode()

def encrypt_file(filename):
    # Si el archivo no existe, no hace nada
    if not os.path.exists(filename):
        return

    # Carga la clave secreta
    key = load_key()

    # Crea el objeto Fernet
    fernet = Fernet(key)

    # Lee el contenido del archivo
    with open(filename, "rb") as file:
        original_data = file.read()

    # Si el archivo está vacío, no lo cifra
    if not original_data:
        return

    # Cifra el contenido completo del archivo
    encrypted_data = fernet.encrypt(original_data)

    # Sobrescribe el archivo con el contenido cifrado
    with open(filename, "wb") as file:
        file.write(encrypted_data)

def decrypt_file(filename):
    # Si el archivo no existe, no hace nada
    if not os.path.exists(filename):
        return

    # Carga la clave secreta
    key = load_key()

    # Crea el objeto Fernet
    fernet = Fernet(key)

    # Lee el contenido cifrado del archivo
    with open(filename, "rb") as file:
        encrypted_data = file.read()

    # Si el archivo está vacío, no hace nada
    if not encrypted_data:
        return

    try:
        # Intenta descifrar el contenido
        decrypted_data = fernet.decrypt(encrypted_data)

        # Sobrescribe el archivo con el contenido descifrado
        with open(filename, "wb") as file:
            file.write(decrypted_data)

    except Exception:
        # Si falla, significa que probablemente el archivo ya estaba descifrado
        pass