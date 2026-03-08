import tkinter as tk

running = False
time = 0

def update_time():
    global time
    if running:
        time += 10   # update every 10 milliseconds
        minutes = time // 60000
        seconds = (time // 1000) % 60
        milliseconds = (time % 1000) // 10

        time_label.config(text=f"{minutes:02}:{seconds:02}:{milliseconds:02}")
        root.after(10, update_time)

def start():
    global running
    if not running:
        running = True
        update_time()

def pause():
    global running
    running = False

def reset():
    global running, time
    running = False
    time = 0
    time_label.config(text="00:00:00")

# Create window
root = tk.Tk()
root.title("Stopwatch")
root.geometry("300x200")

# Time display
time_label = tk.Label(root, text="00:00:00", font=("Arial", 30))
time_label.pack(pady=20)

# Buttons
start_btn = tk.Button(root, text="Start", width=10, command=start)
start_btn.pack(pady=5)

pause_btn = tk.Button(root, text="Pause", width=10, command=pause)
pause_btn.pack(pady=5)

reset_btn = tk.Button(root, text="Reset", width=10, command=reset)
reset_btn.pack(pady=5)

root.mainloop()
