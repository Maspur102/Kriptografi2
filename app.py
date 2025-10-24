from flask import Flask, render_template, request

app = Flask(__name__)

# --- Deskripsi dan Kode Fungsi (Untuk ditampilkan di frontend) ---
FUNCTIONS_INFO = {
    'caesar_encrypt': {
        'name': 'caesar_encrypt(text, shift) 🔑',
        'desc': 'Mengenkripsi teks menggunakan Caesar Cipher. Setiap huruf digeser maju sejauh nilai shift (kunci) dengan operasi modulus 26.',
        'code': """def caesar_encrypt(text, shift):
    result = ""
    for char in text.upper():
        if char.isalpha():
            # Rumus Enkripsi: E(x) = (x + k) mod 26
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        else:
            result += char
    return result"""
    },
    'caesar_decrypt': {
        'name': 'caesar_decrypt(text, shift) 🔓',
        'desc': 'Mendekripsi Caesar Cipher. Dilakukan dengan pergeseran kebalikan (26 - shift) dari proses enkripsi.',
        'code': """def caesar_decrypt(text, shift):
    # Dekripsi Caesar adalah Enkripsi dengan shift = 26 - shift
    return caesar_encrypt(text, 26 - shift)"""
    },
    'vigenere_encrypt': {
        'name': 'vigenere_encrypt(plain, key) 🔑',
        'desc': 'Mengenkripsi teks menggunakan Vigenère Cipher. Kunci (key) diulang sepanjang teks, dan karakter Plaintext digeser berdasarkan nilai alfabet kunci.',
        'code': """def vigenere_encrypt(plain, key):
    key = key.upper()
    result = ""
    key_index = 0
    for char in plain.upper():
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            # Rumus Enkripsi: E(x) = (P + K) mod 26
            encrypted_char_val = (ord(char) - 65 + shift) % 26
            result += chr(encrypted_char_val + 65)
            key_index += 1
        else:
            result += char
    return result"""
    },
    'vigenere_decrypt': {
        'name': 'vigenere_decrypt(cipher, key) 🔓',
        'desc': 'Mendekripsi Vigenère Cipher. Dilakukan dengan mengurangi nilai geseran dari Ciphertext. Rumus (C - K + 26) mod 26 memastikan hasil positif.',
        'code': """def vigenere_decrypt(cipher, key):
    key = key.upper()
    result = ""
    key_index = 0
    for char in cipher.upper():
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            # Rumus Dekripsi: D(x) = (C - K) mod 26
            decrypted_char_val = (ord(char) - 65 - shift + 26) % 26
            result += chr(decrypted_char_val + 65)
            key_index += 1
        else:
            result += char
    return result"""
    }
}

# --- Fungsi Implementasi Cipher Klasik (Sama seperti sebelumnya) ---

def caesar_encrypt(text, shift):
    """Menerapkan Caesar Cipher Enkripsi."""
    result = ""
    for char in text.upper():
        if char.isalpha():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    """Menerapkan Caesar Cipher Dekripsi (enkripsi dengan shift negatif)."""
    return caesar_encrypt(text, 26 - shift)

def vigenere_encrypt(plain, key):
    """Menerapkan Vigenère Cipher Enkripsi."""
    key = key.upper()
    result = ""
    key_index = 0
    for char in plain.upper():
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            encrypted_char_val = (ord(char) - 65 + shift) % 26
            result += chr(encrypted_char_val + 65)
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(cipher, key):
    """Menerapkan Vigenère Cipher Dekripsi."""
    key = key.upper()
    result = ""
    key_index = 0
    for char in cipher.upper():
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            decrypted_char_val = (ord(char) - 65 - shift + 26) % 26
            result += chr(decrypted_char_val + 65)
            key_index += 1
        else:
            result += char
    return result

# --- Rute Aplikasi Flask (Ada penambahan logika untuk mengirim kode) ---

@app.route('/', methods=['GET', 'POST'])
def index():
    ciphertext = ""
    plaintext_result = ""
    original_text = ""
    cipher_type = ""
    key_value = ""
    operation = ""
    error = None
    
    # Variabel baru untuk menampung info fungsi yang dipanggil
    used_function_info = None

    if request.method == 'POST':
        try:
            cipher_type = request.form.get('cipher_type')
            text = request.form.get('text')
            key_input = request.form.get('key')
            operation = request.form.get('operation')
            
            original_text = text.strip()
            key_value = key_input.strip()

            if cipher_type == 'caesar':
                shift = int(key_value) % 26
                if operation == 'encrypt':
                    ciphertext = caesar_encrypt(original_text, shift)
                    used_function_info = FUNCTIONS_INFO['caesar_encrypt']
                elif operation == 'decrypt':
                    plaintext_result = caesar_decrypt(original_text, shift)
                    used_function_info = FUNCTIONS_INFO['caesar_decrypt']
            
            elif cipher_type == 'vigenere':
                if not key_value.isalpha() or not key_value:
                    raise ValueError("Kunci Vigenère harus berupa kata (hanya huruf).")
                
                if operation == 'encrypt':
                    ciphertext = vigenere_encrypt(original_text, key_value)
                    used_function_info = FUNCTIONS_INFO['vigenere_encrypt']
                elif operation == 'decrypt':
                    plaintext_result = vigenere_decrypt(original_text, key_value)
                    used_function_info = FUNCTIONS_INFO['vigenere_decrypt']

        except ValueError as e:
            error = str(e)
        except Exception as e:
            error = f"Terjadi kesalahan: {e}"

    return render_template('index.html', 
                           ciphertext=ciphertext, 
                           plaintext_result=plaintext_result,
                           original_text=original_text,
                           cipher_type=cipher_type,
                           key_value=key_value,
                           operation=operation,
                           error=error,
                           # Kirim info fungsi yang digunakan ke template
                           used_function_info=used_function_info)

if __name__ == '__main__':
    app.run(debug=True)