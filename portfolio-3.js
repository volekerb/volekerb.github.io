'use strict';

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
