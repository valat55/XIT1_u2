import numpy as np
from PIL import Image

STEP = 16


def create_pallete(pr, pg, pb):
    assert pr + pg + pb == 8
    
    r_max = 2**pr - 1
    g_max = 2**pg - 1
    b_max = 2**pb - 1

    # uint16, jinak přeteče při násobení
    values = np.arange(STEP * STEP, dtype=np.uint16).reshape(STEP, STEP)
    zeros = np.zeros_like(values)

    red = (values >> (8-pr)) * 255 // r_max if r_max != 0 else zeros
    green = (values >> pb & g_max) * 255 // g_max if g_max != 0 else zeros
    blue = (values & b_max) * 255 // b_max if b_max != 0 else zeros

    return blocks_to_rgb(red, green, blue)


def blocks_to_rgb(R_blocks, G_blocks, B_blocks):
    # složíme jednotlivé bloky barev do tvaru obrázku, můžeme už pracovat s uint8
    blocks_rgb = np.stack([R_blocks, G_blocks, B_blocks], axis=-1).astype(np.uint8)
    img = np.repeat(np.repeat(blocks_rgb, STEP, axis=0), STEP, axis=1)
    Image.fromarray(img).save("pallete.png")
