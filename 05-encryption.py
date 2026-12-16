from cryptography.fernet import Fernet
import dotenv
import os

# generate crypto keys
""" 
key = Fernet.generate_key()
print("KEY: ", key.decode())
"""

dotenv.load_dotenv()
key = os.getenv("SECCURE_BOX_KEY")
seccureBox = Fernet(key)

def encryptData(seccureBox, data):
    encryptedData = seccureBox.encrypt(data.encode())
    return encryptedData.decode()

def decryptData(seccureBox, encryptedData):
    data = seccureBox.decrypt(encryptedData.encode())
    return data.decode()

if __name__ == "__main__":  # Executed only on a terminal
    dni = input("DNI: ")

    encryptedDNI = encryptData(seccureBox, dni)

    print("Encrypted DNI: ", encryptedDNI)
    print("Decrypted DNI: ", decryptData(seccureBox, encryptedDNI))
