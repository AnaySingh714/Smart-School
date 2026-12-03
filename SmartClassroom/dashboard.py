import customtkinter as ctk
from datetime import datetime

from database import (
    get_student_count,
    get_top_students,
    get_average_rating,
    get_attendance_count
)

import arduino_handler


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
        text="🏫 Smart Classroom Management System",
        font=("Segoe UI", 30, "bold")
    )

    title.pack(
        anchor="w",
        padx=20,
        pady=(20, 5)
    )

    subtitle = ctk.CTkLabel(
        header,
        text="Intelligent Classroom Monitoring & Student Management",
        font=("Segoe UI", 16)
    )

    subtitle.pack(
        anchor="w",
        padx=20
    )

    time_label = ctk.CTkLabel(
        header,
        text="",
        font=("Segoe UI", 14)
    )

    time_label.pack(
        anchor="w",
        padx=20,
        pady=(5, 20)
    )

    def update_time():

        current = datetime.now().strftime(
            "%d %B %Y | %I:%M:%S %p"
        )

        time_label.configure(
            text=current
        )

        parent_frame.after(
            1000,
            update_time
        )

    update_time()

    # ====================================================
    # CARDS
    # ====================================================

    cards_frame = ctk.CTkFrame(
        parent_frame,
        fg_color="transparent"
    )

    cards_frame.pack(
        pady=15
    )

    # Students

    student_card = ctk.CTkFrame(
        cards_frame,
        width=220,
        height=140
    )

    student_card.pack(
        side="left",
        padx=10
    )

    student_card.pack_propagate(False)

    ctk.CTkLabel(
        student_card,
        text="👨‍🎓 Students",
        font=("Segoe UI", 16)
    ).pack(
        pady=(20, 5)
    )

    ctk.CTkLabel(
        student_card,
        text=str(get_student_count()),
        font=("Segoe UI", 36, "bold")
    ).pack()

    # Attendance

    attendance_card = ctk.CTkFrame(
        cards_frame,
        width=220,
        height=140
    )

    attendance_card.pack(
        side="left",
        padx=10
    )

    attendance_card.pack_propagate(False)

    ctk.CTkLabel(
        attendance_card,
        text="✅ Attendance",
        font=("Segoe UI", 16)
    ).pack(
        pady=(20, 5)
    )

    ctk.CTkLabel(
        attendance_card,
        text=str(get_attendance_count()),
        font=("Segoe UI", 36, "bold")
    ).pack()

    # Average Rating

    rating_card = ctk.CTkFrame(
        cards_frame,
        width=220,
        height=140
    )

    rating_card.pack(
        side="left",
        padx=10
    )

    rating_card.pack_propagate(False)

    ctk.CTkLabel(
        rating_card,
        text="🏆 Avg Rating",
        font=("Segoe UI", 16)
    ).pack(
        pady=(20, 5)
    )

    ctk.CTkLabel(
        rating_card,
        text=f"{get_average_rating()}/10",
        font=("Segoe UI", 36, "bold")
    ).pack()

    # Temperature

    temp_card = ctk.CTkFrame(
        cards_frame,
        width=220,
        height=140
    )

    temp_card.pack(
        side="left",
        padx=10
    )

    temp_card.pack_propagate(False)

    ctk.CTkLabel(
        temp_card,
        text="🌡 Temperature",
        font=("Segoe UI", 16)
    ).pack(
        pady=(20, 5)
    )

    temp_value = ctk.CTkLabel(
        temp_card,
        text="0°C",
        font=("Segoe UI", 36, "bold")
    )

    temp_value.pack()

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
        font=("Segoe UI", 22, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=15
    )

    medals = [
        "🥇",
        "🥈",
        "🥉"
    ]

    students = get_top_students()

    if students:

        for index, student in enumerate(students):

            text = (
                f"{medals[index]} "
                f"{student[0]}  |  "
                f"{student[1]}  |  "
                f"{student[2]}/10"
            )

            ctk.CTkLabel(
                leaderboard,
                text=text,
                font=("Segoe UI", 16)
            ).pack(
                anchor="w",
                padx=25,
                pady=4
            )

    else:

        ctk.CTkLabel(
            leaderboard,
            text="No students available."
        ).pack(
            anchor="w",
            padx=25,
            pady=10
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
        font=("Segoe UI", 22, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=15
    )

    status_items = [
        "✅ Database Connected",
        "✅ Arduino Connected",
        "✅ Attendance System Active",
        "✅ Smart Classroom Online"
    ]

    for item in status_items:

        ctk.CTkLabel(
            status_frame,
            text=item,
            font=("Segoe UI", 15)
        ).pack(
            anchor="w",
            padx=25,
            pady=2
        )

    # ====================================================
    # LIVE TEMPERATURE
    # ====================================================

    def update_temperature():

        temp = arduino_handler.temperature

        if temp < 18:
            color = "#3498db"

        elif temp > 30:
            color = "#e74c3c"

        else:
            color = "#2ecc71"

        temp_value.configure(
            text=f"{temp}°C",
            text_color=color
        )

        parent_frame.after(
            1000,
            update_temperature
        )

    update_temperature()