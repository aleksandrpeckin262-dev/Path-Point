from pathlib import Path

title_name = "FortPulse"

# --- ЦВЕТА ---
dark_main = "#121212"
lower_color = "#1E1E1E"
bg_card = "#252526"
accent_color = "#3B8ED0"
border_color = "#333333"
separator_color = "#2D2D30"
hover_nav_color = "#2D2D30"
progress_bg_color = "#18181A"

text_primary = "#FFFFFF"
text_secondary = "#B0B0B0"
text_muted = "#A0A0A0"
text_dark_muted = "#808080"
status_active_color = "#2ECC71"

btn_exit_fg = "#C0392B"
btn_exit_hover = "#922B21"

COLOR_BAR = {
    0: "#292929", # 1
    1: "#1F911D", # 2
    2: "#198017", # 3
    3: "#146913", # 4
    4: "#C4BD25", # 5
    5: "#C4B725", # 6
    6: "#C4AF25", # 7
    7: "#C97D22", # 8
    8: "#C97D22", # 9
    9: "#BA1818", # 10
}

# --- ШРИФТЫ ---
font_family = "Segoe UI"
font_logo = (font_family, 28, "bold")
font_title = (font_family, 34, "bold")
font_subtitle = (font_family, 14)
font_nick = (font_family, 22, "bold")
font_rank = (font_family, 14)
font_xp = (font_family, 12)
font_nav = (font_family, 12)
font_status = (font_family, 12)
font_btn_exit = (font_family, 13, "bold")

# --- ПРОПОРЦИИ И РАЗМЕРЫ ---
sidebar_relwidth = 0.12
main_relheight = 0.92
footer_relheight = 0.08
content_relwidth = 0.88

nav_items = ["Профиль", "Статистика", "Настройки"]
nav_btn_height = 36
nav_btn_relwidth = 0.85
nav_start_y = 95
nav_step_y = 48
logo_y = 25

footer_status_x = 25
footer_exit_width = 110
footer_exit_height = 34
footer_exit_radius = 8
footer_exit_pad_x = -25

content_pad_x = 30
title_y = 25
subtitle_y = 70

card_y = 115
card_height = 190
card_relwidth = 0.93
card_radius = 16
card_border_width = 1

card_text_x = 180
nick_y = 30
rank_y = 65

progress_y = 110
progress_height = 10
progress_radius = 5
progress_relwidth = 0.73
default_xp_progress = 0.35

xp_relx = 0.96
xp_y = 130

# --- ИЗОБРАЖЕНИЯ ---
avatar_path = "icon_avatar.png"
avatar_size = (130, 130)
avatar_x = 25
avatar_y = 30

lvl_path = "icon_lvl_1.png"
lvl_size = (48, 48)
lvl_x = 115
lvl_y = 120

BASE_DIR = Path(__file__).resolve().parent
RANKS_DIR = BASE_DIR / "Assets" / "Ranks"
icon_path = str(RANKS_DIR / "Rank_1.png")