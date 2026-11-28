# nfilizak.github.io

Dr. Nurten Filiz Ak'ın akademik web sayfası — **https://nfilizak.github.io**
Araştırma grubu: [AGNverse](https://agnverse.github.io/)

Site, GitHub Pages'in yerleşik **Jekyll** altyapısıyla derlenir; hiçbir şey kurmanız gerekmez.
Dosyaları GitHub'a gönderdikten (commit/push) 1–2 dakika sonra site güncellenir.

## Klasör yapısı

```
_config.yml          Ad, e-posta, ORCID, Scholar, ADS, grup bağlantısı
_data/
  ui.yml             Menü ve ortak metinler (TR / EN)
  news.yml           Haberler            ← en sık düzenlenecek dosya
  projects.yml       Eğitim projeleri (PROJECT ORBIT vb.)
  publications.yml   Seçilmiş yayınlar
  software.yml       Bilimsel yazılımlar
  research.yml       Araştırma alanları
  cv.yml             Özgeçmiş: görevler, eğitim, projeler, ödüller, dersler, tezler (kaynak: AVESİS)
_layouts/default.html  Tüm sayfaların ortak iskeleti
_includes/           Menü, altbilgi ve tekrar kullanılan kart listeleri
assets/              CSS, JS, görseller
index.html, arastirma.html, yayinlar.html, yazilim.html, egitim.html, haberler.html, ozgecmis.html   Türkçe sayfalar
en/                  İngilizce sayfalar
```

## Sık yapılan işler

**Haber eklemek** — `_data/news.yml` dosyasının en üstüne bir blok ekleyin (TR ve EN).

**Yayın eklemek** — `_data/publications.yml` içine bir blok ekleyin. `ads` alanı makalenin
NASA ADS sayfa adresindeki koddur (ör. `2013ApJ...777..168F`).

**Yeni eğitim projesi / ders materyali yayımlamak**
1. Projeyi ayrı bir GitHub deposu olarak açın (ör. `project-orbit`).
2. O deponun *Settings → Pages* bölümünden yayını açın (Branch: `main`, klasör: `/root`).
3. Proje `https://nfilizak.github.io/project-orbit/` adresinde yayına girer.
4. `_data/projects.yml` içinde ilgili kaydı `status: live` yapın — kart tıklanabilir olur.

**Yeni sayfa eklemek** — mevcut bir sayfayı kopyalayın; en üstteki `title`, `permalink`
ve diğer dildeki karşılığı gösteren `alt` satırlarını değiştirin. Menüye eklemek için
`_data/ui.yml` içindeki `nav` listesine bir satır ekleyin.

**Renkleri değiştirmek** — `assets/css/style.css` başındaki `:root` bölümü.

## Lisans

Kod MIT lisanslıdır (bkz. `LICENSE`). Metin ve görseller © Nurten Filiz Ak.
