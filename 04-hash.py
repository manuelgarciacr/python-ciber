import hashlib # legacy. md5
import bcrypt

passwrd = "secret123"
md5 = hashlib.md5(passwrd.encode()).hexdigest()

print(f"md5: {md5}")
print("---------------------------------------------\n")

def savePassword():
    pwd = input("Enter password: ")
    salt = bcrypt.gensalt()
    hash = bcrypt.hashpw(pwd.encode(), salt)

    print("bcrypt: ", hash.decode())
    return hash

def checkHash(savedHash: str):
    pwd = input("Enter password: ")
    match = bcrypt.checkpw(pwd.encode(), savedHash)
    msg = "✅ Correct password" if match else "❌ Incorrect password"
    print(msg)

if __name__ == "__main__":  # Executed only on a terminal
    hash: str = savePassword()
    checkHash(hash)