"""Generic READ-ONLY browser smoke, not a WCAG certification or full UX audit.
Adapt selectors/criteria, use only authorized public URLs or disposable local builds.
Run: python qa-browser.py config.json outdir. Requires playwright, browser and AXE_PATH
(optional only for a fixture smoke; CI should supply it). Never clicks contact/submit.
"""
import argparse, json, os, re, sys, hashlib, datetime
from pathlib import Path
from urllib.parse import urlsplit, urljoin
from playwright.sync_api import sync_playwright


def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def origin(url):
    u = urlsplit(url)
    return (u.scheme, u.hostname, u.port or (443 if u.scheme == 'https' else 80))
def safe_url(url):
    # Only host/path; omit query, credentials and fragments; do not persist external paths.
    u = urlsplit(url)
    return f'{u.scheme}://{u.hostname or ""}{":"+str(u.port) if u.port else ""}{u.path}'
def label(s): return re.sub(r'[^a-zA-Z0-9_-]', '-', s)[:60]
def validate(c):
    b = urlsplit(c['baseUrl'])
    if b.username or b.password or b.query or b.fragment or not b.hostname: raise ValueError('Use a plain authorized URL')
    if b.scheme != 'https' and not (b.scheme == 'http' and b.hostname in ('127.0.0.1','localhost')): raise ValueError('HTTPS or local HTTP only')
    if not c.get('expectedText') or 'SUBSTITUIR' in c['expectedText']: raise ValueError('Set the actual expectedText first')
    if not c.get('routes') or not c.get('viewports'): raise ValueError('Routes/viewports required')
    for r in c['routes']:
        p = urlsplit(r['path'])
        if p.scheme or p.netloc or p.query or p.fragment or not r['path'].startswith('/'): raise ValueError('Only same-origin paths without query or fragment')
    for w,h in c['viewports']:
        if not (240 <= w <= 2560 and 300 <= h <= 1800): raise ValueError('Invalid viewport')



# Independent R03 implementation, no experimental CDP or external DOM probe.
GEOMETRY_JS = r"""({expectedWidth,mobileEmulated})=>{
 const d=document.documentElement, vv=window.visualViewport;
 const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);
 const missing=[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(x=>{try{return x&&!document.getElementById(decodeURIComponent(x))&&!document.getElementsByName(decodeURIComponent(x)).length}catch{return true}});
 const cw=d.clientWidth, sw=d.scrollWidth, iw=window.innerWidth;
 const limit=2500, sampleLimit=25;
 // Read-only, bounded, no raw text/selector/ID in clipping samples. Only hints.
 // A rect outside the root may be intentional scrolling, offcanvas, transforms or decor.
 // Do not assert visibility/accessibility from rects or report as a normative failure.
 const walker=document.createTreeWalker(document.body||d,NodeFilter.SHOW_ELEMENT);
 const rows=[]; let count=0, visited=0, node;
 const semanticTags=new Set(['H1','H2','H3','H4','H5','H6','P','A','BUTTON','INPUT','SELECT','TEXTAREA','SUMMARY','LABEL','FIGCAPTION','LI','DT','DD']);
 const styleCache=new WeakMap();const style=e=>{if(!styleCache.has(e))styleCache.set(e,getComputedStyle(e));return styleCache.get(e)};
 while(visited<limit && (node=walker.nextNode())){
   visited++;
   const native=semanticTags.has(node.tagName), interactive=node.hasAttribute('tabindex')||node.hasAttribute('role');
   if(!native&&!interactive)continue;
   const st=style(node), rect=node.getBoundingClientRect();
   if(st.visibility==='hidden'||st.visibility==='collapse'||!rect.width||!rect.height||node.closest('[hidden]'))continue;
   // Local horizontal clipping: inspect nearest relevant ancestors, with bounded depth.
   let clipped=false, scrollable=false, depth=0, ancestor=node.parentElement;
   while(ancestor && ancestor!==d && depth++<24){
     const as=style(ancestor), ar=ancestor.getBoundingClientRect();
     if(ar.width>0 && (rect.left<ar.left-1 || rect.right>ar.right+1)){
       if(as.overflowX==='auto'||as.overflowX==='scroll') scrollable=true;
       if(as.overflowX==='hidden'||as.overflowX==='clip') clipped=true;
     }
     ancestor=ancestor.parentElement;
   }
   const outside=rect.right>cw+1||rect.left<-1;
   if((outside||clipped)&&(!scrollable||clipped)){
     count++;if(rows.length<sampleLimit)rows.push({kind:native?node.tagName.toLowerCase():'custom-control',left:Math.round(rect.left),right:Math.round(rect.right),localClipHint:clipped,scrollAncestorHint:scrollable,ancestorDepthBoundReached:!!ancestor&&ancestor!==d});
   }
 }
 const truncated=visited===limit && !!walker.nextNode();
 return {height:d.scrollHeight,viewport:iw,expectedWidth,innerWidth:iw,clientWidth:cw,scrollWidth:sw,visualViewportWidth:vv?vv.width:null,visualViewportScale:vv?vv.scale:null,devicePixelRatio:devicePixelRatio,metaViewportPresent:!!document.querySelector('meta[name="viewport" i]'),mobileEmulated,
   overflow:Math.max(0,sw-cw),overflowVsClientPx:Math.max(0,sw-cw),mobileExpansionPx:mobileEmulated?Math.max(0,iw-expectedWidth):null,
   clippingCandidates:{count,visited,coverageTruncated:truncated,sample:rows,verdict:'investigate-only',limitations:'first 2500 nodes, 24 ancestors, axis x, rect hints; excludes shadow roots/iframes, text range/focus/stacking not tested'},
   duplicateIds:ids.length-new Set(ids).size,missingAnchors:missing.length,brokenImages:[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.getBoundingClientRect().width>0).length,iframes:document.querySelectorAll('iframe').length,sectionGeometry:[...document.querySelectorAll('main section, main aside')].map(e=>{let r=e.getBoundingClientRect();return {id:e.id||null,top:Math.round(r.top+scrollY),height:Math.round(r.height),width:Math.round(r.width)}})};
}"""

