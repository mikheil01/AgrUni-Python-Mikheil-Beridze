ROWS = (
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
)


def build_cipher_maps():
    encrypt_map = {}
    decrypt_map = {}

    for row in ROWS:
        length = len(row)
        for i, ch in enumerate(row):
            next_ch = row[(i + 1) % length]
            prev_ch = row[(i - 1) % length]
            encrypt_map[ch] = next_ch
            decrypt_map[ch] = prev_ch

    return encrypt_map, decrypt_map


ENCRYPT_MAP, DECRYPT_MAP = build_cipher_maps()


def transform_text(text, action):
    mapping = ENCRYPT_MAP if action == "e" else DECRYPT_MAP
    return "".join(mapping.get(ch, ch) for ch in text)


def main():
    while True:
        action = input("Enter action (e/d): ").strip().lower()
        if action in ("e", "d"):
            break
        print("Invalid action. Please enter 'e' to encrypt or 'd' to decrypt.")

    text = input("Enter text: ")
    result = transform_text(text, action)
    print(result)


if __name__ == "__main__":
    main()