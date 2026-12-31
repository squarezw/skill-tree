from base import *
from playwright.sync_api import expect
from collections import Counter
import glob,json,re
loc=p.locator
p.click('#language')
def find(q):
 p.keyboard.press('f')
 expect(loc('#searchInput')).to_be_visible()
 assert loc('#searchInput').get_attribute('placeholder')=='Search 19,000+ materials, skills, disciplines, or tools...'
 p.fill('#searchInput',q)
def esc():p.keyboard.press('Escape')
def basics():
 find('AI Basics')
 loc('#searchResults').get_by_text('AI Basics & Free Certificates',exact=True).first.click()
 expect(loc('#sbResSearch')).to_be_visible()
 wait(400)
data={}
for file in glob.glob('public/src/materials/*.js'):
 s=Path(file).read_text()
 data.update(json.loads(s[s.index('{'):s.rindex('}')+1]))
urls=[r['url'] for rows in data.values() for r in rows]
assert len(urls)==49968 and len(data)==76 and all(u.startswith(('https://','http://')) for u in urls)
assert ev('AST.STATE.allSkills.map(s=>[s.id,s.resourceCount])') and dict(ev('AST.STATE.allSkills.map(s=>[s.id,s.resourceCount])'))=={k:len(v) for k,v in data.items()}
print('rows',len(urls),'distinct URLs',len(set(urls)))
snap('skills')
assert ev("getComputedStyle(document.body).backgroundColor")=='rgb(248, 246, 240)'
print(ev("Array.from(document.fonts).filter(f=>f.status==='loaded').map(f=>f.family+f.weight)"))
p.mouse.click(882,322)
wait(150)
blend=ev('AST.STATE.state.cam.level2Blend')
print('transition',blend)
assert 0<blend<1
snap('disc')
loc('#sbScroll').get_by_text('AI Basics & Free Certificates',exact=True).click()
p.mouse.move(60,150)
snap('detail')
expect(loc('.res-card')).to_have_count(40)
assert loc('.res-card').first.get_attribute('href')==data['fd-101'][0]['url']
assert loc('.res-card').first.get_attribute('target')=='_blank'
p.click('#sbLoadMore')
expect(loc('.res-card')).to_have_count(80)
for pill in ['Docs','Video','Repo','X','Course','Article','Top','All']:
 loc('.pill').filter(has_text=re.compile('^'+pill+'$')).click()
 assert loc('.res-card').count()
p.fill('#sbResSearch','Harvard')
assert 'Harvard' in loc('.res-card').first.inner_text()
loc('.res-check').first.click()
p.click('#sbToggleSkill')
p.reload()
basics()
expect(loc('.res-check.done')).to_have_count(1)
assert ev('AST.STATE.state.learned.has("fd-101")')
p.click('#btnBack')
wait(550)
assert ev('AST.STATE.state.level')==2
esc()
wait(550)
assert ev('AST.STATE.state.level')==1
print('detail, filters, persistence, Back, Esc OK')
find('Harvard CS50')
wait(850)
print(loc('#searchResults').inner_text()[:90])

expect(loc('#searchResults')).to_contain_text('Harvard')
esc()
p.click('[data-lens=tools]')
wait(500)
p.mouse.move(920,291)
snap('tools')
expect(loc('#tooltip')).to_contain_text('Higgsfield')
expect(loc('#toolsCatBar')).to_contain_text('87')
p.mouse.move(700,450);p.mouse.wheel(0,300);wait(250)
assert ev('AST.STATE.state.cam.toolsRot')!=0
loc('#toolsCatBar').get_by_text('Coding',exact=True).click()
loc('[data-save-tool]').first.click()
p.reload()
p.click('[data-lens=tools]')
loc('#toolsCatBar').get_by_text('Stack (1)',exact=False).click()
expect(loc('[data-save-tool]')).to_have_count(1)
assert loc('[data-save-tool]').first.inner_text()=='In Stack'
print('Find, Tools, hover, spin, Stack (1) after refresh OK')
ev('localStorage.clear()');ev("localStorage.setItem('aiskilltree.language','en')")
p.goto(url+'?catalog=current')
expect(loc('#stResources')).to_have_text('49,968')
p.goto(url)
ev('async ()=>{await AST.STATE.loadDetails();await Promise.all(AST.DATA.disciplines.map(d=>AST.STATE.loadMaterials(d)))}')
for disc in ev('AST.DATA.disciplines.map(d=>d.id)'):
 ev('id=>AST.STATE.openDiscipline(id)',disc)
 assert ev('AST.STATE.state.selectedDiscId')==disc
 for skill in ev('id=>AST.STATE.discById[id].skills.map(s=>s.id)',disc):
  ev('id=>AST.STATE.openSkill(id)',skill)
  assert loc('.res-card').first.get_attribute('href')==data[skill][0]['url'],skill
print('17 disciplines, 76 skills and first links OK')
for w,h in [(1366,768),(1024,768),(768,1024),(390,844),(360,640)]:
 p.set_viewport_size(dict(width=w,height=h))
 p.goto(url);p.mouse.move(1,1);snap('map'+str(w))
 basics();snap('detail'+str(w))
 assert loc('#sbToggleSkill').bounding_box()['y']<h
 p.goto(url);p.click('[data-lens=tools]');snap('tools'+str(w))
 assert ev('document.documentElement.scrollWidth<=innerWidth')
 print(w,h,'OK')
b.close()
pw.stop()
assert not errors,errors[:3]
print('No external requests, page or console errors')
