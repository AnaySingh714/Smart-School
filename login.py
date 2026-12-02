import customtkinter as ctk
from tkinter import messagebox

# Default Admin Credentials
ADMIN_USERNAME = "SCMS"
ADMIN_PASSWORD = "SmartClassroom"


class LoginWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.logged_in = False

        self.title("SCMS Login")
        self.geometry("500x450")
        self.resizable(False, False)

        # Title

        title = ctk.CTkLabel(
            self,
            text="🏫 SMART SCHOOL",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(pady=(40, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Management System",
            font=("Segoe UI", 18)
        )

        subtitle.pack(pady=(0, 30))

        # Username Entry

        self.username_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Username"
        )

        self.username_entry.pack(pady=10)

        # Password Entry

        self.password_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Password",
            show="*"
        )

        self.password_entry.pack(pady=10)

        # ENTER KEY SUPPORT

        self.username_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.password_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        # Login Button

        login_button = ctk.CTkButton(
            self,
            text="Login",
            width=300,
            height=40,
            command=self.login
        )

        login_button.pack(pady=25)

        # Login Info

        info = ctk.CTkLabel(
            self,
            text="Use your administrator credentials",
            font=("Segoe UI", 12)
        )

        info.pack(pady=10)

    def login(self):

        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if (
            username == ADMIN_USERNAME
            and password == ADMIN_PASSWORD
        ):

            self.logged_in = True

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )

            self.quit()
            self.destroy()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )


def open_login():

    login_window = LoginWindow()

    login_window.mainloop()

    return login_window.logged_in


if __name__ == "__main__":

    app = LoginWindow()

    app.mainloop()