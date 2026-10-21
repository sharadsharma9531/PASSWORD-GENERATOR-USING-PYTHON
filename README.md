<div align="center">

# 🔑 Password Generator Using Python

**A lightweight, secure Python CLI utility that creates high-entropy, randomized passwords composed of uppercase letters, lowercase letters, numbers, and special symbols.**

[![Python](https://img.shields.io/badge/Python-3.6%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Security](https://img.shields.io/badge/Security-High%20Entropy-red?logo=shield&logoColor=white)](#)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Standard%20Library)-success)](#)
[![OS](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Completed-brightgreen)](#)

<br/>

> *Developed by **Sharad Sharma** for **CodSoft Technologies Pvt. Ltd.** (Task-3: Python Programming Internship).*

</div>

---

## 📌 Overview

Weak or repetitive passwords are one of the primary vulnerabilities exploited in digital security breaches. 

**Password Generator** is a fast, terminal-based tool built in Python to generate robust, unpredictable passwords of arbitrary length. By pooling together uppercase letters, lowercase characters, numerical digits, and punctuation symbols, the script randomizes the character set and outputs a strong password designed to resist brute-force and dictionary attacks.

Built entirely with Python's built-in standard library (`random` and `string`), this script requires **zero third-party dependencies** and runs instantly on any operating system.

---

## ✨ Key Features

- 🛡️ **Comprehensive Character Set**: Pools four distinct character sets for maximum entropy:
  - **Lowercase**: `a-z`
  - **Uppercase**: `A-Z`
  - **Digits**: `0-9`
  - **Symbols & Punctuation**: `!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~`
- 📏 **User-Defined Length**: Customize password length according to specific security requirements (e.g., 8, 12, 16, 24+ characters).
- 🎲 **Non-Deterministic Shuffling**: Utilizes in-place shuffling algorithms to eliminate predictable character order.
- ⚡ **Zero External Dependencies**: Runs strictly on Python’s standard library without requiring `pip install`.
- 💻 **Cross-Platform**: Functions identically across Windows, macOS, and Linux terminals.

---

## 🔠 Character Composition

| Category | Character Source | Examples |
| :--- | :--- | :--- |
| **Lowercase Letters** | `string.ascii_lowercase` | `a, b, c, d, e...` |
| **Uppercase Letters** | `string.ascii_uppercase` | `A, B, C, D, E...` |
| **Numerical Digits** | `string.digits` | `0, 1, 2, 3, 4, 5...` |
| **Punctuation / Symbols** | `string.punctuation` | `!, @, #, $, %, ^, &...` |

---

## ⚙️ How It Works

```text
┌───────────────────────────────────────┐
│       Define Character Pools          │
│ (Lowercase + Uppercase + Digits + Punct)│
└──────────────────┬────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────┐
│     User Inputs Desired Length        │
│          (e.g., plen = 16)            │
└──────────────────┬────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────┐
│    Shuffle Character Array In-Place   │
│           (random.shuffle)            │
└──────────────────┬────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────┐
│       Slice and Join Characters       │
│           ("".join(s[0:plen]))        │
└──────────────────┬────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────┐
│   Output Secure Generated Password    │
└───────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites

Ensure Python 3.6 or higher is installed:

```bash
python --version
```

*No third-party packages or virtual environments are needed!*

---

### Installation & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/sharad1sharma/PASSWORD-GENERATOR-USING-PYTHON.git
   cd PASSWORD-GENERATOR-USING-PYTHON
   ```

2. **Run the script:**
   ```bash
   python pass_generator.py
   ```

3. **Sample Interactive Run:**
   ```text
   Enter password length:-
   16
   Your password is:-
   7$mE9!bX#kQ2@pW8
   ```

---

## 📂 Project Structure

```text
PASSWORD-GENERATOR-USING-PYTHON/
│
├── pass_generator.py   # Core password generation script
└── README.md           # Comprehensive project documentation
```

---

## 👤 Author

**Sharad Sharma**
- GitHub: [@sharad1sharma](https://github.com/sharad1sharma)
- Email: [sharmasharad9531@gmail.com](mailto:sharmasharad9531@gmail.com)
- Organization: **CodSoft Technologies Pvt. Ltd.**

---

## 📄 License

This project is open-source and licensed under the [MIT License](LICENSE).
