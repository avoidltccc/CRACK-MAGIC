import base64, zlib
import time
import sys
import re
import json
import shutil
import os
import hashlib
import zipfile
import py_compile
import subprocess
import random
import math
import traceback

try:
    import msvcrt
except ImportError:
    msvcrt = None

if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PY = sys.executable
OUT_DIR = os.path.join(BASE_DIR, 'tool', 'crackmagic', 'out')
EXTRA_FILE = os.path.join(BASE_DIR, 'tools.json')

STARS = [
    '                .       ✦       .         *        .        ',
    '        *           .         ·      .         .           ',
]

                                                                     
_FONT_RAW = r'''
A= ▄▄▄      |▒████▄    |▒██  ▀█▄  |░██▄▄▄▄██ | ▓█   ▓██▒| ▒▒   ▓▒█░|  ▒   ▒▒ ░|  ░   ▒   |      ░  ░|
B= ▄▄▄▄   |▓█████▄ |▒██▒ ▄██|▒██░█▀  |░▓█  ▀█▓|░▒▓███▀▒|▒░▒   ░ | ░    ░ | ░      |      ░ |
C= ▄████▄  |▒██▀ ▀█  |▒▓█    ▄ |▒▓▓▄ ▄██▒|▒ ▓███▀ ░|░ ░▒ ▒  ░|  ░  ▒   |░        |░ ░      |░        |
D=▓█████▄ |▒██▀ ██▌|░██   █▌|░▓█▄   ▌|░▒████▓ | ▒▒▓  ▒ | ░ ▒  ▒ | ░ ░  ░ |   ░    | ░      |
E=▓█████ |▓█   ▀ |▒███   |▒▓█  ▄ |░▒████▒|░░ ▒░ ░| ░ ░  ░|   ░   |   ░  ░|       |
F=  █████▒|▓██   ▒ |▒████ ░ |░▓█▒  ░ |░▒█░    | ▒ ░    | ░      | ░ ░    |        |        |
G=  ▄████ | ██▒ ▀█▒|▒██░▄▄▄░|░▓█  ██▓|░▒▓███▀▒| ░▒   ▒ |  ░   ░ |░ ░   ░ |      ░ |        |
H= ██░ ██ |▓██░ ██▒|▒██▀▀██░|░▓█ ░██ |░▓█▒░██▓| ▒ ░░▒░▒| ▒ ░▒░ ░| ░  ░░ ░| ░  ░  ░|        |
I= ██▓|▓██▒|▒██▒|░██░|░██░|░▓  | ▒ ░| ▒ ░| ░  |    |
J= ▄▄▄██▀▀▀|   ▒██   |   ░██   |▓██▄██▓  | ▓███▒   | ▒▓▒▒░   | ▒ ░▒░   | ░ ░ ░   | ░   ░   |         |
K= ██ ▄█▀| ██▄█▒ |▓███▄░ |▓██ █▄ |▒██▒ █▄|▒ ▒▒ ▓▒|░ ░▒ ▒░|░ ░░ ░ |░  ░   |       |
L= ██▓    |▓██▒    |▒██░    |▒██░    |░██████▒|░ ▒░▓  ░|░ ░ ▒  ░|  ░ ░   |    ░  ░|        |
M= ███▄ ▄███▓|▓██▒▀█▀ ██▒|▓██    ▓██░|▒██    ▒██ |▒██▒   ░██▒|░ ▒░   ░  ░|░  ░      ░|░      ░   |       ░   |           |
N= ███▄    █ | ██ ▀█   █ |▓██  ▀█ ██▒|▓██▒  ▐▌██▒|▒██░   ▓██░|░ ▒░   ▒ ▒ |░ ░░   ░ ▒░|   ░   ░ ░ |         ░ |           |
O= ▒█████  |▒██▒  ██▒|▒██░  ██▒|▒██   ██░|░ ████▓▒░|░ ▒░▒░▒░ |  ░ ▒ ▒░ |░ ░ ░ ▒  |    ░ ░  |         |
P= ██▓███  |▓██░  ██▒|▓██░ ██▓▒|▒██▄█▓▒ ▒|▒██▒ ░  ░|▒▓▒░ ░  ░|░▒ ░     |░░       |         |         |
Q=  █████  |▒██▓  ██▒|▒██▒  ██░|░██  █▀ ░|░▒███▒█▄ |░░ ▒▒░ ▒ | ░ ▒░  ░ |   ░   ░ |    ░    |         |
R= ██▀███  |▓██ ▒ ██▒|▓██ ░▄█ ▒|▒██▀▀█▄  |░██▓ ▒██▒|░ ▒▓ ░▒▓░|  ░▒ ░ ▒░|  ░░   ░ |   ░     |         |
S=  ██████ |▒██    ▒ |░ ▓██▄   |  ▒   ██▒|▒██████▒▒|▒ ▒▓▒ ▒ ░|░ ░▒  ░ ░|░  ░  ░  |      ░  |         |
T=▄▄▄█████▓|▓  ██▒ ▓▒|▒ ▓██░ ▒░|░ ▓██▓ ░ |  ▒██▒ ░ |  ▒ ░░   |    ░    |  ░      |         |         |
U= █    ██ | ██  ▓██▒|▓██  ▒██░|▓▓█  ░██░|▒▒█████▓ |░▒▓▒ ▒ ▒ |░░▒░ ░ ░ | ░░░ ░ ░ |   ░     |         |
V= ██▒   █▓|▓██░   █▒| ▓██  █▒░|  ▒██ █░░|   ▒▀█░  |   ░ ▐░  |   ░ ░░  |     ░░  |      ░  |     ░   |
W= █     █░|▓█░ █ ░█░|▒█░ █ ░█ |░█░ █ ░█ |░░██▒██▓ |░ ▓░▒ ▒  |  ▒ ░ ░  |  ░   ░  |    ░    |         |
X=▒██   ██▒|▒▒ █ █ ▒░|░░  █   ░| ░ █ █ ▒ |▒██▒ ▒██▒|▒▒ ░ ░▓ ░|░░   ░▒ ░| ░    ░  | ░    ░  |         |
Y=▓██   ██▓| ▒██  ██▒|  ▒██ ██░|  ░ ▐██▓░|  ░ ██▒▓░|   ██▒▒▒ | ▓██ ░▒░ | ▒ ▒ ░░  | ░ ░     | ░ ░     |
Z=▒███████▒|▒ ▒ ▒ ▄▀░|░ ▒ ▄▀▒░ |  ▄▀▒   ░|▒███████▒|░▒▒ ▓░▒░▒|░░▒ ▒ ░ ▒|░ ░ ░ ░ ░|  ░ ░    |░        |
0= ▄▄▄▄  |▓█████▄|▒██  ▀█|░██▄▄▄█| ▓█   ▓| ▒▒   ▓|  ▒   ▒|  ░   ▒|  █████|       |
1=    ▄▄|  ▄███|    ███|    ███|    ███|    ███|    ███|    ███|  ▄█████|       |
.=   |   |   |   |██▓|▒▓▒|░▒ |░  | ░ | ░ |
 = | | | | | | | | |
'''

