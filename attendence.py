import customtkinter as ctk


def show_attendance(parent_frame):

    for widget in parent_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        parent_frame,
        text="✅ Attendance System",
        font=("Segoe UI", 28, "bold")
    )

    title.pack(pady=20)

    status_card = ctk.CTkFrame(
        parent_frame,
        corner_radius=20
    )

    status_card.pack(
        fill="x",
        padx=20,
        pady=10
    )

    ctk.CTkLabel(
        status_card,
        text="RFID Status: Waiting For Scan",
        font=("Segoe UI", 18)
    ).pack(
        anchor="w",
        padx=20,
        pady=15
    )

    ctk.CTkLabel(
        status_card,
        text="Present Students: 0",
        font=("Segoe UI", 18)
    ).pack(
        anchor="w",
        padx=20,
        pady=(0, 15)
    )

    attendance_frame = ctk.CTkScrollableFrame(
        parent_frame
    )

    attendance_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    ctk.CTkLabel(
        attendance_frame,
        text="Attendance history will appear here.",
        font=("Segoe UI", 16)
    ).pack(pady=20)
