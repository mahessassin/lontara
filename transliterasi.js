/*!
 * Alih aksara Lontara: mesin alih aksara Latin ⇄ aksara Lontara (Bugis dan Makassar)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/lontara
 */
// Alih aksara Latin ⇄ aksara Lontara (Unicode blok Buginese, U+1A00–U+1A1F).
// Huruf dasar berbunyi a; tanda vokal i, u, é, o, dan e pepet. Tidak ada pasangan dan tidak ada virama:
// konsonan di akhir suku kata (termasuk ng, n, glotal, dan konsonan rangkap) tidak ditulis, seperti dalam naskah lontara.
// Ragam Bugis (bawaan): gugus sengau ngk, mp, nr, nc di depan vokal memakai huruf ngka, mpa, nra, nca, dan e = pepet.
// Ragam Makassar: tanpa huruf sengau itu (sengau akhir tidak ditulis) dan tanpa pepet (e dibaca é).
// Vokal di awal suku kata memakai huruf a + tanda vokal. Titik, koma, dan tanda baca sejenis menjadi pallawa ᨞.
// Aksara Lontara tidak punya angka: angka tetap 0–9. § = tanda akhir bagian ᨟.
(function (root) {
  const KONS = {
    k: 'ᨀ', g: 'ᨁ', ng: 'ᨂ', p: 'ᨄ', b: 'ᨅ', m: 'ᨆ', t: 'ᨈ', d: 'ᨉ', n: 'ᨊ',
    c: 'ᨌ', j: 'ᨍ', ny: 'ᨎ', y: 'ᨐ', r: 'ᨑ', l: 'ᨒ', w: 'ᨓ', s: 'ᨔ', h: 'ᨖ'
  };
  const SENGAU = { ngk: 'ᨃ', mp: 'ᨇ', nr: 'ᨋ', nc: 'ᨏ' };
  const A = 'ᨕ';
  const VOKAL = { a: '', i: 'ᨗ', u: 'ᨘ', 'é': 'ᨙ', o: 'ᨚ', e: 'ᨛ' };
  const PALLAWA = '᨞', BAGIAN = '᨟';
  const NAMA_VOKAL = { i: 'tanda i', u: 'tanda u', 'é': 'tanda é', o: 'tanda o', e: 'tanda e pepet' };
  const NAMA_KONS = { ng: 'nga', ny: 'nya', ngk: 'ngka', mp: 'mpa', nr: 'nra', nc: 'nca' };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  const RAGAM = {
    bugis: { nama: 'Bugis', sengau: true, pepet: true, lang: 'bug' },
    makassar: { nama: 'Makassar', sengau: false, pepet: false, lang: 'mak' }
  };
  let ragamAktif = 'bugis';
  const aturRagam = r => { if (RAGAM[r]) ragamAktif = r; return ragamAktif; };

  const TOKEN = /ngk|nyc|nk|ng|ny|mp|nr|nc|[aiueéo]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|§|[.,;:!?]+|[\s\S]/g;
  const isV = x => x in VOKAL;
  const isK = x => x in KONS;

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')   // .e = é (taling), pintasan untuk keyboard tanpa é
      .replace(/[èêē]/g, 'é').replace(/[ëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/[’‘`]/g, "'")
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/f/g, 'p').replace(/v/g, 'b').replace(/z/g, 'j');
  }
  const latinRapi = t => t.replace(/§/g, '');

  // Rapikan token: huruf sengau hanya di depan vokal dan hanya pada ragam Bugis
  function rapikan(t, rg) {
    const out = [];
    for (let i = 0; i < t.length; i++) {
      let x = t[i];
      if (x === 'nk') x = 'ngk';
      if (x === 'nyc') x = 'nc';
      if (x in SENGAU) {
        if (rg.sengau && isV(t[i + 1])) { out.push(x); continue; }
        if (x === 'ngk') out.push('ng', 'k'); else out.push(x[0], x.slice(1));
        continue;
      }
      if (x === 'e' && !rg.pepet) x = 'é';
      out.push(x);
    }
    return out;
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisisInti(teks, { spasi = true, ragam } = {}) {
    const rg = RAGAM[ragam] || RAGAM[ragamAktif];
    let t = rapikan(siapkan(teks).match(TOKEN) || [], rg);
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' ' || x === '-'));
    const seg = [];
    let cur = null, butuhVokal = false, sesudahVokal = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];

      if (isV(x)) {
        if (butuhVokal) {                                                   // konsonan + vokal
          cur.a += VOKAL[x]; cur.l += x; if (x !== 'a') cur.k.push(NAMA_VOKAL[x]);
          butuhVokal = false;
        } else {                                                            // vokal di awal suku kata: huruf a + tanda vokal
          baru(A + VOKAL[x], x, x === 'a' ? 'huruf a' : `huruf a + ${NAMA_VOKAL[x]}`);
        }
        sesudahVokal = true;
        continue;
      }

      if (isK(x) || x in SENGAU) {
        if (isV(lanjut)) {                                                  // awal suku kata
          baru(KONS[x] || SENGAU[x], x, x in SENGAU ? `huruf ${namaKons(x)}` : namaKons(x));
          butuhVokal = true; sesudahVokal = false;
          continue;
        }
        if (sesudahVokal && cur) {                                          // konsonan akhir: tidak ditulis
          cur.l += x; cur.k.push(`${x} akhir tidak ditulis`);
          sesudahVokal = false;
          continue;
        }
        // Gugus konsonan di awal kata (misalnya "tr" pada sastra): huruf ditulis dengan bunyi a
        baru(KONS[x], x, `${namaKons(x)} (gugus, dibaca dengan a)`);
        butuhVokal = false; sesudahVokal = false;
        continue;
      }

      // Bukan huruf
      butuhVokal = false; sesudahVokal = false;
      if (x === "'") {                                                      // glotal: tidak ditulis
        if (cur) { cur.l += "'"; cur.k.push('glotal tidak ditulis'); }
        continue;
      }
      if (x === '§') seg.push({ a: BAGIAN, l: '§', k: ['tanda akhir bagian'] });
      else if (/^[.,;:!?]+$/.test(x)) seg.push({ a: PALLAWA, l: x, k: ['pallawa (tanda baca)'] });
      else seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka (aksara Lontara tidak punya angka sendiri)'] : [] });
      cur = null;
    }
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Lontara → Latin. Konsonan akhir tidak tertulis, jadi hasilnya hanya suku kata terbuka.
  const BALIK_K = Object.fromEntries([...Object.entries(KONS), ...Object.entries(SENGAU)].map(([l, a]) => [a, l]));
  const BALIK_V = Object.fromEntries(Object.entries(VOKAL).filter(([, a]) => a).map(([l, a]) => [a, l]));
  function balik(teks, { ragam } = {}) {
    const rg = RAGAM[ragam] || RAGAM[ragamAktif];
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v; suku = null; } };
    for (const c of String(teks).normalize('NFC')) {
      if (c in BALIK_K) { tutup(); suku = { c: BALIK_K[c], v: 'a' }; }
      else if (c === A) { tutup(); suku = { c: '', v: 'a' }; }
      else if (c in BALIK_V && suku) { suku.v = BALIK_V[c] === 'é' && !rg.pepet ? 'e' : BALIK_V[c]; }
      else if (c === PALLAWA) { tutup(); out += '.'; }
      else if (c === BAGIAN) { tutup(); out += '§'; }
      else { tutup(); out += c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Lontara',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/lontara',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraLontara = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, aturRagam, RAGAM, KONS, SENGAU, VOKAL, A, PALLAWA, BAGIAN, NAMA_VOKAL, TENTANG,
    get ragam() { return ragamAktif; } };
  if (typeof module !== 'undefined') module.exports = root.AksaraLontara;
})(typeof window !== 'undefined' ? window : globalThis);
