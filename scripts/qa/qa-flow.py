"""Testa a jornada sem abrir WhatsApp nem enviar mensagens."""
import json, os
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from playwright.sync_api import sync_playwright
url=os.getenv("QA_URL","http://127.0.0.1:4173/")
out=Path("audit-results/flow.json")
results=[]
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width,height in [(390,844),(1440,900)]:
        ctx=browser.new_context(viewport={"width":width,"height":height},reduced_motion="reduce")
        ctx.route("**/*",lambda r: r.continue_() if r.request.method in ("GET","HEAD") and urlsplit(r.request.url).netloc==urlsplit(url).netloc else r.abort())
        page=ctx.new_page()
        page.goto(url,wait_until="domcontentloaded")
        page.wait_for_function("document.querySelector('#wa-go').href.includes('wa.me')")
        if width < 960:
            summary=page.locator(".nav-mobile summary")
            summary.focus()
            page.keyboard.press("Enter")
            menu=page.locator(".nav-mobile")
            results.append({"width":width,"source":"mobile-menu","checks":{"open":menu.get_attribute("open") is not None,"links":menu.locator("nav a:visible").count()==4,"contact":page.locator(".nav-contact").is_visible()}})
            page.keyboard.press("Enter")
            results.append({"width":width,"source":"mobile-menu-close","checks":{"closed":menu.get_attribute("open") is None}})
        else:
            results.append({"width":width,"source":"desktop-menu","checks":{"links":page.locator(".nav-links a:visible").count()==4,"contact":page.locator(".nav-contact").is_visible()}})
        if width==390:
            bounds=page.locator(".nav-bar").bounding_box()
            results.append({"width":width,"source":"mobile-header","checks":{"compact":bool(bounds and bounds["height"]<100),"menu_visible":page.locator(".nav-mobile summary").is_visible(),"contact_visible":page.locator(".nav-contact").is_visible(),"no_fouet":not page.locator(".hero-doodle-whisk").is_visible()}})
        portrait=page.locator(".hero-portrait img")
        portrait.wait_for(state="visible")
        page.locator(".hero-visual img").evaluate_all("(images)=>Promise.all(images.map(i=>i.decode()))")
        box=portrait.bounding_box()
        results.append({"width":width,"source":"hero","checks":{"title":page.locator("#hero-title").is_visible(),"photos":page.locator(".hero-visual img").count()==4,"photos_loaded":page.locator(".hero-visual img").evaluate_all("(images)=>images.every(i=>i.complete && i.naturalWidth>0)"),"portrait_in_first_view":bool(box and box["y"]<height and min(box["y"]+box["height"],height)-max(box["y"],0)>=100),"secondary_target":page.locator(".hero-secondary").get_attribute("href")=="#aulas","primary_target":page.locator(".hero-primary").get_attribute("href")=="#contato"}})
        control=page.locator(".site-motion-toggle")
        results.append({"width":width,"source":"hero-motion-reduced","checks":{"paused":control.get_attribute("aria-pressed")=="true","footer_only":page.locator("footer .site-motion-toggle").count()==1 and page.locator(".hero button").count()==0,"video_paused":page.locator(".hero-video").evaluate("(v)=>v.paused"),"initial_image":page.locator(".hero-slide.is-active").get_attribute("src").endswith("torta-frutas.webp"),"ticker_static":page.locator(".craft-track").evaluate("(e)=>getComputedStyle(e).animationName")=="none"}})
        control.click()
        page.locator(".hero-visual").scroll_into_view_if_needed()
        page.wait_for_function("document.querySelector('.hero-slide.is-active').src.includes('croissant-listrado.webp')",timeout=20000)
        results.append({"width":width,"source":"hero-motion-resume","checks":{"gallery_advanced":page.locator(".hero-slide.is-active").get_attribute("src").endswith("croissant-listrado.webp"),"muted_loop":page.locator(".hero-video").evaluate("(v)=>v.muted && v.loop && !v.controls && v.playsInline")}})
        control.click()
        results.append({"width":width,"source":"hero-motion-pause","checks":{"paused":control.get_attribute("aria-pressed")=="true","video_paused":page.locator(".hero-video").evaluate("(v)=>v.paused"),"global":page.locator("html").get_attribute("data-motion")=="paused","persisted":page.evaluate("localStorage.getItem('bakery-motion')")=="paused"}})
        for goal in ["consultoria","treinamento","aula"]:
            page.locator(f'button.goal[data-goal="{goal}"]').click()
            link=urlsplit(page.locator("#wa-go").get_attribute("href"))
            msg=page.locator("#preview").inner_text()
            checks={"selection":page.locator(f'button.goal[data-goal="{goal}"]').get_attribute("aria-pressed")=="true","one_selected":page.locator('button.goal[aria-pressed="true"]').count()==1,"destination":link.scheme=="https" and link.hostname=="wa.me" and link.path[1:].isdigit(),"message":parse_qs(link.query).get("text")==[msg] and bool(msg)}
            results.append({"width":width,"goal":goal,"checks":checks})
            page.locator(f'a[data-goal="{goal}"]').first.click()
            results.append({"width":width,"goal":goal,"source":"service-link","checks":{"anchor":urlsplit(page.url).fragment=="contato","selection":page.locator(f'button.goal[data-goal="{goal}"]').get_attribute("aria-pressed")=="true"}})
        ctx.close()
    # Validação de movimento automático real em perfil desktop padrão.
    ctx=browser.new_context(viewport={"width":1440,"height":900},reduced_motion="no-preference")
    ctx.route("**/*",lambda r: r.continue_() if r.request.method in ("GET","HEAD") and urlsplit(r.request.url).netloc==urlsplit(url).netloc else r.abort())
    page=ctx.new_page()
    page.goto(url,wait_until="load")
    page.locator(".hero-process").scroll_into_view_if_needed()
    page.wait_for_function("document.querySelector('.hero-video').currentTime > 0.1 && !document.querySelector('.hero-video').paused",timeout=20000)
    page.wait_for_function("document.querySelector('.hero-slide.is-active').src.includes('croissant-listrado.webp')",timeout=20000)
    results.append({"width":1440,"source":"autoplay-normal","checks":{"video_playing":page.locator(".hero-video").evaluate("(v)=>!v.paused && v.currentTime>0.1"),"ticker_running":page.locator(".craft-track").evaluate("(e)=>getComputedStyle(e).animationName")=="oc-craft","gallery_advanced":page.locator(".hero-slide.is-active").get_attribute("src").endswith("croissant-listrado.webp")}})
    page.locator(".site-motion-toggle").click()
    page.locator(".hero-process").scroll_into_view_if_needed()
    results.append({"width":1440,"source":"global-pause-normal","checks":{"video_paused":page.locator(".hero-video").evaluate("(v)=>v.paused"),"ticker_static":page.locator(".craft-track").evaluate("(e)=>getComputedStyle(e).animationName")=="none","global":page.locator("html").get_attribute("data-motion")=="paused"}})
    page.reload(wait_until="load")
    results.append({"width":1440,"source":"global-pause-reload","checks":{"persisted":page.locator("html").get_attribute("data-motion")=="paused"}})
    ctx.close()
    browser.close()
out.write_text(json.dumps(results,indent=2))
raise SystemExit(0 if all(all(r["checks"].values()) for r in results) else 1)
