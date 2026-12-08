import os

# One-line advice for a fresh start (120 chars): a named person, a
# reversal (her silence hurts less than the secret), and a self-inflicted
# irreversibility — once the secret is told, it cannot be untold.
ENTRY = "Tell your mother first, over the phone, before the doubt finds a chair — her silence will hurt less than the secret did."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)

if __name__ == "__main__":
    main()
