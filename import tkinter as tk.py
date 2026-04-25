import tkinter as tk
from tkinter import messagebox

# Save Crush Data
def save_crush():
    name = entry_name.get().strip()
    hobby = entry_hobby.get().strip()
    color = entry_color.get().strip()

    if not name or not hobby or not color:
        messagebox.showwarning("miss uuuuuu", "iloveyouu cathyyy")
        return

    data = f"Name: {name}\nHobby: {hobby}\nFavorite Color: {color}\n{'-'*30}\n"

    with open("cathcath", "u") as file:
        file.write(data)

    messagebox.showinfo("Saved", "Crush information saved ❤️")
    clear_fields()

# Load Saved Data
def load_data():
    try:
        with open("Cath Cath.txt", "r") as file:
            content = file.read()
            text_area.delete(1.0, tk.END)
            text_area.insert(tk.END, content)
    except FileNotFoundError:
        messagebox.showinfo("No Data", "No saved data yet!")

# Clear fields after saving
def clear_fields():
    entry_name.delete(0, tk.END)
    entry_hobby.delete(0, tk.END)
    entry_color.delete(0, tk.END)

# Sweet Message
def sweet_message():
    messagebox.showinfo(
        "Message for u po cathyyy 💌",
        "Hi Cathyyyy im jade read this, Hey I just wanted to remind you how amazing you are. Even on days when things feel heavy or confusing, you still manage to keep going and that’s something I truly admire about you. You inspire me more than you probably realize, not just by what you do, but by who you are.I hope you never doubt your worth, because you bring light into places you dont even notice. Keep chasing your dreams, even the quiet ones, and don’t be afraid to take your time. I’ll be here, cheering for you in my own little way.Take care of yourself always, okay, iloveyouuu cath cathhh, miss uuu palagi, dont forget na willing ako mag hulat in a rigth time okayyy, mwah mwah ka sakin" 
)

# Main Window
root = tk.Tk()
root.title("My Crushyyyy 💖")
root.geometry("600x400")
root.config(bg="#ffe6f0")

# Header
header = tk.Label(root, text="💖 Nahhh Crushyyy 💖",
                  font=("Arial", 16, "bold"), bg="#f5b2bc")
header.pack(fill="x", pady=5)

# Main Frame
main_frame = tk.Frame(root, bg="#6fdbee")
main_frame.pack(fill="both", expand=True, padx=10, pady=10)

# LEFT PANEL (Form)
left_frame = tk.Frame(main_frame, bg="#5fb9ec", bd=2, relief="ridge")
left_frame.pack(side="left", fill="both", expand=True, padx=5)

tk.Label(left_frame, text="Click moit na doss bii!! 💕", bg="#fff0f5",
         font=("Arial", 12, "bold")).pack(pady=10)

tk.Label(left_frame, text="Name:", bg="#fff0f5").pack()
entry_name = tk.Entry(left_frame, width=25)
entry_name.pack(pady=5)

tk.Label(left_frame, text="Hobby:", bg="#fff0f5").pack()
entry_hobby = tk.Entry(left_frame, width=25)
entry_hobby.pack(pady=5)

tk.Label(left_frame, text="Favorite Color:", bg="#fff0f5").pack()
entry_color = tk.Entry(left_frame, width=25)
entry_color.pack(pady=5)

tk.Button(left_frame, text="Remind!!💾", command=save_crush, bg="#ff69b4", fg="white").pack(pady=10)
tk.Button(left_frame, text="Advice ko sayuuu bii 💌", command=sweet_message, bg="#ff85a2").pack(pady=5)

# RIGHT PANEL (Dashboard View)
right_frame = tk.Frame(main_frame, bg="#fff0f5", bd=2, relief="ridge")
right_frame.pack(side="right", fill="both", expand=True, padx=5)

tk.Label(right_frame, text="Saved Data 📂", bg="#fff0f5",
         font=("Arial", 12, "bold")).pack(pady=10)

text_area = tk.Text(right_frame, height=15, width=30)
text_area.pack(padx=10, pady=5)

tk.Button(right_frame, text="Load Data 🔄", command=load_data, bg="#ff69b4", fg="white").pack(pady=10)

root.mainloop()