# Correct historical adjacencies for 68 provinces of Japan (Sengoku period)
# 0: 山城, 1: 大和, 2: 河内, 3: 和泉, 4: 摂津, 5: 伊賀, 6: 伊勢, 7: 志摩, 8: 尾張, 9: 三河,
# 10: 遠江, 11: 駿河, 12: 伊豆, 13: 甲斐, 14: 相模, 15: 武蔵, 16: 安房, 17: 上総, 18: 下総, 19: 常陸,
# 20: 近江, 21: 美濃, 22: 飛騨, 23: 信濃, 24: 上野, 25: 下野, 26: 陸奥, 27: 出羽, 28: 若狭, 29: 越前,
# 30: 加賀, 31: 能登, 32: 越中, 33: 越後, 34: 佐渡, 35: 丹波, 36: 丹後, 37: 但馬, 38: 因幡, 39: 伯耆,
# 40: 出雲, 41: 石見, 42: 隠岐, 43: 播磨, 44: 美作, 45: 備前, 46: 備中, 47: 備後, 48: 安芸, 49: 周防,
# 50: 長門, 51: 紀伊, 52: 淡路, 53: 阿波, 54: 讃岐, 55: 伊予, 56: 土佐, 57: 豊前, 58: 豊後, 59: 筑前,
# 60: 筑後, 61: 肥前, 62: 肥後, 63: 日向, 64: 大隅, 65: 薩摩, 66: 壱岐, 67: 対馬

correct_adj = {
    0: [1, 2, 4, 20, 35], # Yamashiro: Yamato(1), Kawachi(2), Settsu(4), Omi(20), Tanba(35)
    1: [0, 2, 5, 6, 51], # Yamato: Yamashiro(0), Kawachi(2), Iga(5), Ise(6), Kii(51)
    2: [0, 1, 3, 4, 51], # Kawachi: Yamashiro(0), Yamato(1), Izumi(3), Settsu(4), Kii(51)
    3: [2, 51], # Izumi: Kawachi(2), Kii(51)
    4: [0, 2, 35, 43], # Settsu: Yamashiro(0), Kawachi(2), Tanba(35), Harima(43) (Removed Izumi border as Settsu and Izumi border via Kawachi or direct? Yes they border. Added back 3)
    5: [1, 6, 20], # Iga: Yamato(1), Ise(6), Omi(20)
    6: [1, 5, 7, 8, 20, 21, 51], # Ise: Yamato(1), Iga(5), Shima(7), Owari(8), Omi(20), Mino(21), Kii(51)
    7: [6], # Shima: Ise(6)
    8: [6, 9, 21], # Owari: Ise(6), Mikawa(9), Mino(21)
    9: [8, 10, 23], # Mikawa: Owari(8), Totomi(10), Shinano(23)
    10: [9, 11, 23], # Totomi: Mikawa(9), Suruga(11), Shinano(23)
    11: [10, 12, 13, 14], # Suruga: Totomi(10), Izu(12), Kai(13), Sagami(14)
    12: [11, 14], # Izu: Suruga(11), Sagami(14)
    13: [11, 14, 15, 23], # Kai: Suruga(11), Sagami(14), Musashi(15), Shinano(23)
    14: [11, 12, 13, 15], # Sagami: Suruga(11), Izu(12), Kai(13), Musashi(15)
    15: [13, 14, 18, 24, 25], # Musashi: Kai(13), Sagami(14), Shimosa(18), Kozuke(24), Shimotsuke(25)
    16: [17], # Awa: Kazusa(17)
    17: [16, 18], # Kazusa: Awa(16), Shimosa(18)
    18: [15, 17, 19, 25], # Shimosa: Musashi(15), Kazusa(17), Hitachi(19), Shimotsuke(25)
    19: [18, 25, 26], # Hitachi: Shimosa(18), Shimotsuke(25), Mutsu(26)
    20: [0, 5, 6, 21, 28, 29], # Omi: Yamashiro(0), Iga(5), Ise(6), Mino(21), Wakasa(28), Echizen(29)
    21: [6, 8, 20, 22, 23, 29], # Mino: Ise(6), Owari(8), Omi(20), Hida(22), Shinano(23), Echizen(29)
    22: [21, 23, 32], # Hida: Mino(21), Shinano(23), Etchu(32)
    23: [9, 10, 13, 21, 22, 24, 32, 33], # Shinano: Mikawa(9), Totomi(10), Kai(13), Mino(21), Hida(22), Kozuke(24), Etchu(32), Echigo(33)
    24: [15, 23, 25, 33], # Kozuke: Musashi(15), Shinano(23), Shimotsuke(25), Echigo(33)
    25: [15, 18, 19, 24, 26], # Shimotsuke: Musashi(15), Shimosa(18), Hitachi(19), Kozuke(24), Mutsu(26)
    26: [19, 25, 27], # Mutsu: Hitachi(19), Shimotsuke(25), Dewa(27)
    27: [26, 33], # Dewa: Mutsu(26), Echigo(33)
    28: [20, 29, 35, 36], # Wakasa: Omi(20), Echizen(29), Tanba(35), Tango(36)
    29: [20, 21, 28, 30], # Echizen: Omi(20), Mino(21), Wakasa(28), Kaga(30)
    30: [29, 31, 32], # Kaga: Echizen(29), Noto(31), Etchu(32)
    31: [30, 32], # Noto: Kaga(30), Etchu(32)
    32: [22, 23, 30, 31, 33], # Etchu: Hida(22), Shinano(23), Kaga(30), Noto(31), Echigo(33)
    33: [23, 24, 27, 32], # Echigo: Shinano(23), Kozuke(24), Dewa(27), Etchu(32) (Sado 34 is an island)
    34: [], # Sado (Island, no land borders) -> game might want a sea route to Echigo(33). Let's keep 33.
    35: [0, 4, 28, 36, 37, 43], # Tanba: Yamashiro(0), Settsu(4), Wakasa(28), Tango(36), Tajima(37), Harima(43)
    36: [28, 35, 37], # Tango: Wakasa(28), Tanba(35), Tajima(37)
    37: [35, 36, 38, 43], # Tajima: Tanba(35), Tango(36), Inaba(38), Harima(43)
    38: [37, 39, 43, 44], # Inaba: Tajima(37), Hoki(39), Harima(43), Mimasaka(44)
    39: [38, 40, 44, 46], # Hoki: Inaba(38), Izumo(40), Mimasaka(44), Bitchu(46)
    40: [39, 41, 46, 47], # Izumo: Hoki(39), Iwami(41), Bitchu(46), Bingo(47)
    41: [40, 47, 48, 49], # Iwami: Izumo(40), Bingo(47), Aki(48), Suo(49)
    42: [], # Oki (Island) -> usually sea route to Izumo(40) or Hoki(39). Let's connect to 40.
    43: [4, 35, 37, 38, 44, 45], # Harima: Settsu(4), Tanba(35), Tajima(37), Inaba(38), Mimasaka(44), Bizen(45). Game had Awaji(52) via sea. 
    44: [38, 39, 43, 45, 46], # Mimasaka: Inaba(38), Hoki(39), Harima(43), Bizen(45), Bitchu(46)
    45: [43, 44, 46], # Bizen: Harima(43), Mimasaka(44), Bitchu(46)
    46: [39, 40, 44, 45, 47], # Bitchu: Hoki(39), Izumo(40), Mimasaka(44), Bizen(45), Bingo(47)
    47: [40, 41, 46, 48], # Bingo: Izumo(40), Iwami(41), Bitchu(46), Aki(48)
    48: [41, 47, 49], # Aki: Iwami(41), Bingo(47), Suo(49)
    49: [41, 48, 50], # Suo: Iwami(41), Aki(48), Nagato(50)
    50: [49], # Nagato: Suo(49). Sea route to Buzen(57) or Chikuzen(59)
    51: [1, 2, 3, 6], # Kii: Yamato(1), Kawachi(2), Izumi(3), Ise(6)
    52: [43, 53], # Awaji: Harima(43), Awa(53) (Sea route)
    53: [52, 54, 56], # Awa: Awaji(52), Sanuki(54), Tosa(56)
    54: [53, 55], # Sanuki: Awa(53), Iyo(55)
    55: [54, 56], # Iyo: Sanuki(54), Tosa(56). Sea route to Bungo(58).
    56: [53, 55], # Tosa: Awa(53), Iyo(55)
    57: [58, 59], # Buzen: Bungo(58), Chikuzen(59) (Nagato 50 sea route)
    58: [57, 59, 60, 62, 63], # Bungo: Buzen(57), Chikuzen(59), Chikugo(60), Higo(62), Hyuga(63)
    59: [57, 58, 60, 61], # Chikuzen: Buzen(57), Bungo(58), Chikugo(60), Hizen(61)
    60: [58, 59, 61, 62], # Chikugo: Bungo(58), Chikuzen(59), Hizen(61), Higo(62)
    61: [59, 60], # Hizen: Chikuzen(59), Chikugo(60)
    62: [58, 60, 63, 65], # Higo: Bungo(58), Chikugo(60), Hyuga(63), Satsuma(65)
    63: [58, 62, 64, 65], # Hyuga: Bungo(58), Higo(62), Osumi(64), Satsuma(65)
    64: [63, 65], # Osumi: Hyuga(63), Satsuma(65)
    65: [62, 63, 64], # Satsuma: Higo(62), Hyuga(63), Osumi(64)
    66: [59, 67], # Iki (Sea to Chikuzen(59), Tsushima(67))
    67: [66] # Tsushima
}

