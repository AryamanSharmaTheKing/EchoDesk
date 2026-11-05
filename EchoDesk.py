import tkinter as tk
import pyttsx3

def on_click():
    engine = pyttsx3.init()
    engine.say(text_entry.get())
    engine.runAndWait()

root = tk.Tk()
root.title("EchoDesk")
root.geometry("420x280")
root.configure(bg="#11111B")

main_container = tk.Frame(root, bg="#11111B")
main_container.pack(fill="both", expand=True, padx=25, pady=20)

header = tk.Label(main_container, text="🔊 EchoDesk", font=("Helvetica", 20, "bold"), fg="#89B4FA", bg="#11111B")
header.pack(anchor="w", pady=(0, 15))

card_frame = tk.Frame(main_container, bg="#1E1E2E", bd=0, relief="flat")
card_frame.pack(fill="x", pady=5)

frame = tk.Frame(card_frame, bg="#1E1E2E")
frame.pack(fill="x", padx=18, pady=18)

text_label = tk.Label(frame, text="TEXT:", font=("Helvetica", 10, "bold"), fg="#CDD6F4", bg="#1E1E2E")
text_label.grid(row=0, column=0, sticky="w", pady=5, padx=(0, 10))

text_entry = tk.Entry(frame, font=("Helvetica", 11), bg="#313244", fg="#FFFFFF", insertbackground="white", relief="flat", highlightbackground="#45475a", highlightcolor="#89B4FA", highlightthickness=1)
text_entry.grid(row=0, column=1, sticky="ew", pady=5, ipady=4)

frame.grid_columnconfigure(1, weight=1)

convert = tk.Button(main_container, text="CONVERT", font=("Helvetica", 11, "bold"), bg="#89B4FA", fg="#11111B", activebackground="#B4BEFE", activeforeground="#11111B", relief="flat", pady=10, cursor="hand2", command=on_click)
convert.pack(fill="x", pady=(15, 5))

convert.bind("<Enter>", lambda e: convert.config(bg="#B4BEFE"))
convert.bind("<Leave>", lambda e: convert.config(bg="#89B4FA"))

root.mainloop()
