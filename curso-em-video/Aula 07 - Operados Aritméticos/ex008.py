# Conversor de medidas

metros = float(input("Qual a medida em metros? "))

km = metros / 1000
hm = metros / 100
dam = metros / 10
dm = metros * 10
cm = metros * 100
mm = metros * 1000

print(f"{km:.0f}Km",
      f"{hm:.0f}Hm",
      f"{dam:.0f}Dam",
      f"{dm:.0f}Dm",
      f"{cm:.0f}Cm",
      f"{mm:.0f}Mm",
      sep="\n"
)