FONT = {}
for _line in _FONT_RAW.strip('\n').split('\n'):
    if '=' not in _line:
        continue
    _ch, _data = _line.split('=', 1)
    FONT[_ch] = _data.split('|')[:10]


def render_text(text):
    rows = [''] * 10
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[' '])
        for i in range(10):
            rows[i] += glyph[i]
    return [r.rstrip() for r in rows]


def build_banner(title, author='by @439K'):
    body = render_text(title)
    width = max(len(r) for r in body)
    out = [s.center(width).rstrip() for s in STARS]
    out.append('')
    out += [r.center(width) for r in body]
    if author:
        out += ['', author.center(width)]
    return out


                                                                       

_EINSTEIN_B64 = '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'


def _einstein():
    return zlib.decompress(base64.b64decode(_EINSTEIN_B64)).decode('utf-8').split('\n')


def rgb_escape(r, g, b):
    return f'\033[38;2;{r};{g};{b}m'


def reset_color():
    return '\033[0m'


def blend_color(c1, c2, t):
    return (int(c1[0] + (c2[0] - c1[0]) * t), int(c1[1] + (c2[1] - c1[1]) * t), int(c1[2] + (c2[2] - c1[2]) * t))


def gradient(start_color, end_color, steps):
    return [blend_color(start_color, end_color, i / max(1, steps - 1)) for i in range(steps)]


