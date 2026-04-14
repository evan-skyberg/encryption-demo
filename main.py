from encryption_lib import encryptString, decryptString
import hashlib

if __name__ == "__main__":
    method = input("(E)ncryption or (D)ecryption? ")
    match method.upper():
        case "E":
            message = input("Enter the message to encrypt: ")
            password = input("Enter the message's password: ")
            print(encryptString(message, hashlib.sha256(password.encode("utf-8")).hexdigest()))
        case "D":
            message = input("Enter the message to decrypt: ")
            password = input("Enter the message's password: ")
            print(decryptString(message, hashlib.sha256(password.encode("utf-8")).hexdigest()))
        case _:
            exit()