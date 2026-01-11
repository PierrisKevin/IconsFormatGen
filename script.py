import os
import sys
from PIL import Image
import argparse

def resize_and_save(img, size, path):
    resized = img.copy()
    resized = resized.resize((size, size), Image.Resampling.LANCZOS)
    resized.save(path, 'PNG', optimize=True)
    print(f"OK: {os.path.basename(path)} ({size}x{size})")

def make_ico(img, path):
    # Windows .ico avec plusieurs résolutions
    icon_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    imgs = []
    for s in icon_sizes:
        temp = img.copy()
        temp = temp.resize(s, Image.Resampling.LANCZOS)
        imgs.append(temp)
    
    imgs[0].save(path, format='ICO', sizes=icon_sizes, append_images=imgs[1:])
    print(f"OK: {os.path.basename(path)}")

def make_icns(img, path):
    # Pour macOS, on fait juste un gros PNG qu'il faudra convertir
    # Parce que créer un vrai .icns c'est chiant sans outils externes
    print("Warning: .icns pas supporté directement")
    print("  -> Utilise png2icns ou un convertisseur en ligne")
    
    big = img.copy()
    big = big.resize((1024, 1024), Image.Resampling.LANCZOS)
    temp = path.replace('.icns', '_1024.png')
    big.save(temp, 'PNG')
    print(f"  -> Créé {os.path.basename(temp)} à la place")

def generate_icons(source, output):
    if not os.path.exists(output):
        os.makedirs(output)
    
    try:
        img = Image.open(source)
        if img.mode != 'RGBA':
            img = img.convert('RGBA')
        
        print(f"\nSource: {source} ({img.size[0]}x{img.size[1]})")
        print(f"Output: {output}\n")
    except Exception as e:
        print(f"Erreur: {e}")
        return False
    
    # Tous les formats PNG nécessaires
    sizes = {
        '32x32.png': 32,
        '128x128.png': 128,
        '128x128@2x.png': 256,
        'icon.png': 512,
        'Square30x30Logo.png': 30,
        'Square44x44Logo.png': 44,
        'Square71x71Logo.png': 71,
        'Square89x89Logo.png': 89,
        'Square107x107Logo.png': 107,
        'Square142x142Logo.png': 142,
        'Square150x150Logo.png': 150,
        'Square284x284Logo.png': 284,
        'Square310x310Logo.png': 310,
        'StoreLogo.png': 50,
    }
    
    for name, size in sizes.items():
        resize_and_save(img, size, os.path.join(output, name))
    
    print("\n--- Formats spéciaux ---")
    make_ico(img, os.path.join(output, 'icon.ico'))
    make_icns(img, os.path.join(output, 'icon.icns'))
    
    print("\nDone!")
    
    # Stats
    total = 0
    count = 0
    for f in os.listdir(output):
        fp = os.path.join(output, f)
        if os.path.isfile(fp):
            total += os.path.getsize(fp)
            count += 1
    
    print(f"Fichiers: {count}")
    print(f"Taille: {total:,} bytes ({total/1024:.1f} KB)")
    
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Génère les icônes Tauri')
    parser.add_argument('source', help='Image source')
    parser.add_argument('-o', '--output-dir', default='./icons', help='Dossier de sortie')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.source):
        print(f"Erreur: '{args.source}' existe pas")
        sys.exit(1)
    
    ok = generate_icons(args.source, args.output_dir)
    sys.exit(0 if ok else 1)