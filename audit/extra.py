from base import *
p.on('response',lambda r:error(r.url) if r.status>=400 else None)
assert not p.locator('#hudBl,#btnSponsorFoot').count()
p.click('#language')
p.click('#btnFind')
p.fill('#searchInput','AI Basics')
p.locator('#searchResults').get_by_text('AI Basics & Free Certificates',exact=True).first.click()
p.wait_for_selector('.res-card')
wait(600)
p.locator('#crumb').get_by_text('AI Foundations').click()
wait(500)
assert ev('AST.STATE.state.level')==2
p.click('#sbMarkRest')
assert ev('AST.STATE.state.learned.size')==5
p.click('#sbClearAll')
assert ev('AST.STATE.state.learned.size')==0
p.locator('#crumb').get_by_text('Map').click()
wait(500)
assert ev('AST.STATE.state.level')==1
p.click('[data-lens=tools]')
wait(500)
assert ev('AST.DATA.orbitalTools.filter(t=>!t.sponsor).length')==87
assert ev("""async()=> (await Promise.all(AST.DATA.orbitalTools.filter(t=>!t.sponsor).map(async t=>{
 const i=new Image();i.src=AST.DATA.toolIcons[t.domain];await i.decode();return i.naturalWidth>0
}))).every(Boolean)""")
for cat in p.locator('[data-tool-cat]').all_text_contents()[1:]:
 p.locator('#toolsCatBar').get_by_text(cat,exact=True).click()
 assert p.locator('[data-save-tool]').count()>0,cat
 print(cat,p.locator('[data-save-tool]').count())
def check_sponsor(close):
 modal=p.locator('#modalSponsor')
 assert modal.is_visible()
 assert modal.locator('a').count()==1
 email=modal.locator('a')
 assert email.inner_text()=='support@navie.net'
 assert email.get_attribute('href')=='mailto:support@navie.net'
 assert modal.locator('button').count()==1
 zh=ev('document.documentElement.lang')=='zh-CN'
 assert ('赞助位免费' if zh else 'Sponsor slots are free') in modal.inner_text()
 assert not modal.locator('img,form,.price-grid,[data-sponsor-plan]').count()
 assert modal.locator('[role=dialog]').evaluate("""el=>{
 const r=el.getBoundingClientRect()
 return r.left>=0 && r.top>=0 && r.right<=innerWidth && r.bottom<=innerHeight
   && [...el.querySelectorAll('p,a,h2,button')].every(n=>n.scrollWidth<=n.clientWidth+1)
 }""")
 close()
 assert not modal.is_visible()

p.click('#sbFooter [data-open-sponsor]')
check_sponsor(lambda:p.keyboard.press('Escape'))
p.click('.tool-card[data-open-sponsor]')
check_sponsor(lambda:p.mouse.click(4,4))
p.click('[data-tool-cat=All]')
for width,height in [(1440,900),(390,844),(320,568)]:
 p.set_viewport_size(dict(width=width,height=height))
 for _ in range(2):
  p.locator('#toolsCatBar [data-open-sponsor]').click()
  check_sponsor(lambda:p.click('#sponsorClose'))
  p.click('#language')
 print('Sponsor dialog in both languages OK',width,height)
p.click('#btnFind')
p.fill('#searchInput','Sponsor Slot')
p.locator('#searchResults .sb-row').first.click()
check_sponsor(lambda:p.keyboard.press('Escape'))
b.close()
pw.stop()
assert not errors
print('Breadcrumbs, bulk learning, 87 icons, categories, free email and close actions OK')
