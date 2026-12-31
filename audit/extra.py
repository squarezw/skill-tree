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
p.click('[data-tool-cat=All]')
p.locator('#toolsCatBar [data-open-sponsor]').click()
wait(350)
assert p.locator('#modalSponsor').is_visible()
assert ev("""async()=>{for(const name of ['tools-cat','tools','orbit','sidebar']){
const i=new Image();i.src='assets/previews/'+name+'.png';await i.decode()}return true}""")
b.close()
pw.stop()
assert not errors
print('Breadcrumbs, bulk learning, 87 icons, categories and sponsor assets OK')
