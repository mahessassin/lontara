# Bangun ~/alih-aksara-lontara/dokumen/index.html dari halaman Dokumen Kawi
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Lontara: Tulis dalam Latin, Jadi Aksara Lontara (Bugis dan Makassar), Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Lontara (Bugis dan Makassar) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan tanda vokal dan huruf sengau. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#f0e9ee" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#1c1419" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/NotoSansBuginese-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Lontara';src:url('../fonts/NotoSansBuginese-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1A00-1A1F}")
# Palet ungu sabbe dan kuning lontar dari halaman alih aksara Lontara
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#f0e9ee,#1c1419);--g1:light-dark(#c7a9bd,#6a4a60);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#7a2e5e,#e3a3cc);--aksen-ink:light-dark(#ffffff,#24101d);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#faf6f8,#151013);--card:light-dark(#fffdfe,#1f181c);--ink:light-dark(#2a1b22,#f1e6ec);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#75606c,#b9a3b0);--line:light-dark(#ecdde5,#3a2c34);--hover:light-dark(#f5ebf1,#2b2026);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2a1b22,#f6edf2);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#ebe3e8,#0d090b);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#2a1b22').replace('#c98a66', '#a8638f').replace('#d9bba8', '#d8bccd').replace('#f6ede6', '#f5ebf1').replace('#55443a', '#5a4450')
# Glif Noto Sans Buginese pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ᨀ</span><h1>Dokumen aksara Lontara</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti naskah lontara: kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <label class="ragam-pilih" for="atur-ragam"><span>Ragam</span><select id="atur-ragam"><option value="bugis">Bugis</option><option value="makassar">Makassar</option></select></label>\n'
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button>'
       '<button type="button" data-h="§" class="tanda" title="Tanda akhir bagian" aria-label="Sisipkan tanda akhir bagian">§ akhir bagian</button></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Konsonan akhir tidak ditulis. <b>e</b> = pepet, <b>é</b> = tanda e; ragam <b>Bugis</b> memakai huruf sengau dan pepet, <b>Makassar</b> tidak. Titik dan koma menjadi pallawa. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}\n'
    '.ragam-pilih{display:inline-flex;align-items:center;gap:8px;font:600 13px var(--sans);color:var(--soft)}\n'
    '.ragam-pilih select{min-height:36px;padding:0 30px 0 12px;border:1px solid var(--line);border-radius:999px;background:var(--card) url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'8\'%3E%3Cpath d=\'M1 1l5 5 5-5\' fill=\'none\' stroke=\'%237a2e5e\' stroke-width=\'2\'/%3E%3C/svg%3E") no-repeat right 12px center;'
    'color:var(--ink);font:600 14px var(--sans);appearance:none;-webkit-appearance:none;cursor:pointer}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Pappaseng"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Lontara di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Lontara tidak punya virama: konsonan di akhir suku kata, termasuk ng, n, glotal, dan huruf rangkap, <b>tidak ditulis</b>: <i>Makassar</i> → <span class="aks" data-aks="Makassar"></span>.</li>
      <li><b>e</b> = pepet, <b>é</b> = tanda e: <i>Boné</i> → <span class="aks" data-aks="Boné"></span>. Pakai tombol <b>é</b> atau ketik .e atau è.</li>
      <li>Ragam <b>Bugis</b> memakai huruf sengau untuk ngk, mp, nr, nc di depan vokal: <i>Sengkang</i> → <span class="aks" data-aks="Sengkang"></span>. Ragam <b>Makassar</b> tidak memakainya, dan e dibaca é. Pilih ragamnya di atas kolom Tulis.</li>
      <li>Titik, koma, dan tanda sejenis menjadi pallawa <span class="aks" data-aks="."></span>. Ketik <b>§</b> untuk tanda akhir bagian <span class="aks" data-aks="§"></span>. Angka tetap 0–9.</li>
      <li>Bawaannya ditulis <b>berspasi</b> agar mudah dibaca. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung seperti naskah lontara.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dalam aksara Lontara (Unicode). Agar tanda vokalnya tersusun benar di Word, pakai font aksara Lontara seperti <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Buginese" target="_blank" rel="noopener">Noto Sans Buginese</a>. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena aksara Lontara tidak punya angka.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraLontara;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // Lontara tidak punya virama: setiap huruf boleh menjadi awal baris baru
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Lo})/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const ragamAwal = (() => { try { return localStorage.getItem('akslt-ragam') || 'bugis'; } catch (e) { return 'bugis'; } })();\n"
    "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false, ragam: ragamAwal };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi, ragam: dok.setelan.ragam }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Pappaseng' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Sipakatau, sipakalebbi, sipakainge.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Lontara. Tulis dengan huruf Latin, aksaranya langsung muncul.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Buginese agar tampil benar.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraLontara;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks, { ragam: 'bugis' }); el.lang = 'bug-Bugi';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi, ragam: dok.setelan.ragam });")

rep("    $('atur-latin').checked = !!s.latin;\n  };",
    "    $('atur-latin').checked = !!s.latin;\n    $('atur-ragam').value = s.ragam || 'bugis';\n  };")
rep("  $('atur-latin').addEventListener('change', e => { dok.setelan.latin = e.target.checked; gambarKertas(); simpan(); });",
    "  $('atur-latin').addEventListener('change', e => { dok.setelan.latin = e.target.checked; gambarKertas(); simpan(); });\n"
    "  $('atur-ragam').addEventListener('change', e => { dok.setelan.ragam = e.target.value; try { localStorage.setItem('akslt-ragam', e.target.value); } catch (x) {} gambarKertas(); daftar.querySelectorAll('textarea').forEach(cuplik); simpan(); lacak('dokumen_ragam', { ragam: e.target.value }); });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Lontara','Noto Sans Buginese'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Lontara')
s = s.replace('Alih aksara Kawi', 'Alih aksara Lontara').replace('aksara Kawi', 'aksara Lontara').replace('Aksara Kawi', 'Aksara Lontara')
s = s.replace('/kawi/', '/lontara/').replace('aksara-kawi', 'aksara-lontara').replace('dokumen-kawi', 'dokumen-lontara')
s = s.replace('kaw-Kawi', 'bug-Bugi').replace('kaw-Latn', 'bug-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "bug", "mak"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
