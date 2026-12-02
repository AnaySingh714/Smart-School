import customtkinter as ctk


def show_sensors(parent_frame):

    for widget in parent_frame.winfo_children():
        widget.destroy()

    temperature = 28

    if temperature < 18:
        color = "#3498db"
        status = "Too Cold"
    elif temperature > 30:
        color = "#e74c3c"
        status = "Too Hot"
    else:
        color = "#2ecc71"
        status = "Normal"

    title = ctk.CTkLabel(
        parent_frame,
        text="🌡 Sensor Monitoring",
        font=("Segoe UI", 28, "bold")
    )

    title.pack(pady=20)

    card = ctk.CTkFrame(
        parent_frame,
        width=350,
        height=220,
        corner_radius=20
    )

    card.pack(pady=40)

    card.pack_propagate(False)

    ctk.CTkLabel(
        card,
        text="Temperature",
        font=("Segoe UI", 20)
    ).pack(pady=(35, 10))

    ctk.CTkLabel(
        card,
        text=f"{temperature}°C",
        font=("Segoe UI", 48, "bold"),
        text_color=color
    ).pack()

    ctk.CTkLabel(
        card,
        text=status,
        font=("Segoe UI", 20),
        text_color=color
    ).pack(pady=10)