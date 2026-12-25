'use strict';

const thumbnails = document.querySelector('.thumbnails');
const caption = document.querySelector('#photo-caption');
const choices = thumbnails.querySelectorAll('button');

for (const choice of choices) {
  choice.addEventListener('click', () => {
    for (const button of choices) {
      const current = button === choice;
      const photo = document.getElementById(button.getAttribute('aria-controls'));
      photo.classList.toggle('selected', current);
      photo.setAttribute('aria-hidden', String(!current));
      button.setAttribute('aria-pressed', String(current));
    }
    caption.textContent = choice.dataset.caption;
  });
}
thumbnails.hidden = false;
