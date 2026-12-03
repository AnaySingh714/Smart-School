import customtkinter as ctk


def show_splash():

    splash = ctk.CTk()

    splash.title("SCMS")
    splash.geometry("500x300")
    splash.resizable(False, False)

    ctk.CTkLabel(
        splash,
        text="🏫",
        font=("Segoe UI", 60)
    ).pack(
        pady=(40, 10)
    )

    ctk.CTkLabel(
        splash,
        text="SMART CLASSROOM",
        font=("Segoe UI", 24, "bold")
    ).pack()

    ctk.CTkLabel(
        splash,
        text="Management System",
        font=("Segoe UI", 16)
    ).pack()

    splash.after(
        2000,
        splash.destroy
    )

    splash.mainloop()