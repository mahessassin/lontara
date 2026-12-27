# Bangun ~/alih-aksara-lontara/index.html dari halaman Jawa
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def lontara(*teks, spasi=True, ragam='bugis'):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s,ragam:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false', json.dumps(ragam))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(LONTARA, JUDUL, TERIMA, SEMBOYAN, HURUF_A, TANDA_A, SENGAU_A, BACA_A, TANYA_A, GAMBAR_A, TABE) = lontara(
    'Lontara', 'Aksara Lontara', 'Terima kasih', 'Pappaseng', 'Huruf', 'Tanda vokal', 'Huruf sengau', 'Tanda baca', 'Tanya jawab', 'Gambar', "Tabé'")
C_SENGKANG, C_MAKASSAR, C_MAKKUNRAI, C_PINRANG, C_SOMPE, C_IA, C_BONE, C_SULAWESI = lontara('Sengkang', 'Makassar', 'Makkunrai', 'Pinrang', 'sompe', 'ia', 'Boné', 'Sulawési')
C_SENGKANG_MK, = lontara('Sengkang', ragam='makassar')
KA = 'ᨀ'
LANG = 'bug-Bugi'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Lontara (Bugis dan Makassar) secara langsung, lengkap dengan tanda vokal, huruf ngka, mpa, nra, nca, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Lontara · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Lontara Online: Latin ke Aksara Lontara (Bugis dan Makassar) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Lontara: Latin ⇄ aksara Bugis dan Makassar')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/lontara')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/lontara'")
s = s.replace('aksara-jawa.png', 'aksara-lontara.png')
rep('content="#efe5d6" media', 'content="#f0e9ee" media')
rep('content="#1e1712" media', 'content="#1c1419" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Lontara: tulisan {JUDUL} pada gulungan daun lontar"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoSansBuginese-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Lontara (aksara Bugis, Makassar, dan Mandar dari Sulawesi Selatan) dan sebaliknya, dengan tanda vokal i, u, é, o, dan e pepet, huruf sengau ngka, mpa, nra, nca, pilihan ragam Bugis atau Makassar, uraian tiap suku kata, editor gambar untuk meletakkan aksara di atas foto, serta pappaseng (pesan leluhur) Bugis dan Makassar. Tampilannya berwarna ungu sutra sabbe dan kuning daun lontar, dengan gulungan lontar yang bergoyang dan berkilau mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Lontara';src:url('fonts/NotoSansBuginese-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1A00-1A1F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Lontara','Noto Sans Buginese'")
s = s.replace('"Aksara Jawa"', '"Aksara Lontara"')

# Palet ungu sutra sabbe dan kuning daun lontar
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f0e9ee,#1c1419);--g1:light-dark(#c7a9bd,#6a4a60);--g2:light-dark(#d6bfcf,#56394d);--g3:light-dark(#e3d4de,#43303e);--g4:light-dark(#ebe1e8,#2e212b);\n'
       ' --aksen:light-dark(#7a2e5e,#e3a3cc);\n'
       ' --lempeng-garis:light-dark(#2a1b22,#eadcc8);--lempeng-isi:light-dark(#ead9a8,#3b3424);--kilau:light-dark(#ffffff,#f3e8d0);--bulan:light-dark(#f7f1f5,#251b22);--aksen-ink:light-dark(#ffffff,#24101d);\n'
       ' --kayu:light-dark(#6e4630,#a87a5a);--tali:light-dark(#b8862b,#e2b860);\n'
       ' --bg:light-dark(#faf6f8,#151013);--card:light-dark(#fffdfe,#1f181c);--ink:light-dark(#2a1b22,#f1e6ec);\n'
       ' --soft:light-dark(#75606c,#b9a3b0);--line:light-dark(#ecdde5,#3a2c34);--hover:light-dark(#f5ebf1,#2b2026);\n'
       ' --aks:light-dark(#2a1b22,#f6edf2);')
for a, b in [('#3a2717', '#2a1b22'), ('%233a2717', '%232a1b22'), ('#8b5a2b', '#7a2e5e'), ('#e0b787', '#e3a3cc'),
             ('#6e4520', '#2a1b22'), ('#f8f1e6', '#f8f2f5')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "lontar: ['#efe0b2', '#d9c27f']")
rep("sogan: ['#5a3518', '#26140a']", "sabbe: ['#5a1f45', '#2a0c20']")
s = s.replace("['#7a2e5e', 'soga']", "['#7a2e5e', 'ungu sabbe']").replace("['#2a1b22', 'cokelat sogan']", "['#2a1b22', 'tinta gelap']")

# ---------------- Hero: gulungan daun lontar ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 400px}\n'
    '.lempeng-svg text{font-family:\'Aksara Lontara\',\'Noto Sans Buginese\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan pada lembar lontar yang terbentang di antara dua gulungan
BARIS = lontara('Allah subhanahu wa taala', 'Mahésa Muhammad Élba', 'Sipakatau', 'Lontara', spasi=False)
UKURAN = (20, 22, 24, 26)
TEKS = ''.join(f'<text x="262" y="{y}" text-anchor="middle" font-size="{u}">{t}</text>' for t, y, u in zip(BARIS, (300, 366, 432, 498), UKURAN))
def gulungan(x):
    lilit = ''.join(f'<path d="M{x-27},{y} Q{x},{y+7} {x+27},{y}" fill="none" stroke="var(--lempeng-garis)" stroke-width="1" opacity=".35"/>' for y in range(236, 556, 22))
    return (f'<rect x="{x-7}" y="150" width="14" height="500" rx="7" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4"/>'
            f'<rect x="{x-16}" y="140" width="32" height="20" rx="8" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4"/>'
            f'<rect x="{x-16}" y="640" width="32" height="20" rx="8" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4"/>'
            f'<rect x="{x-28}" y="220" width="56" height="350" rx="24" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.6"/>{lilit}')
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="390" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,600 C360,586 410,614 470,600 S560,588 600,598"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Lontara: lembar daun lontar yang digulung pada dua gulungan kayu, dibaca dengan membuka gulungannya.
           Tulisan: nama Allah Subhanahu wa Ta'ala, nama pembuat "Mahesa Muhammad Elba", "Sipakatau" (saling memanusiakan), dan "Lontara". -->
      <g id="lempeng" role="presentation">
        <path d="M118,248 C200,240 324,256 406,248 L406,548 C324,556 200,540 118,548 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>
        <g fill="none" stroke="var(--kayu)" stroke-width="1" opacity=".28"><path d="M140,268 C210,262 314,274 384,268"/><path d="M140,528 C210,522 314,534 384,528"/></g>
        {TEKS}
        <rect x="118" y="240" width="288" height="316" fill="url(#kilau)" opacity=".9"/>
        {gulungan(108)}{gulungan(416)}
        <!-- Benang sutra pengikat -->
        <path d="M108,600 C96,640 104,690 88,724" fill="none" stroke="var(--tali)" stroke-width="4" stroke-linecap="round"/>
        <circle cx="87" cy="730" r="6" fill="var(--tali)"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: gulungan lontar memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik gulungan: kilau menyapu lembar lontar")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -80 + (1 - (1 - p) ** 3) * 460;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Lontara';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../rejang/" title="Alih aksara Rejang">Aksara Rejang</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Lontara</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#pappaseng">Pappaseng</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{TABE}</span> Tabé\'</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Lontara</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#pappaseng">Pappaseng</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa" href="../rejang/">Aksara Rejang</a>')
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Ketik dalam huruf Latin, aksara Lontara langsung muncul, untuk bahasa Bugis maupun Makassar. Bisa juga sebaliknya, dari aksara ke Latin.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Aksara Lontara").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Lontara di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di tanah Bugis.
Sipakatau, sipakalebbi, sipakainge.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Pappaseng acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Lontara di sini. Konsonan akhir tidak tertulis dalam Lontara, jadi hasil Latinnya hanya suku kata terbuka; lengkapi sendiri, misalnya <i>Makasa</i> menjadi <i>Makassar</i>.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Lontara tidak punya pasangan atau virama: konsonan di akhir suku kata, termasuk ng, n, glotal, dan huruf rangkap, <b>tidak ditulis</b>: <b>Makassar</b> → <span class="aks">{C_MAKASSAR}</span>. '
       f'<b>e</b> = pepet, <b>é</b> = tanda e: <b>Boné</b> → <span class="aks">{C_BONE}</span>. '
       f'Pada ragam Bugis, <b>ngk mp nr nc</b> di depan vokal memakai huruf sengau: <b>Sengkang</b> → <span class="aks">{C_SENGKANG}</span>. '
       f'Vokal berurutan ditulis dengan huruf a: <b>ia</b> → <span class="aks">{C_IA}</span>. Titik dan koma menjadi pallawa <span class="aks">᨞</span>; ketik <b>§</b> untuk tanda akhir bagian <span class="aks">᨟</span>. Angka tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Lontara</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Lontara di aplikasi lain?</b> Pasang font aksara Lontara, misalnya Noto Sans Buginese, agar tanda vokalnya tersusun seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Buginese">Font Noto</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lontara: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Lontara','Noto Sans Buginese',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, SENGAU, VOKAL, A, PALLAWA, BAGIAN, NAMA_VOKAL } = window.AksaraLontara;\n"
    "  // Ragam: dari alamat (?ragam=makassar), pilihan terakhir, atau Bugis\n"
    "  try { window.AksaraLontara.aturRagam(new URLSearchParams(location.search).get('ragam') || localStorage.getItem('akslt-ragam') || 'bugis'); } catch (e) {}")
