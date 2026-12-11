from PIL import Image
import customtkinter as ctk
import main_config as mcfg
import major_config as maj_cfg
from ranks import get_rank
import statistic_config as st_cfg
from pathlib import Path
import json

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ProfileWindow(ctk.CTkToplevel):

  def __init__(self, master=None, player_elo=None):
    super().__init__(master)

    # Используем те же цвета, что и в основном окне
    self.bg_main = getattr(mcfg, "dark_main", "#121212")
    self.bg_panel = getattr(mcfg, "lower_color", "#1E1E1E")
    self.bg_card = "#252526"
    self.accent_color = maj_cfg.accent_color
    
    config_path = Path(__file__).parent / "user_config.json"
    with open(config_path, "r", encoding="utf-8") as file:
      config = json.load(file)

    # Приравниваем внутреннюю переменную A к значению nikmame
    self.nik = config["nickname"]

    # Берем актуальное ЭЛО из главного окна или из конфига
    self.player_elo = player_elo if player_elo is not None else st_cfg.ELO
    self.rank_name, self.icon_path = get_rank(self.player_elo)
    
    if maj_cfg.online == True:
        self.online = True
    elif maj_cfg.online == False:
        self.online = False
    else:
        self.online = False
    
    # Локализация
    if maj_cfg.language == 0: # Английский
        title = "profile"
        self.avatar = "[avatar]"
        self.exit = "Exit"
        matches = "Matches played"
        KD = "Average K/D"
        favorite_mode = "Favorite mode"
        for_current_season = "For the current season"
        kill_dead = "Kill/Dead"
        region = "Region"
        self.note = "Enter a status or a note about yourself..."
        
        if self.online == True:
            online_text = "Online"
        elif self.online == False:
            online_text = "Offline"
        else:
            online_text = "Offline"
              
    elif maj_cfg.language == 1: # Русский
        title = "профиль"
        self.avatar = "[аватарка]"
        self.exit = "Выход"
        matches = "Сыграно матчей"
        KD = "Средний K/D"
        favorite_mode = "Любимый режим"
        for_current_season = "За текущий сезон"
        kill_dead = "Убийства/Смерти"
        region = "Регион"
        self.note = "Введите статус или заметку о себе..."
        
        if self.online == True:
            self.online_text = "Online"
        elif self.online == False:
            self.online_text = "Offline"
        else:
            self.online_text = "Offline"
        
    else: # Испанский
        title = "perfil"
        self.avatar = "[avatar]"
        self.exit = "Salida"
        matches = "Partidos jugados"
        KD = "K/D promedio"
        favorite_mode = "Modo favorito"
        for_current_season = "Para la temporada actual"
        kill_dead = "Bajas / Muertes"
        region = "Región"
        self.note = "Introduce un estado o una nota sobre ti..."
        
        if self.online == True:
            self.online_text = "En línea"
        elif self.online == False:
            self.online_text = "Desconectado"
        else:
            self.online_text = "Desconectado"
        
        
    

    self.title(
        f"FortPulse - {title}"
    )
    self.geometry(maj_cfg.window_size)
    self.minsize(maj_cfg.min_window_size_x, maj_cfg.min_window_size_y)
    self.configure(fg_color=self.bg_main)
    
    self.iconbitmap("icon.ico")

    # Окно поверх основного
    self.grab_set()

    # Верхняя шапка
    self.header_card = ctk.CTkFrame(
        self,
        height=170,
        fg_color=self.bg_card,
        corner_radius=16,
        border_width=1,
        border_color="#333333",
    )
    self.header_card.place(relx=0.04, y=25, relwidth=0.92)

    # Аватарка
    try:
      avatar_img = ctk.CTkImage(
          light_image=Image.open("icon_avatar.png"),
          dark_image=Image.open("icon_avatar.png"),
          size=(120, 120),
      )
      ctk.CTkLabel(self.header_card, text="", image=avatar_img).place(
          x=25, y=25
      )
    except Exception:
      ctk.CTkLabel(
          self.header_card,
          text=self.avatar,
          width=120,
          height=120,
          fg_color="#18181A",
          corner_radius=12,
      ).place(x=25, y=25)

    # Ник и статус
    ctk.CTkLabel(
        self.header_card,
        text=self.nik,
        font=("Segoe UI", 24, "bold"),
        text_color="#FFFFFF",
    ).place(x=165, y=25)

    ctk.CTkLabel(
        self.header_card,
        text=f"● {online_text} • {region}: {st_cfg.region}",
        font=("Segoe UI", 13),
        text_color="#2ECC71",
    ).place(x=165, y=62)



    # Текущий ранг
    try:
      rank_img = ctk.CTkImage(
          light_image=Image.open(self.icon_path),
          dark_image=Image.open(self.icon_path),
          size=(64, 64),
      )
      ctk.CTkLabel(self.header_card, text="", image=rank_img).place(
          relx=0.95, y=25, anchor="ne"
      )
    except Exception:
      pass

    ctk.CTkLabel(
        self.header_card,
        text=f"{self.rank_name}",
        font=("Segoe UI", 16, "bold"),
        text_color="#FFFFFF",
    ).place(relx=0.95, y=98, anchor="ne")

    ctk.CTkLabel(
        self.header_card,
        text=f"{self.player_elo} ELO",
        font=("Segoe UI", 13),
        text_color=self.accent_color,
    ).place(relx=0.95, y=124, anchor="ne")

    # Карточка статистики
    stats_data = [
        (f"{matches}", st_cfg.matches, for_current_season),
        (f"Winrate", st_cfg.Winrate, "+2.1% за неделю"),
        (f"{KD}", st_cfg.KD, kill_dead),
        (f"{favorite_mode}", "Рейтинговый 5x5", "89 матчей сыграно"),
    ]

    for i, (title, value, sub) in enumerate(stats_data):
      col = i % 2
      row = i // 2
      card = ctk.CTkFrame(
          self,
          height=110,
          fg_color=self.bg_card,
          corner_radius=14,
          border_width=1,
          border_color="#333333",
      )
      card.place(
          relx=0.04 + col * 0.47, y=215 + row * 125, relwidth=0.45
      )

      ctk.CTkLabel(
          card,
          text=title,
          font=("Segoe UI", 13),
          text_color="#A0A0A0",
      ).place(x=20, y=15)

      ctk.CTkLabel(
          card,
          text=value,
          font=("Segoe UI", 24, "bold"),
          text_color="#FFFFFF",
      ).place(x=20, y=42)

      ctk.CTkLabel(
          card,
          text=sub,
          font=("Segoe UI", 11),
          text_color="#707070",
      ).place(x=20, y=78)

    # --- 3. НИЖНЯЯ ПАНЕЛЬ ---
    self.footer = ctk.CTkFrame(self, fg_color=self.bg_panel, corner_radius=0)
    self.footer.place(relx=0.0, rely=0.89, relwidth=1.0, relheight=0.11)

    ctk.CTkFrame(self.footer, height=1, fg_color="#2D2D30").place(
        relx=0.0, rely=0.0, relwidth=1.0
    )

    self.btn_close = ctk.CTkButton(
        self.footer,
        text=self.exit,
        width=140,
        height=34,
        corner_radius=8,
        font=("Segoe UI", 17, "bold"),
        fg_color=self.accent_color,
        hover_color=maj_cfg.accent_color_hover,
        command=self.destroy,
    )
    self.btn_close.place(relx=0.96, rely=0.5, anchor="e")


if __name__ == "__main__":
  root = ctk.CTk()
  root.withdraw()  # Скрытие корневого окна
  profile = ProfileWindow(master=root)
  profile.protocol("WM_DELETE_WINDOW", root.destroy)
  root.mainloop()
