import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect("contact.db")
cursor = conn.cursor()

new_password = generate_password_hash("Nikesh@123+")

cursor.execute("UPDATE admin SET password=? WHERE username=?", (new_password, "admin"))

conn.commit()
conn.close()

print("Password updated successfully")
