#!/usr/bin/env python3
"""Add a gigamap to the archive from its PDF, PNG or JPEG.

    python3 scripts/add-map.py "My map.pdf" --id my-map --title "My map" --batch 2026

Makes the preview, zoom tiles and download, and adds a draft entry to the catalog.
Then replace every "Replace with" line in dist/data/archive.json and run `npm run check`.
"""
from pathlib import Path
import argparse, hashlib, json, re, shutil, subprocess, sys, tempfile

ROOT = Path(__file__).resolve().parent.parent
LONGEST_SIDE = 18000

parser = argparse.ArgumentParser(description='Add a gigamap to the archive.')
parser.add_argument('file', type=Path, help='the original PDF, PNG or JPEG')
parser.add_argument('--id', required=True, help='web address, such as house-of-vulnerability')
parser.add_argument('--title', required=True, help='the title printed on the map')
parser.add_argument('--batch', required=True, type=int, help='batch year')
args = parser.parse_args()

catalog_path = ROOT / 'dist/data/archive.json'
downloads_path = ROOT / 'dist/data/downloads.json'
catalog = json.loads(catalog_path.read_text('utf-8'))
downloads = json.loads(downloads_path.read_text('utf-8'))
assets = ROOT / 'dist/assets' / args.id
download = ROOT / 'dist/downloads' / f'{args.id}.pdf'
provenance = ROOT / 'sources' / args.id / 'provenance.json'

kind = args.file.suffix.lower()
if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', args.id):
    sys.exit('--id: use lowercase letters, numbers and single hyphens.')
if not 1000 <= args.batch <= 9999:
    sys.exit('--batch: use a four-digit year.')
if not args.file.is_file() or kind not in ('.pdf', '.png', '.jpg', '.jpeg'):
    sys.exit(f'{args.file}: give an existing PDF, PNG or JPEG.')
if any(p['id'] == args.id for p in catalog['projects']) or any(p.exists() for p in (assets, download, provenance)):
    sys.exit(f'{args.id}: already in the archive. Choose another --id.')

try:
    with tempfile.TemporaryDirectory() as folder:
        temporary = Path(folder)
        source = args.file
        if kind == '.pdf':
            import pypdfium2
            pdf = pypdfium2.PdfDocument(args.file)
            if len(pdf) > 1:
                print(f'This PDF has {len(pdf)} pages. Only the first becomes the map.')
            page = pdf[0]
            source = temporary / 'page.png'
            print('Drawing the PDF at full size. This can take a minute.', flush=True)
            page.render(scale=LONGEST_SIDE / max(page.get_size())).to_pil().save(source, compress_level=1)
            page.close()
            pdf.close()
        provenance.parent.mkdir(parents=True, exist_ok=True)
        (temporary / 'ocr.json').write_text('{"words": []}')
        config = temporary / 'config.json'
        config.write_text(json.dumps({
            'source': str(source), 'assets': str(assets), 'manifest': str(provenance),
            'title': args.title, 'batch': args.batch, 'ocr': str(temporary / 'ocr.json'),
            'pdf': str(temporary / 'map.pdf'), 'download': str(download),
        }))
        for mode in ['assets'] if kind == '.pdf' else ['assets', 'pdf']:
            subprocess.run([sys.executable, ROOT / 'scripts/prepare-image-map.py', mode, config], check=True)
        if kind == '.pdf':
            download.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(args.file, download)

    made = json.loads(provenance.read_text())
    with download.open('rb') as stream:
        sha256 = hashlib.file_digest(stream, 'sha256').hexdigest()
    size = download.stat().st_size
    provenance.write_text(json.dumps({'sourceFile': args.file.name, **made, 'pdfSHA256': sha256, 'downloadBytes': size}, indent=2) + '\n')
except BaseException:
    # Leave nothing half-made behind, so the same command can be run again.
    shutil.rmtree(assets, ignore_errors=True)
    shutil.rmtree(provenance.parent, ignore_errors=True)
    download.unlink(missing_ok=True)
    raise

entry = json.loads((ROOT / 'templates/gigamap.json').read_text('utf-8').replace('replace-with-map-id', args.id))
entry.update(title=args.title, batch=args.batch, width=made['width'], height=made['height'], downloadBytes=size)
catalog['projects'].append(entry)
release = downloads['assets'][0]['url'].rsplit('/', 1)[0]
downloads['assets'].append({'path': f'/downloads/{args.id}.pdf', 'url': f'{release}/{args.id}.pdf', 'bytes': size, 'sha256': sha256})
for path, data in ((catalog_path, catalog), (downloads_path, downloads)):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', 'utf-8')

print(f'''
Added {args.title}. Next:
1. In dist/data/archive.json, replace every "Replace with" line. Add "contributors" and "guides" as printed on the map.
2. Run: npm run check
3. Run: npm run dev, and look at http://127.0.0.1:4173/maps/{args.id}
4. Open a pull request. A maintainer uploads dist/downloads/{args.id}.pdf before merging.''')
