import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def calculate_and_plot():
    try:
        V = float(entry_v.get())
        D = float(entry_d.get())
        n = float(entry_n.get())

        if n > 0 and D > 0:
            J = V / (n * D)
            result_label.config(text=f"Advance Ratio (J) = {J:.4f}")
            
            ax.clear()
            # رسم 4 ريش منفصلة
            n_blades = 4
            for i in range(n_blades):
                theta_start = (2 * np.pi / n_blades) * i
                theta_end = theta_start + (np.pi / 3) 
                
                theta = np.linspace(theta_start, theta_end, 30)
                r = np.linspace(0.2 * D/2, D/2, 30) 
                T, R = np.meshgrid(theta, r)
                
                # معادلة الميل Pitch
                Z = R * np.sin(T) * 0.5 
                X = R * np.cos(T)
                Y = R * np.sin(T)
                
                ax.plot_surface(X, Y, Z, cmap='winter', antialiased=True)

            ax.set_title("3D Propeller Blades")
            limit = D/2
            ax.set_xlim(-limit, limit)
            ax.set_ylim(-limit, limit)
            ax.set_zlim(-limit, limit)
            canvas.draw()
        else:
            messagebox.showerror("Error", "القيم يجب أن تكون أكبر من الصفر")
    except ValueError:
        messagebox.showerror("Error", "برجاء إدخال أرقام صحيحة")

root = tk.Tk()
root.title("Marine Propeller 3D")
root.geometry("900x600")

input_frame = tk.Frame(root, padx=20, pady=20)
input_frame.pack(side=tk.LEFT, fill=tk.Y)

tk.Label(input_frame, text="Ship Speed (V):").pack()
entry_v = tk.Entry(input_frame)
entry_v.pack()

tk.Label(input_frame, text="Propeller Diameter (D):").pack()
entry_d = tk.Entry(input_frame)
entry_d.pack()

tk.Label(input_frame, text="Rotational Speed (n):").pack()
entry_n = tk.Entry(input_frame)
entry_n.pack()

calc_btn = tk.Button(input_frame, text="Calculate & Show 3D", command=calculate_and_plot, bg="blue", fg="white")
calc_btn.pack(pady=20)

result_label = tk.Label(input_frame, text="النتيجة ستظهر هنا")
result_label.pack()

fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111, projection='3d')
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

root.mainloop()