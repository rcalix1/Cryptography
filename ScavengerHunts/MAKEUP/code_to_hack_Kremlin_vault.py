
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import unpad

#######################################################

file_in =  open("AES_vault_Kremlin_encrypted.bin", "rb")
iv = file_in.read(16)
cipher_text = file_in.read()
file_in.close()

#######################################################



secret_key = b'??'

cipher_AES = AES.new(secret_key, AES.MODE_CBC, iv=iv)
decrypted_message = cipher_AES.decrypt(cipher_text)


print( decrypted_message   )




