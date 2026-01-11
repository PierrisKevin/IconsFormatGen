# Générateur d'icônes Tauri

Script qui génère tous les formats d'icônes requis pour Tauri à partir d'une image.

## Installation

```bash
pip install Pillow
```

## Utilisation

```bash
python icon_generator.py ton_image.png
```

Ou avec un dossier spécifique :

```bash
python icon_generator.py ton_image.png -o ./mes_icons
```

## Formats générés

Le script crée 16 fichiers :

**PNG classiques :**

- 32x32.png
- 128x128.png
- 128x128@2x.png
- icon.png

**Windows Store :**

- Square30x30Logo.png
- Square44x44Logo.png
- Square71x71Logo.png
- Square89x89Logo.png
- Square107x107Logo.png
- Square142x142Logo.png
- Square150x150Logo.png
- Square284x284Logo.png
- Square310x310Logo.png
- StoreLogo.png

**Spéciaux :**

- icon.ico (Windows)
- icon.icns (macOS - nécessite conversion manuelle)

## Notes

Pour de meilleurs résultats, utilise une image PNG carrée d'au moins 512x512 avec transparence.

Pour le .icns sur macOS :

```bash
png2icns icon.icns icon_1024.png
```

Ou convertis-le en ligne sur cloudconvert.com ou anyconv.com
