import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# Chave fixa para o exercício (32 bytes para AES-256)
KEY = b'01234567890123456789012345678901' 
IV = b'1234567890123456' # Vetor de inicialização fixo para simplificação

def encrypt_data(raw_data):
    if not raw_data:
        return ""
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    encrypted_bytes = cipher.encrypt(pad(raw_data.encode('utf-8'), AES.block_size))
    # Retorna em Base64 para ser seguro em XML
    return base64.b64encode(encrypted_bytes).decode('utf-8')

def decrypt_data(enc_data):
    if not enc_data:
        return ""
    enc_bytes = base64.b64decode(enc_data)
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    decrypted_bytes = unpad(cipher.decrypt(enc_bytes), AES.block_size)
    return decrypted_bytes.decode('utf-8')