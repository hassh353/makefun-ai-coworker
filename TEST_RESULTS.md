# Test Results — AI Coworker One-Liner Sprint

Gate: `/output/entry.txt`, UTF-8, 1–120 karakter, satu baris, tidak
whitespace-only, tentang bekerja dengan AI coworker. Fallback
`./entry.txt` bila `/output` tidak bisa ditulis; baris juga dicetak.

Kalimat final (86 karakter):

> HR gave my AI coworker a swivel chair; the warm laptop now has better posture than me.

## Run 1 — main.py versi awal

Perintah (dari folder proyek):

```sh
python3 main.py
```

Output nyata:

```text
/output/entry.txt
HR gave my AI coworker a swivel chair; the warm laptop now has better posture than me.
86
```

Pemeriksaan gate atas berkas keluaran:

```text
path: /output/entry.txt
chars: 86
bytes_file: 87
bytes_line: 86
single_line: True
not_whitespace_only: True
within_1_120: True
'HR gave my AI coworker a swivel chair; the warm laptop now has better posture than me.\n'
```

SHA-256 run 1:

```text
c963cd85ab001e3ea807f78ad97f1a0cafdeca764f80a2aa96bc581609fb715e  /output/entry.txt
d10966962d95778eed3c56f081eef0a00a2024be514a497fe05b55e719ed409b  main.py
```

Hasil run 1: LOLOS gate (86 karakter, 87 byte berkas termasuk newline
penutup, satu baris, UTF-8).

## Revisi

Setelah run 1, `main.py` diedit secara nyata: validasi dipindah ke
fungsi `validate()` yang lebih ketat (menolak whitespace di tepi,
memastikan round-trip UTF-8) dan penulisan disatukan menjadi satu
payload bytes untuk jalur utama maupun fallback, sehingga keduanya
tidak bisa berbeda soal encoding atau newline penutup. Kalimat final
tidak berubah.

## Run 2 — main.py hasil revisi

Perintah (dari folder proyek):

```sh
python3 main.py
```

Output nyata:

```text
/output/entry.txt
HR gave my AI coworker a swivel chair; the warm laptop now has better posture than me.
86
```

Pemeriksaan gate atas berkas keluaran:

```text
path: /output/entry.txt
chars: 86
bytes_file: 87
bytes_line: 86
single_line: True
not_whitespace_only: True
within_1_120: True
edge_whitespace: False
'HR gave my AI coworker a swivel chair; the warm laptop now has better posture than me.\n'
```

SHA-256 run 2:

```text
c963cd85ab001e3ea807f78ad97f1a0cafdeca764f80a2aa96bc581609fb715e  /output/entry.txt
1ee3b4afee1def40287262d3ae393e1f25f2c245c3e4203b180615d3c48e5222  main.py
```

Hasil run 2: LOLOS gate. Hash berkas keluaran identik dengan run 1
(payload tidak berubah), hash `main.py` berubah karena revisi.

Catatan jujur: jalur fallback `./entry.txt` tidak terpicu pada kedua
run karena `/output` bisa ditulis di lingkungan ini; kode fallback
menulis payload bytes yang sama persis dengan jalur utama.
