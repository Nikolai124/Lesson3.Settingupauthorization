from cryptography.fernet import Fernet
from main import load_key


def authorization(login, password, fernet):
    with open("password.txt", "r") as f:
        for line in f.readlines():
            line = line.rstrip()
            lgn,psw = line.split("|")
            if login == lgn and password == fernet.decrypt(psw.encode()).decode():
                return True 
    return False


def main():
    while True:
        key = load_key()
        fernet = Fernet(key)
        login = input("Введите логин: ") 
        password = input("Введите пароль: ")
        if authorization(login, password, fernet):
            print("Вы авторизованы")
            break
        else:
            print("Попробуйте ещё раз")


if __name__ == '__main__':
    main()