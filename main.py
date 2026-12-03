from database import create_database
from login import open_login
from splash import show_splash

from dashboard import show_dashboard
from students import show_students
from attendence import show_attendance
from sensors import show_sensors
from settings import show_settings

import customtkinter as ctk


# ====================================================
# DATABASE
# ====================================================

create_database()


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
# APP SETTINGS
# ====================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ====================================================
# MAIN WINDOW
# ====================================================

app = ctk.CTk()

app.title(
    "Smart Classroom Management System"
)

app.geometry("1400x850")
app.minsize(1200, 700)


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
# MAIN CONTENT FRAME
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
# NAVIGATION
# ====================================================

buttons = [
    ("📊 Dashboard", open_dashboard),
    ("👨‍🎓 Students", open_students),
    ("✅ Attendance", open_attendance),
    ("🌡 Sensors", open_sensors),
    ("⚙ Settings", open_settings),
]

for text, command in buttons:

    ctk.CTkButton(
        sidebar,
        text=text,
        command=command,
        height=45,
        corner_radius=12
    ).pack(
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


ctk.CTkButton(
    sidebar,
    text="🚪 Logout",
    fg_color="#c0392b",
    hover_color="#922b21",
    command=logout,
    height=45,
    corner_radius=12
).pack(
    fill="x",
    padx=15,
    pady=20
)


# ====================================================
# DEFAULT PAGE
# ====================================================

open_dashboard()


# ====================================================
# RUN APP
# ====================================================

app.mainloop()