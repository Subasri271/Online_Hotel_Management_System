import pyodbc

# DB Connection
con = pyodbc.connect("DSN=FoodDB;UID=root;PWD=system")
cursor = con.cursor()


# --- SHOW DATA ---
def show_data():
    print("\n--- AVAILABLE RESTAURANTS ---")
    cursor.execute("SELECT * FROM Restaurant")
    for r in cursor.fetchall():
        print(f"ID: {r[0]}  Name: {r[1]}")

    print("\n--- AVAILABLE FOOD MENU ---")
    cursor.execute("SELECT * FROM Menu")
    for m in cursor.fetchall():
        print(f"Food: {m[2]}  Price: {m[3]}  (Restaurant ID: {m[1]})")


# --- AUTO GENERATE IDs ---
def get_next_order_id():
    cursor.execute("SELECT IFNULL(MAX(oid),0)+1 FROM Orders")
    return cursor.fetchone()[0]

def get_next_customer_id():
    cursor.execute("SELECT IFNULL(MAX(cid),0)+1 FROM Customer")
    return cursor.fetchone()[0]


# --- PLACE ORDER ---
def place_order():
    cname = input("Enter Customer Name: ")
    rid = int(input("Enter Restaurant ID: "))
    food = input("Enter Food Name: ")

    try:
        # Check restaurant exists
        cursor.execute("SELECT * FROM Restaurant WHERE rid=?", (rid,))
        if cursor.fetchone() is None:
            print("Invalid Restaurant ID")
            return

        # Create customer
        cid = get_next_customer_id()
        cursor.execute("INSERT INTO Customer VALUES (?,?)", (cid, cname))

        # Generate order ID
        oid = get_next_order_id()

        cursor.execute(
            "INSERT INTO Orders VALUES (?, ?, ?, ?, ?)",
            (oid, cid, rid, food, 'Placed')
        )

        con.commit()

        print("\nOrder Placed Successfully!")
        print("Customer ID:", cid)
        print("Order ID:", oid)

    except Exception as e:
        print("Error:", e)


# --- VIEW ORDERS ---
def view_orders():
    cursor.execute("SELECT * FROM Orders")
    rows = cursor.fetchall()

    print("\n--- ALL ORDERS ---")
    for r in rows:
        print(r)


# --- UPDATE STATUS ---
def update_status():
    try:
        oid = int(input("Enter Order ID: "))

        print("1. Sent to Restaurant")
        print("2. Preparing")

        ch = int(input("Enter choice: "))

        if ch == 1:
            status = "Sent to Restaurant"
        elif ch == 2:
            status = "Preparing"
        else:
            print("Invalid choice")
            return

        cursor.execute(
            "UPDATE Orders SET status=? WHERE oid=?",
            (status, oid)
        )

        con.commit()
        print("Status Updated!")

    except Exception as e:
        print("Error:", e)


# --- MAIN MENU ---
while True:
    show_data()

    print("\n--- FOOD DELIVERY SYSTEM ---")
    print("1. Place Order (Customer)")
    print("2. View Orders (Admin)")
    print("3. Update Status (Admin/Restaurant)")
    print("4. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            place_order()
        elif choice == 2:
            view_orders()
        elif choice == 3:
            update_status()
        elif choice == 4:
            print("Exiting...")
            break
        else:
            print("Invalid choice")

    except:
        print("Enter valid input!")