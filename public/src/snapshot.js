// Only the map uses the original tab's historical counters. Search and
// detail views always use the full offline catalog.
const historical = {
  foundations:1210, vibecoding:5580, agents:964, filmmaking:1590,
  imagegen:2883, motion:484, spatial:444, gamedev:367, audio:1171,
  creators:3743, ads:635, ml:1356, localai:2604, robotics:2114,
  quant:848, professions:7182, evals:305
};
const catalog = window.AST.DATA;
const archived = new URLSearchParams(location.search).get('catalog') !== 'current';
const counter = document.getElementById('stResources');
counter.parentElement.title = archived
  ? 'Original map totals · 49,968 materials available locally. Click for current totals.'
  : 'Current local totals · Click for original map totals.';
const link = document.createElement('a');
link.href = archived ? '?catalog=current' : './';
link.style.cssText = 'text-decoration:none;color:inherit;display:block';
counter.parentElement.replaceWith(link);
link.className='stat-item';
link.title=counter.parentElement.title;
link.append(...counter.parentElement.childNodes);
if (archived) {
  document.getElementById('stSaved').title='Original screenshot estimate';
  // Order inferred from icon positions, clockwise within each ring.
  const middle = 'cloudflare v0 bolt lovable replit windsurf aistudio huggingface perplexity midjourney comfyui figma rive remotion kling suno udio zapier dify langchain ollama lmstudio blender fal replicate groq deepseek beehiiv shopify stripe notebooklm'.split(' ');
  const tools = catalog.orbitalTools;
  const byId = id => tools.find(t=>t.id===id);
  byId('cloudflare').orbit=false;
  byId('opusclip').tier=3;
  byId('magnific').tier=3;
  byId('freepik').tier=3;
  const outer=tools.filter(t=>t.tier===3 && !['opusclip','magnific','freepik'].includes(t.id));
  outer.splice(outer.indexOf(byId('capcut'))+1,0,byId('opusclip'));
  outer.splice(outer.indexOf(byId('canva')),0,byId('magnific'),byId('freepik'));
  const inner='cursor higgsfield claude krea elevenlabs make framer runpod openrouter supabase vercel openai runway descript ad-left ad-right'.split(' ').map(byId);
  byId('openrouter').orbit=false;
  catalog.orbitalTools=[...inner,...middle.map(byId),...outer];
}
