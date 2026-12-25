"""Import selected public @engineerreadings posts into the static homepage (requires lxml)."""
import re
from datetime import datetime
from html import escape
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

from lxml import html

CHANNEL = 'engineerreadings'
SELECTION = {741: 'article', 738: 'article', 733: 'video', 726: 'video', 719: 'update'}
PAGE = Path(__file__).resolve().parents[1] / 'index.html'


def element(node, css_class):
    return node.xpath(
        './/*[contains(concat(" ", normalize-space(@class), " "), $value)]',
        value=f' {css_class} ',
    )[0]


def link_identity(url):
    parts = urlsplit(url)
    return ((parts.hostname or '').removeprefix('www.'), parts.path.rstrip('/'), parts.query)


def card(message, number, kind):
    source = element(message, 'tgme_widget_message_date').get('href')
    if source != f'https://t.me/{CHANNEL}/{number}':
        raise ValueError(f'Unexpected source on post {number}')
    date = datetime.fromisoformat(message.xpath('.//time/@datetime')[0]).date()
    body = element(message, 'tgme_widget_message_text')
    preview = element(message, 'tgme_widget_message_link_preview')
    preview_url = preview.get('href')
    # Prefer the link Seva pasted. Telegram sometimes drops www from its preview.
    dest = next((url for url in body.xpath('.//a/@href')
                 if link_identity(url) == link_identity(preview_url)), preview_url)
    parsed = urlsplit(dest)
    if parsed.scheme != 'https' or not parsed.hostname:
        raise ValueError(f'Invalid target on {source}')
    site = parsed.hostname.removeprefix('www.')
    title = element(preview, 'link_preview_title').text_content().strip()
    label = site
    player = ''
    if kind == 'video':
        video_id = parsed.path.strip('/') if site == 'youtu.be' else parse_qs(parsed.query).get('v', [''])[0]
        if site not in ('youtu.be', 'youtube.com') or not re.fullmatch(r'[A-Za-z0-9_-]{11}', video_id):
            raise ValueError(f'No supported YouTube video on {source}')
        label = 'YouTube'
        player = f"""
    <button class="textlink" type="button" data-video="{video_id}" aria-expanded="false" aria-controls="video-{number}" hidden>Watch here</button>
    <div class="player" id="video-{number}" hidden></div>"""
    if number == 719:
        title = 'I released Hivemill on GitHub'
    url = escape(dest, quote=True)
    return f"""<article class="channel-entry" data-kind="{kind}">
  <div class="channel-when">
    <time datetime="{date}">{date:%d %b %Y}</time>
    <a href="{escape(source, quote=True)}">Telegram #{number}</a>
  </div>
  <div>
    <p class="meta">{escape(label)}</p>
    <h3><a href="{url}">{escape(title)}</a></h3>{player}
  </div>
</article>"""


def main():
    cards = {}
    before = max(SELECTION) + 1
    while before > min(SELECTION):
        request = Request(f'https://telegram.me/s/{CHANNEL}?before={before}',
                          headers={'User-Agent': 'PortfolioReadings/1.0'})
        with urlopen(request, timeout=15) as response:
            page = html.fromstring(response.read().decode('utf-8'))
        posts = {int(m.get('data-post').split('/')[-1]): m for m in page.xpath('//*[@data-post]')
                 if m.get('data-post').startswith(CHANNEL + '/')}
        for number in SELECTION.keys() & posts.keys():
            cards[number] = card(posts[number], number, SELECTION[number])
        if len(cards) == len(SELECTION) or not posts or min(posts) >= before:
            break
        before = min(posts)
    if len(cards) != len(SELECTION):
        raise ValueError('Channel snapshot incomplete. The previous selection is intact.')
    start, end = '<!-- telegram entries -->', '<!-- end telegram entries -->'
    left, tail = PAGE.read_text().split(start, 1)
    _, right = tail.split(end, 1)
    entries = '\n'.join(cards[number] for number in sorted(cards, reverse=True))
    PAGE.write_text(f'{left}{start}\n{entries}\n{end}{right}')


if __name__ == '__main__':
    main()
