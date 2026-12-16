# 🔐 Password Strength Analyzer

A beginner-friendly Python project that evaluates password strength based on length, complexity, and common password patterns. It provides a security rating and personalized suggestions to help users create stronger passwords.

## 🎯 Project Objective

To develop a Python-based tool that analyzes user-entered passwords and identifies security weaknesses while promoting better password practices.

## ✨ Features

- **Length Check:** Checks whether the password contains at least 12 characters.
- **Character Complexity:** Detects lowercase letters, uppercase letters, numbers, and special characters.
- **Common Password Detection:** Identifies commonly used passwords.
- **Repeated Character Detection:** Detects sequences of three or more repeated characters.
- **Strength Classification:** Categorizes passwords as Weak, Medium, or Strong.
- **Improvement Suggestions:** Provides specific recommendations for missing security requirements.
- **Secure Input:** Uses Python's `getpass` module to hide password input.
- **Privacy Protection:** Does not print or store the entered password.

## 🛠️ Technologies Used

- Python 3
- Regular Expressions (`re`)
- Getpass Module

## 📋 Password Evaluation Criteria

The analyzer evaluates passwords using seven checks:

| Criteria | Requirement |
|---|---|
| Length | Minimum 12 characters |
| Lowercase | At least one lowercase letter |
| Uppercase | At least one uppercase letter |
| Numbers | At least one digit |
| Special Characters | At least one special character |
| Common Passwords | Must not match a common password |
| Repeated Characters | Must not contain 3 or more consecutive identical characters |

### Strength Classification

| Score | Rating |
|---|---|
| 0–3 | Weak |
| 4–5 | Medium |
| 6–7 | Strong, provided all mandatory security checks pass |

**Note:** Strong passwords must pass all seven checks.

## 💻 How to Run

### 1. Install Python
Download and install Python 3 from https://www.python.org/downloads/.

### 2. Clone the Repository

```bash
git clone https://github.com/PrathibhaShivaranjaniP/Password-Strength-Analyzer.git
```

### 3. Open the Project Folder

```bash
cd Password-Strength-Analyzer
```

### 4. Run the Program

```bash
python password_checker.py
```

### 5. Enter Your Password

Enter a password when prompted. The input remains hidden while typing.

## 🧪 Test Cases

| Test Input | Expected Result |
|---|---|
| `123456` | Weak |
| `password123` | Weak |
| `hello123` | Weak |
| `HelloWorld12` | Medium |
| `HelloWorld12!` | Strong |
| `Secure@Python2026` | Strong |

*These are sample test cases. Test results should be verified by running the program.*

## 📁 Project Structure

```text
Password-Strength-Analyzer/
│
├── password_checker.py
└── README.md
```

## 🔒 Security and Privacy

- Password input is hidden using `getpass`.
- The program never displays the actual entered password.
- Passwords are not saved in files or databases.
- Passwords are evaluated locally.

**Limitation:** This is an educational password-strength checker, not a complete password-security auditing system. It does not check breached-password databases or estimate resistance to advanced password-cracking techniques.

## 📚 Learning Outcomes

Through this project, I learned:

- Python functions and conditional statements.
- Regular expressions for pattern matching.
- Password security fundamentals.
- Secure input handling using `getpass`.
- Basic Git and GitHub version control.

## 🚀 Future Improvements

- Integration with a breached-password checking service.
- More advanced password-strength estimation.
- Password history and reuse detection using secure password hashing.
- Graphical user interface for easier interaction.

## 👩‍💻 Author

**Prathibha Shivaranjani P**

Information Technology Student

---

⭐ If you find this project useful, consider giving the repository a star!

**Project:** Password Strength Analyzer  
**Language:** Python 3  
**Category:** Cybersecurity / Python Programming