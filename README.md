# 🔐 Password Manager

A simple **Python-based password manager** that securely stores account passwords using **Fernet symmetric encryption**.

This project was built to practice Python concepts such as **functions, file handling, encryption, loops, user input, conditional statements, and the ****`cryptography`**** library**.

## ✨ Features

* 🔑 Automatically generates an encryption key
* 🔒 Encrypts passwords before storing them
* 🔓 Decrypts passwords when viewing them
* 💾 Stores passwords in a local `passwords.txt` file
* 👤 Stores an account name along with each password
* ➕ Add new passwords
* 👁️ View saved passwords
* 🚪 Quit the program using `q`
* 🗝️ Automatically creates `key.key` if it doesn't already exist

## 🛠️ Technologies Used

* **Python 3**
* **Cryptography**
* **Fernet Encryption**
* **File Handling**
* **OS Module**

## 📁 Project Structure

```Password-Manager/
│
├── main.py
├── README.md
└── .gitignore
```

### Files

| File            | Purpose                       |
| --------------- | ----------------------------- |
| `main.py`       | Main Python program           |
| `key.key`       | Encryption key used by Fernet |
| `passwords.txt` | Stores encrypted passwords    |
| `README.md`     | Project documentation         |

## 🔐 How Encryption Works

This project uses **Fernet symmetric encryption** from the Python `cryptography` library.

When a password is added:

```text
Plain Password
      ↓
Convert to bytes
      ↓
Fernet Encryption
      ↓
Encrypted Password
      ↓
Save to passwords.txt
```

When a password is viewed:

```text
Encrypted Password
      ↓
Fernet Decryption
      ↓
Convert bytes to text
      ↓
Display original password
```

The encryption key is stored separately in `key.key`.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Password-Manager.git
```

### 2. Open the project directory

```bash
cd Password-Manager
```

### 3. Install the required library

```bash
pip install cryptography
```

### 4. Run the program

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

## ▶️ How to Use

After starting the program, you will see:

```text
Would you like to add a new password or view existing ones
(view, add), press q to quit?
```

### Add a Password

Enter:

```text
add
```

Then provide the account name and password:

```text
Account Name: Gmail
Password: mypassword123
```

The password is encrypted before being saved.

### View Passwords

Enter:

```text
view
```

The program decrypts the stored passwords and displays them:

```text
User: Gmail | Password: mypassword123
```

### Quit

Enter:

```text
q
```

to exit the program.

## 📌 Example

```text
Would you like to add a new password or view existing ones
(view, add), press q to quit? add

Account Name: Instagram
Password: mypassword123

Would you like to add a new password or view existing ones
(view, add), press q to quit? view

User: Instagram | Password: mypassword123
```

## 🧠 Python Concepts Practiced

This project helped me practice:

* Functions
* `while` loops
* `if / elif / else`
* User input
* String manipulation
* File handling
* Reading and writing files
* `with open()`
* File modes (`r`, `a`, `rb`, `wb`)
* Exception-safe resource handling
* The `os` module
* Python modules and imports
* Encoding and decoding
* Symmetric encryption
* The `cryptography` library

## ⚠️ Security Note

This is a **learning project** and should not be considered a production-ready password manager.

The encryption key is stored locally in `key.key`. **If someone obtains both ****`key.key`**** and ****`passwords.txt`****, they may be able to decrypt the stored passwords.**

For a real password manager, additional security features would be required, such as:

* Master password protection
* Secure key derivation
* Better secret storage
* Authentication
* Database security
* Protection against brute-force attacks
* Secure memory handling
* Backup and recovery mechanisms

## 🚀 Future Improvements

Possible improvements for future versions:

* [ ] Add a master password
* [ ] Add password generation
* [ ] Add password deletion
* [ ] Add password editing
* [ ] Search for specific accounts
* [ ] Hide password input while typing
* [ ] Use a database instead of a text file
* [ ] Add a graphical user interface
* [ ] Add stronger key-management practices
* [ ] Add password strength checking

## 👨‍💻 Author

**Shwesh Dubey**

This project was created as part of my Python learning journey to gain practical experience with **Python, file handling, and encryption**.

## 📄 License

This project is intended for **educational purposes**.
