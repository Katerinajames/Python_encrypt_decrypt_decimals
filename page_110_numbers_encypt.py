       
import pyperclip

message = "0.1,0.2"
key = 6
mode = "encrypt"
SYMBOLS = "0123456789.,"

translated = ""
for symbol in message:
    if symbol in SYMBOLS:
        symbol_index = SYMBOLS.find(symbol)
        if mode == "encrypt":
            translated_index = symbol_index + key
        elif mode == "decrypt":
            translated_index = symbol_index - key
        translated_index = translated_index % len(SYMBOLS)
        translated = translated + SYMBOLS[translated_index]
    else:
        translated = translated + symbol

print(translated)
pyperclip.copy(translated)
