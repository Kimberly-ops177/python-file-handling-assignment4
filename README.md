# 📂 Python File Handling & Exception Handling Assignment

This repository contains two Python programs demonstrating **file handling** and **exception handling** concepts in Python.  

## 🚀 Repository Structure
- `file_read_write.py` → Reads a file (`sample.txt`), modifies its content by adding line numbers, and writes the result to `modified_sample.txt`.  
- `error_handling_lab.py` → Asks the user for a filename, reads it, and gracefully handles errors if the file does not exist or cannot be opened.  
- `sample.txt` → A text file created automatically if it does not exist.  

---

## 📝 Assignment Descriptions

### 1️⃣ File Read & Write Challenge 🖋️
- Reads `sample.txt` (creates it with default content if missing).  
- Modifies the text by adding line numbers.  
- Saves the output into `modified_sample.txt`.  

**Example Output (`modified_sample.txt`):**
```

1: Hello Kimberly!
2: This is a test file.

```

---

### 2️⃣ Error Handling Lab 🧪
- Asks the user to enter a filename.  
- If the file exists → displays the content.  
- If the file does not exist → shows a user-friendly error message.  

**Example Run (file exists):**
```

Enter the filename to read: sample.txt

📄 File Content:

Hello Kimberly!
This is a test file.

```

**Example Run (file does not exist):**
```

❌ Error: The file does not exist.

````

---

## Outcomes
By completing this assignment, I learned:
- How to read and write files in Python.  
- How to handle exceptions like `FileNotFoundError` and `PermissionError`.  
- How to build robust Python programs that don’t crash when unexpected input occurs.  

---

