from pathlib import Path
import subprocess,tempfile,concurrent.futures,re
def run(m):
 with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
  r=subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless','--disable-gpu','--no-first-run','--hide-scrollbars','--user-data-dir='+d,'--window-size='+str(m)+',1630' if m==390 else '--window-size=1200,1040','--dump-dom' if m==0 else '--screenshot='+str(Path(str(m)+'.png').resolve()),Path('index.html').resolve().as_uri()+('#test' if not m else '')],capture_output=True)
  if not m:
   x=re.search('<pre id="test">(.*?)</pre>',r.stdout.decode(),re.S)[1];print(x);Path('tested.txt').write_text(x,encoding='utf8')
with concurrent.futures.ThreadPoolExecutor(3) as e:list(e.map(run,[390,1200,0]))
