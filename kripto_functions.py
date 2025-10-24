from Crypto.Hash import SHA256
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
from Crypto.PublicKey import RSA

# ==================================
# 1. HASH FUNCTION (SHA-256)
# ==================================
def calculate_hash(data):
    """Menghitung SHA-256 dari string input."""
    data_bytes = data.encode('utf-8')
    h = SHA256.new(data_bytes)
    return h.hexdigest()

# ==================================
# 2. AES ENCRYPTION
# ==================================
def aes_encrypt(plaintext, key_hex=None):
    """Enkripsi menggunakan AES-256 dalam mode CBC. Kunci baru dibuat jika tidak disediakan."""
    try:
        if key_hex and len(key_hex) == 64: # 32 bytes = 64 hex chars
            key = bytes.fromhex(key_hex)
        else:
            # Generate key baru (256-bit)
            key = get_random_bytes(32) 
        
        cipher = AES.new(key, AES.MODE_CBC)
        iv = cipher.iv
        ciphertext = cipher.encrypt(pad(plaintext.encode('utf-8'), AES.block_size))

        return {
            "status": "success",
            "key": key.hex(),
            "iv": iv.hex(),
            "ciphertext": ciphertext.hex()
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

# ==================================
# 3. AES DECRYPTION
# ==================================
def aes_decrypt(ciphertext_hex, key_hex, iv_hex):
    """Dekripsi menggunakan AES-256 dalam mode CBC."""
    try:
        key = bytes.fromhex(key_hex)
        iv = bytes.fromhex(iv_hex)
        ciphertext = bytes.fromhex(ciphertext_hex)

        # Cek validitas ukuran
        if len(key) not in [16, 24, 32] or len(iv) != 16:
             raise ValueError("Ukuran Kunci atau IV tidak valid.")

        decipher = AES.new(key, AES.MODE_CBC, iv=iv)
        plaintext = unpad(decipher.decrypt(ciphertext), AES.block_size)
        
        return {
            "status": "success",
            "plaintext": plaintext.decode('utf-8')
        }
    except Exception as e:
        return {"status": "error", "message": "Gagal Dekripsi: Kunci, IV, atau Ciphertext Hex salah. " + str(e)}

# ==================================
# 4. RSA KEY GENERATION
# ==================================
def generate_rsa_keys():
    """Menghasilkan dan mengembalikan pasangan kunci RSA."""
    key = RSA.generate(2048)
    private_key_pem = key.export_key().decode('utf-8')
    public_key_pem = key.publickey().export_key().decode('utf-8')
    return private_key_pem, public_key_pem