s = s.replace("'aksj-'", "'akslt-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Lontara')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Lontara';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Lontara' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = a === 'maju' ? '{LANG}' : 'bug';\n    latin.lang = a === 'maju' ? 'bug' : '{LANG}';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Lontara', 'Sulawési', 'Makassar', 'Boné', 'Wajo', 'Sengkang', 'Pinrang', 'Sipakatau', 'Pinisi'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya', ngk: 'ngka', mp: 'mpa', nr: 'nra', nc: 'nca' };
  const DASAR = ['k', 'g', 'ng', 'p', 'b', 'm', 't', 'd', 'n', 'c', 'j', 'ny', 'y', 'r', 'l', 'w', 's'];
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a')).join('') + tile(A, 'a', 'huruf vokal') + tile(KONS.h, 'ha');
  $('g-ngimbang').innerHTML = ['ngk', 'mp', 'nr', 'nc'].map(l => tile(SENGAU[l], NAMA_K[l], `${l} di depan vokal`)).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'é', 'o', 'e'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda /, ''))).join('');
  $('g-pada').innerHTML = tile(PALLAWA, '.', 'pallawa') + tile(BAGIAN, '§', 'akhir bagian');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Lontara agar tampil rapi, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Pappaseng (pengganti paribasan) ----------------
