# Pinta a malha com 4 vistas em alta (frente, costas, dois perfis), achando o ângulo de cada perfil
import json, sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
M = json.load(open('/tmp/malha.json'))
P = np.array(M['p']).reshape(-1, 3); N = np.array(M['n']).reshape(-1, 3); I = np.array(M['i']).reshape(-1, 3)
U = '/mnt/user-data/uploads/'
VISTAS = [(U + 'fd8210d5-avatar-corpo-inteiro-metal.jpg', 0, 2.5, 8),
          (U + '8b8bb56b-vista-costas.jpg', 180, 1.2, 25),
          (U + 'b6404dfa-vista-lado-pele.jpg', -75, 1.2, 0),
          (U + '7a864cd2-vista-lado-metal.jpg', 75, 1.2, 0)]
lin = lambda c: np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def mascara(a):
    sat = a.max(-1) - a.min(-1)
    fundo = ~((a.mean(-1) < 0.55) | (sat > 0.12))
    # fundo estrito para o preenchimento: perto da cor do fundo da borda, quase sem cor
    borda = np.concatenate([a[:10].reshape(-1, 3), a[:, :10].reshape(-1, 3), a[:, -10:].reshape(-1, 3)])
    bgc = np.median(borda, 0)
    estrito = (np.abs(a - bgc).sum(-1) < 0.16) & (sat < 0.05)
    mf = Image.fromarray((estrito * 255).astype(np.uint8)); H, W = fundo.shape
    for sx, sy in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1), (W // 2, 0), (0, H // 2), (W - 1, H // 2), (W // 2, H - 1)]:
        if mf.getpixel((sx, sy)) == 255: ImageDraw.floodfill(mf, (sx, sy), 128)
    pessoa = np.asarray(mf) != 128
    ys = np.where(pessoa.sum(1) >= 4)[0]; y0, y1 = ys.min(), ys.max()
    corte = int(y0 + 0.18 * (y1 - y0)); pessoa[corte:] &= ~fundo[corte:]
    escuro = a.mean(-1) < 0.3            # cabelo no alto, botas embaixo
    ys = np.where(escuro.sum(1) >= 3)[0]; y0, y1 = ys.min(), ys.max()
    global ESTRITO
    ESTRITO = np.asarray(Image.fromarray((estrito * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0
    return pessoa, y0, y1
def eixos(phi):
    f = np.radians(phi); return np.array([np.sin(f), 0, np.cos(f)]), np.array([np.cos(f), 0, -np.sin(f)])
def projetar(phi, y0, y1, cx):
    c, r = eixos(phi); s = P @ r; y = P[:, 1]
    k = (y1 - y0) / (y.max() - y.min())
    return c, r, cx + (s - (s.min() + s.max()) / 2) * k, y0 + (y.max() - y) * k, k
def centro_x(pessoa, y0, y1):
    global CX_ESCURO
    # centro pela faixa do tronco e das pernas (sem braços muito abertos): mediana das colunas
    return CX_ESCURO
soma = np.zeros((len(P), 3)); peso = np.zeros(len(P)); alt = P[:, 1].max() - P[:, 1].min()
for caminho, phi0, pw, busca in VISTAS:
    a = np.asarray(Image.open(caminho).convert('RGB')).astype(float) / 255
    pessoa, y0, y1 = mascara(a)
    CX_ESCURO = np.median(np.where(a.mean(-1) < 0.3)[1])
    cx = centro_x(pessoa, y0, y1)
    # procura o ângulo que melhor encaixa a silhueta (IoU em baixa resolução)
    esc = 4; pm = pessoa[::esc, ::esc]; melhor = (-1, phi0)
    for phi in range(phi0 - busca, phi0 + busca + 1, 3):
        c, r, px, py, k = projetar(phi, y0, y1, cx)
        g = np.zeros_like(pm); gx = np.clip((px / esc).astype(int), 0, pm.shape[1] - 1); gy = np.clip((py / esc).astype(int), 0, pm.shape[0] - 1)
        g[gy, gx] = True
        g = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
        iou = (g & pm).sum() / (g | pm).sum()
        if iou > melhor[0]: melhor = (iou, phi)
    phi = melhor[1]
    c, r, px, py, k = projetar(phi, y0, y1, cx)
    d = P @ c; s = P @ r; y = P[:, 1]
    # cabeça alinhada à parte: centro da cabeça na imagem x centro da cabeça na malha
    cab = y > y.min() + 0.87 * (y.max() - y.min())
    faixa = pessoa[y0:int(y0 + 0.12 * (y1 - y0))]
    xs_cab = np.where(faixa)[1]
    if len(xs_cab):
        cx_img = (np.percentile(xs_cab, 2) + np.percentile(xs_cab, 98)) / 2
        cx_mal = (s[cab].min() + s[cab].max()) / 2
        px = np.where(cab, cx_img + (s - cx_mal) * k, px)
    G = 300; cel = alt / G
    gx = ((s - s.min()) / cel).astype(int); gy = ((y.max() - y) / cel).astype(int)
    prof = np.full((gy.max() + 1, gx.max() + 1), -1e9); np.maximum.at(prof, (gy, gx), d)
    pm2 = prof.copy()
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): pm2 = np.maximum(pm2, np.roll(np.roll(prof, dy, 0), dx, 1))
    vis = d >= pm2[gy, gx] - 0.02 * alt
    raio = max(2, a.shape[0] // 200)
    pe = np.asarray(Image.fromarray((pessoa * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(raio * 2 + 1))) > 0
    H, W = pe.shape
    yy = np.clip(py.round().astype(int), 0, H - 1); xx = np.clip(px.round().astype(int), 0, W - 1)
    ok = pe[yy, xx] & ~ESTRITO[yy, xx]
    w = np.clip(N @ c, 0, 1) ** 3 * vis * ok * pw
    xi = np.clip(px, 0, W - 1.001); yi = np.clip(py, 0, H - 1.001); x0 = xi.astype(int); y0i = yi.astype(int); fx = (xi - x0)[:, None]; fy = (yi - y0i)[:, None]
    am = a[y0i, x0] * (1 - fx) * (1 - fy) + a[y0i, x0 + 1] * fx * (1 - fy) + a[y0i + 1, x0] * (1 - fx) * fy + a[y0i + 1, x0 + 1] * fx * fy
    soma += lin(am) * w[:, None]; peso += w
    print(caminho.split('/')[-1], 'ângulo', phi, 'IoU', round(melhor[0], 3), 'pontos com cor', int((w > 0).sum()))
cor = np.where(peso[:, None] > 1e-4, soma / np.maximum(peso, 1e-4)[:, None], np.nan)
viz = [[] for _ in range(len(P))]
for t in I:
    for q in range(3): viz[t[q]].extend([t[(q + 1) % 3], t[(q + 2) % 3]])
for _ in range(40):
    falta = np.where(np.isnan(cor[:, 0]))[0]
    if not len(falta): break
    for v in falta:
        vs = [u for u in viz[v] if not np.isnan(cor[u, 0])]
        if vs: cor[v] = cor[vs].mean(0)
print('sem cor', int(np.isnan(cor[:, 0]).sum()))
cor = np.nan_to_num(cor, nan=0.03)
json.dump(cor.reshape(-1).round(4).tolist(), open('/tmp/cores.json', 'w'))
