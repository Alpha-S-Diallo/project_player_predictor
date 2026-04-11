from team import Team
from players_class import Player


# 6 prem teams




 
# ── FC BARCELONA ──────────────────────────────────────────────────────────────
# OVR ratings (official FC 26 EA.com / SoFIFA Apr 2026):
#   Raphinha 89, Pedri 89, Lamine Yamal 89, Lewandowski 88, Koundé 87,
#   Ter Stegen 86 (injured), Frenkie de Jong 87, Dani Olmo 85,
#   Szczesny 84, Joan Garcia 83, Gavi 83, Ferran Torres 83, Balde 83,
#   Araujo 83, Pau Cubarsí 83, Rashford 81 (loan), Fermín 80,
#   Christensen 80, Marc Casadó 79, Eric García 79, João Cancelo 84,
#   Gerard Martín 74, Marc Bernal 73, Roony Bardghji 69
# Attribute stats (PAC / SHO / PAS / DRI / DEF / PHY) from ea.com
 
barcelona = Team("Barcelona")
 
# Goalkeepers
barcelona.add_player(Player("Ter Stegen",     "GK", "Barcelona", 15, 68, 14, 75, 22, 35))  # 86 OVR, injured all season
barcelona.add_player(Player("Szczesny",       "GK", "Barcelona", 14, 58, 13, 75, 20, 34))  # 84 OVR
barcelona.add_player(Player("Joan Garcia",    "GK", "Barcelona", 14, 55, 14, 72, 20, 32))  # 83 OVR
 
# Defenders
barcelona.add_player(Player("Koundé",         "RB", "Barcelona", 58, 76, 82, 76, 78, 86))  # 87 OVR
barcelona.add_player(Player("João Cancelo",   "RB", "Barcelona", 65, 78, 76, 72, 78, 82))  # 84 OVR
barcelona.add_player(Player("Araujo",         "CB", "Barcelona", 32, 65, 85, 84, 60, 78))  # 83 OVR
barcelona.add_player(Player("Pau Cubarsí",    "CB", "Barcelona", 28, 70, 83, 75, 62, 66))  # 83 OVR
barcelona.add_player(Player("Eric García",    "CB", "Barcelona", 22, 68, 80, 70, 58, 60))  # 79 OVR
barcelona.add_player(Player("Christensen",    "CB", "Barcelona", 28, 70, 80, 76, 58, 62))  # 80 OVR
barcelona.add_player(Player("Iñigo Martínez", "CB", "Barcelona", 22, 64, 82, 82, 52, 60))  # ~78 OVR
barcelona.add_player(Player("Baldé",          "LB", "Barcelona", 52, 70, 78, 72, 76, 87))  # 83 OVR
barcelona.add_player(Player("Gerard Martín",  "LB", "Barcelona", 45, 64, 72, 68, 66, 76))  # 74 OVR

print(barcelona.get_players_by_position("GK"))
 
# Midfielders
barcelona.add_player(Player("Pedri",          "CM", "Barcelona", 73, 85, 78, 77, 91, 77))  # 89 OVR — ea.com confirmed
barcelona.add_player(Player("Frenkie de Jong","CDM","Barcelona", 68, 84, 76, 78, 86, 72))  # 87 OVR
barcelona.add_player(Player("Gavi",           "CM", "Barcelona", 65, 82, 65, 74, 84, 74))  # 83 OVR
barcelona.add_player(Player("Dani Olmo",      "CAM","Barcelona", 80, 85, 55, 72, 85, 77))  # 85 OVR
barcelona.add_player(Player("Fermín López",   "CM", "Barcelona", 72, 76, 58, 72, 78, 74))  # 80 OVR
barcelona.add_player(Player("Marc Casadó",    "CDM","Barcelona", 45, 74, 75, 72, 70, 68))  # 79 OVR
barcelona.add_player(Player("Marc Bernal",    "CDM","Barcelona", 42, 66, 68, 68, 68, 68))  # 73 OVR
 
