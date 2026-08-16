from cryptography.fernet import Fernet
import os


def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)


def load_key():
    with open("key.key", "rb") as file:
        return file.read()


if not os.path.exists("key.key"):
    write_key()

key = load_key()
fer = Fernet(key)


def view():
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()

            user, passw = data.split("|", 1)

            user = user.strip()
            passw = passw.strip()

            print(
                "User:", user,
                "| Password:", fer.decrypt(passw.encode()).decode()
            )


def add():
    name = input("Account Name: ")
    pwd = input("Password: ")

    with open("passwords.txt", "a") as f:
        encrypted_password = fer.encrypt(pwd.encode()).decode()
        f.write(name + "|" + encrypted_password + "\n")


while True:
    mode = input(
        "Would you like to add a new password or "
        "view existing ones (view, add), press q to quit? "
    ).lower()

    if mode == "q":
        break

    if mode == "view":
        view()

    elif mode == "add":
        add()

    else:
        print("Invalid mode.")