from dither import dither
from pallete import create_pallete

dither("davis.jpg")
dither("mezni-hodnoty.png", "vystup_mez.png")

create_pallete(3, 3, 2)