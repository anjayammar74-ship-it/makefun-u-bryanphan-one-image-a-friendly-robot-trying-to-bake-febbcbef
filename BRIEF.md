# Brief — One Image: A Friendly Robot Trying to Bake Bread

Gate (resmi): program menulis satu gambar ke `/output/entry.png`,
PNG/JPEG utuh, tepat 1024x1024 piksel, maks 1 MiB (1.048.576 byte).
Subjek: robot dapur mungil yang sungguh-sungguh, berdebu tepung, bangga
memegang roti sourdough yang miring lucu. Juri pairwise menilai charm
karakter, comic timing, kejelasan visual; satu ide komik jelas.

## Adegan
Robot mungil bercelemek hati mengangkat tinggi-tinggi di atas kepala
sebuah loyang berisi sourdough raksasa yang miring sebelah (kubah
tinggi di kiri, melorot di kanan, satu "telinga" renyah mencuat).
Topi koki miring hampir jatuh, tepung di hidung/wajah/topi/kulit roti,
mata menatap roti dengan kagum, mulut terbuka bangga, sarung tangan
oven merah mencengkeram loyang, uap mengepul, dapur fajar hangat
(jendela matahari terbit, oven menyala, karung tepung, rak toples),
dan seekor kucing kecil menonton dari samping.

## Teknik
`main.py` Python + PIL murni, deterministik (seed tetap), digambar
supersample 3x lalu di-downscale LANCZOS ke 1024x1024. Tulis ke
`/output/entry.png` mode 0644, fallback `./out/entry.png`.
