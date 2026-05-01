import pyodbc
import tkinter as tk
from tkinter import messagebox

# DB Connection
con = pyodbc.connect("DSN=FoodDB;UID=root;PWD=system")
cursor = con.cursor()

# --- FETCH DATA ---
def get_restaurants():
    cursor.execute("SELECT name FROM Restaurant")
    return [row[0] for row in cursor.fetchall()]

def get_food_items():
    cursor.execute("SELECT food_name FROM Menu")
    return [row[0] for row in cursor.fetchall()]

# --- AUTO GENERATE IDs ---
def get_next_order_id():
    cursor.execute("SELECT IFNULL(MAX(oid),0)+1 FROM Orders")
    return cursor.fetchone()[0]

def get_next_customer_id():
    cursor.execute("SELECT IFNULL(MAX(cid),0)+1 FROM Customer")
    return cursor.fetchone()[0]

# --- FUNCTIONS ---
def place_order():
    cname = e_name.get()
    restaurant = restaurant_var.get()
    food = food_var.get()

    try:
        # Create customer automatically
        cid = get_next_customer_id()
        cursor.execute("INSERT INTO Customer VALUES (?,?)", (cid, cname))

        # Get restaurant ID
        cursor.execute("SELECT rid FROM Restaurant WHERE name=?", (restaurant,))
        rid = cursor.fetchone()[0]

        # Generate order ID
        oid = get_next_order_id()

        cursor.execute(
            "INSERT INTO Orders VALUES (?, ?, ?, ?, ?)",
            (oid, cid, rid, food, 'Placed')
        )

        con.commit()

        messagebox.showinfo("Success", f"Order Placed!\nOrder ID: {oid}")

        e_name.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Error", str(e))

def view_orders():
    cursor.execute("SELECT * FROM Orders")
    rows = cursor.fetchall()

    output.delete(1.0, tk.END)
    for r in rows:
        output.insert(tk.END, str(r) + "\n")

def update_status():
    oid = e_update.get()
    status = status_var.get()

    try:
        cursor.execute(
            "UPDATE Orders SET status=? WHERE oid=?",
            (status, oid)
        )
        con.commit()
        messagebox.showinfo("Success", "Status Updated!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# --- GUI ---
root = tk.Tk()
root.title("Food Delivery System")
root.geometry("500x450")
root.configure(bg="#2c3e50")

tk.Label(root, text="Food Delivery System",
         font=("Arial", 18, "bold"),
         bg="#2c3e50", fg="white").pack(pady=10)

frame = tk.Frame(root, bg="#34495e", padx=10, pady=10)
frame.pack(pady=10)

# Inputs
tk.Label(frame, text="Customer Name", bg="#34495e", fg="white").grid(row=0, column=0)
tk.Label(frame, text="Restaurant", bg="#34495e", fg="white").grid(row=1, column=0)
tk.Label(frame, text="Food Item", bg="#34495e", fg="white").grid(row=2, column=0)

e_name = tk.Entry(frame)
e_name.grid(row=0, column=1)

# Dropdowns
restaurant_var = tk.StringVar(root)
restaurant_var.set("Select Restaurant")
tk.OptionMenu(frame, restaurant_var, *get_restaurants()).grid(row=1, column=1)

food_var = tk.StringVar(root)
food_var.set("Select Food")
tk.OptionMenu(frame, food_var, *get_food_items()).grid(row=2, column=1)

# Buttons
tk.Button(root, text="Place Order", bg="#27ae60", fg="white",
          command=place_order, width=20).pack(pady=5)

tk.Button(root, text="View Orders", bg="#2980b9", fg="white",
          command=view_orders, width=20).pack(pady=5)

# Update section
update_frame = tk.Frame(root, bg="#34495e", padx=10, pady=10)
update_frame.pack(pady=10)

tk.Label(update_frame, text="Order ID", bg="#34495e", fg="white").grid(row=0, column=0)

e_update = tk.Entry(update_frame)
e_update.grid(row=0, column=1)

status_var = tk.StringVar(root)
status_var.set("Status")

tk.OptionMenu(update_frame, status_var, "Sent to Restaurant", "Preparing").grid(row=1, column=0)

tk.Button(update_frame, text="Update Status", bg="#e67e22", fg="white",
          command=update_status).grid(row=1, column=1)

# Output
output = tk.Text(root, height=10, width=55, bg="#ecf0f1")
output.pack(pady=10)

root.mainloop()