# Add sea routes that make sense for Sengoku gameplay (frequently used)
# Settsu(4) - Izumi(3)
correct_adj[4].append(3)
correct_adj[3].append(4)

# Sado(34) - Echigo(33)
correct_adj[34].append(33)
correct_adj[33].append(34)

# Oki(42) - Izumo(40)
correct_adj[42].append(40)
correct_adj[40].append(42)

# Nagato(50) - Buzen(57) / Chikuzen(59) 
correct_adj[50].extend([57, 59])
correct_adj[57].append(50)
correct_adj[59].append(50)

# Iyo(55) - Bungo(58)
correct_adj[55].append(58)
correct_adj[58].append(55)

# Ensure bidirectionality and remove duplicates
for k in correct_adj:
    correct_adj[k] = list(set(correct_adj[k]))

for k in correct_adj:
    for neighbor in correct_adj[k]:
        if k not in correct_adj[neighbor]:
            correct_adj[neighbor].append(k)

# Sort them for clean output
for k in correct_adj:
    correct_adj[k].sort()

js_output = "        const adjacents = {\n"
lines = []
for i in range(0, 68, 5):
    line_parts = []
    for j in range(i, min(i+5, 68)):
        line_parts.append(f"{j}: {correct_adj[j]}")
    lines.append("            " + ", ".join(line_parts))
js_output += ",\n".join(lines)
js_output += "\n        };\n"

print(js_output)

# Write to file for easy copy
with open("adj_fixed.txt", "w") as f:
    f.write(js_output)
