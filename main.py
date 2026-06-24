import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Function to generate wave
def generate_wave():
    wave_type = wave_var.get()
    frequency = float(freq_entry.get())
    amplitude = float(amp_entry.get())

    t = np.linspace(0, 1, 1000)

    if wave_type == "Sine":
        y = amplitude * np.sin(2 * np.pi * frequency * t)

    elif wave_type == "Square":
        y = amplitude * signal.square(2 * np.pi * frequency * t)

    elif wave_type == "Triangle":
        y = amplitude * signal.sawtooth(2 * np.pi * frequency * t, width=0.5)

    plt.figure(figsize=(8,4))
    plt.plot(t, y)
    plt.title(f"{wave_type} Wave")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid()
    plt.show()


# GUI
root = tk.Tk()
root.title("Virtual Oscilloscope")
root.geometry("500x300")

title = tk.Label(root, text="Virtual Oscilloscope", font=("Arial",18))
title.pack(pady=10)

tk.Label(root, text="Wave Type").pack()
wave_var = ttk.Combobox(root, values=["Sine", "Square", "Triangle"])
wave_var.current(0)
wave_var.pack()

tk.Label(root, text="Frequency (Hz)").pack()
freq_entry = tk.Entry(root)
freq_entry.insert(0, "5")
freq_entry.pack()

tk.Label(root, text="Amplitude").pack()
amp_entry = tk.Entry(root)
amp_entry.insert(0, "1")
amp_entry.pack()

generate_btn = tk.Button(root, text="Generate Wave", command=generate_wave)
generate_btn.pack(pady=15)

developer_label = tk.Label(root, text="Developed by: Rajesh G R", font=("Arial", 10))
developer_label.pack(pady=10)

root.mainloop()