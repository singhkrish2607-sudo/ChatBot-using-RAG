import os


import os


def get_file_from_user():
    """
    Asks the user to provide their own file path (PDF or TXT).
    """
    print("\n📂 Please provide your file to use as the knowledge base.")

    file_path = input("Enter full file path (e.g. C:/Users/hp/Documents/myfile.pdf): ").strip()

    # Remove quotes if user copied path with quotes
    file_path = file_path.strip('"').strip("'")

    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return get_file_from_user()  # Ask again

    ext = os.path.splitext(file_path)[1].lower()
    if ext not in [".pdf", ".txt"]:
        print("⚠️  Only PDF and TXT files are supported.")
        return get_file_from_user()  # Ask again

    print(f"✅ File selected: {file_path}")
    return file_path


def load_local_file(file_path: str):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"❌ File not found: {file_path}")
    return open(file_path, "rb")