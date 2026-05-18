# 🤝 Contributing to Password Generator

Thank you for your interest in contributing! This guide will help you get started.

---

## 📋 How to Contribute

### 1. Find an Issue

Check the [Issues](https://github.com/your-username/Password_Generator/issues) tab for open issues. Look for issues labeled:
- `good first issue` - Great for beginners
- `bug` - Something that needs fixing
- `enhancement` - New features to add

### 2. Fork & Clone

```bash
# Fork the repo on GitHub, then:
git clone https://github.com/YOUR-USERNAME/Password_Generator.git
cd Password_Generator
```

### 3. Create a Branch

```bash
git checkout -b fix/issue-number-description
# Example: git checkout -b fix/issue-4-length-validation
```

### 4. Make Changes

- Edit the relevant `.py` files
- Follow Python coding conventions (PEP 8)
- Add comments explaining your changes
- Test your changes thoroughly

### 5. Test Your Changes

```bash
python3 main.py
```

Make sure:
- The program runs without errors
- Your fix addresses the issue
- You haven't broken existing functionality

### 6. Commit & Push

```bash
git add .
git commit -m "Fix #<issue-number>: Brief description of changes"
git push origin fix/issue-number-description
```

### 7. Open a Pull Request

- Go to the original repository on GitHub
- Click "New Pull Request"
- Select your branch
- Describe your changes clearly
- Reference the issue number (e.g., "Fixes #4")

---

## 📁 File Guide

| File            | Purpose                        | Related Issues |
|-----------------|--------------------------------|----------------|
| `main.py`       | CLI menu and main program flow | #3, #4         |
| `generator.py`  | Password generation logic      | #1, #2         |
| `strength.py`   | Password strength checking     | #5             |
| `clipboard.py`  | Copy-to-clipboard feature      | #6             |
| `utils.py`      | Helper/utility functions       | Any            |

---

## ✅ Code Style Guidelines

- Use **4 spaces** for indentation (no tabs)
- Add **docstrings** to all functions
- Use **meaningful variable names**
- Keep functions **small and focused**
- Add **comments** for complex logic

---

## 🐛 Issue Descriptions

### Issue #1: Fix Weak Password Logic
**File:** `generator.py`
- The `generate_password()` function uses `random` instead of `secrets`
- Only lowercase letters are used by default
- No guarantee that the password contains a mix of character types
- **Hint:** Use the `secrets` module and ensure character variety

### Issue #2: Add Special Character Support
**File:** `generator.py` and `main.py`
- Add an option in the menu to include special characters
- Update `generate_password()` to use symbols like `@`, `#`, `$`, `%`, `&`, `*`
- **Hint:** Use `string.punctuation` or a custom set of symbols

### Issue #3: Improve CLI/Menu Design
**File:** `main.py`
- The `display_menu()` function output is plain and confusing
- Add proper formatting, borders, and clear instructions
- **Hint:** Use box-drawing characters or simple ASCII art

### Issue #4: Fix Length Validation Bug
**File:** `main.py`
- The `get_password_length()` function crashes if user enters non-numeric input
- No validation for negative numbers or zero
- **Hint:** Use try/except and while loops for input validation

### Issue #5: Add Password Strength Indicator
**File:** `strength.py`
- The `check_strength()` function only checks length
- Should evaluate: uppercase, lowercase, digits, special characters
- Should return "Weak", "Medium", or "Strong"
- **Hint:** Use a scoring system based on character types and length

### Issue #6: Fix Copy Password Feature
**File:** `clipboard.py`
- Only works on Linux with `xclip` installed
- Add support for Windows (`clip`) and macOS (`pbcopy`)
- Add error handling and user feedback
- **Hint:** Use `platform` module to detect OS, or use the `pyperclip` library

---

## 💬 Need Help?

If you're stuck, feel free to:
- Open a discussion
- Comment on the issue
- Ask questions in the PR

Happy Contributing! 🎉
