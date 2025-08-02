import asyncio
#from playwright.async_api import async_playwright
from patchright.async_api import async_playwright

import os
from twocaptcha_extension_python import TwoCaptcha

from playwright_stealth import stealth_async
from dotenv import load_dotenv
import random
async def annotate_page(page):
    """
    Injects ANNOTATION_JS into the page and returns an array of metadata objects
    describing annotated elements.
    """
    ANNOTATION_JS = r'''
// ──────────────────────────────────────────────────────────────────────────────
// Annotate only unfilled form fields + all clickable elements.
// Returns an array of metadata objects.
// ──────────────────────────────────────────────────────────────────────────────

const BOX_CLASS = '__ai-annot';
function unmarkPage() {
  document.querySelectorAll('.' + BOX_CLASS).forEach(el => el.remove());
}
function randColor() {
  return '#' + Math.floor(Math.random()*0xFFFFFF)
                 .toString(16).padStart(6,'0');
}

function markPage() {
  unmarkPage();
  const vw = Math.max(document.documentElement.clientWidth, window.innerWidth);
  const vh = Math.max(document.documentElement.clientHeight, window.innerHeight);

  // 1) gather candidates
  const allEls = Array.from(document.querySelectorAll('*')).map(el => {
    const type      = el.tagName.toLowerCase();
    const text      = el.textContent.trim().replace(/\s{2,}/g,' ');
    const ariaLabel = el.getAttribute('aria-label') || '';
    const rects = [...el.getClientRects()]
      .filter(bb => {
        const cx = bb.left+bb.width/2, cy = bb.top+bb.height/2;
        const hit = document.elementFromPoint(cx,cy);
        return hit===el||el.contains(hit);
      })
      .map(bb => {
        const L = Math.max(0, bb.left),
              T = Math.max(0, bb.top),
              R = Math.min(vw, bb.right),
              B = Math.min(vh, bb.bottom);
        return { left:L, top:T, width:R-L, height:B-T };
      });
    const area = rects.reduce((sum,r)=>sum + r.width*r.height, 0);

    // ─── only unfilled form fields
    const isFormField = ['input','textarea','select'].includes(type);
    const filled      = isFormField && !!(el.value||'').trim();

    // ─── include if unfilled form-field OR any clickable element
    const include = (
      (isFormField && !filled) ||
      ['button','a','iframe','video','span'].includes(type) ||
      el.onclick != null ||
      getComputedStyle(el).cursor==='pointer'
    ) && area >= 20;

    return { el, rects, type, text, ariaLabel, include, filled };
  });

  // 2) filter & dedupe nested
  const included = allEls.filter(x => x.include);
  const items    = included.filter(x =>
    !included.some(y => y.el!==x.el && y.el.contains(x.el))
  );

  // 3) draw overlays
  items.forEach((item, idx) => {
    item.id = idx;
    item.rects.forEach(r => {
      const box   = document.createElement('div');
      const color = item.filled ? '#f87171' : randColor(); // red if unfilled field
      Object.assign(box.style, {
        outline:`2px dashed ${color}`,
        position:'fixed',
        left:`${r.left}px`, top:`${r.top}px`,
        width:`${r.width}px`, height:`${r.height}px`,
        pointerEvents:'none', boxSizing:'border-box',
        zIndex:2147483647
      });
      box.classList.add(BOX_CLASS);

      const lbl = document.createElement('span');
      lbl.textContent = idx;
      Object.assign(lbl.style, {
        position:'absolute', top:'-18px', left:'0',
        background: color, color:'#fff',
        padding:'2px 4px', fontSize:'12px', borderRadius:'2px'
      });
      box.appendChild(lbl);
      document.body.appendChild(box);
    });
  });

  // 4) return metadata
  return items.flatMap(item =>
    item.rects.map(r => ({
      id:         item.id,
      x:          r.left + r.width/2,
      y:          r.top  + r.height/2,
      tag:        item.type,
      text:       item.text,
      ariaLabel:  item.ariaLabel,
      filled:     item.filled,
      bbox:       { left:r.left, top:r.top, width:r.width, height:r.height }
    }))
  );
}
'''
    # Assuming ANNOTATION_JS variable is available in scope
    return await page.evaluate(ANNOTATION_JS + "\n markPage();")
load_dotenv()

# proxy = {
#     "server": f"http://{os.getenv('PROXY_DNS')}",  # just IP:port
#     "username": os.getenv("PROXY_USERNAME"),
#     "password": os.getenv("PROXY_PASSWORD")
# }

async def human_pause(min_s: float = 0.3, max_s: float = 0.9):
    """Sleep for a random duration to mimic natural pauses."""
    await asyncio.sleep(random.uniform(min_s, max_s))


