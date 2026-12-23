from pathlib import Path
import json
d=[['山野酸种',1,2600,5,1],['黄油可颂',2,1600,7,4],['肉桂卷',2,1700,5,3],['小麦法棍',1,1800,4,2],['海盐卷',3,1200,6,0],['紫薯吐司',3,2500,3,4]]
Path('input.json').write_text(json.dumps(d,ensure_ascii=False),encoding='utf8')
s=Path('page.txt').read_text(encoding='utf-8-sig').replace('DATASET',json.dumps(d)).replace('ARTS',','.join(chr(96)+p.read_text(encoding='utf8')+chr(96) for p in sorted(Path('art').glob('*.svg'))))
Path('index.html').write_text(s,encoding='utf8')
