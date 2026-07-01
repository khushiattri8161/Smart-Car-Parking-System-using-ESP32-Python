import tkinter as tk
import parking_reader

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Smart Parking System")
root.geometry("350x380")
root.config(bg="#0f172a")

# ---------------- VARIABLES ----------------
car_count = 0
previous_state = "0"

# ---------------- TITLE ----------------
title = tk.Label(
    root,
    text="🚗 SMART PARKING SYSTEM",
    font=("Arial", 16, "bold"),
    bg="#0f172a",
    fg="white"
)
title.pack(pady=10)

# ---------------- STATUS CARD ----------------
card = tk.Frame(root, bg="#1e293b")
card.pack(pady=10, ipadx=20, ipady=20)

status_label = tk.Label(
    card,
    text="LOADING...",
    font=("Arial", 22, "bold"),
    bg="#1e293b",
    fg="white",
    width=12,
    height=2
)
status_label.pack(pady=10)

sub_label = tk.Label(
    card,
    text="Waiting for data",
    font=("Arial", 10),
    bg="#1e293b",
    fg="#94a3b8"
)
sub_label.pack()

# ---------------- COUNTER BOX ----------------
counter_label = tk.Label(
    root,
    text="Cars Entered: 0",
    font=("Arial", 14, "bold"),
    bg="#0f172a",
    fg="#fbbf24"
)
counter_label.pack(pady=15)

# ---------------- UPDATE FUNCTION ----------------
def update():
    global car_count, previous_state

    data = parking_reader.get_status()

    if data:
        # CAR ENTER LOGIC (0 → 1 transition)
        if previous_state == "0" and data == "1":
            car_count += 1

        previous_state = data

        # STATUS DISPLAY
        if data == "1":
            status_label.config(text="FULL 🔴", bg="#ef4444")
            sub_label.config(text="Parking Occupied")
        elif data == "0":
            status_label.config(text="EMPTY 🟢", bg="#22c55e")
            sub_label.config(text="Slot Available")

        # COUNTER UPDATE
        counter_label.config(text=f"Cars Entered: {car_count}")

    root.after(500, update)

update()
root.mainloop()