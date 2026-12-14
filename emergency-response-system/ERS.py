import tkinter as tk
import os
from tkinter import messagebox, ttk
import mysql.connector
from dotenv import load_dotenv
from datetime import datetime
import geocoder
import webbrowser
from deep_translator import GoogleTranslator 

# Load database settings from the local .env file.
load_dotenv()

# MySQL Connection
def connect_db():
    required = ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            "Missing database settings in .env: " + ", ".join(missing)
        )

    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

#  Get Dashboard Stats
def get_dashboard_stats():
    try:
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT COUNT(*) FROM emergency_reports")
        total = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM emergency_reports WHERE resolved=0")
        active = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM emergency_reports WHERE resolved=1")
        resolved = cursor.fetchone()[0]
        db.close()
        return total, active, resolved
    except:
        return 0, 0, 0

# Submit Emergency Report
def submit_report():
    name = entry_name.get()
    phone = entry_phone.get()
    location = entry_location.get()
    emergency_type = entry_emergency_type.get()
    description = entry_description.get("1.0", tk.END).strip()

    if not all([name, phone, location]) or emergency_type == "Select Emergency Type":
        messagebox.showerror("Missing Fields", "Please fill in all fields.")
        return

    try:
 # Translate all text fields to English
        translator = GoogleTranslator(source='auto', target='en')
        name_en = translator.translate(name)
        location_en = translator.translate(location)
        emergency_type_en = translator.translate(emergency_type)
        description_en = translator.translate(description)

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO emergency_reports 
            (name, phone, location, emergency_type, description, report_time, resolved)
            VALUES (%s, %s, %s, %s, %s, %s, 0)
        """, (name_en, phone, location_en, emergency_type_en, description_en, datetime.now()))
        db.commit()
        db.close()
        messagebox.showinfo("Success", "Emergency report submitted successfully (translated to English).")
        clear_form()
        update_dashboard()
        load_reports()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

# Load Reports
def load_reports():
    for row in report_table.get_children():
        report_table.delete(row)

    try:
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("""
            SELECT id, name, phone, location, emergency_type, 
                   IFNULL(description, 'None'), report_time, resolved 
            FROM emergency_reports ORDER BY report_time DESC
        """)
        reports = cursor.fetchall()
        db.close()

        for report in reports:
            status = "🟢 Resolved" if report[7] else "Not Resolved"
            report_table.insert("", tk.END, values=report[:7] + (status,))
    except Exception as e:
        messagebox.showerror("Error Loading Reports", str(e))

#Mark as Resolved (Popup)
def mark_resolved():
    selected = report_table.focus()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a report first.")
        return

    messagebox.showinfo(
        "Resolve Report",
        "Hello User,\n\n"
        "If you wish to resolve this report, please contact our support team.\n\n"
        "Toll-Free Numbers:\n• 93104XXXXX\n• 88267XXXXX\n\n"
        "You can SMS, WhatsApp, or call to provide proof or details.\n\n"
        "Once verified, our team will mark it as resolved.\n\n"
        "Thank you for helping us maintain safety and accuracy!"
    )

#Clear Form
def clear_form():
    entry_name.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_location.delete(0, tk.END)
    entry_description.delete("1.0", tk.END)
    entry_emergency_type.set("Select Emergency Type")

# GPS Auto-Fill
def autofill_location():
    try:
        g = geocoder.ip('me')
        if g.ok:
            loc_str = f"{g.city}, {g.state}, {g.country} ({g.latlng})"
            entry_location.delete(0, tk.END)
            entry_location.insert(0, loc_str)
            gps_url = f"https://maps.google.com/?q={g.latlng[0]},{g.latlng[1]}"
            lbl_map_link.config(text="View on Google Maps", fg="blue", cursor="hand2")
            lbl_map_link.bind("<Button-1>", lambda e: webbrowser.open(gps_url))
        else:
            messagebox.showwarning("GPS Failed", "Could not get location. Please fill manually.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

#Update Dashboard
def update_dashboard():
    total, active, resolved = get_dashboard_stats()
    lbl_total.set(str(total))
    lbl_active.set(str(active))
    lbl_resolved.set(str(resolved))

# UI Setup
root = tk.Tk()
root.title("Emergency Response System")
root.geometry("1000x600")

notebook = ttk.Notebook(root)
tab_home = tk.Frame(notebook)
tab_form = tk.Frame(notebook)
tab_reports = tk.Frame(notebook)

notebook.add(tab_home, text="Home")
notebook.add(tab_form, text="Report Incident")
notebook.add(tab_reports, text="View Reports")
notebook.pack(expand=True, fill="both")

#Home Tab
tk.Label(tab_home, text="Emergency Response System", font=("Helvetica", 20, "bold"), fg="red").pack(pady=10)
tk.Label(tab_home, text="Rapid Response for Emergency Situations", font=("Arial", 12)).pack()

contact_frame = tk.Frame(tab_home, bg="#ffe6e6", bd=1, relief="solid", padx=10, pady=10)
contact_frame.pack(pady=15)
tk.Label(contact_frame, text="Emergency Contacts India:", font=("Arial", 12, "bold"), bg="#ffe6e6").pack()
tk.Label(contact_frame, text="Police: 100 | Fire: 101 | Ambulance: 102 | Emergency: 112", font=("Arial", 11), bg="#ffe6e6").pack()

dash_frame = tk.Frame(tab_home)
dash_frame.pack(pady=20)

def create_card(parent, text, var):
    card = tk.Frame(parent, bg="#e6f0ff", padx=30, pady=20, bd=1, relief="solid")
    tk.Label(card, textvariable=var, font=("Arial", 20, "bold"), bg="#e6f0ff").pack()
    tk.Label(card, text=text, font=("Arial", 12), bg="#e6f0ff").pack()
    return card

lbl_total = tk.StringVar()
lbl_active = tk.StringVar()
lbl_resolved = tk.StringVar()

create_card(dash_frame, "Total Incidents", lbl_total).grid(row=0, column=0, padx=15)
create_card(dash_frame, "Active Cases", lbl_active).grid(row=0, column=1, padx=15)
create_card(dash_frame, "Resolved", lbl_resolved).grid(row=0, column=2, padx=15)

tk.Button(tab_home, text="Report New Incident", bg="red", fg="white", font=("Arial", 12, "bold"),
          command=lambda: notebook.select(tab_form)).pack(pady=20)

# Form Tab
tk.Label(tab_form, text="Emergency Report Form", font=("Helvetica", 16, "bold")).pack(pady=10)
form_frame = tk.Frame(tab_form)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
tk.Label(form_frame, text="Phone Number:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
tk.Label(form_frame, text="Location:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
tk.Label(form_frame, text="Emergency Type:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
tk.Label(form_frame, text="Description:").grid(row=4, column=0, sticky="ne", padx=5, pady=5)

entry_name = tk.Entry(form_frame, width=40)
entry_phone = tk.Entry(form_frame, width=40)
entry_location = tk.Entry(form_frame, width=40)

emergency_types = [
    "Fire Emergency",
    "Medical Emergency",
    "Police / Crime Case",
    "Road Accident",
    "Electrical Hazard",
    "Natural Disaster",
    "Animal Rescue",
    "Chemical Spill",
    "Water Leakage / Flooding",
    "Other"
]
entry_emergency_type = ttk.Combobox(form_frame, values=emergency_types, width=38, state="readonly")
entry_emergency_type.set("Select Emergency Type")

entry_description = tk.Text(form_frame, width=30, height=5)

entry_name.grid(row=0, column=1)
entry_phone.grid(row=1, column=1)
entry_location.grid(row=2, column=1)
entry_emergency_type.grid(row=3, column=1, pady=5)
entry_description.grid(row=4, column=1, pady=5)

tk.Button(tab_form, text="📍 Use My Location", bg="#0077b6", fg="white", command=autofill_location).pack(pady=5)
lbl_map_link = tk.Label(tab_form, text="", font=("Arial", 10, "underline"))
lbl_map_link.pack()

tk.Button(tab_form, text="Submit Emergency Report", bg="#e63946", fg="white", font=("Arial", 12, "bold"),
          command=submit_report).pack(pady=15)

# Reports Tab
tk.Label(tab_reports, text="Recent Emergency Reports", font=("Helvetica", 14, "bold")).pack(pady=10)

report_frame = tk.Frame(tab_reports)
report_frame.pack(fill='both', expand=True, padx=10, pady=10)

columns = ("id", "name", "phone", "location", "type", "description", "time", "status")
report_table = ttk.Treeview(report_frame, columns=columns, show="headings", height=18)
scrollbar = ttk.Scrollbar(report_frame, orient="vertical", command=report_table.yview)
report_table.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")

headings = ["ID", "Name", "Phone", "Location", "Type", "Description", "Time", "Status"]
for col, heading in zip(columns, headings):
    report_table.heading(col, text=heading)
    report_table.column(col, anchor="center", width=120)

report_table.pack(fill="both", expand=True)

tk.Button(tab_reports, text="Resolve Report", command=mark_resolved, bg="green", fg="white").pack(pady=10)

# Final Setup
update_dashboard()
load_reports()
root.mainloop()
