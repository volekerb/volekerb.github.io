'use strict';
const section = document.getElementById('readings');
const filters = section.querySelectorAll('[data-filter]');
const cards = section.querySelectorAll('[data-kind]');
section.querySelector('.filters').hidden = false;

function closeVideo(card) {
  const button = card.querySelector('[data-video]');
  if (!button) return;
  const player = document.getElementById(button.getAttribute('aria-controls'));
  player.replaceChildren();
  player.hidden = true;
  button.setAttribute('aria-expanded', 'false');
  button.textContent = 'Watch here';
}

for (const filter of filters) {
  filter.addEventListener('click', () => {
    for (const option of filters) option.setAttribute('aria-pressed', String(option === filter));
    for (const card of cards) {
      card.hidden = filter.dataset.filter !== 'all' && card.dataset.kind !== filter.dataset.filter;
      if (card.hidden) closeVideo(card);
    }
  });
}
for (const button of section.querySelectorAll('[data-video]')) {
  button.hidden = false;
  button.addEventListener('click', () => {
    if (button.getAttribute('aria-expanded') === 'true') {
      closeVideo(button.closest('article'));
      return;
    }
    const active = section.querySelector('[data-video][aria-expanded="true"]');
    if (active) closeVideo(active.closest('article'));
    const player = document.getElementById(button.getAttribute('aria-controls'));
    const frame = document.createElement('iframe');
    frame.title = button.closest('article').querySelector('h3').textContent;
    frame.src = 'https://www.youtube-nocookie.com/embed/' + button.dataset.video;
    frame.referrerPolicy = 'strict-origin-when-cross-origin';
    frame.allowFullscreen = true;
    player.append(frame);
    player.hidden = false;
    button.setAttribute('aria-expanded', 'true');
    button.textContent = 'Close player';
  });
}