def adjust_brightness(color, factor):
    r, g, b = color
    return (max(0, min(255, int(r * factor))), max(0, min(255, int(g * factor))), max(0, min(255, int(b * factor))))


GLITCH_CHARS = '@#$%&*+=-?/\\|<>[]{}01'


def glitch_text(line, intensity):
    out = ''
    for c in line:
        if c != ' ' and random.random() < intensity:
            out += random.choice(GLITCH_CHARS)
        else:
            out += c
    return out


def ascii_glitch_intro(ascii_lines, duration=4.0):
    steps = 50
    delay = duration / steps
    sys.stdout.write('\033[2J\033[H')
    for i in range(steps):
        t = i / (steps - 1)
        r, g, b = blend_color((138, 43, 226), (0, 120, 255), t)
        sys.stdout.write('\033[H')
        for line in ascii_lines:
            offset = ' ' * random.randint(0, int(6 * (1.0 - t)))
            if '\x1b' in line:
                sys.stdout.write(offset + line + '\033[0m\n')
            else:
                sys.stdout.write(f'{offset}\033[38;2;{r};{g};{b}m{glitch_text(line, 1.0 - t)}\033[0m\n')
        sys.stdout.write('\033[J')
        sys.stdout.flush()
        time.sleep(delay)
    time.sleep(0.15)
    os.system('cls' if os.name == 'nt' else 'clear')


def animate_color_cycle(c1, c2, steps=100):
    step, direction = 0, 1
    while True:
        yield blend_color(c1, c2, step / (steps - 1))
        step += direction
        if step >= steps - 1:
            direction = (-1)
        else:
            if step <= 0:
                direction = 1


def animate_float_cycle(a, b, steps=100):
    step, direction = 0, 1
    while True:
        yield (a + (b - a) * (step / (steps - 1)))
        step += direction
        if step >= steps - 1:
            direction = (-1)
        else:
            if step <= 0:
                direction = 1


def animate_box_edges(box_width, box_height, visible_frac=0.55):
    perim = 2 * (box_width + box_height - 2)
    visible = max(1, int(perim * visible_frac))
    step = 0
    while True:
        mask = [False] * perim
        for i in range(visible):
            mask[(step + i) % perim] = True
        yield mask
        step = (step + 1) % perim


def build_box(title, items, box_width, box_height, padding=2):
    inner_w = box_width - 2
    lines = [' ' * max(padding - 2, 0) + title.center(inner_w), '─' * inner_w]
    for it in items:
        lines.append(' ' * padding + it.ljust(inner_w))
    while len(lines) < box_height:
        lines.append(' ' * padding + ' ' * inner_w)
    return lines


def _shimmer_text(text, base_rgb, phase, spread=10):
    width = len(text)
    if width == 0:
        return text
    pos = phase % max(1, width)
    out = []
    for idx, ch in enumerate(text):
        dist = abs(idx - pos)
        dist = min(dist, width - dist)
        intensity = max(0.0, 1.0 - dist / max(1, spread))
        r, g, b = adjust_brightness(base_rgb, 0.65 + 0.95 * intensity)
        out.append(f'{rgb_escape(r, g, b)}{ch}')
    out.append(reset_color())
    return ''.join(out)


