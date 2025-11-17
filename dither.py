from PIL import Image
import numpy as np


def create_dither_matrix(size):
    if size == 1:
        return 0
    quadrant_size = size // 2
    M = 4*create_dither_matrix(quadrant_size)
    ones = np.ones((quadrant_size, quadrant_size))
    left_up = M
    right_up = M + 3 * ones
    left_down = M + 2 * ones
    right_down = M + ones
    result = np.block([
        [left_up, right_up],
        [left_down, right_down]
    ])
    return result


def dither(path, output_path="vystup.png"):
    my_matrix = create_dither_matrix(16)
    img = np.asarray(Image.open(path).convert("L")).astype(np.float16)
    print(img.shape)
    H, W = img.shape
    rows = []
    for y in range(H):
        row = []
        for x in range(W):
            # rozšíříme na 257 možných hodnot
            mask = (my_matrix) < (img[y, x] * 256/255)
            extended_bit = np.where(
                mask[..., None],
                [255, 255, 255],
                [0, 0, 0]
                ).astype(np.uint8)  # (4,4,3)
            row.append(extended_bit)

        row_img = np.concatenate(row, axis=1)   # slepíme bloky vedle sebe
        rows.append(row_img)

    final_img = np.concatenate(rows, axis=0)    # slepíme řádky pod sebe
    Image.fromarray(final_img).save(output_path)