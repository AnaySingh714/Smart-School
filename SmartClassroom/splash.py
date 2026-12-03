import customtkinter as ctk


def show_splash():

    splash = ctk.CTk()

    splash.title("SCMS")
    splash.geometry("600x350")
    splash.resizable(False, False)

    ctk.CTkLabel(
        splash,
        text="🏫",
        font=("Segoe UI", 80)
    ).pack(
        pady=(40, 10)
    )

    ctk.CTkLabel(
        splash,
        text="SMART CLASSROOM",
        font=("Segoe UI", 28, "bold")
    ).pack()

    ctk.CTkLabel(
        splash,
        text="Management System",
        font=("Segoe UI", 18)
    ).pack(
        pady=(0, 20)
    )

    ctk.CTkLabel(
        splash,
        text="Powered by Arduino Uno & Python",
        font=("Segoe UI", 14)
    ).pack()

    progress = ctk.CTkProgressBar(
        splash,
        width=350
    )

    progress.pack(
        pady=30
    )

    progress.set(1)

    splash.after(
        4000,
        splash.destroy
    )

    splash.mainloop()