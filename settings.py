import customtkinter as ctk
import sqlite3
from tkinter import messagebox


def show_settings(parent_frame):

    # Clear page
    for widget in parent_frame.winfo_children():
        widget.destroy()

    # ==============================================
    # TITLE
    # ==============================================

    title = ctk.CTkLabel(
        parent_frame,
        text="⚙ Settings",
        font=("Segoe UI", 28, "bold")
    )

    title.pack(pady=20)

    # ==============================================
    # SETTINGS PANEL
    # ==============================================

    settings_frame = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    settings_frame.pack(
        fill="x",
        padx=20,
        pady=10
    )

    # ==============================================
    # THEME SETTINGS
    # ==============================================

    ctk.CTkLabel(
        settings_frame,
        text="🎨 Appearance",
        font=("Segoe UI", 18, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(20, 5)
    )

    def change_theme(choice):

        choice = choice.lower()

        if choice == "light":
            ctk.set_appearance_mode("light")

        elif choice == "dark":
            ctk.set_appearance_mode("dark")

        else:
            ctk.set_appearance_mode("system")

    theme_menu = ctk.CTkOptionMenu(
        settings_frame,
        values=[
            "Dark",
            "Light",
            "System"
        ],
        command=change_theme
    )

    theme_menu.pack(
        anchor="w",
        padx=20,
        pady=(0, 20)
    )

    # ==============================================
    # DATABASE MANAGEMENT
    # ==============================================

    ctk.CTkLabel(
        settings_frame,
        text="🗄 Database Management",
        font=("Segoe UI", 18, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(10, 5)
    )

    def reset_database():

        answer = messagebox.askyesno(
            "Reset Database",
            "This will permanently delete ALL students and attendance records.\n\nContinue?"
        )

        if not answer:
            return

        try:

            conn = sqlite3.connect(
                "school.db",
                timeout=10
            )

            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM students"
            )

            cursor.execute(
                "DELETE FROM attendance"
            )

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Success",
                "Database reset completed."
            )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    reset_btn = ctk.CTkButton(
        settings_frame,
        text="🗑 Reset School Database",
        fg_color="#c0392b",
        hover_color="#922b21",
        command=reset_database,
        height=40
    )

    reset_btn.pack(
        anchor="w",
        padx=20,
        pady=(0, 20)
    )

    # ==============================================
    # ABOUT
    # ==============================================

    about_frame = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    about_frame.pack(
        fill="x",
        padx=20,
        pady=20
    )

    ctk.CTkLabel(
        about_frame,
        text="ℹ About",
        font=("Segoe UI", 20, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=15
    )

    ctk.CTkLabel(
        about_frame,
        text="Smart School Management System",
        font=("Segoe UI", 16)
    ).pack(
        anchor="w",
        padx=25
    )

    ctk.CTkLabel(
        about_frame,
        text="Version 1.0",
        font=("Segoe UI", 14)
    ).pack(
        anchor="w",
        padx=25,
        pady=(5, 5)
    )

    ctk.CTkLabel(
        about_frame,
        text="Built with Python, CustomTkinter and SQLite",
        font=("Segoe UI", 14)
    ).pack(
        anchor="w",
        padx=25,
        pady=(0, 15)
    )