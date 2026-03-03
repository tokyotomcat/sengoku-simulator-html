const coords = {
  // Kinai (0-4)
  0: {x: 52, y: 60}, // Yamashiro
  1: {x: 53, y: 65}, // Yamato
  2: {x: 50, y: 63}, // Kawachi
  3: {x: 48, y: 66}, // Izumi
  4: {x: 48, y: 58}, // Settsu

  // Tokaido (5-19)
  5: {x: 55, y: 60}, // Iga
  6: {x: 57, y: 65}, // Ise
  7: {x: 60, y: 68}, // Shima
  8: {x: 58, y: 58}, // Owari
  9: {x: 62, y: 58}, // Mikawa
  10: {x: 66, y: 58}, // Totomi
  11: {x: 70, y: 55}, // Suruga
  12: {x: 71, y: 61}, // Izu
  13: {x: 71, y: 48}, // Kai
  14: {x: 76, y: 55}, // Sagami
  15: {x: 78, y: 48}, // Musashi
  16: {x: 82, y: 60}, // Awa
  17: {x: 83, y: 53}, // Kazusa
  18: {x: 82, y: 45}, // Shimousa
  19: {x: 87, y: 42}, // Hitachi

  // Tosando (20-27)
  20: {x: 54, y: 53}, // Omi
  21: {x: 58, y: 51}, // Mino
  22: {x: 61, y: 43}, // Hida
  23: {x: 66, y: 43}, // Shinano
  24: {x: 74, y: 39}, // Kozuke
  25: {x: 79, y: 34}, // Shimotsuke
  26: {x: 86, y: 20}, // Mutsu
  27: {x: 79, y: 15}, // Dewa

  // Hokurikudo (28-34)
  28: {x: 49, y: 48}, // Wakasa
  29: {x: 53, y: 45}, // Echizen
  30: {x: 56, y: 38}, // Kaga
  31: {x: 58, y: 31}, // Noto
  32: {x: 62, y: 36}, // Etchu
  33: {x: 72, y: 30}, // Echigo
  34: {x: 69, y: 20}, // Sado

  // Sanindo (35-42)
  35: {x: 47, y: 52}, // Tamba
  36: {x: 46, y: 45}, // Tango
  37: {x: 41, y: 45}, // Tajima
  38: {x: 35, y: 45}, // Inaba
  39: {x: 29, y: 45}, // Hoki
  40: {x: 23, y: 46}, // Izumo
  41: {x: 17, y: 48}, // Iwami
  42: {x: 25, y: 38}, // Oki

  // Sanyodo (43-50)
  43: {x: 41, y: 54}, // Harima
  44: {x: 35, y: 51}, // Mimasaka
  45: {x: 34, y: 57}, // Bizen
  46: {x: 29, y: 54}, // Bitchu
  47: {x: 23, y: 53}, // Bingo
  48: {x: 18, y: 55}, // Aki
  49: {x: 12, y: 56}, // Suo
  50: {x: 7, y: 54}, // Nagato

  // Nankaido (51-56)
  51: {x: 48, y: 73}, // Kii
  52: {x: 42, y: 64}, // Awaji
  53: {x: 37, y: 68}, // Awa
  54: {x: 31, y: 63}, // Sanuki
  55: {x: 22, y: 67}, // Iyo
  56: {x: 27, y: 73}, // Tosa

  // Saikaido (57-67)
  57: {x: 15, y: 64}, // Buzen
  58: {x: 16, y: 72}, // Bungo
  59: {x: 9, y: 64}, // Chikuzen
  60: {x: 10, y: 70}, // Chikugo
  61: {x: 4, y: 68}, // Hizen
  62: {x: 8, y: 78}, // Higo
  63: {x: 15, y: 81}, // Hyuga
  64: {x: 11, y: 88}, // Osumi
  65: {x: 5, y: 86}, // Satsuma
  66: {x: 1, y: 58}, // Iki
  67: {x: 0, y: 49}  // Tsushima
};

// Center the coordinates on a roughly 2500x1500 space
// Original limits (x: 0 to 87, y: 15 to 88)
// Let's rescale x -> x*24, y -> y*18 to spread them around pixels instead of %
// Wait, rendering by percentage is better for responsiveness.
let out = "const PROVINCE_COORDS = {\n";
for (let id in coords) {
    out += `  ${id}: {x: ${coords[id].x}, y: ${coords[id].y}},\n`;
}
out += "};";
console.log(out);
