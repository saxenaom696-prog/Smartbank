import tkinter as tk
from tkinter import messagebox
# Function to start the process
def start_process():
    label_status.config(text="Process Started 􈆆􎀱", fg="green")
# Function to stop the process
def stop_process():
    label_status.config(text="Process Stopped 􎈐", fg="red")
# Create the main window
root = tk.Tk()
root.title("Process Control Window")
root.geometry("350x200")
root.config(bg="#f0f0f0")
# Heading label
label_title = tk.Label(root, text="Process Control Panel", font=("Arial", 14, "bold"),
bg="#f0f0f0")
label_title.pack(pady=10)
# Status label
label_status = tk.Label(root, text="No Process Running", font=("Arial", 12), fg="gray",
bg="#f0f0f0")
label_status.pack(pady=10)
# Buttons for process control
btn_start = tk.Button(root, text="Start Process", width=15, bg="lightgreen",
command=start_process)
btn_start.pack(pady=5)
btn_stop = tk.Button(root, text="Stop Process", width=15, bg="tomato",
command=stop_process)
btn_stop.pack(pady=5)
# Run the main loop
root.mainloop()