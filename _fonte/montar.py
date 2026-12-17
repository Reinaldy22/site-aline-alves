"""Gera ../index.html com as imagens embutidas, para abrir com dois cliques ou mandar como um arquivo só.
Edite _fonte/index.html e rode: python3 _fonte/montar.py"""
import re, base64, pathlib
aqui = pathlib.Path(__file__).parent
s = (aqui / 'index.html').read_text()
tipos = {'jpg': 'image/jpeg', 'webp': 'image/webp', 'png': 'image/png', 'mp4': 'video/mp4'}
def troca(m):
    f = m.group(1)
    if f.endswith('.mp4') or '-anim.' in f:  # animação fica como arquivo ao lado: o iPhone não toca vídeo embutido no HTML
        (aqui.parent / 'img').mkdir(exist_ok=True)
        (aqui.parent / 'img' / f).write_bytes((aqui / 'img' / f).read_bytes())
        return m.group(0)
    dados = base64.b64encode((aqui / 'img' / f).read_bytes()).decode()
    return f'{m.group(0).split("=")[0]}="data:{tipos[f.rsplit(".", 1)[1]]};base64,{dados}"'
s = re.sub(r'(?:src|poster|data-anim)="img/([^"]+)"', troca, s)
(aqui.parent / 'index.html').write_text(s)
print('ok', round(len(s) / 1024), 'KB')
