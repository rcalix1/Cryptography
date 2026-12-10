
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import unpad

#######################################################

file_in =  open("AES_vault_JPMorgan_encrypted.bin", "rb")

iv = file_in.read(16)

cipher_text = file_in.read()

file_in.close()

#######################################################


f_read_AES_key = open("??", "rb")
secret_key = f_read_AES_key.read()
f_read_AES_key.close()

cipher_AES = AES.new(secret_key, AES.MODE_CBC, iv=iv)
decrypted_message = cipher_AES.decrypt(cipher_text)

print(decrypted_message)
## print(unpad(decrypted_message, AES.block_size))




