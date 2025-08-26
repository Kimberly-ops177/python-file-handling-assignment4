"""
Assignment 1: File Read & Write Challenge
----------------------------------------
Reads 'sample.txt', modifies its content, and writes to a new file.
If 'sample.txt' doesn't exist, it will create one with default content.
"""


def read_and_modify_file(input_file, output_file):
    try:
        # Try opening the input file
        with open(input_file, "r") as file:
            content = file.readlines()

    except FileNotFoundError:
        print(
            f"⚠️ '{input_file}' not found. Creating a new one with default content...")
        default_content = ["Hello Kimberly!\n", "This is a test file.\n"]
        with open(input_file, "w") as file:
            file.writelines(default_content)
        content = default_content

    # Modify content: add line numbers
    modified_content = [f"{i+1}: {line}" for i, line in enumerate(content)]

    # Write to new file
    with open(output_file, "w") as file:
        file.writelines(modified_content)

    print(f"✅ Modified content saved in '{output_file}'")


if __name__ == "__main__":
    read_and_modify_file("sample.txt", "modified_sample.txt")
