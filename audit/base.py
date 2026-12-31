from playwright.sync_api import sync_playwright
from PIL import Image
from pathlib import Path
pw=sync_playwright().start()
b=pw.chromium.launch(channel='chrome',args=['--disable-background-networking','--disable-component-update'])
p=b.new_page(viewport={'width':1707,'height':949})
p.set_default_timeout(3500)
errors=[]
def error(msg):errors.append(msg);print(str(msg)[:220])
p.on('pageerror',error)
p.on('console',lambda m:error(m.text) if m.type=='error' else None)
url='http://127.0.0.1:8765/'
p.context.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else (error(r.request.url),r.abort()))
p.goto(url)
wait=p.wait_for_timeout
ev=p.evaluate
def snap(n):
 wait(850)
 path='audit/'+n+'.png'
 p.screenshot(path=path)
 im=Image.open(path);im.thumbnail((900,600));im.save('audit/s'+n+'.png')
