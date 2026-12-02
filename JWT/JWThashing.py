from passlib.context import CryptContext


#Creating the password-hashing object
password_hasing=CryptContext(schemes=["argon2"],deprecated="auto")



# For hashing of password we write

def hashpassword(passwod:str)->str:
    return password_hasing.hash(passwod)


# for confirmation of the password

def verify(password:str,hash_password:str)->bool:
    return password_hasing.verify(password,hash_password)