---

## 1. caesar_cipher.py

A Python program that encrypts or decrypts a message with a Caesar cipher, shifting each symbol by a key.

### How It Works

Each symbol of the message is looked up in `SYMBOLS = "0123456789.,"`. In encrypt mode the key is added to its index, in decrypt mode it is subtracted, and `% len(SYMBOLS)` wraps the index around. Symbols that are not in `SYMBOLS` are kept as they are. The result is printed and copied to the clipboard with `pyperclip`.

### Features

- Caesar cipher with encrypt and decrypt modes
- Index lookup with `find()`
- Wrap-around with the modulo operator `%`
- Clipboard copy with `pyperclip`

### How to Run

```bash
pip install pyperclip
python caesar_cipher.py
```

### Example

With `message = "0.1,0.2"`, `key = 6`, and `mode = "encrypt"`:

```
6475648
```

---

## 2. caesar_cipher_2.py

A Python program that encrypts or decrypts a message with a Caesar cipher, shifting each symbol by a key.

### How It Works

Each symbol of the message is looked up in `SYMBOLS = "0123456789.,"`. In encrypt mode the key is added to its index, in decrypt mode it is subtracted, and `% len(SYMBOLS)` wraps the index around. Symbols that are not in `SYMBOLS`, such as spaces, are kept as they are. The result is printed and copied to the clipboard with `pyperclip`.

### Features

- Caesar cipher with encrypt and decrypt modes
- Index lookup with `find()`
- Wrap-around with the modulo operator `%`
- Clipboard copy with `pyperclip`

### How to Run

```bash
pip install pyperclip
python caesar_cipher_2.py
```

### Example

With `message = "0.4 0.5"`, `key = 4`, and `mode = "encrypt"`:

```
428 429
```
