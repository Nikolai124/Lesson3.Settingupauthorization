import os
from cryptography.fernet import Fernet


def view(fernet):
    with open("password.txt", "r") as f:
        for line in f.readlines():
            line = line.rstrip()
            login,password = line.split("|")
            print(f"логин:{login}|пароль:{fernet.decrypt(password.encode()).decode()}")


def add(fernet):
    login = input("Введите логин: ") 
    password = input("Введите пароль: ")
    with open("password.txt", "a") as f:
        f.write(f"{login}|{fernet.encrypt(password.encode()).decode()}\n")


def load_key():
    with open("key.key", "rb") as f:
        key = f.read()
        return key


def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)


def main():
    while True:
        if not os.path.exists('key.key'):
            write_key()
        key = load_key()
        fernet = Fernet(key)
        choice = int(input("Хотите добавить новый пароль или посмотреть уже существующие 1. Посмотреть, 2. Добавить? Нажмите 3 чтобы выйти: "))
        if choice == 1:
            view(fernet)
        elif choice == 2:
            add(fernet)
        elif choice == 3:
            break
        else:
            print("Попробуйте снова")


if __name__ == '__main__':
    main()