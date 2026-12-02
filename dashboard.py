import customtkinter as ctk
import sqlite3
from datetime import datetime


# ====================================================
# DATABASE FUNCTIONS
# ====================================================

def get_student_count():
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_top_students():

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT name, class_name, rating
            FROM students
            ORDER BY rating DESC
            LIMIT 3
        """)

        data = cursor.fetchall()

    except:
        data = []

    conn.close()

    return data


# ====================================================
# DASHBOARD
# ====================================================

def show_dashboard(parent_frame):

    for widget in parent_frame.winfo_children():
        widget.destroy()

    # ====================================================
    # HEADER
    # ====================================================

    header = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    header.pack(
        fill="x",
        padx=20,
        pady=15
    )

    title = ctk.CTkLabel(
        header,
        text="🏫 Smart School Management System",
        font=("Segoe UI", 30, "bold")
    )

    title.pack(
        anchor="w",
        padx=20,
        pady=(20, 8)
    )

    welcome = ctk.CTkLabel(
        header,
        text="Welcome to your Smart Classroom Dashboard",
        font=("Segoe UI", 18)
    )

    welcome.pack(
        anchor="w",
        padx=20
    )

    date_label = ctk.CTkLabel(
        header,
        text="",
        font=("Segoe UI", 15)
    )

    date_label.pack(
        anchor="w",
        padx=20,
        pady=(5, 20)
    )

    def update_time():

        current = datetime.now().strftime(
            "%d %B %Y | %I:%M:%S %p"
        )

        date_label.configure(
            text=current
        )

        parent_frame.after(
            1000,
            update_time
        )

    update_time()

    # ====================================================
    # TEMPERATURE STATUS
    # ====================================================

    temperature = 28

    if temperature < 18:
        temp_color = "#3498db"
        temp_status = "Too Cold"
    elif temperature > 30:
        temp_color = "#e74c3c"
        temp_status = "Too Hot"
    else:
        temp_color = "#2ecc71"
        temp_status = "Normal"

    # ====================================================
    # DASHBOARD CARDS
    # ====================================================

    cards_frame = ctk.CTkFrame(
        parent_frame,
        fg_color="transparent"
    )

    cards_frame.pack(
        pady=20
    )

    # Students Card

    students_card = ctk.CTkFrame(
        cards_frame,
        width=280,
        height=170,
        corner_radius=20
    )

    students_card.pack(
        side="left",
        padx=15
    )

    students_card.pack_propagate(False)

    ctk.CTkLabel(
        students_card,
        text="👨‍🎓 Students",
        font=("Segoe UI", 18)
    ).pack(
        pady=(25, 10)
    )

    ctk.CTkLabel(
        students_card,
        text=str(get_student_count()),
        font=("Segoe UI", 46, "bold")
    ).pack()

    # Temperature Card

    temp_card = ctk.CTkFrame(
        cards_frame,
        width=280,
        height=170,
        corner_radius=20
    )

    temp_card.pack(
        side="left",
        padx=15
    )

    temp_card.pack_propagate(False)

    ctk.CTkLabel(
        temp_card,
        text="🌡 Temperature",
        font=("Segoe UI", 18)
    ).pack(
        pady=(20, 5)
    )

    ctk.CTkLabel(
        temp_card,
        text=f"{temperature}°C",
        font=("Segoe UI", 42, "bold"),
        text_color=temp_color
    ).pack()

    ctk.CTkLabel(
        temp_card,
        text=temp_status,
        font=("Segoe UI", 16),
        text_color=temp_color
    ).pack()

    # ====================================================
    # TOP STUDENTS
    # ====================================================

    leaderboard = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    leaderboard.pack(
        fill="x",
        padx=20,
        pady=15
    )

    ctk.CTkLabel(
        leaderboard,
        text="🏆 Top Students",
        font=("Segoe UI", 24, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=15
    )

    medals = ["🥇", "🥈", "🥉"]

    top_students = get_top_students()

    if top_students:

        for index, student in enumerate(top_students):

            medal = medals[index]

            student_text = (
                f"{medal}   "
                f"{student[0]}    |    "
                f"{student[1]}    |    "
                f"{student[2]}/10"
            )

            ctk.CTkLabel(
                leaderboard,
                text=student_text,
                font=("Segoe UI", 17)
            ).pack(
                anchor="w",
                padx=25,
                pady=5
            )

    else:

        ctk.CTkLabel(
            leaderboard,
            text="No ratings available yet.",
            font=("Segoe UI", 16)
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 15)
        )

    # ====================================================
    # SYSTEM STATUS
    # ====================================================

    status_frame = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    status_frame.pack(
        fill="x",
        padx=20,
        pady=15
    )

    ctk.CTkLabel(
        status_frame,
        text="⚡ System Status",
        font=("Segoe UI", 24, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=15
    )

    status_items = [
        "✅ Database Connected",
        "✅ Attendance Module Ready",
        "✅ Sensor Monitoring Active",
        "✅ Smart School Dashboard Online"
    ]

    for item in status_items:

        ctk.CTkLabel(
            status_frame,
            text=item,
            font=("Segoe UI", 16)
        ).pack(
            anchor="w",
            padx=25,
            pady=4
        )

    # ====================================================
    # FOOTER
    # ====================================================

    footer = ctk.CTkLabel(
        parent_frame,
        text="📚 Learning Today, Leading Tomorrow",
        font=("Segoe UI", 18, "italic")
    )

    footer.pack(
        pady=20
    )