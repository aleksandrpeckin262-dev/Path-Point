import json
import os

import customtkinter as ctk
from PIL import Image

import main_config as mcfg
import major_config as maj_cfg
import statistic_config as st_cfg

import localization_English as loc_eng
import localization_Ru as loc_ru
import localization_Span as loc_sp

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):

    def __init__(self):
        super().__init__()
        
        # Локализация
        if maj_cfg.language == 0:
            self.title_name = loc_eng.team_button
            self.text_exit = loc_eng.exit_button
            self.text_welcome = loc_eng.greetings
            self.text_subtitle = loc_eng.subtile_team
        elif maj_cfg.language == 1:
            self.title_name = loc_ru.team_button
            self.text_exit = loc_ru.exit_button
            self.text_welcome = loc_ru.greetings
            self.text_subtitle = loc_ru.subtile_team
        else:
            self.title_name = loc_sp.team_button
            self.text_exit = loc_sp.exit_button
            self.text_welcome = loc_sp.greetings
            self.text_subtitle = loc_sp.subtile_team
        
        self.iconbitmap("icon.ico")
        self.geometry(maj_cfg.window_size)
        self.minsize(maj_cfg.min_window_size_x, maj_cfg.min_window_size_y)
        self.title(f"FortPulse {self.title_name}")
        
        self.bg_main = getattr(mcfg, "dark_main", "#121212")
        self.bg_panel = getattr(mcfg, "lower_color", "#1E1E1E")
        
        self.configure(fg_color=self.bg_main)
        
        self.player_elo = st_cfg.ELO
        
        # Нижняя панель
        self.footer = ctk.CTkFrame(self, fg_color=self.bg_panel, corner_radius=0)
        self.footer.place(relx=0.0, rely=0.92, relwidth=1.0, relheight=0.08)

        ctk.CTkFrame(self.footer, height=1, fg_color="#2D2D30").place(
            relx=0.0, rely=0.0, relwidth=1.0
        )
        
        self.button_exit = ctk.CTkButton(
            self.footer,
            text=self.text_exit,
            width=110,
            height=34,
            corner_radius=8,
            font=("Segoe UI", 13, "bold"),
            fg_color="#C0392B",
            hover_color="#922B21",
            command=self.destroy,
        )
        self.button_exit.place(relx=1.0, x=-25, rely=0.5, anchor="e")
        
        self.sidebar = ctk.CTkFrame(self, fg_color=self.bg_panel, corner_radius=0)
        self.sidebar.place(relx=0.0, rely=0.0, relwidth=0.12, relheight=0.92)

        icon_logo = ctk.CTkImage(
            light_image=Image.open("logo.png"),
            dark_image=Image.open("logo.png"),
            size=(70, 70),
        )
        self.label_logo = ctk.CTkLabel(self, text="", image=icon_logo)
        self.label_logo.place(x=25, y=15)
    
        self.sidebar_buttons = []
        
        
        # --- 3. ОСНОВНАЯ ОБЛАСТЬ
        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.place(relx=0.12, rely=0.0, relwidth=0.88, relheight=0.92)

        self.label_welcome = ctk.CTkLabel(
            self.content,
            text=self.text_welcome,
            font=("Segoe UI", 34, "bold"),
            text_color="#FFFFFF",
        )
        self.label_welcome.place(x=30, y=25)
        
        self.label_subtitle = ctk.CTkLabel(
            self.content,
            text=self.text_subtitle,
            font=("Segoe UI", 14),
            text_color="#A0A0A0",
        )
        self.label_subtitle.place(x=30, y=70)
        


if __name__ == "__main__":
    app = App()
    app.mainloop()