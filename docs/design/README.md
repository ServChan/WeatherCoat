# Weather Coat icon

A hooded coat and a yellow raindrop, not a forecast badge. The tile geometry, rim and bevel match the Field Kit family. The yellow accent marks precipitation touching the subject, not a button or an alert.

| 16 px | 32 px |
| :---: | :---: |
| ![Weather Coat 16 px](../media/icon-16.png) | ![Weather Coat 32 px](../media/icon-32.png) |

The 16 px coat is an optical master of its own. The 128 px Fabric export scales the 32 px master without interpolation. Run `python -B docs/design/make_icon.py --check` with Pillow to verify the three PNG exports; omit `--check` to regenerate them.
