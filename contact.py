import pyodbc

from comma import execute

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=userdb;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
cursor = conn.cursor()

contacts = {}

# add contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    try:
        cursor.execute("insert into contacts (name, phone, email) values (?, ?, ?)", (name, phone, email))
        conn.commit()
        print("✅ Contact added successfully!")
    except pyodbc.IntegrityError:
        print("❌ Contact with this name already exists.")

# view contact
def view_contacts():
    cursor.execute("select name, phone, email from contacts")
    rows = cursor.fetchall()
    if not rows:
        print("📭 No contacts found.")
    else:
        for row in rows:
            print(f"Name : {row.name}, Phone : {row.phone}, Email : {row.email}")

# search contact
def search_contacts():
    name = input("Enter name to search: ")
    cursor.execute("select phone, email from contacts where name = ?", name)
    row = cursor.fetchone()
    if row:
        print(f"📞 Phone: {row.phone}, 📧 Email: {row.email}")
    else:
        print("❌ Contact not found.")

# update contact
def update_contact():
    name = input("Enter name to update: ")
    cursor.execute("select * from contacts where name = ?", (name,))
    if cursor.fetchone():
        phone = input("Enter new phone number to update: ")
        email = input("Enter new email: ")
        cursor.execute("update contacts set phone = ?, email = ? where name = ?", (phone, email, name))
        conn.commit()
        print("🔄 Contact updated successfully!")
    else:
        print("❌ Contact name not found.")

# delete contact
def delete_contact():
    name = input("Enter name to delete: ")
    cursor.execute("select * from contacts where name = ?", (name,))
    if name in contacts:
        cursor.execute("delete from contacts where name = ?", (name,))
        conn.commit()
        print("🗑️ Contact deleted successfully!")
    else:
        print("❌ Contact not found.")

while True:
    print("Contact List Menu")
    print("1. Add contact")
    print("2. view contacts")
    print("3. search contact")
    print("4. update contact")
    print("5. delete contact")
    print("6. Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_contact()
    elif choice == 2:
        view_contacts()
    elif choice == 3:
        search_contacts()
    elif choice == 4:
        update_contact()
    elif choice == 5:
        delete_contact()
    elif choice == 6:
        print("👋 Exiting Contact List System")
        break
    else:
        print("❌ Invalid choice")



