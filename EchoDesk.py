import tkinter as tk
import pyttsx3
engine = pyttsx3.init()
def on_click():
    engine.say(text_entry.get())
    engine.runAndWait()

root = tk.Tk()
frame = tk.Frame(root)
frame.pack()
text_label = tk.Label(frame, text="TEXT:")
text_label.grid(row=1,column=0,padx=5,pady=5)

text_entry = tk.Entry(frame)
text_entry.grid(row=1,column=1,padx=5,pady=5)

convert = tk.Button(text="CONVERT" ,command=on_click).pack()

root.mainloop()