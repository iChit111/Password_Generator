# 🔐 Password Generator

A simple Python-based Password Generator application that creates secure and customizable passwords for users. This project is **beginner-friendly** and designed for **open-source contributions**.

---

## 📋 Features

- ✅ Generate passwords
- ✅ Custom password length
- ✅ Option to include numbers
- ⬜ Include special symbols *(needs implementation)*
- ⬜ Copy password to clipboard *(buggy)*
- ⬜ Password strength checker *(incomplete)*
- ⬜ User-friendly CLI *(needs improvement)*

---

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Password_Generator.git
   cd Password_Generator
   ```

2. Run the application:
   ```bash
   python3 main.py
   ```

---

## 📁 Project Structure

```
Password_Generator/
├── main.py          # Main entry point & CLI menu
├── generator.py     # Password generation logic
├── strength.py      # Password strength checker
├── clipboard.py     # Copy-to-clipboard functionality
├── utils.py         # Utility/helper functions
├── README.md        # Project documentation
├── CONTRIBUTING.md  # Contribution guidelines
└── LICENSE          # License file
```

---

## 🐛 Known Issues (Open for Contribution!)

| Issue # | Title                          | Difficulty   | Description                                                                 |
|---------|--------------------------------|--------------|-----------------------------------------------------------------------------|
| 1       | Fix Weak Password Logic        | 🟡 Medium    | Passwords are predictable. Improve randomness and strength.                |
| 2       | Add Special Character Support  | 🟢 Easy      | Allow users to include special symbols like `@`, `#`, `%`, `&`, etc.       |
| 3       | Improve CLI/Menu Design        | 🟢 Easy      | Menu layout is confusing. Make the interface cleaner and easier to use.     |
| 4       | Fix Length Validation Bug      | 🟢 Easy      | Program crashes for invalid password lengths. Add proper input validation. |
| 5       | Add Password Strength Indicator| 🟡 Medium    | Display whether password is Weak, Medium, or Strong with proper logic.     |
| 6       | Fix Copy Password Feature      | 🔴 Hard      | Clipboard functionality doesn't work correctly on some systems.            |

---

## 🤝 Contributing

We welcome contributions! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on how to contribute.

### Quick Start for Contributors

1. Fork the repository
2. Create a new branch (`git checkout -b fix/issue-number`)
3. Make your changes
4. Test your changes
5. Commit and push (`git commit -m "Fix: description"`)
6. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⭐ Show Your Support

Give a ⭐ if this project helped you learn about open-source contributions!