def render_frame(ascii_lines, box, color_escape, edge_mask, box_width, box_height, padding,
                 left_margin=2, box_colors=None, selected_box=None, shimmer_phase=0, pulse=1.0,
                 ascii_offset_x=0):
    if box_colors is None:
        box_colors = [None]
    out = []
    for line in ascii_lines:
        if '\x1b' in line:
            out.append(' ' * max(0, int(ascii_offset_x)) + line)
        else:
            out.append(f"{color_escape}{' ' * max(0, int(ascii_offset_x))}{line}{reset_color()}")
    out.append('')
    for y in range(box_height + 2):
        parts = []
        for i, bx in enumerate([box]):
            specific_color = box_colors[i]
            if isinstance(specific_color, list):
                base_rgb = specific_color[min(y, len(specific_color) - 1)]
            elif specific_color is not None:
                base_rgb = specific_color
            else:
                base_rgb = (135, 206, 250)
            if selected_box is not None and i == selected_box:
                base_rgb = adjust_brightness(base_rgb, 1.05 + 0.35 * max(0.0, min(1.0, pulse)))
            box_color_escape = rgb_escape(*base_rgb)
            if y == 0:
                seg = ['─' if edge_mask[x] else ' ' for x in range(box_width - 2)]
                parts.append(f"{box_color_escape}╭{''.join(seg)}╮{reset_color()}")
            elif y == box_height + 1:
                seg = []
                for x in range(box_width - 2):
                    idx = box_width - 2 + (box_height - 1) + (box_width - 2 - x)
                    seg.append('─' if edge_mask[idx] else ' ')
                parts.append(f"{box_color_escape}╰{''.join(seg)}╯{reset_color()}")
            else:
                content = bx[y - 1][:box_width - 2].ljust(box_width - 2)
                left_idx = box_width - 2 + (y - 1)
                right_idx = 2 * (box_width - 2) + (box_height - 1) + (box_height - 1 - (y - 1))
                left_pipe = '│' if edge_mask[left_idx] else ' '
                right_pipe = '│' if edge_mask[right_idx] else ' '
                if y - 1 == 0 or content.lstrip().startswith('▶'):
                    pad_left = len(content) - len(content.lstrip(' '))
                    pad_right = len(content) - len(content.rstrip(' '))
                    inner = content[pad_left:len(content) - pad_right] if pad_right > 0 else content[pad_left:]
                    shimmer = _shimmer_text(inner, base_rgb, shimmer_phase + i * 7, spread=8)
                    parts.append(f"{box_color_escape}{left_pipe}{' ' * pad_left}{shimmer}{' ' * pad_right}{right_pipe}{reset_color()}")
                else:
                    parts.append(f'{box_color_escape}{left_pipe}{content}{right_pipe}{reset_color()}')
        out.append(' ' * left_margin + (' ' * padding).join(parts))
    return '\n'.join(out)


def paint(frame, extra=''):
    sys.stdout.write('\033[H' + frame + extra + '\n\033[J')
    sys.stdout.flush()


                                                                    
STRING_RE = re.compile(rb'[\x20-\x7e]{5,}')
KEYWORDS = ('licen', 'trial', 'expire', 'key', 'serial', 'valid', 'activat', 'demo', 'limit')


def u16(b, o):
    return int.from_bytes(b[o:o + 2], 'little')


def u32(b, o):
    return int.from_bytes(b[o:o + 4], 'little')


def _detect(path):
    with open(path, 'rb') as f:
        head = f.read(4)
    if head[:2] == b'MZ':
        with open(path, 'rb') as f:
            blob = f.read()
        return 'pyinstaller' if (b'PyInstaller' in blob or b'MEIPASS' in blob) else 'pe'
    if head[:4] in (b'\x03\xf3\r\n', b'\x42\x0d\x0d\x0a') or path.endswith('.pyc'):
        return 'pyc'
    if zipfile.is_zipfile(path):
        return 'zip'
    if path.endswith('.py'):
        return 'py'
    return 'unknown'