async def human_scroll(page, max_offset: int = 600):
    """Scroll the page by a random vertical offset."""
    offset = random.randint(-max_offset, max_offset)
    await page.evaluate(f"window.scrollBy(0, {offset});")
    await human_pause()


async def human_move_click(page, element):
    """
    Move the virtual mouse towards the element with small random jitters
    and click on it.
    """
    # Bring element into view smoothly (best-effort)
    try:
        await page.evaluate(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
            element
        )
    except Exception:
        # If scrolling fails just ignore – element might already be in view.
        pass

    await human_pause()

    # Apply a tiny random offset so every click is unique
    offset_x = random.randint(-5, 5)
    offset_y = random.randint(-5, 5)
    
    # Get element bounding box
    bbox = await element.bounding_box()
    if bbox:
        # Calculate center point with random offset
        center_x = bbox['x'] + bbox['width'] / 2 + offset_x
        center_y = bbox['y'] + bbox['height'] / 2 + offset_y
        
        # Move to element with random pauses
        await page.mouse.move(center_x, center_y)
        await human_pause(0.1, 0.4)
        
        # Click with another small random offset
        click_offset_x = random.randint(-3, 3)
        click_offset_y = random.randint(-3, 3)
        await page.mouse.click(center_x + click_offset_x, center_y + click_offset_y)
    
    await human_pause()

async def run():
    async with async_playwright() as p:
        # Enable the 2captcha browser extension using a persistent context
        user_data_dir = user_data_dir = "./curr-browser-profile"
        #extension_path = TwoCaptcha(api_key="4574945528e323db2fa0aa132212048d").load(with_command_line_option=False)

        context = await p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,  # set True for headless
            no_viewport=True,
            # args=[
            #     f"--disable-extensions-except={extension_path}",
            #     f"--load-extension={extension_path}",
            # ]
        )
        await asyncio.sleep(3)
        page = await context.new_page()
        #await stealth_async(page)

        
        # await page.goto("https://www.immobilienscout24.de/newhome/")
        # await page.wait_for_timeout(3000) 
        # first = page.locator("body > div.content-container > main > div.HeroSection_host__shM1K > div.HeroSection_contentWrapper__4T8YX > div > div > div > div:nth-child(3) > div > button > span.ButtonRounded_label__oxNzn")
        # await human_move_click(page,first)
        
        # second = page.locator("body > div.content-container > main > div.HeroSection_host__shM1K > div.HeroSection_contentWrapper__4T8YX > div > div > div > div:nth-child(3) > div > ul > div > div.SegmentControl_segment-control__s0x-P > button.ButtonRounded_button-rounded__irimi.ButtonRounded_button-rounded-elevated-inversive__HUfkR.ButtonRounded_button-rounded-size-medium__wQihL.ButtonRounded_button-rounded-width-hug__-hcmY > span")
        # await human_move_click(page,second)
        
        # third = page.locator("body > div.content-container > main > div.HeroSection_host__shM1K > div.HeroSection_contentWrapper__4T8YX > div > div > div > div:nth-child(4) > button > span.ButtonRounded_label__oxNzn")
        # await human_move_click(page,third)
        # print("success")
        
        # fourth = page.locator("#reactCockpit > div > div.grid-item.one-half > section > div.grid-item-fixed-width.ai-search-toggle > p")
        # await human_move_click(page,fourth)
        
        # await page.goto("https://www.immobilienscout24.de/Suche/radius/wohnung-kaufen?centerofsearchaddress=Hamburg;20253;;;;;&geocoordinates=53.57976;9.9677;5.0&pagenumber=3&enteredFrom=one_step_search")
        


        # metadata = await annotate_page(page)
        # await asyncio.sleep(1)
        # metadata = str(metadata)

        # down = page.locator("#result-list-content > div > div.grid-item.grid-item-fixed-width.HybridViewMain__Listings.lazyload-hybrid-list-marker > div.HybridViewListViewContainer > div.absolute-reference.padding-horizontal-l.padding-bottom-l.HybridViewListView > div.padding-top-xl > div > div > nav > ul > li:nth-child(1) > button > svg > path")
        #await down.scroll_into_view_if_needed()
        #await button.click()
        await page.goto("https://www.immobilienscout24.de/neubau/e-v-hamburg-immobilien-gmbh/friedensallee-254/129923.html")
        meta1 = await annotate_page(page)
        meta1 = str(meta1)
        with open("meta_text.txt","w", encoding="utf-8") as f:
            f.write(meta1)
        print(meta1)
        await asyncio.sleep(4)
        await page.screenshot(path="screenshot.png", full_page=True)
        await asyncio.sleep(1)
        dom = await page.content()

        # Save to an XML file
        with open('page_dom.xml', 'w', encoding='utf-8') as f:
            f.write(dom)

        print("DOM saved to 'page_dom.xml'.")

             
        
        
        await page.wait_for_timeout(3000)
        await context.close()

asyncio.run(run())
