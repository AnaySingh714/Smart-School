import customtkinter as ctk
import sqlite3
from datetime import datetime
from tkinter import messagebox

import esp_handler


# ====================================================
# DATABASE HELPERS
# ====================================================

def get_connection():
    return sqlite3.connect(
        "school.db",
        timeout=10
    )


def get_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, name
    FROM students
    ORDER BY name
    """)

    students = cursor.fetchall()

    conn.close()

    return students


def mark_attendance(
    student_id,
    date_time
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO attendance
    (
        student_id,
        date_time
    )
    VALUES (?, ?)
    """,
    (
        student_id,
        date_time
    ))

    conn.commit()
    conn.close()


def get_attendance():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        attendance.id,
        students.name,
        attendance.date_time
    FROM attendance

    JOIN students
    ON students.id = attendance.student_id

    ORDER BY attendance.id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records


# ====================================================
# ATTENDANCE PAGE
# ====================================================

def show_attendance(parent_frame):

    for widget in parent_frame.winfo_children():
        widget.destroy()

    # ====================================================
    # TITLE
    # ====================================================

    ctk.CTkLabel(
        parent_frame,
        text="✅ Attendance Management",
        font=("Segoe UI", 28, "bold")
    ).pack(
        pady=20
    )

    # ====================================================
    # TOP FRAME
    # ====================================================

    top_frame = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    top_frame.pack(
        fill="x",
        padx=20,
        pady=10
    )

    student_data = get_students()

    if student_data:

        student_names = [
            student[1]
            for student in student_data
        ]

    else:

        student_names = [
            "No Students Available"
        ]

    ctk.CTkLabel(
        top_frame,
        text="Select Student",
        font=("Segoe UI", 16)
    ).pack(
        pady=(15, 5)
    )

    student_dropdown = ctk.CTkOptionMenu(
        top_frame,
        values=student_names,
        width=300
    )

    student_dropdown.pack(
        pady=10
    )

    # ====================================================
    # HISTORY FRAME
    # ====================================================

    history_frame = ctk.CTkScrollableFrame(
        parent_frame,
        height=400
    )

    history_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # ====================================================
    # REFRESH ATTENDANCE
    # ====================================================

    def refresh_attendance():

        for widget in history_frame.winfo_children():
            widget.destroy()

        records = get_attendance()

        if not records:

            ctk.CTkLabel(
                history_frame,
                text="No attendance records found.",
                font=("Segoe UI", 16)
            ).pack(
                pady=20
            )

            return

        for record in records:

            card = ctk.CTkFrame(
                history_frame,
                corner_radius=20
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            ctk.CTkLabel(
                card,
                text=f"👨‍🎓 {record[1]}",
                font=("Segoe UI", 18, "bold")
            ).pack(
                anchor="w",
                padx=15,
                pady=(15, 5)
            )

            ctk.CTkLabel(
                card,
                text=f"🕒 {record[2]}",
                font=("Segoe UI", 14)
            ).pack(
                anchor="w",
                padx=20,
                pady=(0, 15)
            )

    # ====================================================
    # MARK ATTENDANCE
    # ====================================================

    def submit_attendance():

        if not student_data:

            messagebox.showerror(
                "Error",
                "No students available."
            )

            return

        selected_name = (
            student_dropdown.get()
        )

        student_id = None

        for student in student_data:

            if student[1] == selected_name:

                student_id = student[0]
                break

        current_time = datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )

        try:

            mark_attendance(
                student_id,
                current_time
            )

            messagebox.showinfo(
                "Success",
                f"Attendance marked for {selected_name}"
            )

            refresh_attendance()

            try:
                esp_handler.send_lcd_data()
            except:
                pass

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ====================================================
    # BUTTON
    # ====================================================

    ctk.CTkButton(
        top_frame,
        text="✅ Mark Attendance",
        height=40,
        command=submit_attendance
    ).pack(
        pady=(10, 20)
    )

    # ====================================================
    # INITIAL LOAD
    # ====================================================

    refresh_attendance()

    try:
        esp_handler.send_lcd_data()
    except:
        pass