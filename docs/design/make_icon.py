from pathlib import Path
from PIL import Image, ImageChops, ImageDraw
import argparse

ROOT = Path(__file__).resolve().parents[2]
PALETTE = {
    'k': '#09090B', 'd': '#251834', 'v': '#534071', 's': '#80649F', 'm': '#A38AC7',
    'l': '#C9B6EA', 'a': '#E9DFFF', 'w': '#FFFAFF', 'b': '#34244E',
    'o': '#B56825', 'g': '#E6992D', 'y': '#F6C84F', 'h': '#FFE995', 'i': '#FFF8CB',
}


def cut(draw, xy, steps, color):
    x, y, u, v = xy
    for z in range(len(steps) + 1):
        inset = steps[z] if z < len(steps) else 0
        draw.rectangle((x + inset, y + z, u - inset, v - z), color)


def tile(size):
    image = Image.new('RGBA', (size, size))
    draw = ImageDraw.Draw(image)
    if size == 32:
        cut(draw, (0, 0, 31, 31), (4, 2, 2, 1), '#211633')
        cut(draw, (1, 1, 30, 30), (3, 1, 1), '#624884')
        cut(draw, (2, 2, 29, 29), (2, 2), '#211633')
        cut(draw, (2, 3, 29, 28), (2,), '#301F49')
        draw.rectangle((4, 1, 27, 1), '#9275B1')
        draw.rectangle((2, 2, 3, 3), '#8867AA')
        draw.rectangle((28, 2, 29, 3), '#8867AA')
        draw.rectangle((4, 30, 27, 30), '#51386E')
        draw.rectangle((2, 28, 3, 29), '#624884')
        draw.rectangle((28, 28, 29, 29), '#624884')
    elif size == 16:
        cut(draw, (0, 0, 15, 15), (2, 1), '#624884')
        cut(draw, (1, 1, 14, 14), (1,), '#301F49')
        draw.rectangle((2, 14, 13, 14), '#211633')
        draw.point((1, 1), '#967ABB')
    else:
        raise ValueError(size)
    return image


def coat16(d):
    d.polygon([(5, 4), (6, 3), (8, 3), (9, 4), (12, 6), (11, 9), (10, 8),
               (10, 12), (4, 12), (4, 8), (3, 9), (2, 7), (3, 5)], fill=PALETTE['s'])
    d.line([(3, 5), (5, 4), (6, 3), (8, 3)], fill=PALETTE['l'])
    d.line([(4, 6), (6, 4), (8, 4), (10, 6)], fill=PALETTE['m'])
    d.line([(6, 4), (7, 5), (8, 4)], fill=PALETTE['d'])
    d.line([(7, 6), (7, 12)], fill=PALETTE['d'])
    d.line([(4, 8), (4, 11), (5, 12)], fill=PALETTE['v'])
    d.line([(8, 11), (10, 11)], fill=PALETTE['v'])
    d.polygon([(11, 7), (12, 10), (12, 12), (11, 13), (10, 13), (9, 12), (9, 10)], fill=PALETTE['k'])
    d.polygon([(11, 8), (12, 10), (12, 12), (10, 12), (10, 10)], fill=PALETTE['y'])
    d.point((10, 10), fill=PALETTE['h'])
    d.point((12, 12), fill=PALETTE['g'])


def coat32(d):
    d.polygon([(11, 6), (14, 5), (17, 5), (20, 7), (24, 9), (26, 16), (23, 19),
               (21, 17), (22, 24), (19, 25), (11, 26), (8, 24), (9, 17), (7, 19), (5, 16), (7, 10)],
              fill=PALETTE['s'])
    d.polygon([(7, 10), (11, 7), (14, 5), (17, 5), (19, 6), (18, 8), (14, 9), (10, 10), (7, 14)], fill=PALETTE['l'])
    d.polygon([(12, 8), (15, 6), (17, 6), (18, 7), (17, 9), (15, 10), (13, 9)], fill=PALETTE['v'])
    d.line([(12, 9), (15, 11), (18, 9), (19, 7)], fill=PALETTE['d'])
    d.line([(13, 9), (15, 10), (17, 9)], fill=PALETTE['a'])
    d.polygon([(9, 13), (12, 11), (15, 12), (15, 23), (10, 24), (9, 23)], fill=PALETTE['m'])
    d.polygon([(16, 12), (20, 10), (24, 12), (25, 16), (23, 18), (21, 16), (21, 23), (16, 24)], fill=PALETTE['v'])
    d.line([(16, 12), (16, 24)], fill=PALETTE['d'])
    d.line([(15, 13), (15, 23)], fill=PALETTE['l'])
    d.line([(11, 21), (13, 20)], fill=PALETTE['v'])
    d.line([(9, 24), (12, 25), (17, 25), (21, 24)], fill=PALETTE['v'])
    d.line([(6, 16), (7, 18), (9, 16)], fill=PALETTE['v'])
    d.polygon([(23, 14), (23, 17), (26, 21), (26, 24), (24, 26), (20, 26), (18, 24), (18, 21), (20, 18)],
              fill=PALETTE['k'])
    d.polygon([(22, 16), (23, 19), (25, 22), (25, 24), (23, 25), (21, 25), (19, 23), (20, 20)],
              fill=PALETTE['y'])
    d.line([(21, 20), (20, 22), (20, 23)], fill=PALETTE['h'])
    d.line([(24, 22), (24, 24), (22, 25)], fill=PALETTE['g'])


def icon(size):
    subject = Image.new('RGBA', (size, size))
    draw = ImageDraw.Draw(subject)
    if size == 16:
        coat16(draw)
        allowed = (2, 3, 13, 14)
    else:
        coat32(draw)
        allowed = (5, 5, 27, 27)
    x, y, u, v = subject.getbbox()
    left, top, right, bottom = allowed
    if not (x >= left and y >= top and u <= right and v <= bottom):
        raise ValueError('Subject crosses the safe area.')
    base = tile(size)
    alpha = subject.getchannel('A')
    if size == 32:
        base.paste('#1A102B', (0, 2, size, size + 2), alpha)
    for x, y in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
        base.paste(PALETTE['k'], (x, y, x + size, y + size), alpha)
    base.alpha_composite(subject)
    return base


def exports():
    for path, master, size in [
        ('docs/media/icon-16.png', 16, 16),
        ('docs/media/icon-32.png', 32, 32),
        ('src/client/resources/assets/weathercoat/icon.png', 32, 128),
    ]:
        yield ROOT / path, icon(master).resize((size, size), Image.Resampling.NEAREST)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    for path, expected in exports():
        if not check:
            expected.save(path, optimize=True)
        with Image.open(path) as actual:
            if actual.mode != 'RGBA' or actual.size != expected.size or any(
                channel.getbbox() for channel in ImageChops.difference(actual, expected).split()
            ):
                raise ValueError(f'Icon differs from master: {path}')
