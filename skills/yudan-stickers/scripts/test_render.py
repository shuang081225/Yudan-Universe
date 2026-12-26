"""Smoke-test all ten plain GIFs, independent of system fonts."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
from PIL import Image, ImageSequence


def main():
    script = Path(__file__).with_name('render.py').resolve()
    with TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(script), '--mode', 'plain'], cwd=tmp, check=True)
        files = list((Path(tmp) / 'stickers').glob('*-无字.gif'))
        assert len(files) == 10
        for path in files:
            blue = path.name.startswith('鱼蛋-')
            with Image.open(path) as gif:
                assert gif.size == ((480, 480) if blue else (432, 432))
                assert gif.info['loop'] == 0 and gif.n_frames > 1
                duration = 0
                for frame in ImageSequence.Iterator(gif):
                    duration += frame.info['duration']
                    alpha = frame.convert('RGBA').getchannel('A')
                    assert alpha.getextrema() == (0, 255)
                    assert alpha.getpixel((0, 0)) == 0
                assert duration == (2880 if blue else 2400)
    print('OK')


if __name__ == '__main__':
    main()
