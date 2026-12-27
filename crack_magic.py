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
    paint(frame, extra + '\n' + '\n'.join('  ' + _l for _l in _einstein()))


def main():
    global BANNER
    BANNER = build_banner('CRACK MAGIC V.1.0', 'by @439K')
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