[README.md](https://github.com/user-attachments/files/26609453/README.md)
# 🔐 File Integrity Checker

A Python-based cybersecurity tool that detects file modifications using cryptographic hashing (SHA-256).

---

## 📌 Overview

The File Integrity Checker ensures that a file has not been altered by comparing its cryptographic hash values over time.

In cybersecurity, maintaining file integrity is critical. Even a minor change in a file results in a completely different hash value, making it an effective method for detecting tampering.

---

## 🧠 What is File Integrity?

File integrity refers to ensuring that a file remains unchanged and authentic.

Each file generates a unique **hash value (digital fingerprint)**.  
If the file is modified, its hash changes — indicating possible tampering.

---

## 🔐 Why SHA-256?

SHA-256 is a cryptographic hashing algorithm that:

- Produces a fixed-length 256-bit hash
- Is highly secure and collision-resistant
- Is widely used in cybersecurity and blockchain systems

---

## 🚀 Features

- Generate SHA-256 hash of any file
- Detect unauthorized file modifications
- Compare original and current hash values
- Efficient file reading using chunking (handles large files)
- Works with all file types (text, images, executables, etc.)
- Simple CLI-based interface

---

## ⚙️ Technologies Used

- **Python**
- **hashlib module** (built-in Python library)

---

## 🧩 How It Works (Step-by-Step)

1. User inputs the file path  
2. Program reads the file in binary mode  
3. File is processed in chunks (4096 bytes at a time)  
4. SHA-256 hash is generated (original hash)  
5. User is allowed to modify the file  
6. Program recalculates hash (current hash)  
7. Both hashes are compared  
8. If hashes differ → file has been modified  

---

## ▶️ How to Run

```bash
python integrity.py
