from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import check_password_hash, generate_password_hash
import sqlite3
from functools import wraps
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)
app.secret_key = "supersecretkey"


# ================= EMAIL CONFIGURATION =================
EMAIL_ADDRESS = "nikeshojha71@gmail.com"
EMAIL_PASSWORD = "muxa cdhg qbgh vvzm"  # Use app password for Gmail
ADMIN_EMAIL = "nikeshojha71@gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


# ================= SEND EMAIL =================
def send_email_notification(name, email, message):
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = ADMIN_EMAIL
        msg['Subject'] = "New Contact Form Message"

        body = f"New message received:\n\nName: {name}\nEmail: {email}\nMessage: {message}"
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Email sent successfully")
    except Exception as e:
        print("Failed to send email:", e)


# ================= DATABASE =================
def init_db():
    conn = sqlite3.connect("contact.db")
    cursor = conn.cursor()

    # CONTACT TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_read INTEGER DEFAULT 0
        )
    """)

    # ADMIN TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    # CREATE DEFAULT ADMIN (only first time)
    cursor.execute("SELECT * FROM admin WHERE username=?", ("admin",))
    if not cursor.fetchone():
        hashed = generate_password_hash("Nikesh@123+")
        cursor.execute("INSERT INTO admin (username,password) VALUES (?,?)",
                       ("admin", hashed))
        print("Default admin created → username: admin password: Nikesh@123+")

    conn.commit()
    conn.close()

init_db()


# ================= LOGIN REQUIRED =================
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated_function


# ================= ADMIN LOGIN =================
@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = sqlite3.connect("contact.db")
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM admin WHERE username=?", (username,))
        row = cursor.fetchone()
        conn.close()

        if row and check_password_hash(row[0], password):
            session["admin"] = True
            return redirect(url_for("admin"))

        return render_template("admin_login.html", error="Invalid username or password")

    return render_template("admin_login.html")


# ================= ADMIN DASHBOARD =================
@app.route("/admin")
@admin_required
def admin():
    conn = sqlite3.connect("contact.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    messages = cursor.execute("SELECT * FROM contacts ORDER BY id DESC").fetchall()
    total_messages = cursor.execute("SELECT COUNT(*) FROM contacts").fetchone()[0]
    unread_messages = cursor.execute("SELECT COUNT(*) FROM contacts WHERE is_read=0").fetchone()[0]

    conn.close()
    return render_template("admin.html",
                           messages=messages,
                           total_messages=total_messages,
                           unread_messages=unread_messages)


# ================= MARK READ =================
@app.route("/mark_read/<int:id>")
@admin_required
def mark_read(id):
    conn = sqlite3.connect("contact.db")
    cursor = conn.cursor()
    cursor.execute("SELECT is_read FROM contacts WHERE id=?", (id,))
    row = cursor.fetchone()
    if row:
        new_status = 0 if row[0] == 1 else 1
        cursor.execute("UPDATE contacts SET is_read=? WHERE id=?", (new_status, id))
        conn.commit()
    conn.close()
    return redirect(url_for("admin"))


# ================= DELETE MESSAGE =================
@app.route("/delete/<int:id>")
@admin_required
def delete_message(id):
    conn = sqlite3.connect("contact.db")
    conn.execute("DELETE FROM contacts WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("admin"))


# ================= LOGOUT =================
@app.route("/logout")
@admin_required
def logout():
    session.pop("admin", None)
    return redirect(url_for("admin_login"))


# ================= FRONTEND ROUTES =================
qualifications = [
    {"title": "MS in Software Engineering", "institution": "University of Wisconsin, USA", "year": "2024 - Current", "side": "left"},
    {"title": "BSC Hons Computer System Engineering", "institution": "University of Sunderland, UK", "year": "2019 - 2023", "side": "right"},
    {"title": "+2 Management", "institution": "Trinity International College, Nepal", "year": "2017 - 2019", "side": "left"},
    {"title": "Secondary Education Examination", "institution": "Brighter Academy, Nepal", "year": "2016 - 2017", "side": "right"}
]

work_experience = [
    {"title": "Software Developer", "company": "Ziva Medico Pvt Ltd.", "year": "Summer 2023 - Present", "description": "Developed web applications using Flask and React.", "side": "right"},
    {"title": "Junior Developer", "company": "Web Innovators", "year": "2022 - 2023", "description": "Assisted in building e-commerce platforms and maintaining codebases.", "side": "left"}
]

skills = [
    {"name": "Python", "color": "#306998"},
    {"name": "Java", "color": "#b07219"},
    {"name": "React", "color": "#61dafb"},
    {"name": "Flask", "color": "#000000"},
    {"name": "SQL", "color": "#f29111"},
    {"name": "Git", "color": "#f05032"}
]

projects = [
    {"title": "Blog Website", "description": "Build a fully functional, production-style blogging system using modern Django best practices.", "link": "https://github.com/nikesh1-asus/Django-Blog.git"},
    {"title": "Travel App", "description": "Plan and track trips efficiently.", "link": "https://github.com/nikesh1-asus/Travel"},
    {"title": "Suitcase App", "description": "Buy and sell products easily.", "link": "https://github.com/nikesh1-asus/Suitcase-App"},
    {"title": "Heart Disease Prediction", "description": "AI-based system to predict heart disease risk.", "link": "https://github.com/nikesh1-asus/Heart-Diseases-Prediction"}
]

about_me = {
    "title": "About Me",
    "description": "Hi! I'm Nikesh, a passionate software developer with experience in Python, Flask, React, and web development..."
}

@app.route("/")
def home():
    return render_template(
        "index.html",
        qualifications=qualifications,
        work_experience=work_experience,
        skills=skills,
        projects=projects,
        about_me=about_me
    )

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    conn = sqlite3.connect("contact.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO contacts (name,email,message) VALUES (?,?,?)",
        (name, email, message)
    )
    conn.commit()
    conn.close()

    send_email_notification(name, email, message)
    return redirect(url_for("home"))


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