def collect_geometry(page, expected_width, mobile_emulated=False):
    return page.evaluate(GEOMETRY_JS, {'expectedWidth':expected_width,'mobileEmulated':mobile_emulated})


def run(cfg,out):
    validate(cfg); out.mkdir(parents=True,exist_ok=True)
    base=cfg['baseUrl']; o=origin(base); axe=os.environ.get('AXE_PATH'); report={'started':stamp(),'checkoutSha':os.environ.get('QA_SOURCE_SHA'),'eventSha':os.environ.get('GITHUB_SHA'),'mode':os.environ.get('QA_MODE','unspecified'),'base':safe_url(base),'profiles':[],'limitations':['Generic smoke; no interaction tests, transactions or actual media playback.','Public revision is unknown until independently verified.','Root font 200% is not native browser zoom.','Screenshots use reduced motion; optional third-party blocking changes network conditions.','Axe checks the main document excluding iframes; manual WCAG checks still required.','Mobile emulation is Chromium, not physical device; expansion is checked at configured default zoom. Clipping candidates are bounded geometry hints, not a conformance verdict. Passing smoke is not approval.']}
    failed=False
    def save(): (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--disable-dev-shm-usage'])
        report['browser']=browser.version
        try:
            for ri,route in enumerate(cfg['routes']):
                profiles=[(w,h,1,'normal') for w,h in cfg['viewports']]
                if cfg.get('extraProfiles',True): profiles += [(390,844,2,'dpr2'),(390,844,3,'dpr3'),(390,844,1,'text200'),(390,844,1,'nojs'),(390,844,1,'forced-colors'),(390,844,1,'mobile-emulated'),(320,640,1,'mobile-emulated'),(390,844,1,'mobile-text200')]
                for w,h,dpr,state in profiles:
                    prefix=f'{ri}-{label(route["name"])}-{w}x{h}-{state}'
                    r={'name':prefix,'width':w,'height':h,'dpr':dpr,'state':state,'errors':[],'httpErrors':[],'blocked':{'mutable':0,'external':0},'checks':{},'status':'inconclusive'}
                    report['profiles'].append(r)
                    mobile_emulated=state in ('mobile-emulated','mobile-text200')
                    ctx=browser.new_context(is_mobile=mobile_emulated,has_touch=mobile_emulated,viewport={'width':w,'height':h},device_scale_factor=dpr,locale='pt-BR',reduced_motion='reduce',java_script_enabled=state!='nojs',forced_colors='active' if state=='forced-colors' else 'none',accept_downloads=False,service_workers='block')
                    def guard(reqroute):
                        req=reqroute.request
                        if req.method not in ('GET','HEAD','OPTIONS'):
                            r['blocked']['mutable']+=1;reqroute.abort();return
                        same=origin(req.url)==o if req.url.startswith(('http:','https:')) else True
                        if not same and (req.is_navigation_request() or cfg.get('blockThirdParty',True)):
                            r['blocked']['external']+=1;reqroute.abort();return
                        reqroute.continue_()
                    ctx.route('**/*',guard)
                    page=ctx.new_page()
                    # Store no raw console message, headers or external URL parameters.
                    page.on('pageerror',lambda e:r['errors'].append({'type':type(e).__name__,'fingerprint':hashlib.sha256(str(e).encode()).hexdigest()[:12]}))
                    page.on('response',lambda res:r['httpErrors'].append({'status':res.status,'urlHash':hashlib.sha256(res.url.encode()).hexdigest()[:12]}) if res.status>=400 and origin(res.url)==o else None)
                    try:
                        url=urljoin(base,route['path']); response=page.goto(url,wait_until='domcontentloaded',timeout=30000)
                        r['statusCode']=response.status if response else None
                        r['checks']['expectedPage']=bool(response and response.ok and origin(page.url)==o and cfg['expectedText'] in page.locator('body').inner_text(timeout=10000))
                        if not r['checks']['expectedPage']: raise RuntimeError('Expected page not confirmed; abort capture')
                        r['effectiveUrl']=safe_url(page.url)
                        if state in ('text200','mobile-text200'): page.add_style_tag(content='html{font-size:200% !important}')
                        if state!='nojs': page.evaluate('Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,4000))])')
                        page.screenshot(path=str(out/f'{prefix}-first.png'),animations='disabled',timeout=20000)
                        if state!='nojs':
                            page.evaluate('''async()=>{for(let y=0;y<Math.min(document.documentElement.scrollHeight,80000);y+=Math.max(250,innerHeight*.8)){scrollTo(0,y);await new Promise(r=>setTimeout(r,35));}scrollTo(0,0);await Promise.race([Promise.all([...document.images].map(i=>i.decode().catch(()=>{}))),new Promise(r=>setTimeout(r,3500))]);}''')
                        geom=collect_geometry(page, w, mobile_emulated)
                        r['geometry']=geom;r['checks'].update(overflow=geom['overflow']<=1,mobileExpansion=(geom['mobileExpansionPx']<=1 if mobile_emulated else True),uniqueIds=geom['duplicateIds']==0,anchors=geom['missingAnchors']==0,images=geom['brokenImages']==0,jsErrors=not r['errors'],httpErrors=not r['httpErrors'])
                        r['manualReviewRequired']=bool(geom['clippingCandidates']['count'] or geom['clippingCandidates']['coverageTruncated'])
                        if state=='normal' and w in cfg.get('sectionWidths',[]):
                            if geom['height']<=24000 and geom['height']*w<=32000000: page.screenshot(path=str(out/f'{prefix}-full.png'),full_page=True,animations='disabled',timeout=30000)
                            else: r['fullCapture']='skipped: bounded pixel count; use viewport series'
                            for si,sel in enumerate(route.get('sections',[])):
                                el=page.locator(sel).first
                                if not el.count() or not el.is_visible(): continue
                                el.evaluate('(e)=>e.scrollIntoView({block:"start",behavior:"instant"})')
                                page.screenshot(path=str(out/f'{prefix}-section-{si}-viewport.png'),animations='disabled')
                                overlay=None
                                try:
                                    selectors=route.get('hideForSections',[])
                                    if selectors: overlay=page.add_style_tag(content=','.join(selectors)+'{visibility:hidden!important}')
                                    box=el.bounding_box()
                                    if box and box['height']<=20000 and box['height']*box['width']<=24000000: el.screenshot(path=str(out/f'{prefix}-section-{si}-isolated.png'),animations='disabled')
                                finally:
                                    if overlay: overlay.evaluate('(e)=>e.remove()')
                            if axe:
                                page.add_script_tag(path=axe)
                                a=page.evaluate("async()=>axe.run({exclude:[['iframe']]},{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})")
                                # Minimal summary; do not store element HTML, raw selectors or URLs.
                                a_summary={'passes':len(a['passes']),'incomplete':len(a['incomplete']),'violations':[{'id':v['id'],'impact':v['impact'],'nodes':len(v['nodes'])} for v in a['violations']]}
                                (out/f'{prefix}-axe.json').write_text(json.dumps(a_summary,indent=2),encoding='utf-8'); r['checks']['axe']=not a['violations']
                            else: r['axe']='not executed: AXE_PATH unavailable'
                        r['status']='pass' if all(r['checks'].values()) else 'fail'
                    except Exception as e:
                        # Raw exception may contain private URLs. Record category only.
                        r['status']='fail';r['exceptionType']=type(e).__name__
                        code=re.search(r'net::ERR_[A-Z0-9_]+',str(e))
                        if code: r['networkErrorCode']=code.group(0)
                    finally:
                        ctx.close(); save()
                    failed |= r['status']!='pass';print(prefix,r['status'],flush=True)
        finally: browser.close()
    report['finished']=stamp();report['passed']=sum(p['status']=='pass' for p in report['profiles']);report['failed']=sum(p['status']=='fail' for p in report['profiles']);save();return 1 if failed else 0

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('config');p.add_argument('out');a=p.parse_args();c=json.loads(Path(a.config).read_text());c['baseUrl']=os.getenv('QA_URL',c['baseUrl']);sys.exit(run(c,Path(a.out)))
