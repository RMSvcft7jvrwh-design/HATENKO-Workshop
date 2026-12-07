"""Check the school-feedback changes on desktop and iPhone 14 WebKit."""
import os
from functools import partial
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import urlparse, parse_qs

from playwright.sync_api import sync_playwright, expect

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

repo = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=str(repo)))
Thread(target=server.serve_forever,daemon=True).start()
root=f'http://127.0.0.1:{server.server_port}/'
try:
  with sync_playwright() as pw:
    browser=pw.webkit.launch(executable_path=os.environ.get('HT_WEBKIT_EXECUTABLE'))
    for mobile in [False, True]:
      context=browser.new_context(**(pw.devices['iPhone 14'] if mobile else {'viewport':{'width':1366,'height':900}}),reduced_motion='reduce')
      context.route('**/*',lambda r: r.continue_() if r.request.url.startswith(root) else r.abort())
      page=context.new_page(); errors=[]; page.on('pageerror',lambda e: errors.append(str(e)))
      page.goto(root, wait_until='domcontentloaded')
      for i,name in enumerate(['門前','抜裏','河岸']):
        page.locator('[data-walk]').nth(i).evaluate('e => e.click()')
        expect(page.locator('#modalTitle')).to_contain_text(name)
        box=page.locator('#walkModal .modal-box')
        expect(box).to_be_visible()
        page.wait_for_function("""() => {const e=document.getElementById('walkRouteMapImage'); return e.complete && e.naturalWidth>0}""",timeout=20000)
        geometry=box.evaluate("""e => {
          const q=s=>e.querySelector(s).getBoundingClientRect();
          const m=e.querySelector('#walkRouteMapImage'), a=q('.modal-map-column'), b=q('.modal-reading'), p=q('.walk-detail-photos'), h=q('.modal-heading');
          return {ratio:a.width/(a.width+b.width), map:[a.top,a.bottom], intro:[b.top,b.bottom], photos:p.top, heading:h.bottom, aspect:m.width/m.height, natural:m.naturalWidth/m.naturalHeight, scroll:e.scrollWidth, client:e.clientWidth}
        }""")
        assert abs(geometry['aspect']-geometry['natural'])<.015,geometry
        assert geometry['scroll']<=geometry['client'] and geometry['heading']<=geometry['map'][0],geometry
        if mobile:
          assert geometry['intro'][0]>=geometry['map'][1] and geometry['photos']>=geometry['intro'][1],geometry
        else:
          assert abs(geometry['ratio']-.45)<.015 and 0<=geometry['photos']-geometry['map'][1]<30,geometry
        box.evaluate('e => e.scrollTop=e.scrollHeight')
        expect(page.locator('#modalClose')).to_be_in_viewport()
        assert page.locator('#walkRouteMapImage').get_attribute('src').endswith('.webp')
        link=page.locator('#walkModal .map-link')
        expect(link).to_be_visible()
        q=parse_qs(urlparse(link.get_attribute('href')).query)
        assert q['api']==['1'] and q['travelmode']==['walking']
        assert q['origin'][0].startswith('inimu STORE')
        assert ['浅草寺 本堂','浅草演芸ホール','吾妻橋'][i] in q['destination'][0]
        assert len(q['waypoints'][0].split('|')) in [1,2,3]
        expect(link).to_have_attribute('target','_blank')
        expect(link).to_have_attribute('rel','noopener noreferrer')
        if i==0: page.keyboard.press('Escape')
        else: page.locator('#modalClose').click()
        expect(box).to_be_hidden()
      cards=page.locator('.kikigasane-card')
      expect(cards).to_have_count(4)
      expected=['浅草の聞き重ね','灯響','百鬼夜行','花魁道']
      for i,title in enumerate(expected):
        expect(cards.nth(i).locator('figcaption')).to_contain_text(title)
        if i: expect(cards.nth(i).locator('figcaption')).to_contain_text('浅草 1プッシュ')
      expect(cards.nth(3).locator('figcaption')).to_contain_text('魁 2プッシュ')
      track=page.locator('.kikigasane-track')
      track.scroll_into_view_if_needed()
      next=page.locator('[data-kikigasane-next]'); prev=page.locator('[data-kikigasane-prev]')
      expect(prev).to_be_disabled()
      next.evaluate('e => e.click()')
      page.wait_for_function("document.querySelector('.kikigasane-track').scrollLeft>0")
      expect(prev).to_be_enabled()
      prev.evaluate('e => e.click()')
      page.wait_for_function("document.querySelector('.kikigasane-track').scrollLeft<=1")
      booking=page.locator('[data-demo-booking]')
      if not mobile:
        booking.first.evaluate('e => e.click()')
        expect(page.locator('#demoBookingModal')).to_be_visible()
        page.keyboard.press('Escape')
        expect(page.locator('#demoBookingModal')).to_be_hidden()
      assert not page.locator('a[href="#"],a[href="#footer"]').count()
      assert page.locator('.study-disclaimer').is_visible()
      assert page.locator('.footer-links a').evaluate_all('els => els.map(a => a.href)') == [
        'https://www.hatenko.jp/','https://inimu.jp/','https://www.instagram.com/hatenkofragrances/']
      assert page.locator('a[href^="#"]').evaluate_all(
        'els => els.every(a => document.getElementById(a.hash.slice(1)))')
      assert booking.evaluate_all('els => els.every(e => e.tagName === "BUTTON")')
      assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
      if mobile:
        page.locator('#menuButton').click()
        expect(page.locator('#menuButton')).to_have_attribute('aria-expanded','true')
        page.locator('#menuClose').click()
        expect(page.locator('#menuButton')).to_have_attribute('aria-expanded','false')
      assert not errors,errors
      print('PASS','iPhone 14 (390px)' if mobile else 'desktop (1366px)',flush=True)
      context.close()
    browser.close()
finally:
  server.shutdown()
  server.server_close()
