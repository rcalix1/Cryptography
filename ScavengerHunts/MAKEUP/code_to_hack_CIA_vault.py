
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import unpad

#######################################################

file_in =  open("vault_at_CIA_encrypted.bin", "rb")

iv = file_in.read(16)

cipher_text = file_in.read()

file_in.close()

#######################################################


secret_code1 = b""
secret_code2 = b""
secret_code3 = b""
secret_code4 = b""

comb_codes = secret_code1 + secret_code2 + secret_code3 + secret_code4

secret_key = comb_codes 

## b'?????????????????'

cipher_AES = AES.new(secret_key, AES.MODE_CBC, iv=iv)
decrypted_message = cipher_AES.decrypt(cipher_text)

## print(decrypted_message)

f_out = open("decrypted_message.txt", "wb")
f_out.write(decrypted_message)
f_out.close()



