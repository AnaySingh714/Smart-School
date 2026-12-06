from database import create_database
from login import open_login
from splash import show_splash

from dashboard import show_dashboard
from students import show_students
from attendence import show_attendance
from sensors import show_sensors
from settings import show_settings

from arduino_handler import connect_arduino

import customtkinter as ctk


# ====================================================
# CREATE DATABASE
# ====================================================

create_database()


# ====================================================
# APP THEME
# ====================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ====================================================
# SPLASH SCREEN
# ====================================================

show_splash()


# ====================================================
# LOGIN
# ====================================================

if not open_login():
    exit()


# ====================================================
# MAIN WINDOW
# ====================================================

app = ctk.CTk()

app.title(
    "Smart Classroom Management System"
)

app.geometry(
    "1400x850"
)

app.minsize(
    1200,
    700
)


# ====================================================
# SIDEBAR
# ====================================================

sidebar = ctk.CTkFrame(
    app,
    width=260,
    corner_radius=0
)

sidebar.pack(
    side="left",
    fill="y"
)


# ====================================================
# BRANDING
# ====================================================

title = ctk.CTkLabel(
    sidebar,
    text="🏫 SCMS",
    font=("Segoe UI", 30, "bold")
)

title.pack(
    pady=(30, 5)
)

subtitle = ctk.CTkLabel(
    sidebar,
    text="Smart Classroom",
    font=("Segoe UI", 14)
)

subtitle.pack(
    pady=(0, 25)
)


# ====================================================
# MAIN FRAME
# ====================================================

main_frame = ctk.CTkFrame(
    app,
    corner_radius=0
)

main_frame.pack(
    side="right",
    fill="both",
    expand=True
)


# ====================================================
# PAGE FUNCTIONS
# ====================================================

def open_dashboard():
    show_dashboard(main_frame)


def open_students():
    show_students(main_frame)


def open_attendance():
    show_attendance(main_frame)


def open_sensors():
    show_sensors(main_frame)


def open_settings():
    show_settings(main_frame)


# ====================================================
# NAVIGATION BUTTONS
# ====================================================

dashboard_btn = ctk.CTkButton(
    sidebar,
    text="📊 Dashboard",
    command=open_dashboard,
    height=45,
    corner_radius=12
)

dashboard_btn.pack(
    fill="x",
    padx=15,
    pady=8
)

students_btn = ctk.CTkButton(
    sidebar,
    text="👨‍🎓 Students",
    command=open_students,
    height=45,
    corner_radius=12
)

students_btn.pack(
    fill="x",
    padx=15,
    pady=8
)

attendance_btn = ctk.CTkButton(
    sidebar,
    text="✅ Attendance",
    command=open_attendance,
    height=45,
    corner_radius=12
)

attendance_btn.pack(
    fill="x",
    padx=15,
    pady=8
)

sensors_btn = ctk.CTkButton(
    sidebar,
    text="🌡 Sensors",
    command=open_sensors,
    height=45,
    corner_radius=12
)

sensors_btn.pack(
    fill="x",
    padx=15,
    pady=8
)

settings_btn = ctk.CTkButton(
    sidebar,
    text="⚙ Settings",
    command=open_settings,
    height=45,
    corner_radius=12
)

settings_btn.pack(
    fill="x",
    padx=15,
    pady=8
)


# ====================================================
# SPACER
# ====================================================

ctk.CTkLabel(
    sidebar,
    text=""
).pack(
    expand=True
)


# ====================================================
# LOGOUT
# ====================================================

def logout():
    app.destroy()


logout_btn = ctk.CTkButton(
    sidebar,
    text="🚪 Logout",
    fg_color="#c0392b",
    hover_color="#922b21",
    command=logout,
    height=45,
    corner_radius=12
)

logout_btn.pack(
    fill="x",
    padx=15,
    pady=20
)


# ====================================================
# DEFAULT PAGE
# ====================================================

open_dashboard()


# ====================================================
# CONNECT ARDUINO IN BACKGROUND
# ====================================================

app.after(
    1000,
    connect_arduino
)


# ====================================================
# START APPLICATION
# ====================================================

app.mainloop()