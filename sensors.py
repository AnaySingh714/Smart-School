import customtkinter as ctk
import esp_handler


def show_sensors(parent_frame):

    # ====================================================
    # CLEAR FRAME
    # ====================================================

    for widget in parent_frame.winfo_children():
        widget.destroy()

    # ====================================================
    # TITLE
    # ====================================================

    title = ctk.CTkLabel(
        parent_frame,
        text="🌦 Environment Monitor",
        font=("Segoe UI", 30, "bold")
    )

    title.pack(
        pady=20
    )

    # ====================================================
    # WEATHER CARD
    # ====================================================

    card = ctk.CTkFrame(
        parent_frame,
        width=650,
        height=280,
        corner_radius=20
    )

    card.pack(
        pady=40
    )

    card.pack_propagate(False)

    ctk.CTkLabel(
        card,
        text="☁ Live Noida Weather",
        font=("Segoe UI", 22)
    ).pack(
        pady=(25, 15)
    )

    weather_label = ctk.CTkLabel(
        card,
        text="Loading Weather...",
        font=("Segoe UI", 20, "bold"),
        justify="center"
    )

    weather_label.pack(
        pady=15
    )

    status_label = ctk.CTkLabel(
        card,
        text="📡 ESP8266 Connected",
        font=("Segoe UI", 14)
    )

    status_label.pack(
        pady=10
    )

    # ====================================================
    # INFO CARD
    # ====================================================

    info_card = ctk.CTkFrame(
        parent_frame,
        width=650,
        corner_radius=20
    )

    info_card.pack(
        fill="x",
        padx=40,
        pady=10
    )

    ctk.CTkLabel(
        info_card,
        text="ℹ Smart Classroom Environment Data",
        font=("Segoe UI", 18, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(15, 5)
    )

    ctk.CTkLabel(
        info_card,
        text=
        "This information is retrieved by the ESP8266 "
        "through an internet weather service and displayed "
        "inside the Smart Classroom dashboard.",
        font=("Segoe UI", 14),
        wraplength=600,
        justify="left"
    ).pack(
        anchor="w",
        padx=20,
        pady=(0, 15)
    )

    # ====================================================
    # LIVE UPDATE
    # ====================================================

    def update_weather():

        weather_label.configure(
            text=esp_handler.weather_data
        )

        parent_frame.after(
            3000,
            update_weather
        )

    update_weather()