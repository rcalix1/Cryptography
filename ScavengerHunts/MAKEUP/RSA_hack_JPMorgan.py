
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
#from Crypto.Cipher import AES


file_in = open("cipher_AES_key_JPMorgan.bin", "rb")
enc_data = file_in.read()
file_in.close()

f = open("key", "rb")
key_in = f.read()
private_key = RSA.import_key(key_in)

cipher_RSA = PKCS1_OAEP.new(private_key)

plain_data = cipher_RSA.decrypt( enc_data  )

f_out = open("decrypted_AES_key_JPMorgan.txt", "wb")
f_out.write(   plain_data   )
f_out.close()
