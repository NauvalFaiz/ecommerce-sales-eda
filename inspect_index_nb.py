import json, pathlib
p = pathlib.Path(r'c:/KKA/amazon-sales-eda/index.ipynb')
data = json.loads(p.read_text(encoding='utf-8'))
for i, c in enumerate(data.get('cells', [])):
    if c.get('cell_type') == 'markdown':
        src = ''.join(c.get('source', []))
        if 'Kesimpulan' in src or 'Visualisasi Grafik' in src or '## E-Commerce Sales EDA' in src:
            print('CELL', i)
            print('---')
            print(src)
            print('===')
