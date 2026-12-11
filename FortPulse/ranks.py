import main_config as mcfg

# Уровень: (минимальное ЭЛО, название ранга)
RANKS = {
    1: (0, "I"),
    2: (400, "II"),
    3: (700, "III"),
    4: (900, "IV"),
    5: (1100, "V"),
    6: (1300, "VI"),
    7: (1500, "VII"),
    8: (1700, "II"),
    9: (1900, "XI"),
    10: (2100, "X")
}


def get_rank(elo):
  current_lvl = 1
  current_name = "Бронза I"

  for lvl, (min_elo, name) in RANKS.items():
    if elo >= min_elo:
      current_lvl = lvl
      current_name = name

  icon_path = str(mcfg.RANKS_DIR / f"Rank_{current_lvl}.png")
  return current_name, icon_path