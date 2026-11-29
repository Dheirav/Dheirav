"""24x24-ish pixel sprites built from primitives, with an automatic outline pass."""
N = 26
def blank(): return [['.']*N for _ in range(N)]
def disc(g, cx, cy, r, ch):
    for y in range(N):
        for x in range(N):
            if (x-cx)**2 + (y-cy)**2 <= r*r: g[y][x] = ch
def erase(g, cx, cy, r):
    for y in range(N):
        for x in range(N):
            if (x-cx)**2 + (y-cy)**2 <= r*r: g[y][x] = '.'
def box(g, x0, y0, x1, y1, ch):
    for y in range(max(0,y0), min(N,y1+1)):
        for x in range(max(0,x0), min(N,x1+1)): g[y][x] = ch
def tri(g, cx, ytop, ybot, wtop, wbot, ch):
    n = ybot - ytop
    for i in range(n+1):
        w = wtop + (wbot-wtop)*i//max(1,n)
        box(g, cx-w//2, ytop+i, cx+w//2, ytop+i, ch)
def outline(g, ch='K'):
    src = [row[:] for row in g]
    for y in range(N):
        for x in range(N):
            if src[y][x] != '.': continue
            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                nx, ny = x+dx, y+dy
                if 0 <= nx < N and 0 <= ny < N and src[ny][nx] not in ('.', ch):
                    g[y][x] = ch; break

def chess():
    g = blank()
    disc(g, 13, 6, 3, 'W')                 # head
    box(g, 11, 9, 15, 11, 'W')             # neck
    box(g, 9, 11, 17, 12, 'W')             # collar
    tri(g, 13, 13, 19, 5, 13, 'W')         # body
    box(g, 7, 20, 19, 21, 'S')             # base
    box(g, 11, 10, 12, 11, 'S')
    outline(g)
    return g, {'W':'#F2F2F5','S':'#9AA3B8','K':'#1B2233'}

def uke():
    g = blank()
    disc(g, 12, 17, 6, 'B')                # lower bout
    disc(g, 12, 11, 4, 'B')                # upper bout
    box(g, 11, 2, 13, 9, 'N')              # neck
    box(g, 10, 1, 14, 3, 'H')              # headstock
    disc(g, 12, 16, 2, 'K')                # sound hole
    for x in (11, 12, 13): box(g, x, 4, x, 20, 'S')
    outline(g)
    return g, {'B':'#D9A05B','N':'#8A5A2B','H':'#6E4520','S':'#F3E4C8','K':'#2A1B0E'}

def chip():
    g = blank()
    disc(g, 12, 12, 9, 'R')
    for a in ((12,3),(12,21),(3,12),(21,12)):
        box(g, a[0]-2, a[1]-1, a[0]+2, a[1]+1, 'W')
    box(g, 4, 11, 8, 13, 'W'); box(g, 16, 11, 20, 13, 'W')
    disc(g, 12, 12, 5, 'W'); disc(g, 12, 12, 4, 'R')
    outline(g)
    return g, {'R':'#C0392B','W':'#F5F5F0','K':'#2B1512'}

def eye():
    g = blank()
    tri(g, 12, 6, 12, 3, 21, 'W')          # upper lid
    tri(g, 12, 12, 18, 21, 3, 'W')         # lower lid
    disc(g, 12, 12, 5, 'I')
    disc(g, 12, 12, 2, 'K')
    box(g, 9, 9, 10, 10, 'W')              # glint
    outline(g)
    return g, {'W':'#F2F4FA','I':'#5B7BC9','K':'#14161F'}

def moon():
    g = blank()
    disc(g, 11, 13, 9, 'M')
    erase(g, 17, 10, 8)
    disc(g, 8, 10, 1, 'C'); disc(g, 7, 16, 1, 'C')
    outline(g)
    return g, {'M':'#E8E2F5','C':'#B9AEDC','K':'#2A2340'}

def news():
    g = blank()
    box(g, 3, 5, 21, 20, 'P')
    box(g, 5, 7, 13, 11, 'D')
    for y in (13, 15, 17): box(g, 5, y, 19, y, 'D')
    for y in (8, 10): box(g, 15, y, 19, y, 'D')
    box(g, 21, 8, 22, 20, 'S')
    outline(g)
    return g, {'P':'#F4F1E4','D':'#4A5568','S':'#C9C3AE','K':'#20242E'}

def photos():
    g = blank()
    box(g, 3, 4, 15, 16, 'P'); box(g, 5, 6, 13, 12, 'A')
    box(g, 10, 9, 22, 21, 'P'); box(g, 12, 11, 20, 17, 'B')
    outline(g)
    return g, {'P':'#F6F4EC','A':'#7FA8D8','B':'#8FC08A','K':'#23262E'}

SPRITES = {1:chess, 2:uke, 3:chip, 4:eye, 5:moon, 6:news, 7:photos}

# ---------- PC-box sprites (smaller, simpler silhouettes) ----------
def helper():
    g = blank()
    box(g, 6, 6, 19, 17, 'M')              # head
    box(g, 9, 9, 11, 11, 'E'); box(g, 14, 9, 16, 11, 'E')
    box(g, 9, 14, 16, 15, 'E')             # mouth
    box(g, 12, 2, 13, 6, 'A'); disc(g, 12, 2, 2, 'A')
    box(g, 4, 10, 5, 14, 'M'); box(g, 20, 10, 21, 14, 'M')
    outline(g)
    return g, {'M':'#9BB3D4','E':'#2E4A6E','A':'#D96C4A','K':'#1A2436'}

def mic():
    g = blank()
    box(g, 9, 3, 16, 14, 'M'); disc(g, 12, 4, 4, 'M'); disc(g, 12, 13, 4, 'M')
    for y in (6, 8, 10): box(g, 10, y, 15, y, 'D')
    box(g, 6, 13, 7, 16, 'S'); box(g, 18, 13, 19, 16, 'S')
    box(g, 6, 16, 19, 17, 'S'); box(g, 11, 17, 14, 21, 'S')
    box(g, 8, 21, 17, 22, 'S')
    outline(g)
    return g, {'M':'#C6CBD8','D':'#5A6478','S':'#8A93A6','K':'#1D2230'}

def clipboard():
    g = blank()
    box(g, 4, 3, 20, 22, 'B'); box(g, 6, 6, 18, 20, 'P')
    box(g, 9, 1, 15, 5, 'C')
    for y in (9, 12, 15): box(g, 8, y, 16, y, 'D')
    box(g, 8, 17, 12, 18, 'G')
    outline(g)
    return g, {'B':'#8A6A45','P':'#F4F1E4','C':'#B0B7C4','D':'#6B7686','G':'#4FA05A','K':'#22252E'}

def calendar():
    g = blank()
    box(g, 3, 5, 21, 21, 'P'); box(g, 3, 5, 21, 9, 'R')
    box(g, 7, 2, 8, 6, 'D'); box(g, 16, 2, 17, 6, 'D')
    for y in (12, 15, 18):
        for x in (6, 10, 14, 18): box(g, x, y, x+1, y+1, 'D')
    box(g, 13, 14, 14, 15, 'G'); box(g, 15, 13, 16, 14, 'G'); box(g, 16, 12, 17, 13, 'G')
    outline(g)
    return g, {'P':'#F5F2E6','R':'#C4574B','D':'#78829A','G':'#3F9E52','K':'#22252E'}

def tag():
    g = blank()
    for i in range(14): box(g, 4+i, 4+i, 17+i-i, 5+i, 'T')
    box(g, 4, 4, 16, 16, 'T')
    tri(g, 16, 16, 22, 12, 1, 'T')
    disc(g, 8, 8, 2, 'H')
    outline(g)
    return g, {'T':'#D9A33C','H':'#F5F1E2','K':'#2A2214'}

def gauge():
    g = blank()
    disc(g, 12, 14, 9, 'F')
    erase(g, 12, 20, 7)
    box(g, 3, 15, 21, 22, '.')
    disc(g, 12, 14, 6, 'P')
    box(g, 11, 8, 12, 14, 'N'); disc(g, 12, 14, 2, 'N')
    box(g, 4, 18, 20, 20, 'B')
    outline(g)
    return g, {'F':'#5FA35A','P':'#F2F0E2','N':'#C4483C','B':'#7C8796','K':'#1E2A20'}

SPRITES.update({8:helper, 9:mic, 10:clipboard, 11:calendar, 12:tag, 13:gauge})

# ---------- trainer sprite from the real avatar ----------
def avatar_sprite(path_png):
    from PIL import Image
    im = Image.open(path_png).convert('RGB').resize((24, 24), Image.LANCZOS)
    im = im.quantize(colors=6, method=Image.MEDIANCUT).convert('RGB')
    seen, pal, g = {}, {}, blank()
    letters = 'ABCDEFGH'
    for y in range(24):
        for x in range(24):
            rgb = im.getpixel((x, y))
            if rgb not in seen:
                c = letters[len(seen)]
                seen[rgb] = c
                pal[c] = '#%02X%02X%02X' % rgb
            g[y+1][x+1] = seen[rgb]
    outline(g)
    pal['K'] = '#1A1F2B'
    return g, pal


def scales():
    """who-pays-for-fairness: a balance, tipped. The question the project asks is
    who absorbs the cost of a fairness constraint, so the beam is not level."""
    g = blank()
    box(g, 12, 4, 13, 20, 'S')          # column
    box(g, 7, 20, 18, 22, 'B')          # base
    box(g, 9, 19, 16, 20, 'B')          # plinth
    disc(g, 12, 4, 1, 'G')              # finial
    for i, x in enumerate(range(4, 22)):  # beam, tilted one step
        box(g, x, 7 + (i // 9), x, 7 + (i // 9), 'G')
    box(g, 4, 8, 4, 11, 'C')            # left hanger
    box(g, 21, 9, 21, 12, 'C')          # right hanger
    box(g, 1, 11, 7, 12, 'L')           # left pan, riding high
    box(g, 2, 13, 6, 13, 'L')
    box(g, 18, 12, 24, 13, 'R')         # right pan, carrying the cost
    box(g, 19, 14, 23, 14, 'R')
    outline(g)
    return g, {'S': '#8A93A8', 'B': '#5C6478', 'G': '#E3C766',
               'C': '#B9C0D0', 'L': '#7FB3E0', 'R': '#E0906F', 'K': '#20242E'}

SPRITES[14] = scales


def brass():
    """BrassBot: a bot for Brass: Birmingham. A brass cog with a game piece
    standing in front of it, ivory so it reads as the same piece as chess().

    Six fat teeth rather than a finer gear, and the piece stands full height
    rather than sitting in the hub: the archive tile renders this through
    gen.half() at 13x13, and anything smaller than these dissolves in the
    majority vote. The gear itself does not survive that reduction - what
    reads at tile size is the ivory piece against brass."""
    g = blank()
    # teeth first; the body discs cap their inner ends and leave the gaps
    for x0, y0, x1, y1 in ((10, 0, 14, 4), (19, 5, 23, 9), (19, 15, 23, 19),
                           (10, 20, 14, 24), (1, 15, 5, 19), (1, 5, 5, 9)):
        box(g, x0, y0, x1, y1, 'H')
    disc(g, 12, 12, 8, 'G')             # rim
    disc(g, 12, 12, 7, 'H')             # brass face
    disc(g, 12, 7, 3, 'P')              # head
    box(g, 10, 10, 14, 12, 'P')         # neck
    box(g, 8, 12, 16, 13, 'P')          # collar
    tri(g, 12, 14, 19, 5, 11, 'P')      # body
    box(g, 6, 20, 18, 21, 'P')          # base
    outline(g)
    return g, {'H': '#C8912F', 'G': '#8A5F1E', 'P': '#F2F2F5', 'K': '#241A08'}

SPRITES[15] = brass

def lifeclock():
    """ConwayClock: a digital clock computed inside Conway's Game of Life and run
    as a wallpaper. A plain clock face rather than a Life pattern - a glider or a
    cell grid is unreadable once gen.half() takes this to 13x13 for the archive
    tile, and the steel-and-amber case keeps it clear of brass()'s gold disc in
    the same grid."""
    g = blank()
    disc(g, 12, 12, 11, 'B')            # case
    disc(g, 12, 12, 8, 'F')             # face, dark like the wallpaper
    # A euclidean disc ends in one pixel at each cardinal point. Left alone the
    # case's four sprout outline spikes, and the face's four punch through the
    # ring - which at 13x13 reads as a notch in the bottom of the case.
    for x, y in ((12, 1), (12, 23), (1, 12), (23, 12)):
        g[y][x] = '.'
    for x, y in ((12, 4), (12, 20), (4, 12), (20, 12)):
        g[y][x] = 'B'
    box(g, 11, 6, 13, 13, 'A')          # hour hand
    box(g, 12, 11, 17, 13, 'A')         # minute hand, kept clear of the ring
    disc(g, 12, 12, 1, 'A')
    outline(g)
    return g, {'B': '#7E8AA0', 'F': '#12161E', 'A': '#F2B03C', 'K': '#1A2030'}

SPRITES[16] = lifeclock

def potscale():
    """ThirstTrap: a pot standing on a kitchen scale. The whole apparatus the
    app needs. The scale is a slab rather than a drawn appliance because at 26
    pixels the detail turns to mud and only the silhouette survives."""
    g = blank()
    disc(g, 12, 5, 4, 'L')              # crown
    disc(g,  7, 8, 3, 'L')              # left leaf
    disc(g, 17, 8, 3, 'L')              # right leaf
    box(g, 12, 9, 13, 11, 'M')          # stem, only where it shows
    box(g, 6, 12, 19, 13, 'P')          # pot rim
    box(g, 8, 12, 17, 12, 'D')          # soil sitting in the rim
    tri(g, 12, 14, 18, 13, 9, 'P')      # pot body, tapering to the base
    box(g, 2, 19, 23, 23, 'S')          # the scale, wider than the pot
    box(g, 2, 19, 23, 19, 'H')          # lit top edge
    box(g, 5, 21, 11, 22, 'G')          # display window
    outline(g)
    return g, {'L': '#5E9E6B', 'M': '#3F7A4E', 'P': '#B5674A', 'D': '#4A3A2E',
               'S': '#9AA3B5', 'H': '#C4CBD9', 'G': '#1E3A38', 'K': '#20242E'}

SPRITES[17] = potscale


def convert():
    """convertkit: a page going in, an image coming out. Two small panels with
    an arrow between them, because the tool's whole job is turning one kind of
    file into another. The panels are kept narrow so the arrow survives the trip
    down to 13x13 for the archive tile."""
    g = blank()
    box(g, 2, 5, 9, 20, 'P')            # the page going in
    box(g, 7, 5, 9, 7, '.')             # folded corner, cut then filled
    box(g, 7, 7, 9, 7, 'F'); box(g, 7, 5, 7, 7, 'F')
    for y in (10, 13, 16): box(g, 3, y, 8, y, 'D')
    box(g, 16, 5, 23, 20, 'I')          # the result, drawn as a picture frame
    box(g, 17, 6, 22, 19, 'V')
    disc(g, 19, 9, 1, 'P')              # sun
    tri(g, 19, 13, 18, 1, 6, 'H')       # hill
    box(g, 10, 12, 14, 13, 'A')         # arrow shaft
    tri(g, 14, 9, 16, 1, 1, 'A')
    for i in range(4): box(g, 14+i//2, 10+i, 14+i//2, 10+i, 'A'); box(g, 14+i//2, 15-i, 14+i//2, 15-i, 'A')
    outline(g)
    return g, {'P': '#F4F1E4', 'F': '#C9C4B0', 'D': '#6B7686', 'I': '#7E8570',
               'V': '#4C5BA8', 'H': '#3F7A4E', 'A': '#E0873C', 'K': '#1E2230'}

SPRITES[18] = convert

def flightwall():
    """flightwall: a screen with one plane on it. The app is a wallpaper, so
    the screen is the object and the plane is the content. Seen from above,
    swept wings, because a side-on plane is a blob at this size."""
    g = blank()
    box(g, 2, 3, 23, 18, 'B')           # bezel
    box(g, 3, 4, 22, 17, 'S')           # sky
    box(g, 11, 6, 13, 15, 'W')          # fuselage
    disc(g, 12, 6, 1, 'W')              # nose
    tri(g, 12, 9, 12, 3, 13, 'W')       # swept wings
    tri(g, 12, 13, 15, 3, 7, 'W')       # tailplane
    box(g, 5, 15, 8, 15, 'G'); box(g, 16, 14, 20, 14, 'G')   # land edge
    box(g, 11, 19, 13, 21, 'B')         # stand
    box(g, 8, 22, 17, 23, 'B')
    outline(g)
    return g, {'B': '#8A93A6', 'S': '#1E3556', 'W': '#F2F0E2', 'G': '#3F7A4E', 'K': '#1C2230'}

SPRITES[19] = flightwall


# ---------- generic fallback ----------
def generic():
    """Used for a repo that has no sprite of its own yet. A sealed carton with a
    question mark, so an un-illustrated entry reads as 'not drawn yet' rather
    than as a real sprite."""
    g = blank()
    box(g, 4, 7, 21, 21, 'B')          # carton body
    box(g, 4, 7, 21, 10, 'L')          # lid band
    for y, x0, x1 in ((12, 11, 14), (13, 10, 11), (13, 14, 15), (14, 14, 15),
                      (15, 13, 14), (16, 12, 13), (17, 12, 13), (19, 12, 13)):
        box(g, x0, y, x1, y, 'Q')      # question mark
    outline(g)
    return g, {'B': '#C9A46A', 'L': '#E0BE86', 'Q': '#3A2E1C', 'K': '#241C10'}

SPRITES[0] = generic
