"""Render selected Yudan Universe pixel stickers. Requires Pillow."""
import argparse
from pathlib import Path
from PIL import Image, ImageFilter, ImageFont

import daili
import inspect_daili
import yudan

ACTIONS = ('震惊了', '自闭了', '装死', '好耶')
SETS = {
    '鱼蛋': (yudan, ACTIONS, 72, 12),
    '代鲤': (daili, ACTIONS, 60, 10),
    '代鲤原版': (inspect_daili, ('我不同意', '必须严查'), 60, 10),
}
FONTS = [
    ('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 2),
    ('C:/Windows/Fonts/msyhbd.ttc', 0),
    ('/System/Library/Fonts/PingFang.ttc', 0),
    ('NotoSansCJKsc-Bold.otf', 0),
]


def font_for(size, path, index):
    for name, face in ([(path, index)] if path else FONTS):
        try:
            font = ImageFont.truetype(name, size, index=face)
        except OSError:
            continue
        return font
    raise SystemExit('请用 --font 指定支持中文的字体，或用 --mode plain 导出无字版。')


def frames(module, action, count, offset, words, custom):
    for i in range(count):
        blue = module is yudan
        layer = module.draw(action, i) if blue else module.frame(i, action)
        if words:
            label = (module.caption(action, i, custom) if blue
                     else module.title(i, action, custom))
            layer.alpha_composite(label)
        else:
            centered = Image.new('RGBA', layer.size)
            centered.alpha_composite(layer, (0, offset))
            layer = centered
        # Expand the silhouette by one native pixel before integer upscaling.
        sticker = Image.new('RGBA', layer.size, 'white')
        alpha = layer.getchannel('A')
        sticker.putalpha(alpha.filter(ImageFilter.MaxFilter(3)))
        sticker.alpha_composite(layer)
        pal = sticker.quantize(220 if blue else 200, method=2)
        pal.paste(255, mask=sticker.getchannel('A').point(lambda v: 255-v))
        yield pal.resize((layer.width*3, layer.height*3), Image.Resampling.NEAREST)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--character', choices=['鱼蛋', '代鲤'])
    parser.add_argument('--action', choices=ACTIONS + SETS['代鲤原版'][1])
    parser.add_argument('--mode', choices=['both', 'plain', 'caption'], default='both')
    parser.add_argument('--text', help='替换字幕，最多五个汉字')
    parser.add_argument('--font')
    parser.add_argument('--index', type=int, default=0)
    parser.add_argument('--out', type=Path, default=Path('stickers'))
    parser.add_argument('--force', action='store_true')
    args = parser.parse_args()
    if args.text is not None and (not 1 <= len(args.text.strip()) <= 5
                                  or len(args.text) > 5 or not args.text.isprintable()
                                  or args.mode == 'plain'):
        parser.error('自定义字幕限 1–5 个可打印字符，不能用于 plain 模式。')
    jobs = []
    for key, (module, actions, count, offset) in SETS.items():
        who = key.removesuffix('原版')
        if args.character and who != args.character:
            continue
        for idx, name in enumerate(actions):
            if args.action and name != args.action:
                continue
            if args.mode != 'plain':
                module.font = font_for(23 if module is yudan else 20, args.font, args.index)
            for words in (True, False):
                if args.mode == ('plain' if words else 'caption'):
                    continue
                suffix = '' if words else '-无字'
                dest = args.out / f'{who}-{name}{suffix}.gif'
                if dest.exists() and not args.force:
                    parser.error(f'{dest} 已存在，请换输出目录或使用 --force')
                jobs.append((dest, module, idx, count, offset, words))
    if not jobs:
        parser.error('这个角色没有所选动作。')
    args.out.mkdir(parents=True, exist_ok=True)
    for dest, module, idx, count, offset, words in jobs:
        images = list(frames(module, idx, count, offset, words, args.text))
        images[0].save(dest, save_all=True, append_images=images[1:], duration=40,
                       loop=0, transparency=255, disposal=2, optimize=False)
        print(dest)


if __name__ == '__main__':
    main()
