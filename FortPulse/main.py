import json
import os
from PIL import Image

import customtkinter as ctk

import main_config as mcfg
import major_config as maj_cfg
import statistic_config as st_cfg

import ranks as ranks
from ranks import get_rank

import localization_English as loc_eng
import localization_Ru as loc_ru
import localization_Span as loc_sp

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

USER_CONFIG_FILE = "user_config.json"


class App(ctk.CTk):

  def __init__(self):
    super().__init__()

    self.bg_main = getattr(mcfg, "dark_main", "#121212")
    self.bg_panel = getattr(mcfg, "lower_color", "#1E1E1E")
    self.bg_card = "#252526"
    self.accent_color = "#3B8ED0"

    self.iconbitmap("icon.ico")

    self.language = (
        maj_cfg.language
    )  # 0 - английский, 1 - русский, 2 - испанский

    # Загрузка ника из JSON
    self.nickname = self.load_nickname()
    self.player_elo = st_cfg.ELO

    # Настройка цвета полосы в карте
    bar_colors = [
        getattr(mcfg, f"color_bar_{i}", self.accent_color) for i in range(10)
    ]
    self.color_bar = bar_colors[0]

    for pointer in range(8, -1, -1):
      item = (
          ranks.RANKS(pointer)
          if callable(ranks.RANKS)
          else ranks.RANKS[pointer]
      )
      # Если элемент — кортеж (или список), берём из него первое значение [0]
      threshold = item[0] if isinstance(item, (tuple, list)) else item

      if self.player_elo >= threshold:
        self.color_bar = mcfg.COLOR_BAR[pointer + 1]
        break

            


    self.title(getattr(mcfg, "title_name", "FortPulse"))
    self.geometry(maj_cfg.window_size)
    self.minsize(maj_cfg.min_window_size_x, maj_cfg.min_window_size_y)
    self.configure(fg_color=self.bg_main)
    
    self.language_menu = ["English", "Russian", "Spanish"]
    self.localization()

    # --- 1. БОКОВАЯ ПАНЕЛЬ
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
    
    for i, item in enumerate([self.text_profile, self.text_statistics, self.text_team]):
      buttons = ctk.CTkButton(
          self.sidebar,
          text=item,
          height=36,
          fg_color="transparent",
          hover_color="#2D2D30",
          font=("Segoe UI", 12),
      )
      buttons.place(relx=0.5, y=95 + i * 48, relwidth=0.85, anchor="n")
      self.sidebar_buttons.append(buttons)

    # --- 2. НИЖНЯЯ ПАНЕЛЬ
    self.footer = ctk.CTkFrame(self, fg_color=self.bg_panel, corner_radius=0)
    self.footer.place(relx=0.0, rely=0.92, relwidth=1.0, relheight=0.08)

    ctk.CTkFrame(self.footer, height=1, fg_color="#2D2D30").place(
        relx=0.0, rely=0.0, relwidth=1.0
    )

    self.offline = ctk.CTkLabel(
        self.footer,
        text=self.online_text,
        font=("Segoe UI", 16),
        text_color="#2ECC71",
    )
    self.offline.place(x=25, rely=0.5, anchor="w")
    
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

    # --- 4. КАРТОЧКА ПРОФИЛЯ
    self.profile_card = ctk.CTkFrame(
        self.content,
        height=190,
        fg_color=self.bg_card,
        corner_radius=16,
        border_width=1,
        border_color="#333333",
    )
    self.profile_card.place(x=30, y=115, relwidth=0.93)

    # Никнейм игрока (теперь берется из self.nickname, а не захардкожен)
    self.label_nickname = ctk.CTkLabel(
        self.profile_card,
        text=self.nickname,
        font=("Segoe UI", 22, "bold"),
        text_color="#FFFFFF",
    )
    self.label_nickname.place(x=180, y=30)

    # Кнопка быстрой смены ника в правом верхнем углу карточки
    self.btn_edit_nick = ctk.CTkButton(
        self.profile_card,
        text=self.text_nik,
        width=120,
        height=28,
        corner_radius=6,
        font=("Segoe UI", 12),
        fg_color="#333337",
        hover_color="#45454A",
        command=self.open_nickname_dialog,
    )
    self.btn_edit_nick.place(relx=0.96, y=30, anchor="ne")

    self.label_rank = ctk.CTkLabel(
        self.profile_card,
        text=f"{self.text_rank}: I ({self.player_elo} ELO)",
        font=("Segoe UI", 14),
        text_color="#B0B0B0",
    )
    self.label_rank.place(x=180, y=65)

    # Прогресс-бар
    self.progress = ctk.CTkProgressBar(
        self.profile_card,
        height=10,
        corner_radius=5,
        progress_color=self.color_bar,
        fg_color=self.color_bar,
    )
    self.progress.set(1)
    self.progress.place(x=180, y=110, relwidth=0.73)

    # Аватарка
    icon_avatar = ctk.CTkImage(
        light_image=Image.open("icon_avatar.png"),
        dark_image=Image.open("icon_avatar.png"),
        size=(130, 130),
    )
    self.label_avatar = ctk.CTkLabel(self.profile_card, text="", image=icon_avatar)
    self.label_avatar.place(x=25, y=30)

    # Иконка уровня
    icon_lvl = ctk.CTkImage(
        light_image=Image.open(mcfg.icon_path),
        dark_image=Image.open(mcfg.icon_path),
        size=(48, 48),
    )
    self.label_lvl = ctk.CTkLabel(self.profile_card, text="", image=icon_lvl)
    self.label_lvl.place(x=180, y=130)

    # Тестовая кнопка
    self.btn_test = ctk.CTkButton(
        self.content,
        text="Тест: +350 ELO",
        fg_color=self.accent_color,
        command=lambda: self.update_elo(self.player_elo + 350),
    )
    self.btn_test.place(x=30, y=325)

    # Кнопка выбора языка
    self.lang_option_menu = ctk.CTkOptionMenu(
        self.content,
        values=self.language_menu,
        command=self.localization,
        fg_color=self.bg_card,
        button_color=self.accent_color,
        button_hover_color="#2A6F9E"
    )
    self.lang_option_menu.set(self.language_menu[self.language])
    self.lang_option_menu.place(x=200, y=325)

  # --- НОВЫЕ МЕТОДЫ ДЛЯ РАБОТЫ С НИКОМ ---
  def load_nickname(self):
    """Читает ник из user_config.json. Если файла нет или он сломан — создает дефолтный."""
    if os.path.exists(USER_CONFIG_FILE):
      try:
        with open(USER_CONFIG_FILE, "r", encoding="utf-8") as f:
          data = json.load(f)
          if data.get("nickname"):
            return data["nickname"]
      except (json.JSONDecodeError, OSError):
        pass

    self.save_nickname("Player #0001")
    return "Player #0001"

  def save_nickname(self, new_nick):
    """Сохраняет ник в JSON-файл."""
    with open(USER_CONFIG_FILE, "w", encoding="utf-8") as f:
      json.dump({"nickname": new_nick}, f, indent=4, ensure_ascii=False)

  def open_nickname_dialog(self):
    """Открывает стильное темное окно ввода нового ника."""
    dialog = ctk.CTkInputDialog(
        text=self.dialog_nik, title="Смена профиля"
    )
    new_nick = dialog.get_input()

    # Проверяем, что игрок не нажал "Отмена" и не ввел пустую строку
    if new_nick and new_nick.strip():
      self.nickname = new_nick.strip()
      self.save_nickname(self.nickname)
      self.label_nickname.configure(text=self.nickname)
      # Здесь в будущем можно сразу вызвать функцию загрузки статистики по self.nickname!

  def update_elo(self, new_elo):
    """Меняет ЭЛО, обновляет подпись ранга и перерисовывает иконку уровня."""
    self.player_elo = max(0, new_elo)
    rank_name, new_icon_path = get_rank(self.player_elo)

    mcfg.icon_path = new_icon_path
    new_icon = ctk.CTkImage(
        light_image=Image.open(new_icon_path),
        dark_image=Image.open(new_icon_path),
        size=(48, 48),
    )
    self.label_lvl.configure(image=new_icon)
    self.label_rank.configure(
        text=f"{self.text_rank}: {rank_name} ({self.player_elo} ELO)"
    )

  def localization(self, choice=None):
    if choice is not None:
      self.language = self.language_menu.index(choice)
      maj_cfg.language = self.language

    if maj_cfg.language == 0:
      self.text_exit = loc_eng.exit_button
      self.text_profile = loc_eng.profile
      self.text_statistics = loc_eng.statistics
      self.text_settings = loc_eng.settings
      self.text_welcome = loc_eng.greetings
      self.text_subtitle = loc_eng.subtitle
      self.text_nik = loc_eng.changing_nickname
      self.text_rank = loc_eng.current_rank
      self.text_offline = loc_eng.offline
      self.text_team = loc_eng.team_button
      self.dialog_nik = loc_eng.dialog_nik
      if maj_cfg.online == 0:
          self.online_text = "● Offline"
      elif maj_cfg.online == 1:
          self.online_text = "● Online"
    elif maj_cfg.language == 1:
      self.text_exit = loc_ru.exit_button
      self.text_profile = loc_ru.profile
      self.text_statistics = loc_ru.statistics
      self.text_settings = loc_ru.settings
      self.text_welcome = loc_ru.greetings
      self.text_subtitle = loc_ru.subtitle
      self.text_nik = loc_ru.changing_nickname
      self.text_rank = loc_ru.current_rank
      self.text_offline = loc_ru.offline
      self.text_team = loc_ru.team_button
      self.dialog_nik = loc_eng.dialog_nik
      if maj_cfg.online == 0:
          self.online_text = "● Офлайн"
      elif maj_cfg.online == 1:
          self.online_text = "● Онлайн"
    else:
      self.text_exit = loc_sp.exit_button
      self.text_profile = loc_sp.profile
      self.text_statistics = loc_sp.statistics
      self.text_settings = loc_sp.settings
      self.text_welcome = loc_sp.greetings
      self.text_subtitle = loc_sp.subtitle
      self.text_nik = loc_sp.changing_nickname
      self.text_rank = loc_sp.current_rank
      self.text_offline = loc_sp.offline
      self.text_team = loc_sp.team_button
      self.dialog_nik = loc_eng.dialog_nik
      if maj_cfg.online == 0:
          self.online_text = "● Desconectado"
      elif maj_cfg.online == 1:
          self.online_text = "● En línea"

    if choice is not None:
      self.button_exit.configure(text=self.text_exit)
      self.btn_edit_nick.configure(text=self.text_nik)
      self.label_rank.configure(text=f"{self.text_rank}: I ({self.player_elo} ELO)")
      self.label_welcome.configure(text=self.text_welcome)
      self.label_subtitle.configure(text=self.text_subtitle)
      self.offline.configure(text=self.text_offline)
      for btn, text in zip(self.sidebar_buttons, [self.text_profile, self.text_statistics, self.text_settings]):
          btn.configure(text=text)


if __name__ == "__main__":
  app = App()
  app.mainloop()
