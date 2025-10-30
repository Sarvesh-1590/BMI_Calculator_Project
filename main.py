import tkinter as tk
import mysql.connector

# --------- MySQL Connection (edit credentials) ----------
conn = mysql.connector.connect(
    host="localhost",
    user="root",           # your MySQL username
    password="kira",  # your MySQL password
    database="bmi_db"
)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS bmi_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    weight FLOAT,
    height FLOAT,
    bmi FLOAT,
    category VARCHAR(50)
)
""")
conn.commit()

# --------- Function to Calculate BMI ----------
def calc():
    try:
        w = float(wt.get())
        h = float(ht.get()) / 100  # convert cm to m
        bmi = w / (h * h)
        res.set(f"BMI: {bmi:.2f}")

        if bmi < 18.5:
            c = "Underweight"
        elif bmi < 25:
            c = "Normal weight"
        elif bmi < 30:
            c = "Overweight"
        else:
            c = "Obese"

        cat.set(c)

        # insert record into MySQL
        cur.execute(
            "INSERT INTO bmi_records (weight, height, bmi, category) VALUES (%s,%s,%s,%s)",
            (w, h * 100, bmi, c)
        )
        conn.commit()

    except ValueError:
        res.set("Invalid input")
        cat.set("")

# --------- Function to View All Stored Records ----------
def view_records():
    win = tk.Toplevel(root)
    win.title("BMI Records")
    tk.Label(win, text="Weight(kg) | Height(cm) | BMI | Category", font=("Arial", 10, "bold")).pack()
    cur.execute("SELECT weight, height, bmi, category FROM bmi_records")
    for w, h, b, c in cur.fetchall():
        tk.Label(win, text=f"{w:.1f} | {h:.1f} | {b:.2f} | {c}").pack()

# --------- Tkinter UI ----------
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("280x220")

tk.Label(root, text="Weight (kg):").grid(row=0, column=0, padx=5, pady=5)
tk.Label(root, text="Height (cm):").grid(row=1, column=0, padx=5, pady=5)

wt, ht, res, cat = tk.StringVar(), tk.StringVar(), tk.StringVar(), tk.StringVar()
tk.Entry(root, textvariable=wt).grid(row=0, column=1)
tk.Entry(root, textvariable=ht).grid(row=1, column=1)

tk.Button(root, text="Calculate", command=calc, bg="#ADD8E6").grid(row=2, columnspan=2, pady=5)
tk.Button(root, text="View Records", command=view_records, bg="#90EE90").grid(row=3, columnspan=2, pady=5)
tk.Label(root, textvariable=res, font=("Arial", 12, "bold")).grid(row=4, columnspan=2)
tk.Label(root, textvariable=cat, font=("Arial", 12)).grid(row=5, columnspan=2)

root.mainloop()
conn.close()
