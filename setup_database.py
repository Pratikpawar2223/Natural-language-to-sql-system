import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("clinic.db")
cursor = conn.cursor()

cursor.executescript("""
DROP TABLE IF EXISTS patients;
DROP TABLE IF EXISTS doctors;
DROP TABLE IF EXISTS appointments;
DROP TABLE IF EXISTS invoices;

CREATE TABLE patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    city TEXT,
    gender TEXT,
    registered_date DATE
);

CREATE TABLE doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    specialization TEXT,
    department TEXT
);

CREATE TABLE appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date DATETIME,
    status TEXT
);

CREATE TABLE invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    invoice_date DATE,
    total_amount REAL,
    status TEXT
);
""")

# Dummy data
for i in range(200):
    cursor.execute("INSERT INTO patients (first_name,last_name,city,gender,registered_date) VALUES (?,?,?,?,?)",
                   ("Name"+str(i), "Surname", "Pune", "Male", datetime.now()))

for i in range(15):
    cursor.execute("INSERT INTO doctors (name,specialization,department) VALUES (?,?,?)",
                   ("Dr."+str(i), "General", "OPD"))

for i in range(500):
    cursor.execute("INSERT INTO appointments (patient_id,doctor_id,appointment_date,status) VALUES (?,?,?,?)",
                   (random.randint(1,200), random.randint(1,15), datetime.now(), "Completed"))

for i in range(300):
    cursor.execute("INSERT INTO invoices (patient_id,invoice_date,total_amount,status) VALUES (?,?,?,?)",
                   (random.randint(1,200), datetime.now(), random.randint(100,5000), "Paid"))

conn.commit()
conn.close()

print("Database created successfully")