import customtkinter as ctk
from tkinter import messagebox

from database import check_login


class LoginWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.logged_in = False

        # ====================================================
        # WINDOW
        # ====================================================

        self.title("SCMS Login")

        self.geometry("500x500")

        self.resizable(False, False)

        # ====================================================
        # HEADER
        # ====================================================

        title = ctk.CTkLabel(
            self,
            text="🏫 SMART CLASSROOM",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(
            pady=(50, 10)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Management System (SCMS)",
            font=("Segoe UI", 18)
        )

        subtitle.pack(
            pady=(0, 30)
        )

        # ====================================================
        # USERNAME
        # ====================================================

        self.username_entry = ctk.CTkEntry(
            self,
            width=320,
            height=45,
            placeholder_text="Username"
        )

        self.username_entry.pack(
            pady=10
        )

        # Auto Focus

        self.username_entry.focus()

        # ====================================================
        # PASSWORD
        # ====================================================

        self.password_entry = ctk.CTkEntry(
            self,
            width=320,
            height=45,
            placeholder_text="Password",
            show="*"
        )

        self.password_entry.pack(
            pady=10
        )

        # ====================================================
        # ENTER KEY LOGIN
        # ====================================================

        self.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.username_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.password_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        # ====================================================
        # LOGIN BUTTON
        # ====================================================

        login_button = ctk.CTkButton(
            self,
            text="🚀 Login",
            width=320,
            height=45,
            command=self.login
        )

        login_button.pack(
            pady=25
        )

        # ====================================================
        # FOOTER
        # ====================================================

        info = ctk.CTkLabel(
            self,
            text="Smart Classroom Management System",
            font=("Segoe UI", 12)
        )

        info.pack(
            pady=(10, 0)
        )

    # ====================================================
    # LOGIN
    # ====================================================

    def login(self):

        username = (
            self.username_entry
            .get()
            .strip()
        )

        password = (
            self.password_entry
            .get()
            .strip()
        )

        user = check_login(
            username,
            password
        )

        if user:

            self.logged_in = True

            self.destroy()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )


# ====================================================
# OPEN LOGIN
# ====================================================

def open_login():

    login_window = LoginWindow()

    login_window.mainloop()

    return login_window.logged_in


# ====================================================
# TEST
# ====================================================

if __name__ == "__main__":

    open_login()