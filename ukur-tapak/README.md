# Peta ukur tapak

Gambar tapak → peta ukuran bernombor dengan kotak kosong → isi di telefon atau PDF.

- `katalog.js`: senarai ukuran wajib ikut jenis kerja dan lukisan panduan. Tambah ukuran wajib baru di sini.
- `app.js`: simpanan, arahan AI, editor tanda.
- `pdf.js`: PDF A4 yang boleh dicetak atau diisi.

AI, simpanan awan dan muat turun hanya berfungsi bila halaman dibuka sebagai artifact dalam Claude. Di luar Claude, tanda manual, lukisan panduan dan PDF masih boleh digunakan.

## Contoh lukisan bersih (`contoh/dapur-L.py`)

Susunan borang: perspektif 2 titik, perspektif 1 titik setiap dinding, pelan, kemudian butiran komponen.

- Dinding yang tiada dalam gambar bermaksud tiada kerja di situ. Jangan lukis dan jangan minta ukurannya.
- Backsplash wajib ada butiran sendiri: berapa ia terkeluar dari plaster, tepi atas, hujung, bucu dan grout. Ia menentukan sama ada kabinet atas perlu di-scribe atau tergantung renggang.
- Lantai atau komponen yang berlainan aras dipecahkan kepada beberapa titik ukur.
- Poin (suis, soket, paip): ambil saiz (diameter atau L x T), kemudian jarak dari rujukan terdekat yang mudah dicapai ke sisi poin. Jangan ukur ke tengah. Di atas kaunter konkrit, rujukan ialah atas kaunter, bukan lantai. Rujukan mesti nampak pada lukisan.
- Susun borang sebagai langkah bernombor: setiap langkah satu lukisan, tempat berdiri, gambar tapak kecil, dan nombor ukuran ikut turutan.
- `contoh/lukis.py` ialah pembantu lukisan untuk projek baru; `contoh/dapur-semenanjung.py [fail.pdf] [folder gambar]` contoh penggunaannya.
- Jangan simpan gambar rumah pelanggan, atau PDF yang mengandunginya, dalam repo ini.
