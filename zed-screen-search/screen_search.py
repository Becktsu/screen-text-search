import tkinter as tk
from tkinter import simpledialog
from PIL import ImageGrab
import easyocr
import urllib.parse
import webbrowser

# 1. Запускаем распознавание текста
reader = easyocr.Reader(['ru', 'en'])

# 2. Создаём затемнённое окно для выделения области
root = tk.Tk()
root.attributes("-fullscreen", True)
root.attributes("-alpha", 0.3)
root.configure(bg="black")

canvas = tk.Canvas(root, cursor="cross", bg="black")
canvas.pack(fill="both", expand=True)

start_x = 0
start_y = 0
rect = None

def on_press(event):
    global start_x, start_y, rect
    start_x, start_y = event.x, event.y
    rect = canvas.create_rectangle(start_x, start_y, start_x, start_y, outline="red", width=2)

def on_move(event):
    canvas.coords(rect, start_x, start_y, event.x, event.y)

def on_release(event):
    root.withdraw()
    x1 = min(start_x, event.x)
    y1 = min(start_y, event.y)
    x2 = max(start_x, event.x)
    y2 = max(start_y, event.y)

    if x2 - x1 > 5 and y2 - y1 > 5:
        # 3. Фотографируем область и читаем текст
        img = ImageGrab.grab(bbox=(x1, y1, x2, y2))
        img.save("crop.png")
        result = reader.readtext("crop.png", detail=0)
        recognized = " ".join(result)

        # 4. Показываем окно с текстом и ищем в Google
        query = simpledialog.askstring(
            "Поиск по скриншоту",
            "Распознанный текст:",
            initialvalue=recognized
        )

        if query:
            safe_query = urllib.parse.quote(query)
            url = "https://google.com/search?q=" + safe_query
            webbrowser.open(url)

    root.destroy()

canvas.bind("<ButtonPress-1>", on_press)
canvas.bind("<B1-Motion>", on_move)
canvas.bind("<ButtonRelease-1>", on_release)

root.mainloop()
