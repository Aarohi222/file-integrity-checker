import hashlib

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        print("File not found.")
        return None


def check_integrity(file_path, original_hash):
    current_hash = calculate_hash(file_path)

    if current_hash is None:
        return

    print("\nOriginal Hash :", original_hash)
    print("Current Hash  :", current_hash)

    if current_hash == original_hash:
        print("\nFile is SAFE (unchanged)")
    else:
        print("\nWARNING: File has been MODIFIED!")


if __name__ == "__main__":
    file_path = input("Enter file path: ")

    print("\nStep 1: Generate original hash")
    original_hash = calculate_hash(file_path)

    if original_hash:
        print("Original Hash:", original_hash)

        input("\nModify the file if you want, then press Enter...")

        print("\nStep 2: Checking integrity...")
        check_integrity(file_path, original_hash)