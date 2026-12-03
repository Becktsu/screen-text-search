# Screen Text Search (Beta)

> ⚠️ **Status:** Beta version (first learning project in Python, built with AI assistance).

A lightweight Windows utility that lets you select any area of your screen with the mouse, automatically recognize both English and Russian text (OCR), and instantly search it on Google.

## Project Files
* `global_search.py` — System-wide background version for Windows (works over any window using the **`Ctrl + Alt + S`** hotkey).
* `screen_search.py` — Editor-integrated version designed to run via custom tasks and keybindings in **Zed**.

## Installation & Usage
1. Install the required dependencies:
   ```bash
   pip install pillow easyocr keyboard
   ```
2. Run the background script:
   ```bash
   python global_search.py
   ```
3. Press **`Ctrl + Alt + S`**, drag to select text on your screen, review or edit the recognized query in the popup dialog, and press **OK** to search.
