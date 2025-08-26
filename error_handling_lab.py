"""
Assignment 2: Error Handling Lab
--------------------------------
Asks the user for a filename and handles errors gracefully.
"""


def safe_file_read():
    try:
        filename = input("Enter the filename to read: ")
        with open(filename, "r") as file:
            content = file.read()

        print("\n📄 File Content:\n")
        print(content)

    except FileNotFoundError:
        print("❌ Error: The file does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to open this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    safe_file_read()
