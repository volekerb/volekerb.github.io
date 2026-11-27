'use strict';
const inspector = document.querySelector('.press');
const caseSelect = document.querySelector('#case');
const stamp = document.querySelector('#stamp');
const receipt = document.querySelector('#receipt');
const verdicts = {
  stash: ['KEEP', 'A Git stash contains local work. The runner keeps the clone.', 'keep'],
  clear: ['RECLAIM', 'The retention period has passed and every check passed. A real run could remove this workspace.', 'clear'],
  busy: ['KEEP', 'A process still has this workspace open as its working directory.', 'keep']
};
caseSelect.addEventListener('change', () => {
  delete inspector.dataset.verdict;
  stamp.textContent = 'DRY RUN';
  receipt.textContent = 'Ready to inspect this case.';
});
document.querySelector('#inspect').addEventListener('click', () => {
  const [label, reason, style] = verdicts[caseSelect.value];
  stamp.textContent = label;
  receipt.textContent = label + ' · ' + reason;
  inspector.dataset.verdict = style;
});

const player=document.querySelector('#player');
const watch=document.querySelector('#video-start');
function closePlayer(){
  player.replaceChildren();player.hidden=true;watch.textContent='Watch here';watch.setAttribute('aria-expanded','false');
}
watch.setAttribute('aria-controls','player');watch.setAttribute('aria-expanded','false');
watch.addEventListener('click',()=>{
  if(!player.hidden){closePlayer();return;}
  const iframe=document.createElement('iframe');
  iframe.title='Designing a Workflow Engine From First Principles with Maxim Fateev';
  iframe.allow='encrypted-media; fullscreen; picture-in-picture';
  iframe.allowFullscreen=true;iframe.referrerPolicy='strict-origin-when-cross-origin';
  iframe.src='https://www.youtube-nocookie.com/embed/7XG6IRkY-Fc';
  player.append(iframe);player.hidden=false;watch.textContent='Close player';watch.setAttribute('aria-expanded','true');
});
const filters=[...document.querySelectorAll('[data-filter]')];
const readings=[...document.querySelectorAll('[data-kind]')];
filters.forEach(button=>button.addEventListener('click',()=>{
  const kind=button.dataset.filter;
  filters.forEach(other=>other.setAttribute('aria-pressed',String(other===button)));
  readings.forEach(card=>card.hidden=kind!=='all' && kind!==card.dataset.kind);
  if(kind!=='all' && kind!=='video') closePlayer();
}));