PAPPASENG = [
    {'l': 'Sipakatau, sipakalebbi, sipakainge', 'r': 'bugis',
     'a': 'Saling memanusiakan, saling memuliakan, saling mengingatkan.', 's': 'Pappaseng Bugis'},
    {'l': 'Taro ada taro gau', 'r': 'bugis',
     'a': 'Kata sejalan dengan perbuatan: apa yang diucapkan, itu yang dikerjakan.', 's': 'Pappaseng Bugis'},
    {'l': 'Resopa temmangingngi namalomo naletei pammase dewata', 'r': 'bugis',
     'a': 'Hanya kerja keras tanpa kenal lelah yang akan dititi rahmat Tuhan.', 's': 'Pappaseng Bugis'},
    {'l': 'Mali siparappe, rebba sipatokkong, malilu sipakainge', 'r': 'bugis',
     'a': 'Hanyut saling menepikan, rebah saling menegakkan, khilaf saling mengingatkan.', 's': 'Pappaseng Bugis'},
    {'l': "Siri' na pacce", 'r': 'makassar',
     'a': 'Harga diri dan rasa pedih atas penderitaan sesama: dua nilai utama orang Makassar.', 's': 'Ungkapan Makassar'},
    {'l': 'Abbulo sibatang', 'r': 'makassar',
     'a': 'Bersatu seperti sebatang bambu.', 's': 'Ungkapan Makassar'},
]
for k in PAPPASENG:
    k['x'] = lontara(k['l'], ragam=k['r'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{'mak' if k['r'] == 'makassar' else 'bug'}-Bugi">{html.escape(k['x'])}</p><p class="l" lang="{'mak' if k['r'] == 'makassar' else 'bug'}">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(PAPPASENG))
PAPPASENG_HTML = f'''<section class="kt" id="pappaseng"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Pesan leluhur</p>
    <h2>Pappaseng Bugis dan Makassar</h2>
    <p class="isi">Pappaseng adalah pesan dan nasihat leluhur yang dulu dicatat dalam lontara. Masing-masing ditulis menurut ragam bahasanya. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', PAPPASENG_HTML)

PAPPASENG_CSS = '''
/* Pappaseng */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', PAPPASENG_CSS + '\n/* Arah & uraian */')

PAPPASENG_JS = '''<script>
{
  // Pappaseng: tulis ke alat (ragam ikut berganti) atau jadikan gambar
  const { alihAksara } = window.AksaraLontara;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = u => {
    window.pilihRagam?.(u.r);
    const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click();
    l.value = u.l; l.dispatchEvent(new Event('input', { bubbles: true }));
  };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { const u = DATA[f.dataset.i]; f.querySelector('.aks').textContent = alihAksara(u.l, { spasi, ragam: u.r }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const u = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(u); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.pilihRagam?.(u.r); window.editorAksara?.muat(u.l, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Pappaseng acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([{'l': k['l'], 'r': k['r']} for k in PAPPASENG], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', PAPPASENG_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda Lontara</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">5 pelajaran aksara Lontara</a>, lengkap dengan latihan.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>19 huruf dasar yang berbunyi a, ditambah huruf a untuk vokal di awal suku kata</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf sengau <span class="aks" aria-hidden="true">{SENGAU_A}</span><small>khusus Bugis: ngk, mp, nr, nc di depan vokal</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>mengubah bunyi a; pepet hanya dipakai dalam bahasa Bugis</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda baca <span class="aks" aria-hidden="true">{BACA_A}</span><small>pallawa untuk titik dan koma; tanda akhir bagian, ketik §</small></h3>
  <div class="grid" id="g-pada"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
FAQ = [
    ('Apa itu aksara Lontara?',
     'Aksara Lontara adalah aksara untuk bahasa Bugis, Makassar, dan Mandar di Sulawesi Selatan dan Sulawesi Barat. Namanya berasal dari daun lontar, bahan tempat menulisnya dulu: lembar lontar yang panjang digulung pada dua gulungan kayu dan dibaca sambil dibuka. Aksara ini termasuk keluarga aksara Brahmi, berkerabat dengan aksara Rejang, Batak, dan Kawi. Epos I La Galigo, salah satu karya sastra terpanjang di dunia, ditulis dalam aksara Lontara dan diakui UNESCO sebagai Memori Dunia pada 2011. Aksara Lontara masuk Unicode pada versi 4.1 tahun 2005 dengan nama Buginese.',
     'Aksara Lontara adalah aksara untuk bahasa <b>Bugis</b>, <b>Makassar</b>, dan <b>Mandar</b> di Sulawesi Selatan dan Sulawesi Barat. Namanya berasal dari daun lontar, bahan tempat menulisnya dulu: lembar lontar yang panjang digulung pada dua gulungan kayu dan dibaca sambil dibuka. Aksara ini termasuk keluarga aksara Brahmi, berkerabat dengan aksara <a href="../rejang/">Rejang</a>, <a href="../batak/">Batak</a>, dan <a href="../kawi/">Kawi</a>. Epos <i>I La Galigo</i>, salah satu karya sastra terpanjang di dunia, ditulis dalam aksara Lontara dan diakui UNESCO sebagai Memori Dunia pada 2011. Aksara Lontara masuk Unicode pada versi 4.1 tahun 2005 dengan nama Buginese.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Lontara?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara, lalu pilih ragam Bugis atau Makassar. Aksara Lontara langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya ngkang pada Sengkang = huruf ngka, sedangkan ng di akhir tidak ditulis. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>, lalu pilih ragam <b>Bugis</b> atau <b>Makassar</b>. Aksara Lontara langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>ngkang</i> pada <i>Sengkang</i> {A_(C_SENGKANG)} = huruf ngka, sedangkan ng di akhir tidak ditulis. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Kenapa konsonan di akhir suku kata tidak ditulis?',
     'Lontara tidak punya pasangan maupun virama (tanda pemati). Konsonan di akhir suku kata, seperti ng, n, bunyi glotal, dan konsonan rangkap, tidak ditulis; pembaca menebaknya dari konteks. Makassar ditulis ma-ka-sa, dan Makkunrai ditulis ma-ku-nra-i. Karena itu, hasil alih aksara dari Lontara ke Latin hanya berisi suku kata terbuka dan perlu dilengkapi sendiri.',
     f'Lontara tidak punya pasangan maupun virama (tanda pemati). Konsonan di akhir suku kata, seperti <b>ng, n</b>, bunyi glotal, dan konsonan rangkap, <b>tidak ditulis</b>; pembaca menebaknya dari konteks. <i>Makassar</i> ditulis {A_(C_MAKASSAR)} (ma-ka-sa), dan <i>Makkunrai</i> ditulis {A_(C_MAKKUNRAI)} (ma-ku-nra-i). Karena itu, hasil alih aksara dari Lontara ke Latin hanya berisi suku kata terbuka dan perlu dilengkapi sendiri.'),
    ('Apa itu huruf ngka, mpa, nra, dan nca?',
     'Bahasa Bugis punya empat huruf untuk bunyi sengau yang diikuti konsonan: ngka, mpa, nra, dan nca. Huruf ini dipakai bila ngk, mp, nr, atau nc berada di depan vokal, misalnya Sengkang, Pinrang, dan sompe. Bahasa Makassar tidak memakainya: sengaunya tidak ditulis, sehingga Sengkang ditulis se-ka.',
     f'Bahasa Bugis punya empat huruf untuk bunyi sengau yang diikuti konsonan: <b>ngka, mpa, nra, nca</b>. Huruf ini dipakai bila ngk, mp, nr, atau nc berada di depan vokal: <i>Sengkang</i> {A_(C_SENGKANG)}, <i>Pinrang</i> {A_(C_PINRANG)}, <i>sompe</i> {A_(C_SOMPE)}. Bahasa Makassar tidak memakainya: sengaunya tidak ditulis, sehingga <i>Sengkang</i> ditulis {A_(C_SENGKANG_MK)}.'),
    ('Apa beda ragam Bugis dan Makassar di alat ini?',
     'Keduanya memakai huruf yang sama. Ragam Bugis memakai empat huruf sengau dan tanda e pepet. Ragam Makassar tidak memakai huruf sengau, dan karena bahasa Makassar tidak punya bunyi pepet, huruf e dibaca é. Pilih ragamnya di atas kotak hasil; pappaseng di halaman ini otomatis memakai ragam bahasanya masing-masing.',
     'Keduanya memakai huruf yang sama. Ragam <b>Bugis</b> memakai empat huruf sengau dan tanda e pepet. Ragam <b>Makassar</b> tidak memakai huruf sengau, dan karena bahasa Makassar tidak punya bunyi pepet, huruf <b>e</b> dibaca é. Pilih ragamnya di atas kotak hasil; <a href="#pappaseng">pappaseng</a> di halaman ini otomatis memakai ragam bahasanya masing-masing.'),
    ('Bagaimana menulis e pepet, é, dan vokal di awal kata?',
     'Ketik e untuk pepet dan é untuk e taling; tombol é ada di atas kotak, atau ketik .e atau è. Dalam bahasa Bugis banyak e dibaca é, misalnya Boné, jadi perhatikan ejaannya. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya ia.',
     f'Ketik <b>e</b> untuk pepet dan <b>é</b> untuk e taling; tombol é ada di atas kotak, atau ketik .e atau è. Dalam bahasa Bugis banyak e dibaca é, misalnya <i>Boné</i> {A_(C_BONE)}, jadi perhatikan ejaannya. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>ia</i> {A_(C_IA)}.'),
    ('Apakah aksara Lontara punya angka dan tanda baca?',
     'Lontara tidak punya angka sendiri, jadi angka di alat ini tetap 0–9. Tanda bacanya adalah pallawa, yang dipakai untuk memisahkan kalimat atau bagian kalimat; titik, koma, dan tanda sejenis otomatis menjadi pallawa. Ada juga tanda akhir bagian; ketik § untuk menulisnya. Naskah lontara lama ditulis tanpa spasi; pilih Tanpa spasi bila ingin meniru gaya itu.',
     f'Lontara tidak punya angka sendiri, jadi angka di alat ini tetap 0–9. Tanda bacanya adalah <b>pallawa</b> {A_("᨞")}, yang dipakai untuk memisahkan kalimat atau bagian kalimat; titik, koma, dan tanda sejenis otomatis menjadi pallawa. Ada juga tanda akhir bagian {A_("᨟")}; ketik <b>§</b> untuk menulisnya. Naskah lontara lama ditulis tanpa spasi; pilih <b>Tanpa spasi</b> bila ingin meniru gaya itu.'),
    ('Kenapa aksara Lontara tampil kotak-kotak?',
     'Perangkatmu belum punya font aksara Lontara. Pasang font Noto Sans Buginese. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar.',
     'Perangkatmu belum punya font aksara Lontara. Pasang font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Buginese">Noto Sans Buginese</a>. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.'),
    ('Apakah alih aksara Lontara ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Lontara ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, dan Rejang, serta font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    daftar.append(f'''    <details{' open' if i == 0 else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, dan <a href="../rejang/">Rejang</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Lontara</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/lontara/'; node['image'] = 'https://aksara.terus.in/lontara/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/lontara/#aplikasi'; node['name'] = 'Alih Aksara Lontara'
        node['url'] = 'https://aksara.terus.in/lontara/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/lontara/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Lontara', 'Alih aksara aksara Lontara ke Latin', 'Ragam Bugis dan Makassar',
                               'Huruf sengau ngka, mpa, nra, nca', 'Uraian tiap suku kata', 'Editor gambar aksara Lontara', 'Pappaseng Bugis dan Makassar']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/lontara/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Lontara di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Buginese">Noto Sans Buginese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Sans Buginese © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Lontara%20(Bugis%20dan%20Makassar)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Flontara%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraLontara')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Teks yang disalin ke WhatsApp atau Instagram sering tampil kotak-kotak karena fontnya tidak ada.')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraLontara.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Lontara', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Sipakatau',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Sipakatau\\nsipakalebbi', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᨀᨁᨂᨃᨄᨅᨆᨇᨈᨉᨊᨋᨌᨍᨎᨏᨐᨑᨒᨓᨔᨕᨖ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Lontara di aksara.terus.in/lontara';")
rep("document.fonts.load('400 100px \"Aksara Lontara\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Lontara\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Lontara\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Lontara\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Lontara').replace('alih aksara Jawa ini', 'alih aksara Lontara ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/lontara')
s = s.replace('aksara Jawa', 'aksara Lontara').replace('Aksara Jawa', 'Aksara Lontara')
s = s.replace('aksara <a href="../jawa/">Lontara</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: Lontara tidak punya virama, jadi setiap huruf boleh menjadi awal potongan
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /(?!)/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian pappaseng */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
# Di layar sempit keterangan judul tabel turun ke baris sendiri
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')

# Pilihan ragam Bugis / Makassar di samping pilihan spasi
rep(""".lbl .seg button{min-height:32px;padding:0 12px;font-size:13px}""",
    """.lbl .seg button{min-height:32px;padding:0 12px;font-size:13px}
.lbl .atur-kanan{display:flex;flex-wrap:wrap;gap:6px;justify-content:flex-end}""")
rep("""        <div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">""",
    """        <div class="atur-kanan hanya-maju"><div class="seg" id="ragam" role="group" aria-label="Ragam bahasa">
          <button type="button" data-ragam="bugis" aria-pressed="true" title="Bahasa Bugis: dengan huruf ngka, mpa, nra, nca dan tanda pepet">Bugis</button>
          <button type="button" data-ragam="makassar" aria-pressed="false" title="Bahasa Makassar: tanpa huruf sengau dan tanpa pepet">Makassar</button>
        </div><div class="seg" role="group" aria-label="Spasi antarkata">""")
rep("""          <button type="button" id="m-spasi" aria-pressed="false" title="Kata dipisah spasi agar mudah dibaca">Berspasi</button>
        </div></div>""",
    """          <button type="button" id="m-spasi" aria-pressed="false" title="Kata dipisah spasi agar mudah dibaca">Berspasi</button>
        </div></div></div>""")
rep("  $('m-spasi').addEventListener('click', () => setSpasi(true));",
    """  $('m-spasi').addEventListener('click', () => setSpasi(true));
  // Pilihan ragam: alat, pappaseng, dan editor gambar ikut berganti
  const tombolRagam = [...document.querySelectorAll('#ragam button')];
  const tandaiRagam = () => tombolRagam.forEach(b => b.setAttribute('aria-pressed', b.dataset.ragam === window.AksaraLontara.ragam));
  const setRagam = r => {
    window.AksaraLontara.aturRagam(r); simpan('ragam', window.AksaraLontara.ragam); tandaiRagam();
    const lg = window.AksaraLontara.ragam === 'makassar' ? 'mak' : 'bug';
    if (arah === 'maju') { hasil.lang = lg + '-Bugi'; latin.lang = lg; } else { hasil.lang = lg; latin.lang = lg + '-Bugi'; }
    tulis(); window.editorAksara?.segarkan?.();
    window.lacak?.('ragam', { ragam: window.AksaraLontara.ragam });
  };
  tombolRagam.forEach(b => b.addEventListener('click', () => setRagam(b.dataset.ragam)));
  window.pilihRagam = r => { if (r && r !== window.AksaraLontara.ragam) setRagam(r); };
  tandaiRagam();""")

s = motif.pasang(s, 'lontara', '#2a1b22')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))
