import customtkinter as ctk
import sqlite3
from tkinter import messagebox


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
    SELECT *
    FROM students
    ORDER BY id DESC
    """)

    students = cursor.fetchall()

    conn.close()

    return students


def delete_student(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()


# ====================================================
# STUDENTS PAGE
# ====================================================

def show_students(parent_frame):

    for widget in parent_frame.winfo_children():
        widget.destroy()

    # ====================================================
    # TITLE
    # ====================================================

    ctk.CTkLabel(
        parent_frame,
        text="👨‍🎓 Student Management",
        font=("Segoe UI", 28, "bold")
    ).pack(
        pady=20
    )

    # ====================================================
    # FORM
    # ====================================================

    form_frame = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    form_frame.pack(
        fill="x",
        padx=20,
        pady=10
    )

    name_entry = ctk.CTkEntry(
        form_frame,
        width=300,
        placeholder_text="Student Name"
    )
    name_entry.pack(pady=10)

    class_entry = ctk.CTkEntry(
        form_frame,
        width=300,
        placeholder_text="Class"
    )
    class_entry.pack(pady=10)

    rfid_entry = ctk.CTkEntry(
        form_frame,
        width=300,
        placeholder_text="RFID UID"
    )
    rfid_entry.pack(pady=10)

    rating_entry = ctk.CTkEntry(
        form_frame,
        width=300,
        placeholder_text="Rating (0-10)"
    )
    rating_entry.pack(pady=10)

    # ====================================================
    # STUDENT LIST
    # ====================================================

    student_list = ctk.CTkScrollableFrame(
        parent_frame,
        height=420
    )

    student_list.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # ====================================================
    # REFRESH STUDENTS
    # ====================================================

    def refresh_students():

        for widget in student_list.winfo_children():
            widget.destroy()

        students = get_students()

        if not students:

            ctk.CTkLabel(
                student_list,
                text="No Students Added Yet",
                font=("Segoe UI", 16)
            ).pack(
                pady=30
            )

            return

        for student in students:

            card = ctk.CTkFrame(
                student_list,
                corner_radius=20
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            # Student Name

            ctk.CTkLabel(
                card,
                text=f"👨‍🎓 {student[1]}",
                font=("Segoe UI", 22, "bold")
            ).pack(
                anchor="w",
                padx=15,
                pady=(15, 5)
            )

            # Class

            ctk.CTkLabel(
                card,
                text=f"📚 Class: {student[2]}",
                font=("Segoe UI", 15)
            ).pack(
                anchor="w",
                padx=25
            )

            # RFID

            ctk.CTkLabel(
                card,
                text=f"🎫 RFID: {student[3]}",
                font=("Segoe UI", 15)
            ).pack(
                anchor="w",
                padx=25
            )

            # Rating

            rating = student[4]

            if rating >= 8:
                rating_color = "#2ecc71"
            elif rating >= 5:
                rating_color = "#f39c12"
            else:
                rating_color = "#e74c3c"

            stars = "⭐" * rating

            ctk.CTkLabel(
                card,
                text=f"🏆 Rating: {rating}/10",
                text_color=rating_color,
                font=("Segoe UI", 16, "bold")
            ).pack(
                anchor="w",
                padx=25,
                pady=(5, 0)
            )

            ctk.CTkLabel(
                card,
                text=stars,
                font=("Segoe UI", 18)
            ).pack(
                anchor="w",
                padx=25
            )

            ctk.CTkLabel(
                card,
                text=f"Student ID: {student[0]}",
                font=("Segoe UI", 12)
            ).pack(
                anchor="w",
                padx=25,
                pady=(5, 10)
            )

            # Delete Button

            def make_delete(student_id):

                def delete_action():

                    try:

                        delete_student(
                            student_id
                        )

                        refresh_students()

                    except Exception as e:

                        messagebox.showerror(
                            "Database Error",
                            str(e)
                        )

                return delete_action

            delete_btn = ctk.CTkButton(
                card,
                text="🗑 Delete Student",
                width=150,
                fg_color="#c0392b",
                hover_color="#922b21",
                command=make_delete(student[0])
            )

            delete_btn.pack(
                anchor="e",
                padx=15,
                pady=(0, 15)
            )

    # ====================================================
    # ADD STUDENT
    # ====================================================

    def add_student():

        name = (
            name_entry.get()
            .strip()
        )

        class_name = (
            class_entry.get()
            .strip()
        )

        rfid_uid = (
            rfid_entry.get()
            .strip()
        )

        try:
            rating = int(
                rating_entry.get()
            )
        except:
            rating = 5

        rating = max(
            0,
            min(rating, 10)
        )

        if not name or not class_name:

            messagebox.showerror(
                "Error",
                "Please fill all required fields."
            )

            return

        try:

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO students
            (
                name,
                class_name,
                rfid_uid,
                rating
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                name,
                class_name,
                rfid_uid,
                rating
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Student Added Successfully!"
            )

            name_entry.delete(
                0,
                "end"
            )

            class_entry.delete(
                0,
                "end"
            )

            rfid_entry.delete(
                0,
                "end"
            )

            rating_entry.delete(
                0,
                "end"
            )

            refresh_students()

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ====================================================
    # ADD BUTTON
    # ====================================================

    ctk.CTkButton(
        form_frame,
        text="➕ Add Student",
        height=40,
        command=add_student
    ).pack(
        pady=20
    )

    refresh_students()