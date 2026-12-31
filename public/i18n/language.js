// View labels never replace stable identifiers, URLs, filter values or stored progress.
const Locale = (() => {
  const key='aiskilltree.language';
  let zh=true;
  try { zh=localStorage.getItem(key)!=='en' } catch {}
  const words={
    Skills:'技能',Tools:'工具',Find:'搜索',Back:'返回',Map:'地图',Discipline:'学科',Tool:'工具',
    'AI STACK':'AI 工具集','My Stack':'我的收藏',All:'全部',Top:'精选',Video:'视频',Article:'文章',Paper:'论文',Course:'课程',Docs:'文档',Repo:'代码库',
    Beginner:'入门',Intermediate:'中级',Advanced:'高级',Expert:'专家',
    'Free tier':'有免费额度',Credits:'点数计费','Pay-as-you-go':'按量付费','Open Source':'开源',Paid:'付费',Free:'免费','Free trial':'免费试用',
    'Coding & Dev':'编程与开发','Models & APIs':'模型与 API','Video & Cinema':'视频与影视','Image & Design':'图像与设计','Audio & Voice':'音频与语音',
    'Agents & Automation':'智能体与自动化','Infra & GPUs':'基础设施与 GPU','Local & Open':'本地与开源','Growth & Content':'增长与内容',
    Coding:'编程',Models:'模型',Image:'图像',Audio:'音频',Agents:'智能体',Infra:'算力',Local:'本地',Growth:'增长',
    Sponsor:'赞助','Sponsor Slot':'赞助位',Featured:'推荐','Free placement':'免费展示','Click to open':'点击打开','Free Material':'免费资源',
    'In Stack':'已收藏','+ Stack':'+ 收藏',Open:'打开','Mark as learned':'标记为已学','Learned (click to undo)':'已学会（点击撤销）',
    'Mark as unread':'标记为未读','Mark material as learned':'标记资源为已学','Mark whole skill as learned':'标记整项技能为已学',
    'Loading…':'加载中…','Loading materials…':'正在加载资源…','Searching materials…':'正在搜索资源…',
    'Retry Tools':'重试加载工具','Some materials are unavailable.':'部分资源无法加载。',
    'Deep-dive: AI Film 2027':'深入学习 AI 影视制作 2027','Deep-dive: AI Game Dev 2027':'深入学习 AI 游戏开发 2027'
  };
  const t=s=>zh?(words[s]??s):s;
  const originals=new Map();
  const index=new Map();
  const normalize=s=>s.toLowerCase().replace(/[\s·&、，（）()\-]/g,'');
  function display(item,fields,translated,extra=''){
    if(!originals.has(item)) originals.set(item,fields.map(field=>item[field]));
    const en=originals.get(item);
    fields.forEach((field,i)=>item[field]=zh?translated[i]:en[i]);
    index.set(item,normalize([...translated,...en,extra].join(' ')));
  }
  function redraw(){
    document.documentElement.lang=zh?'zh-CN':'en';
    document.title=zh?'AI 技能树 2027':'AI Skill Tree 2027';
    for(const d of catalog.disciplines){
      const [name,summary]=zhCatalog[d.id];
      display(d,['name','summary','perimeter'],[name,summary,name]);
      for(const s of d.skills){
        display(s,['title','desc'],zhCatalog[s.id],
          [name,originals.get(d)[0],s.id==='fd-101'?'AI基础入门 人工智能基础 免费认证':''].join(' '));
        s.disciplineName=d.name;
      }
    }
    for(const tool of catalog.orbitalTools){
      const [cat,desc]=zhCatalog[tool.id]||['免费展示','请发邮件申请添加赞助位。'];
      const name=originals.get(tool)?.[0]??tool.name;
      display(tool,['name','cat','desc'],[tool.sponsor?'赞助位':name,cat,desc],
        [tool.category,words[tool.category],tool.domain,tool.badge,words[tool.badge]].join(' '));
    }
    const el=id=>document.getElementById(id);
    const button=el('language');
    button.textContent=zh?'English':'简体中文';
    button.title=zh?'Switch to English':'切换到简体中文';
    button.lang=zh?'en':'zh-CN';
    document.querySelectorAll('.tab').forEach((b,i)=>b.textContent=t(['Skills','Tools'][i]));
    el('sponsorTitle').textContent=zh?'添加赞助位':'Add a sponsor slot';
    el('sponsorMessage').textContent=zh?'赞助位免费。如需添加，请发邮件至':'Sponsor slots are free. To request one, email';
    el('sponsorClose').textContent=zh?'关闭':'Close';
    el('btnBack').firstChild.nodeValue=t('Back')+' ';
    el('btnFind').firstChild.nodeValue=t('Find')+' ';
    document.querySelectorAll('.stat-l').forEach((e,i)=>e.textContent=(zh?
      ['学科','技能','资源','已学']:['disciplines','skills','resources','learned'])[i]);
    el('stResources').parentElement.title=zh?(archived?'历史地图统计，点击查看本地 49,968 条资源的统计':'点击查看原始地图统计'):(archived?'Original map totals · Click for current totals':'Click for original map totals');
    el('searchInput').placeholder=zh?'搜索 19,000+ 条资源、技能、学科或工具…':'Search 19,000+ materials, skills, disciplines, or tools...';
    el('toolsCatBar').setAttribute('aria-label',zh?'工具分类':'Tool Categories');
    document.querySelectorAll('[data-chip]').forEach(e=>e.textContent=zh?({vibecoding:'氛围编程',filmmaking:'影视制作'}[e.dataset.chip]||e.dataset.chip):e.dataset.chip);
    document.querySelector('#modalFind .modal-foot').innerHTML=zh?'<span>可用中英文搜索 · 未翻译的资源显示原文</span><span>按 <kbd>Esc</kbd> 关闭</span>':'<span>Jump directly to any discipline, skill, or tool</span><span>Press <kbd>Esc</kbd> to close</span>';
  }
  function title(r){return zh?(zhTitles.get(r.title)||'原文 · '+r.title):r.title}
  function matches(r,q){
    return [r.title,r.author,r.type,words[r.type],zhTitles.get(r.title)].some(v=>v&&v.toLowerCase().includes(q));
  }
  redraw();
  document.getElementById('language').addEventListener('click',()=>{
    zh=!zh;
    try{localStorage.setItem(key,zh?'zh-CN':'en')}catch{}
    const pane=document.getElementById('sbScroll'), scroll=pane.scrollTop;
    redraw();
    AST.UI.hideTooltip();
    AST.ENGINE.resize();
    AST.UI.updateHUD();
    pane.scrollTop=scroll;
    if(document.getElementById('modalFind').classList.contains('open')) AST.UI.renderSearch(document.getElementById('searchInput').value);
  });
  return {get zh(){return zh},t,title,matches,has:(row,q)=>index.get(row).includes(normalize(q)),
    desc:(row,value)=>zh?zhCatalog[row.id][1]:value,
    card:(r,escape)=>!zh?escape(r.title):zhTitles.has(r.title)?
       escape(zhTitles.get(r.title))+'<small class="original" lang="en">原文 · '+escape(r.title)+'</small>':
       '<small class="raw">原文</small> '+escape(r.title)};
})();