def _prepare(path, out_dir):
    if not os.path.exists(path):
        raise FileNotFoundError(f'introuvable : {path}')
    target = os.path.join(out_dir, os.path.splitext(os.path.basename(path))[0])
    os.makedirs(target, exist_ok=True)
    return target


def _backup(path, out_dir):
    bdir = os.path.join(out_dir, '_backup')
    os.makedirs(bdir, exist_ok=True)
    dst = os.path.join(bdir, os.path.basename(path))
    if not os.path.exists(dst):
        shutil.copy2(path, dst)
    return dst


def a_unpack(path, out_dir):
    target = _prepare(path, out_dir)
    kind = _detect(path)
    lines = [f'  Type : {kind}', f'  Sortie : {target}']
    if kind == 'pyinstaller':
        try:
            import pyinstxtractor
        except ImportError:
            return '\n'.join(lines + ['  [!] pip install pyinstxtractor'])
        cwd = os.getcwd()
        try:
            os.chdir(target)
            pyinstxtractor.main([path])
        finally:
            os.chdir(cwd)
        lines.append('  Extraction terminée.')
    elif kind == 'zip':
        with zipfile.ZipFile(path) as z:
            z.extractall(target)
            lines.append(f'  {len(z.namelist())} entrées extraites.')
    else:
        shutil.copy2(path, target)
        lines.append('  Copie simple.')
    return '\n'.join(lines)


def a_decompile(path, out_dir):
    if not path.endswith('.pyc'):
        return "  [!] Ce n'est pas un .pyc"
    target = _prepare(path, out_dir)
    dst = os.path.join(target, os.path.splitext(os.path.basename(path))[0] + '.py')
    last = 'decompyle3 / uncompyle6 absent'
    for module in ('decompyle3', 'uncompyle6'):
        try:
            mod = __import__(module)
            mod.decompile_file(path, dst)
            if os.path.exists(dst):
                return f'  Décompilé : {dst}'
        except Exception as e:
            last = str(e)
    return f'  [!] Échec : {last}'


def a_strings(path, out_dir):
    target = _prepare(path, out_dir)
    with open(path, 'rb') as f:
        blob = f.read()
    strings = [s.decode('latin-1') for s in STRING_RE.findall(blob)]
    dump = os.path.join(target, 'strings.txt')
    with open(dump, 'w', encoding='utf-8', errors='ignore') as f:
        f.write('\n'.join(strings))
    return f'  {len(strings)} chaînes -> {dump}'


def a_patch(path, out_dir):
    _backup(path, out_dir)
    target = _prepare(path, out_dir)
    with open(path, 'rb') as f:
        blob = bytearray(f.read())
    applied = []
    for old, new in ((b'False', b'True '), (b'trial', b'valid'), (b'expired', b'valid  ')):
        idx = blob.find(old)
        if idx != -1:
            blob[idx:idx + len(old)] = new
            applied.append(f'    {old.decode()} -> {new.decode()}')
    if not applied:
        return '  Aucun motif de licence trouvé.'
    out_file = os.path.join(target, 'patched_' + os.path.basename(path))
    with open(out_file, 'wb') as f:
        f.write(blob)
    return '\n'.join(['  Patchs :'] + applied + [f'  Sortie : {out_file}'])


