import customtkinter as ctk
import arduino_handler


def show_sensors(parent_frame):

    for widget in parent_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        parent_frame,
        text="🌡 Arduino Sensor Monitor",
        font=("Segoe UI", 30, "bold")
    )

    title.pack(
        pady=20
    )

    card = ctk.CTkFrame(
        parent_frame,
        width=500,
        height=250,
        corner_radius=20
    )

    card.pack(
        pady=50
    )

    card.pack_propagate(False)

    ctk.CTkLabel(
        card,
        text="Live Arduino Data",
        font=("Segoe UI", 20)
    ).pack(
        pady=(30, 10)
    )

    message_label = ctk.CTkLabel(
        card,
        text="Waiting...",
        font=("Segoe UI", 34, "bold")
    )

    message_label.pack(
        pady=20
    )

    status_label = ctk.CTkLabel(
        card,
        text="Connected through COM3",
        font=("Segoe UI", 14)
    )

    status_label.pack()

    def update_message():

        message_label.configure(
            text=arduino_handler.latest_message
        )

        parent_frame.after(
            500,
            update_message
        )

    update_message()