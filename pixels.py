PALITRA = {
    '.': None,
    'A': '#000000',
    'B': '#F9E1CB',
    'C': '#71451E',
    'D': '#2980B9',
    'E': '#FFFFFF',
    'J': '#F1C40F',
    'G': '#27AE60',   
    'R': '#E74C3C', 
}

FARMER = [
    "....AAAAAA....",
    "...ACCCCCCA...",
    "..ACCCCCCCCA..",
    "..ACBBBBBBCA..",
    "..ACBBBBBBCA..",
    "..ACBABABBCA..",
    "..ACBBBBBBCA..",
    "..ACBBBBBBCA..",
    "..ACCBBBBCCA..",
    "....ACCCCA....",
    "..ADDDDDDDDA..",
    ".ADDADDDDADDA.",
    ".ADDDDDDDDDDA.",
    "..ADDDDDDDDA..",
    "..ACCCAACCCA..",
    "...AAA..AAA...",
]

HAT = [
    "....AAAAAA....",
    "...AJJJJJJA...",
    "..AJJJJJJJJA..",
    ".AAAAAAAAAAAA.",
    ".ACBBBBBBBBCA.",
    "..ACBABABBCA..",
    "..ACBBBBBBCA..",
    "..ACBBBBBBCA..",
    "..ACCBBBBCCA..",
    "....ACCCCA....",
    "..ADDDDDDDDA..",
    ".ADDADDDDADDA.",
    ".ADDDDDDDDDDA.",
    "..ADDDDDDDDA..",
    "..ACCCAACCCA..",
    "...AAA..AAA...",
]



PLOT_SPRITES = {
    0: [],
    1: [
        "........",
        "........",
        "........",
        "...CC...",
        "..CCCC..",
        "...CC...",
        "........",
        "........",
    ],
    2: [
        "........",
        "........",
        "...GG...",
        "..GGGG..",
        "...GG...",
        "...CC...",
        "...CC...",
        "........",
    ],
    3: [
        "........",
        "..RRRR..",
        ".RGGGGR.",
        "..GGGG..",
        "...GG...",
        "...CC...",
        "...CC...",
        "........",
    ],
}

def draw_sprite(canvas, sprite, x, y, pixel=8):
    for row, line in enumerate(sprite):
        for col, ch in enumerate(line):
            color = PALITRA.get(ch)
            if color is None:
                continue
            x1 = x + col * pixel
            y1 = y + row * pixel
            x2 = x1 + pixel
            y2 = y1 + pixel
            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color, outline=color
            )