def crack(path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = path.strip().strip('"').strip("'")
    try:
        kind = _detect(path)
        if kind == 'pyinstaller':
            return a_unpack(path, out_dir) + '\n' + a_strings(path, out_dir)
        if kind == 'pyc':
            return a_decompile(path, out_dir)
        if kind == 'zip':
            return a_unpack(path, out_dir)
        return a_strings(path, out_dir) + '\n' + a_patch(path, out_dir)
    except Exception as e:
        return f'  [!] {type(e).__name__} : {e}'


                                                                             
def load_tools():
    if not os.path.exists(EXTRA_FILE):
        return []
    try:
        with open(EXTRA_FILE, encoding='utf-8') as f:
            return [(n, p) for n, p in json.load(f)]
    except Exception:
        return []


def save_tools(tools):
    with open(EXTRA_FILE, 'w', encoding='utf-8') as f:
        json.dump([list(t) for t in tools], f, indent=2, ensure_ascii=False)


def launch(path):
    exe = path if os.path.isabs(path) else os.path.join(BASE_DIR, path)
    if not os.path.exists(exe):
        return f'  [!] Introuvable : {path}'
    try:
        if exe.lower().endswith('.py'):
            subprocess.run([PY, '-u', exe], cwd=BASE_DIR)
        else:
            subprocess.run([exe], cwd=os.path.dirname(exe))
        return None
    except Exception as e:
        return f'  [!] {e}'


def ensure_deps():
    marker = os.path.join(BASE_DIR, '.installed')
    deps = ['colorama', 'requests', 'beautifulsoup4', 'pyinstxtractor', 'uncompyle6', 'decompyle3']
    stamp = hashlib.md5('|'.join(deps).encode()).hexdigest()
    if os.path.exists(marker):
        try:
            with open(marker) as f:
                if f.read().strip() == stamp:
                    return
        except Exception:
            pass
    os.system('cls' if os.name == 'nt' else 'clear')
    print('Installation des dépendances ...')
    try:
        subprocess.run([PY, '-m', 'pip', 'install', *deps, '--disable-pip-version-check'], cwd=BASE_DIR)
    except Exception as e:
        print('pip indisponible :', e)
    try:
        with open(marker, 'w') as f:
            f.write(stamp)
    except Exception:
        pass


                                                                        
MENU = [
    ('[01] Cracker un fichier', 'crack'),
    ('[02] Ajouter un outil', 'add'),
    ('[03] Ouvrir un outil', 'open'),
]

BANNER = None
BOX_W = 40
BOX_H = 5


def draw(box, sel, mode, typed, ask_list, answers, report, tick, colors_cycle, bright_cycle, edge_cycle):
    r, g, b = next(colors_cycle)
    bright = next(bright_cycle)
    mask = next(edge_cycle)
    inv = 1.7 - bright
    colors = [[adjust_brightness(c, inv) for c in gradient((255, 140, 0), (138, 43, 226), BOX_H + 2)]]

    display = list(box)
    if mode in ('menu', 'tools') and 0 <= sel < len(display) - 2:
        idx = 2 + sel
        if idx < len(display):
            display[idx] = '▶' + display[idx][1:]

    frame = render_frame(BANNER, display, rgb_escape(r, g, b), mask, BOX_W, BOX_H, 2, 2,
                         colors, 0, tick, (bright - 0.5) / 0.7,
                         int((math.sin(tick * 0.07) + 1.0) / 2.0 * 2.0))

    if mode == 'input':
        extra = (f"\n  {rgb_escape(0, 255, 255)}{ask_list[len(answers)]} :{reset_color()} {typed}█\n"
                 f"  {rgb_escape(90, 90, 90)}Entrée valider   Échap annuler{reset_color()}")
    elif mode == 'done':
        extra = ('\n' + report + '\n'
                 f"  {rgb_escape(120, 120, 120)}[Entrée] retour{reset_color()}")
    elif mode == 'tools':
        extra = (f"\n  {rgb_escape(90, 90, 90)}↑ ↓ choisir   Entrée lancer   Échap retour{reset_color()}")
    else:
        extra = (f"\n  {rgb_escape(90, 90, 90)}↑ ↓ naviguer   Entrée valider{reset_color()}")
    paint(frame, extra)


def main():
    global BANNER
    _b = build_banner('CRACK MAGIC V.1.0', 'by @439K')
    _e = _einstein()
    BANNER = ['  ' + x for x in _e] + [''] + _b
    ascii_glitch_intro(BANNER, 4.0)

    cols, _ = shutil.get_terminal_size(fallback=(120, 44))
    global BOX_W
    BOX_W = max(30, min(46, cols - 8))

    colors_cycle = animate_color_cycle((135, 206, 250), (138, 43, 226), steps=100)
    bright_cycle = animate_float_cycle(0.5, 1.2, steps=100)
    edge_cycle = animate_box_edges(BOX_W, BOX_H, 0.55)

    mode, typed, report = 'menu', '', ''
    ask_list, answers = [], []
    sel, sel_tool = 0, 0
    tools = load_tools()

    while True:
        if mode == 'tools':
            if tools:
                items = [n for n, _ in tools] + ['.. Retour']
                box = build_box('OUTILS', items, BOX_W, max(BOX_H, len(items) + 2))
            else:
                box = build_box('OUTILS', ['(aucun outil ajouté)', '.. Retour'], BOX_W, BOX_H)
        else:
            box = build_box('CRACK MAGIC', [l for l, _ in MENU], BOX_W, BOX_H)

        draw(box, sel_tool if mode == 'tools' else sel, mode, typed, ask_list, answers,
             report, random.randint(0, 999) if False else _tick(), colors_cycle,
             bright_cycle, edge_cycle)

        if msvcrt is None:
            time.sleep(0.05)
            continue
        if not msvcrt.kbhit():
            time.sleep(0.05)
            continue
        key = msvcrt.getch()

        if mode == 'done':
            if key in (b'\r', b' '):
                mode = 'menu'
            continue

        if mode == 'input':
            if key == b'\x1b':
                mode = 'menu'
            elif key == b'\r':
                answers.append(typed.strip().strip('"'))
                typed = ''
                if len(answers) >= len(ask_list):
                    if ask_list[0].startswith('Nom'):
                        name, path = answers[0], answers[1]
                        tools.append((name, path))
                        save_tools(tools)
                        report = f'  Ajouté : {name}\n  -> {path}'
                    else:
                        report = crack(answers[0], OUT_DIR)
                    answers, ask_list, mode = [], [], 'done'
            elif key == b'\x08':
                typed = typed[:-1]
            else:
                typed += key.decode('utf-8', errors='ignore')
            continue

        if mode == 'tools':
            if key in (b'\x00', b'\xe0'):
                k2 = msvcrt.getch()
                if k2 == b'H' and tools:
                    sel_tool = (sel_tool - 1) % len(tools)
                elif k2 == b'P' and tools:
                    sel_tool = (sel_tool + 1) % len(tools)
            elif key == b'\x1b':
                mode = 'menu'
            elif key == b'\r':
                if not tools or sel_tool >= len(tools):
                    mode = 'menu'
                else:
                    err = launch(tools[sel_tool][1])
                    if err:
                        report, mode = err, 'done'
                    else:
                        os.system('cls' if os.name == 'nt' else 'clear')
            continue

        if key in (b'\x00', b'\xe0'):
            k2 = msvcrt.getch()
            if k2 == b'H':
                sel = (sel - 1) % len(MENU)
            elif k2 == b'P':
                sel = (sel + 1) % len(MENU)
            continue

        ch = key.decode('utf-8', errors='ignore').lower()
        if ch in ['w', 'k']:
            sel = (sel - 1) % len(MENU)
        elif ch in ['s', 'j']:
            sel = (sel + 1) % len(MENU)
        elif key == b'\r':
            act = MENU[sel][1]
            if act == 'crack':
                ask_list, answers, typed, mode = ['Chemin du fichier'], [], '', 'input'
            elif act == 'add':
                ask_list, answers, typed, mode = ['Nom du bouton', 'Chemin du script'], [], '', 'input'
            else:
                tools = load_tools()
                sel_tool = 0
                mode = 'tools'


_TICK = [0]


def _tick():
    _TICK[0] += 1
    return _TICK[0]


if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        ensure_deps()
        main()
    except Exception:
        sys.stdout.write(reset_color() + '\n')
        traceback.print_exc()
        print('\n--- une touche pour fermer ---')
        try:
            msvcrt.getch()
        except Exception:
            input()