# Forwards
barcelona.add_player(Player("Raphinha",       "LW", "Barcelona", 84, 85, 53, 75, 87, 91))  # 89 OVR — ea.com confirmed
barcelona.add_player(Player("Lamine Yamal",   "RW", "Barcelona", 81, 86, 23, 53, 90, 85))  # 89 OVR — ea.com confirmed
barcelona.add_player(Player("Lewandowski",    "ST", "Barcelona", 89, 79, 44, 84, 85, 74))  # 88 OVR — ea.com confirmed
barcelona.add_player(Player("Ferran Torres",  "LW", "Barcelona", 78, 72, 38, 70, 80, 84))  # 83 OVR
barcelona.add_player(Player("Rashford",       "LW", "Barcelona", 78, 72, 42, 74, 80, 84))  # 81 OVR (loan from Man Utd)
barcelona.add_player(Player("Roony Bardghji", "RW", "Barcelona", 65, 68, 30, 60, 76, 80))  # 69 OVR
 
 
# ── REAL MADRID ───────────────────────────────────────────────────────────────
real_madrid = Team("Real Madrid")
real_madrid.add_player(Player("Courtois",         "GK", "Real Madrid", 14, 58, 14, 80, 22, 38))  # 88 OVR
real_madrid.add_player(Player("T. Alexander-Arnold","RB","Real Madrid", 68, 88, 68, 72, 78, 78)) # 88 OVR
real_madrid.add_player(Player("Rüdiger",           "CB", "Real Madrid", 30, 65, 87, 88, 52, 74)) # 86 OVR
real_madrid.add_player(Player("Éder Militão",      "CB", "Real Madrid", 28, 64, 84, 82, 52, 80)) # 85 OVR
real_madrid.add_player(Player("D. Huijsen",        "CB", "Real Madrid", 30, 66, 82, 80, 55, 76)) # 83 OVR
real_madrid.add_player(Player("F. Mendy",          "LB", "Real Madrid", 45, 66, 79, 78, 68, 84)) # 83 OVR
real_madrid.add_player(Player("Álvaro Carreras",   "LB", "Real Madrid", 48, 68, 78, 75, 70, 82)) # 82 OVR
real_madrid.add_player(Player("Tchouaméni",        "CDM","Real Madrid", 55, 72, 82, 84, 70, 72)) # 85 OVR
real_madrid.add_player(Player("Camavinga",         "CM", "Real Madrid", 60, 75, 72, 78, 78, 80)) # 84 OVR
real_madrid.add_player(Player("Valverde",          "CM", "Real Madrid", 84, 80, 83, 85, 84, 88)) # 89 OVR
real_madrid.add_player(Player("Bellingham",        "CM", "Real Madrid", 85, 84, 74, 84, 87, 79)) # 90 OVR
real_madrid.add_player(Player("Güler",             "CAM","Real Madrid", 78, 82, 42, 68, 84, 74)) # 82 OVR
real_madrid.add_player(Player("Brahim Díaz",       "CAM","Real Madrid", 72, 76, 38, 62, 82, 78)) # 80 OVR
real_madrid.add_player(Player("Vini Jr.",          "LW", "Real Madrid", 83, 76, 38, 75, 91, 95)) # 89 OVR
real_madrid.add_player(Player("Rodrygo",           "RW", "Real Madrid", 80, 78, 38, 68, 84, 86)) # 85 OVR
real_madrid.add_player(Player("Mbappé",            "ST", "Real Madrid", 90, 80, 36, 78, 92, 97)) # 91 OVR
real_madrid.add_player(Player("Endrick",           "ST", "Real Madrid", 76, 64, 32, 76, 74, 82)) # 78 OVR
real_madrid.add_player(Player("Lunin",             "GK", "Real Madrid", 13, 52, 13, 72, 20, 30)) # 79 OVR
 
 
# ── ATLÉTICO MADRID ──────────────────────────────────────────────────────────
atletico = Team("Atletico Madrid")
atletico.add_player(Player("Oblak",           "GK", "Atletico Madrid", 14, 58, 14, 82, 20, 30))  # 88 OVR
atletico.add_player(Player("Marcos Llorente", "RB", "Atletico Madrid", 62, 75, 74, 78, 74, 84))  # 83 OVR
atletico.add_player(Player("Giménez",         "CB", "Atletico Madrid", 28, 65, 84, 84, 50, 72))  # 84 OVR
atletico.add_player(Player("Le Normand",      "CB", "Atletico Madrid", 26, 64, 82, 82, 50, 68))  # 83 OVR
atletico.add_player(Player("D. Hancko",       "CB", "Atletico Madrid", 45, 72, 83, 78, 68, 78))  # 83 OVR
atletico.add_player(Player("Ruggeri",         "LB", "Atletico Madrid", 45, 65, 74, 72, 66, 78))  # 80 OVR
atletico.add_player(Player("Koke",            "CM", "Atletico Madrid", 60, 82, 68, 72, 78, 68))  # 82 OVR
atletico.add_player(Player("Pablo Barrios",   "CM", "Atletico Madrid", 62, 78, 72, 76, 78, 74))  # 82 OVR
atletico.add_player(Player("Johnny Cardoso",  "CDM","Atletico Madrid", 50, 72, 76, 78, 68, 70))  # 79 OVR
atletico.add_player(Player("T. Almada",       "CAM","Atletico Madrid", 68, 76, 52, 68, 78, 76))  # 79 OVR
atletico.add_player(Player("Álex Baena",      "LW", "Atletico Madrid", 72, 78, 38, 66, 82, 84))  # 83 OVR
atletico.add_player(Player("Giuliano Simeone","RW", "Atletico Madrid", 68, 68, 42, 70, 76, 84))  # 77 OVR
atletico.add_player(Player("A. Lookman",      "RW", "Atletico Madrid", 80, 74, 38, 70, 84, 86))  # 85 OVR
atletico.add_player(Player("Griezmann",       "CAM","Atletico Madrid", 84, 82, 52, 74, 84, 76))  # 86 OVR
atletico.add_player(Player("J. Alvarez",      "ST", "Atletico Madrid", 84, 78, 48, 80, 82, 80))  # 85 OVR
atletico.add_player(Player("A. Sørloth",      "ST", "Atletico Madrid", 82, 65, 40, 82, 72, 76))  # 81 OVR
 
 
# ── LIVERPOOL ─────────────────────────────────────────────────────────────────
liverpool = Team("Liverpool")
liverpool.add_player(Player("Alisson",        "GK", "Liverpool", 14, 65, 15, 78, 22, 40))  # 89 OVR
liverpool.add_player(Player("Mamardashvili",  "GK", "Liverpool", 13, 58, 13, 78, 20, 35))  # 84 OVR
liverpool.add_player(Player("Frimpong",       "RB", "Liverpool", 68, 72, 70, 74, 76, 94))  # 83 OVR
liverpool.add_player(Player("Quansah",        "CB", "Liverpool", 25, 60, 78, 78, 50, 76))  # 78 OVR
liverpool.add_player(Player("Van Dijk",       "CB", "Liverpool", 30, 72, 90, 87, 58, 72))  # 90 OVR
liverpool.add_player(Player("Ibou Konaté",    "CB", "Liverpool", 28, 62, 82, 82, 52, 82))  # 84 OVR
liverpool.add_player(Player("Kerkez",         "LB", "Liverpool", 50, 68, 76, 74, 70, 87))  # 82 OVR
liverpool.add_player(Player("Szoboszlai",     "CM", "Liverpool", 75, 82, 62, 78, 82, 78))  # 84 OVR
liverpool.add_player(Player("Mac Allister",   "CM", "Liverpool", 68, 83, 68, 75, 80, 70))  # 84 OVR
liverpool.add_player(Player("Gravenberch",    "CM", "Liverpool", 65, 78, 70, 80, 76, 76))  # 83 OVR
liverpool.add_player(Player("F. Wirtz",       "CAM","Liverpool", 82, 88, 55, 72, 88, 80))  # 89 OVR
liverpool.add_player(Player("Salah",          "RW", "Liverpool", 88, 82, 45, 72, 88, 89))  # 91 OVR
liverpool.add_player(Player("Gakpo",          "LW", "Liverpool", 80, 76, 42, 74, 82, 83))  # 83 OVR
liverpool.add_player(Player("Díaz",           "LW", "Liverpool", 76, 72, 40, 72, 82, 86))  # 82 OVR
liverpool.add_player(Player("Ekitike",        "ST", "Liverpool", 82, 68, 35, 78, 80, 86))  # 83 OVR
liverpool.add_player(Player("Núñez",          "ST", "Liverpool", 82, 66, 38, 80, 78, 88))  # 83 OVR
 
 
# ── ARSENAL ───────────────────────────────────────────────────────────────────
arsenal = Team("Arsenal")
arsenal.add_player(Player("David Raya",       "GK", "Arsenal", 14, 62, 15, 74, 22, 38))  # 86 OVR
arsenal.add_player(Player("Timber",           "RB", "Arsenal", 58, 72, 80, 74, 72, 80))  # 83 OVR
arsenal.add_player(Player("Ben White",        "RB", "Arsenal", 55, 70, 78, 72, 70, 78))  # 81 OVR
arsenal.add_player(Player("Saliba",           "CB", "Arsenal", 25, 68, 88, 82, 52, 78))  # 88 OVR
arsenal.add_player(Player("Gabriel",          "CB", "Arsenal", 28, 66, 89, 84, 52, 64))  # 86 OVR
arsenal.add_player(Player("Hincapié",         "LB", "Arsenal", 48, 70, 80, 76, 68, 80))  # 82 OVR
arsenal.add_player(Player("Calafiori",        "LB", "Arsenal", 55, 72, 78, 74, 70, 74))  # 81 OVR
arsenal.add_player(Player("Declan Rice",      "CDM","Arsenal", 65, 82, 84, 85, 78, 72))  # 87 OVR
arsenal.add_player(Player("Zubimendi",        "CDM","Arsenal", 60, 82, 82, 78, 76, 70))  # 84 OVR
arsenal.add_player(Player("Ødegaard",         "CAM","Arsenal", 80, 90, 60, 68, 88, 74))  # 87 OVR
arsenal.add_player(Player("E. Eze",           "CAM","Arsenal", 78, 82, 55, 70, 84, 78))  # 85 OVR
arsenal.add_player(Player("Merino",           "CM", "Arsenal", 68, 78, 72, 78, 74, 68))  # 82 OVR
arsenal.add_player(Player("Saka",             "RW", "Arsenal", 80, 83, 55, 70, 86, 82))  # 87 OVR
arsenal.add_player(Player("Martinelli",       "LW", "Arsenal", 76, 72, 42, 72, 82, 86))  # 83 OVR
arsenal.add_player(Player("Trossard",         "LW", "Arsenal", 74, 76, 48, 68, 80, 78))  # 82 OVR
arsenal.add_player(Player("Gyökeres",         "ST", "Arsenal", 88, 72, 40, 82, 80, 82))  # 87 OVR
arsenal.add_player(Player("Havertz",          "ST", "Arsenal", 78, 74, 55, 76, 76, 72))  # 83 OVR
 
 
# ── MANCHESTER CITY ───────────────────────────────────────────────────────────
man_city = Team("Man City")
man_city.add_player(Player("Donnarumma",   "GK", "Man City", 14, 62, 15, 80, 22, 38))  # 89 OVR
man_city.add_player(Player("Ederson",      "GK", "Man City", 14, 60, 14, 76, 20, 40))  # 86 OVR
man_city.add_player(Player("Kyle Walker",  "RB", "Man City", 55, 68, 74, 76, 66, 86))  # 82 OVR
man_city.add_player(Player("Rúben Dias",   "CB", "Man City", 28, 68, 87, 84, 55, 70))  # 86 OVR
man_city.add_player(Player("Gvardiol",     "CB", "Man City", 40, 70, 82, 82, 62, 78))  # 85 OVR
man_city.add_player(Player("Aké",          "CB", "Man City", 35, 66, 80, 80, 58, 72))  # 81 OVR
man_city.add_player(Player("Stones",       "CB", "Man City", 35, 72, 80, 76, 62, 68))  # 82 OVR
man_city.add_player(Player("Aït-Nouri",    "LB", "Man City", 52, 70, 78, 76, 72, 84))  # 82 OVR
man_city.add_player(Player("Rodri",        "CDM","Man City", 62, 86, 86, 82, 78, 65))  # 90 OVR
man_city.add_player(Player("Bernardo Silva","CM", "Man City", 72, 84, 65, 70, 86, 78))  # 87 OVR
man_city.add_player(Player("Kovačić",      "CM", "Man City", 62, 80, 68, 74, 78, 70))  # 81 OVR
man_city.add_player(Player("Reijnders",    "CM", "Man City", 70, 82, 65, 76, 80, 76))  # 83 OVR
man_city.add_player(Player("Foden",        "CAM","Man City", 80, 84, 50, 68, 88, 78))  # 87 OVR
man_city.add_player(Player("Doku",         "LW", "Man City", 72, 68, 38, 65, 84, 92))  # 84 OVR
man_city.add_player(Player("Savinho",      "RW", "Man City", 74, 70, 38, 68, 82, 88))  # 82 OVR
man_city.add_player(Player("Marmoush",     "RW", "Man City", 80, 74, 42, 74, 80, 82))  # 85 OVR
man_city.add_player(Player("Haaland",      "ST", "Man City", 93, 70, 32, 88, 78, 88))  # 90 OVR
man_city.add_player(Player("R. Cherki",    "CAM","Man City", 76, 76, 40, 64, 84, 80))  # 81 OVR
 
 
# ── CHELSEA ───────────────────────────────────────────────────────────────────
chelsea = Team("Chelsea")
chelsea.add_player(Player("Jörgensen",     "GK", "Chelsea", 13, 52, 13, 72, 20, 30))  # 79 OVR
chelsea.add_player(Player("Reece James",   "RB", "Chelsea", 65, 76, 78, 78, 74, 78))  # 85 OVR
chelsea.add_player(Player("Gusto",         "RB", "Chelsea", 60, 68, 72, 72, 68, 82))  # 80 OVR
chelsea.add_player(Player("Disasi",        "CB", "Chelsea", 28, 62, 78, 80, 52, 76))  # 79 OVR
chelsea.add_player(Player("Colwill",       "CB", "Chelsea", 30, 66, 78, 76, 58, 74))  # 81 OVR
chelsea.add_player(Player("Chalobah",      "CB", "Chelsea", 28, 60, 76, 78, 50, 72))  # 78 OVR
chelsea.add_player(Player("Cucurella",     "LB", "Chelsea", 48, 72, 78, 72, 70, 80))  # 81 OVR
chelsea.add_player(Player("Caicedo",       "CDM","Chelsea", 55, 76, 82, 82, 72, 74))  # 85 OVR
chelsea.add_player(Player("Enzo Fernández","CM", "Chelsea", 68, 82, 65, 74, 80, 72))  # 82 OVR
chelsea.add_player(Player("Andrey Santos", "CM", "Chelsea", 60, 74, 68, 76, 72, 74))  # 78 OVR
chelsea.add_player(Player("Cole Palmer",   "CAM","Chelsea", 86, 84, 45, 68, 88, 72))  # 87 OVR
chelsea.add_player(Player("Pedro Neto",    "RW", "Chelsea", 72, 74, 38, 66, 82, 88))  # 82 OVR
chelsea.add_player(Player("Nkunku",        "CAM","Chelsea", 76, 74, 45, 72, 82, 80))  # 82 OVR
chelsea.add_player(Player("João Pedro",    "ST", "Chelsea", 76, 70, 38, 74, 78, 78))  # 81 OVR
chelsea.add_player(Player("Jackson",       "ST", "Chelsea", 78, 68, 36, 76, 76, 84))  # 81 OVR
 
 
# ── TOTTENHAM ─────────────────────────────────────────────────────────────────
tottenham = Team("Tottenham")
tottenham.add_player(Player("Vicario",       "GK", "Tottenham", 14, 55, 14, 76, 20, 32))  # 83 OVR
tottenham.add_player(Player("Pedro Porro",   "RB", "Tottenham", 60, 72, 72, 74, 72, 82))  # 82 OVR
tottenham.add_player(Player("C. Romero",     "CB", "Tottenham", 30, 66, 84, 84, 55, 74))  # 85 OVR
tottenham.add_player(Player("van de Ven",    "CB", "Tottenham", 28, 66, 83, 80, 52, 88))  # 84 OVR
tottenham.add_player(Player("Udogie",        "LB", "Tottenham", 52, 68, 76, 74, 72, 84))  # 82 OVR
tottenham.add_player(Player("Palhinha",      "CDM","Tottenham", 52, 70, 84, 86, 62, 68))  # 84 OVR
tottenham.add_player(Player("Bentancur",     "CM", "Tottenham", 60, 76, 72, 75, 74, 70))  # 81 OVR
tottenham.add_player(Player("Sarr",          "CM", "Tottenham", 58, 74, 70, 76, 72, 74))  # 80 OVR
tottenham.add_player(Player("Bergvall",      "CM", "Tottenham", 58, 76, 62, 68, 76, 74))  # 79 OVR
tottenham.add_player(Player("Maddison",      "CAM","Tottenham", 78, 82, 52, 70, 82, 72))  # 83 OVR
tottenham.add_player(Player("X. Simons",     "CAM","Tottenham", 76, 82, 52, 68, 84, 76))  # 84 OVR
tottenham.add_player(Player("Kulusevski",    "RW", "Tottenham", 74, 78, 50, 72, 80, 80))  # 83 OVR
tottenham.add_player(Player("Solanke",       "ST", "Tottenham", 76, 68, 38, 80, 72, 74))  # 80 OVR
tottenham.add_player(Player("Kolo Muani",    "ST", "Tottenham", 78, 70, 38, 76, 76, 82))  # 81 OVR
tottenham.add_player(Player("Son Heung-min", "LW", "Tottenham", 82, 76, 40, 68, 82, 86))  # 85 OVR
 
 
# ── MANCHESTER UNITED ─────────────────────────────────────────────────────────
man_united = Team("Man United")
man_united.add_player(Player("Lammens",        "GK", "Man United", 13, 55, 13, 74, 20, 32))  # 78 OVR
man_united.add_player(Player("Mazraoui",       "RB", "Man United", 58, 70, 74, 74, 70, 76))  # 80 OVR
man_united.add_player(Player("Dalot",          "RB", "Man United", 60, 70, 72, 70, 70, 78))  # 80 OVR
man_united.add_player(Player("M. de Ligt",     "CB", "Man United", 28, 64, 82, 82, 52, 72))  # 82 OVR
man_united.add_player(Player("L. Martínez",    "CB", "Man United", 28, 66, 82, 82, 52, 74))  # 82 OVR
man_united.add_player(Player("H. Maguire",     "CB", "Man United", 28, 65, 80, 82, 50, 65))  # 79 OVR
man_united.add_player(Player("L. Shaw",        "LB", "Man United", 45, 70, 76, 74, 68, 72))  # 79 OVR
man_united.add_player(Player("Casemiro",       "CDM","Man United", 55, 72, 80, 82, 66, 60))  # 81 OVR
man_united.add_player(Player("M. Ugarte",      "CDM","Man United", 52, 72, 76, 78, 68, 70))  # 80 OVR
man_united.add_player(Player("K. Mainoo",      "CM", "Man United", 60, 76, 68, 72, 74, 72))  # 79 OVR
man_united.add_player(Player("Bruno Fernandes","CAM","Man United", 80, 88, 55, 74, 86, 72))  # 87 OVR
man_united.add_player(Player("Matheus Cunha",  "LW", "Man United", 76, 72, 42, 72, 80, 82))  # 84 OVR
man_united.add_player(Player("B. Mbeumo",      "RW", "Man United", 80, 74, 42, 72, 80, 84))  # 85 OVR
man_united.add_player(Player("Amad",           "RW", "Man United", 72, 68, 40, 65, 78, 80))  # 79 OVR
man_united.add_player(Player("B. Šeško",       "ST", "Man United", 80, 66, 35, 82, 74, 82))  # 83 OVR
man_united.add_player(Player("Højlund",        "ST", "Man United", 76, 64, 34, 76, 72, 80))  # 79 OVR
 
 
# ── PSG ───────────────────────────────────────────────────────────────────────
psg = Team("PSG")
psg.add_player(Player("Safonov",        "GK", "PSG", 13, 55, 13, 74, 20, 30))   # 82 OVR
psg.add_player(Player("L. Chevalier",   "GK", "PSG", 14, 56, 14, 75, 20, 32))   # 79 OVR
psg.add_player(Player("Hakimi",         "RB", "PSG", 75, 80, 74, 76, 82, 92))   # 89 OVR
psg.add_player(Player("Marquinhos",     "CB", "PSG", 32, 70, 87, 82, 58, 72))   # 87 OVR
psg.add_player(Player("W. Pacho",       "CB", "PSG", 28, 65, 84, 82, 52, 78))   # 83 OVR
psg.add_player(Player("L. Hernández",   "CB", "PSG", 28, 64, 80, 80, 52, 74))   # 81 OVR
psg.add_player(Player("Nuno Mendes",    "LB", "PSG", 60, 74, 78, 74, 76, 88))   # 84 OVR
psg.add_player(Player("Vitinha",        "CM", "PSG", 72, 88, 65, 70, 90, 80))   # 89 OVR
psg.add_player(Player("João Neves",     "CM", "PSG", 62, 82, 74, 74, 78, 74))   # 83 OVR
psg.add_player(Player("Fabián Ruiz",    "CM", "PSG", 68, 84, 62, 72, 80, 72))   # 83 OVR
psg.add_player(Player("W. Zaïre-Emery","CM",  "PSG", 68, 76, 62, 72, 76, 80))   # 82 OVR
psg.add_player(Player("Lee Kang In",    "CAM","PSG", 72, 78, 48, 66, 80, 72))   # 80 OVR
psg.add_player(Player("O. Dembélé",    "ST",  "PSG", 88, 82, 40, 72, 93, 91))   # 90 OVR
psg.add_player(Player("K. Kvaratskhelia","LW","PSG", 82, 76, 40, 70, 88, 86))   # 87 OVR
psg.add_player(Player("B. Barcola",     "LW", "PSG", 76, 72, 38, 66, 82, 90))   # 84 OVR
psg.add_player(Player("D. Doué",        "RW", "PSG", 76, 74, 40, 68, 82, 86))   # 83 OVR
psg.add_player(Player("Gonçalo Ramos",  "ST", "PSG", 78, 66, 35, 76, 74, 76))   # 82 OVR
psg.add_player(Player("Asensio",        "CAM","PSG", 75, 80, 45, 68, 82, 74))   # 81 OVR
 
 
# ── LYON ──────────────────────────────────────────────────────────────────────
lyon = Team("Lyon")
lyon.add_player(Player("D. Greif",        "GK", "Lyon", 13, 52, 13, 72, 20, 30))   # 76 OVR
lyon.add_player(Player("Maitland-Niles",  "RB", "Lyon", 55, 68, 72, 72, 66, 78))   # 76 OVR
lyon.add_player(Player("Niakhaté",        "CB", "Lyon", 26, 60, 80, 80, 50, 74))   # 78 OVR
lyon.add_player(Player("Clinton Mata",    "CB", "Lyon", 25, 58, 76, 76, 48, 72))   # 76 OVR
lyon.add_player(Player("Tagliafico",      "LB", "Lyon", 48, 66, 74, 70, 66, 76))   # 78 OVR
lyon.add_player(Player("Abner Vinícius",  "LB", "Lyon", 45, 64, 72, 70, 62, 74))   # 75 OVR
lyon.add_player(Player("Tolisso",         "CM", "Lyon", 65, 76, 68, 78, 74, 70))   # 79 OVR
lyon.add_player(Player("T. Morton",       "CM", "Lyon", 58, 74, 68, 72, 72, 72))   # 77 OVR
lyon.add_player(Player("O. Mangala",      "CDM","Lyon", 50, 66, 74, 78, 62, 68))   # 75 OVR
lyon.add_player(Player("Tessmann",        "CM", "Lyon", 55, 70, 66, 74, 66, 68))   # 76 OVR
lyon.add_player(Player("M. Fofana",       "LW", "Lyon", 70, 68, 38, 66, 76, 84))   # 78 OVR
lyon.add_player(Player("E. Nuamah",       "RW", "Lyon", 68, 64, 36, 64, 74, 88))   # 77 OVR
lyon.add_player(Player("P. Šulc",         "CAM","Lyon", 72, 74, 45, 66, 76, 72))   # 78 OVR
lyon.add_player(Player("Said Benrahma",   "LW", "Lyon", 70, 70, 38, 66, 78, 76))   # 78 OVR
lyon.add_player(Player("Gift Orban",      "ST", "Lyon", 76, 64, 32, 70, 74, 84))   # 76 OVR
lyon.add_player(Player("Lacazette",       "ST", "Lyon", 76, 72, 42, 72, 78, 72))   # 78 OVR
 