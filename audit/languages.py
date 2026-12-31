from base import *
from playwright.sync_api import expect
l=p.locator
def toggle():
 p.click('#language')
 wait(100)
def has(sel,text):
 expect(l(sel).first).to_contain_text(text,timeout=3500)
def query(q,label):
 p.fill('#searchInput',q)
 has('#searchResults',label)
def home():
 p.goto(url)
 wait(300)
def check():
 assert ev('document.documentElement.scrollWidth<=innerWidth')
 assert ev("""() => {
 const a=document.querySelector('.hud-top-left').getBoundingClientRect(), b=document.querySelector('.hud-top-right').getBoundingClientRect();
 return b.right<=innerWidth && (a.right<=b.left || !a.width)
 }""")
p.on('response',lambda r:error(r.url) if r.status>=400 else None)
assert ev("document.documentElement.lang")=='zh-CN'
assert not l('#hudBl,.socials,#btnSponsorFoot').count()
has('#language','English')
assert ev('AST.DATA.disciplines.every(d=>/[一-龥]/.test(d.name)&&d.skills.every(s=>/[一-龥]/.test(s.title)&&/[一-龥]/.test(s.desc)))')
snap('zh')
toggle();p.reload()
has('#language','简体中文')
assert ev("document.documentElement.lang")=='en'
p.keyboard.press('f')
query('免费证书','AI Basics & Free Certificates')
query('哈佛','Harvard CS50')
query('智能编程','Claude Code')
p.keyboard.press('Escape')
toggle();p.reload()
assert ev("document.documentElement.lang")=='zh-CN'
print('Default zh-CN, both choices and cross-language Find in English OK')
p.click('#btnFind')
query('AI Foundations','AI 基础')
query('AI Basics','AI 入门与免费证书')
query('AI 入门','AI 入门与免费证书')
query('Harvard CS50','哈佛')
query('哈佛','Harvard CS50')
snap('zhfind')
query('免费证书','AI 入门与免费证书')
l('#searchResults').get_by_text('AI 入门与免费证书',exact=True).first.click()
p.wait_for_selector('#sbResSearch');wait(600)
snap('zhdetail')
assert l('.raw').count()>0
first=l('.res-card').first
href=first.get_attribute('href')
assert href=='https://www.youtube.com/watch?v=5NgNicANyqM'
for q in ['哈佛','Harvard CS50']:
 p.fill('#sbResSearch',q)
 assert first.get_attribute('href')==href
l('.res-check').first.click();p.click('#sbToggleSkill')
p.fill('#sbResSearch','')
p.click('[data-filter=Docs]')
has('.pill.active','文档')
toggle()
has('.pill.active','Docs')
has('#sbToggleSkill','Learned')
p.reload()
ev("AST.STATE.openSkill('fd-101')")
p.wait_for_selector('#sbResSearch')
assert l('.res-check.done').count()==1
toggle()
has('#sbToggleSkill','已学会')
has('.res-card','哈佛')
assert first.get_attribute('href')==href
print('Resource original, link, translated title, Docs, completion across refresh and locale OK')
p.click('#btnBack');wait(400)
has('#sidebar','提示词工程')
p.keyboard.press('Escape');wait(500)
p.click('[data-lens=tools]')
p.click('[data-tool-cat="Coding & Dev"]')
has('.sb-title','编程与开发')
for q in ['代码编辑器','code editor']:
 p.fill('#sbToolSearch',q)
 has('#sbToolList','Cursor')
l('[data-save-tool]').first.click()
toggle();p.reload()
p.click('[data-lens=tools]')
p.click('[data-tool-cat="My Stack"]')
has('#sbToolList','Cursor')
toggle()
has('.sb-title','我的收藏')
has('[data-save-tool]','已收藏')
p.click('[data-tool-cat="Coding & Dev"]')
snap('zhtool')
print('Tools search and saved stack OK')
p.goto(url+'?catalog=current')
assert ev("AST.DATA.orbitalTools.filter(t=>!t.sponsor).length===97 && AST.DATA.orbitalTools.every(t=>/[一-龥]/.test(t.desc))")
ev('async ()=>{await AST.STATE.loadDetails();await Promise.all(AST.DATA.disciplines.map(d=>AST.STATE.loadMaterials(d)))}')
counts=ev('''()=>{const a=AST.STATE.allSkills.flatMap(s=>s.resources);return [a.length,a.filter(r=>zhTitles.has(r.title)).length,a.filter(r=>r.desc||r.note||r.description).length]}''')
print('total, translated title rows, source descriptions',counts)
assert counts==[49968,620,0]
for w,h in [(1440,900),(1024,768),(768,1024),(390,844),(320,640)]:
 p.set_viewport_size({'width':w,'height':h})
 home();check();snap('zhmap'+str(w))
 toggle();check();toggle()
 ev("AST.STATE.openSkill('fd-101')")
 p.wait_for_selector('#sbResSearch');wait(300);check()
 assert l('#sbToggleSkill').bounding_box()['y']<h
 if w<=390:snap('zhdetail'+str(w))
 home();p.click('[data-lens=tools]');wait(300);check()
 if w<=390:snap('zhtools'+str(w))
 print(w,h,'OK')
b.close();pw.stop()
assert not errors
print('No external requests or browser errors')
