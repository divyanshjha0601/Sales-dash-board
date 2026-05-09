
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

# ----------------------------------------------------------------
# Data Fetch Functions
# ----------------------------------------------------------------
def fetch_monthly_sales():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT 
            MONTHNAME(sale_date) AS month_name,
            SUM(sale_amount) AS total_sales
        FROM sales
        WHERE YEAR(sale_date) = 2024
        GROUP BY MONTH(sale_date), MONTHNAME(sale_date)
        ORDER BY MONTH(sale_date)
    """)
    data = cursor.fetchall()
    conn.close()
    return data

def fetch_region_sales():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT region_name, total_sales FROM region_sales')
    data = cursor.fetchall()
    conn.close()
    return data

def fetch_profit_analysis():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT product_name, gross_profit FROM profit_analysis LIMIT 10')
    data = cursor.fetchall()
    conn.close()
    return data

def fetch_category_performance():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT category_name, total_revenue FROM category_performance')
    data = cursor.fetchall()
    conn.close()
    return data

def fetch_kpis():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT
            SUM(sale_amount) AS total_revenue,
            COUNT(sale_id) AS total_orders,
            AVG(sale_amount) AS avg_order_value,
            COUNT(DISTINCT customer_id) AS unique_customers
        FROM sales
        WHERE YEAR(sale_date) = 2024
    ''')
    result = cursor.fetchone()
    conn.close()
    return result

# ----------------------------------------------------------------
# Chart 1: Monthly Sales Chart
# ----------------------------------------------------------------
def plot_monthly_sales(frame):
    data = fetch_monthly_sales()
    months = [d['month_name'][:3] for d in data]
    sales = [float(d['total_sales']) for d in data]

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(months, sales, color='#2196F3', edgecolor='white', linewidth=0.5)
    ax.set_title('Monthly Sales - 2024', fontsize=14, fontweight='bold')
    ax.set_xlabel('Month')
    ax.set_ylabel('Sales (INR)')
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x/1000:.0f}K'))
    plt.xticks(rotation=45)
    plt.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)