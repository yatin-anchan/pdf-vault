# PDF Vault — Bulk PDF Encryption Utility

A Windows desktop utility built using Python and CustomTkinter that allows users to encrypt and decrypt multiple PDF files locally using password protection.

---

# Features

- Bulk PDF Encryption
- Bulk PDF Decryption
- Modern CustomTkinter UI
- Output Folder Selection
- Device-Based Licensing System
- Supabase Backend Validation
- Local Encrypted License Storage
- Threaded File Processing
- Windows EXE Support

---

# Tech Stack

## Frontend/Desktop
- Python
- CustomTkinter

## Backend
- Supabase
- Supabase Edge Functions

## PDF Processing
- PyPDF2

---

# Project Structure

```txt
PDF-Encryptor/
│
├── app/
│   ├── core/
│   │   ├── encryptor.py
│   │   ├── decryptor.py
│   │
│   ├── licensing/
│   │   ├── api.py
│   │   ├── device.py
│   │   ├── storage.py
│   │   ├── validator.py
│   │   └── activation_window.py
│
├── assets/
│
├── main.py
├── requirements.txt
├── build.spec
└── README.md
```

---

# Installation

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

```bash
python main.py
```

---

# Build EXE

## Install PyInstaller

```bash
pip install pyinstaller
```

## Build

```bash
pyinstaller build.spec
```

EXE output:

```txt
dist/PDFVault/PDFVault.exe
```

---

# Licensing System

The application uses:

- Supabase Edge Functions
- Device/MAC ID Binding
- Local License Storage
- Activation Code Validation

License validation occurs online while PDF processing remains completely local.

---

# Security Features

- No PDF uploads to server
- HTTPS API communication
- Device-bound activation
- Encrypted local license storage
- Modular licensing architecture

---

# Database Schema

```sql
create table licenses (
    id bigint generated always as identity primary key,

    email text not null,

    activation_code text not null unique,

    device_id text,

    is_active boolean default true,

    activated_at timestamp default now()
);
```

---

# Author

Yatin Anchan