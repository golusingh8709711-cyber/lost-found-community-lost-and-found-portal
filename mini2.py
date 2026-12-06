import sqlite3


# ================= DATABASE =================

conn = sqlite3.connect("lost_found.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    report_type TEXT NOT NULL,
    item_name TEXT NOT NULL,
    category TEXT,
    location TEXT,
    date TEXT,
    description TEXT,
    contact TEXT
)
""")

conn.commit()


# ================= DISPLAY =================

def show_title():
    print("\n" + "=" * 60)
    print("        LOST & FOUND COMMUNITY PORTAL")
    print("=" * 60)


# ================= ADD REPORT =================

def add_report():
    print("\n----------- ADD NEW REPORT -----------")

    print("\n1. Lost Item")
    print("2. Found Item")

    choice = input("Enter report type: ").strip()

    if choice == "1":
        report_type = "Lost"
    elif choice == "2":
        report_type = "Found"
    else:
        print("\nInvalid choice!")
        return

    item_name = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()
    location = input("Enter location: ").strip()
    date = input("Enter date: ").strip()
    description = input("Enter description: ").strip()
    contact = input("Enter contact number/email: ").strip()

    if not item_name or not location or not contact:
        print("\nItem name, location and contact are required!")
        return

    cursor.execute("""
        INSERT INTO reports
        (report_type, item_name, category, location, date, description, contact)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        report_type,
        item_name,
        category,
        location,
        date,
        description,
        contact
    ))

    conn.commit()

    print("\n----------------------------------------")
    print("Report added successfully!")
    print("----------------------------------------")


# ================= VIEW REPORTS =================

def view_reports():
    print("\n----------- ALL REPORTS -----------")

    cursor.execute("SELECT * FROM reports ORDER BY id DESC")
    reports = cursor.fetchall()

    if not reports:
        print("\nNo reports found.")
        return

    print("-" * 100)

    for report in reports:
        print(f"ID          : {report[0]}")
        print(f"Type        : {report[1]}")
        print(f"Item        : {report[2]}")
        print(f"Category    : {report[3]}")
        print(f"Location    : {report[4]}")
        print(f"Date        : {report[5]}")
        print(f"Description : {report[6]}")
        print(f"Contact     : {report[7]}")
        print("-" * 100)


# ================= SEARCH =================

def search_report():
    print("\n----------- SEARCH REPORT -----------")

    keyword = input(
        "Enter item name, category, location or type: "
    ).strip()

    cursor.execute("""
        SELECT * FROM reports
        WHERE item_name LIKE ?
           OR category LIKE ?
           OR location LIKE ?
           OR report_type LIKE ?
    """, (
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%"
    ))

    reports = cursor.fetchall()

    if not reports:
        print("\nNo matching reports found.")
        return

    print("\nSearch Results")
    print("-" * 100)

    for report in reports:
        print(f"ID          : {report[0]}")
        print(f"Type        : {report[1]}")
        print(f"Item        : {report[2]}")
        print(f"Category    : {report[3]}")
        print(f"Location    : {report[4]}")
        print(f"Date        : {report[5]}")
        print(f"Description : {report[6]}")
        print(f"Contact     : {report[7]}")
        print("-" * 100)


# ================= DELETE =================

def delete_report():
    print("\n----------- DELETE REPORT -----------")

    try:
        report_id = int(input("Enter Report ID to delete: "))
    except ValueError:
        print("\nPlease enter a valid number.")
        return

    cursor.execute(
        "SELECT * FROM reports WHERE id = ?",
        (report_id,)
    )

    report = cursor.fetchone()

    if report is None:
        print("\nReport not found.")
        return

    print("\nReport found:")
    print(f"Item: {report[2]}")
    print(f"Type: {report[1]}")

    confirm = input(
        "Are you sure you want to delete it? (y/n): "
    ).lower()

    if confirm == "y":
        cursor.execute(
            "DELETE FROM reports WHERE id = ?",
            (report_id,)
        )

        conn.commit()

        print("\nReport deleted successfully!")
    else:
        print("\nDelete cancelled.")


# ================= MAIN MENU =================

def main():
    while True:

        show_title()

        print("\n1. Add Lost/Found Report")
        print("2. View All Reports")
        print("3. Search Report")
        print("4. Delete Report")
        print("5. Exit")

        print("\n" + "-" * 60)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_report()

        elif choice == "2":
            view_reports()

        elif choice == "3":
            search_report()

        elif choice == "4":
            delete_report()

        elif choice == "5":
            print("\nThank you for using Lost & Found Portal!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please try again.")

        input("\nPress Enter to continue...")


# ================= START =================

try:
    main()

finally:
    conn.close()