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
    _w = max(len(x) for x in _b)
    _e = _einstein()
    _pad = ' ' * max(0, (_w - 50) // 2)
    BANNER = [_pad + x for x in _e] + [''] + _b[2:]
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