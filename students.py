import customtkinter as ctk
import sqlite3
from tkinter import messagebox

import esp_handler


# ====================================================
# DATABASE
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
        width=320,
        placeholder_text="Student Name"
    )

    name_entry.pack(
        pady=(20, 10)
    )

    class_entry = ctk.CTkEntry(
        form_frame,
        width=320,
        placeholder_text="Class"
    )

    class_entry.pack(
        pady=10
    )

    rating_entry = ctk.CTkEntry(
        form_frame,
        width=320,
        placeholder_text="Rating (0-10)"
    )

    rating_entry.pack(
        pady=10
    )

    # ====================================================
    # STUDENT LIST
    # ====================================================

    student_list = ctk.CTkScrollableFrame(
        parent_frame,
        height=400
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

            student_id = student[0]
            name = student[1]
            class_name = student[2]
            rating = student[3]

            card = ctk.CTkFrame(
                student_list,
                corner_radius=20
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            ctk.CTkLabel(
                card,
                text=f"👨‍🎓 {name}",
                font=("Segoe UI", 22, "bold")
            ).pack(
                anchor="w",
                padx=15,
                pady=(15, 5)
            )

            ctk.CTkLabel(
                card,
                text=f"📚 Class: {class_name}",
                font=("Segoe UI", 15)
            ).pack(
                anchor="w",
                padx=25
            )

            if rating >= 8:
                color = "#2ecc71"
            elif rating >= 5:
                color = "#f39c12"
            else:
                color = "#e74c3c"

            stars = "⭐" * rating

            ctk.CTkLabel(
                card,
                text=f"🏆 Rating: {rating}/10",
                text_color=color,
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
                text=f"Student ID: {student_id}",
                font=("Segoe UI", 12)
            ).pack(
                anchor="w",
                padx=25,
                pady=(5, 10)
            )

            # ====================================================
            # DELETE BUTTON
            # ====================================================

            def make_delete(current_id):

                def delete_action():

                    answer = messagebox.askyesno(
                        "Delete Student",
                        "Are you sure?"
                    )

                    if answer:

                        delete_student(
                            current_id
                        )

                        refresh_students()

                        try:
                            esp_handler.send_lcd_data()
                        except:
                            pass

                return delete_action

            delete_button = ctk.CTkButton(
                card,
                text="🗑 Delete Student",
                width=150,
                fg_color="#c0392b",
                hover_color="#922b21",
                command=make_delete(student_id)
            )

            delete_button.pack(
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
                "Please fill all fields."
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
                rating
            )
            VALUES (?, ?, ?)
            """,
            (
                name,
                class_name,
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

            rating_entry.delete(
                0,
                "end"
            )

            refresh_students()

            try:
                esp_handler.send_lcd_data()
            except:
                pass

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

    try:
        esp_handler.send_lcd_data()
    except:
        pass