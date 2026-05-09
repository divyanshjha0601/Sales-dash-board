
# ================================================================
# Sales Analysis Dashboard - Python + MySQL
# Author: Divyansh | Tools: Python, MySQL, Matplotlib, Tkinter
# ================================================================

import mysql.connector # type: ignore
import matplotlib.pyplot as plt # type: ignore
import matplotlib.patches as mpatches# type: ignore
import numpy as np# type: ignore
import tkinter as tk# type: ignore
from tkinter import ttk, messagebox# type: ignore
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg# type: ignore
import pandas as pd# type: ignore
from datetime import datetime# type: ignore

# ----------------------------------------------------------------
# Database Connection
# ----------------------------------------------------------------
def get_connection():
    return mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='password',
        database='sales_dashboard'
    )

def fetch_category_performance():
    conn = get_connection()
    if not conn: return []
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT category_name, total_revenue FROM category_performance')
    data = cursor.fetchall()
    conn.close()
    return data
# ----------------------------------------------------------------
# Data Fetch Functions
# ----------------------------------------------------------------
def plot_category_performance(frame):
    data = fetch_category_performance()
    if not data: return
    categories = [d['category_name'] for d in data]
    revenues = [float(d['total_revenue']) for d in data]

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(categories, revenues, color='#9b59b6')
    ax.set_title('Category Revenue', fontsize=12, fontweight='bold')
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x/100000:.1f}L'))

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    # ----------------------------------------------------------------
# Main Dashboard Window
# ----------------------------------------------------------------
root = tk.Tk()
root.title("Sales Analysis Dashboard")
root.geometry("1000x700")

frame1 = tk.Frame(root)
frame1.pack(fill=tk.BOTH, expand=True)



plot_category_performance(frame1)

root.mainloop()