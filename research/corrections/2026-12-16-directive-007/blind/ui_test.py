import subprocess,json
from playwright.sync_api import sync_playwright
solver=open('test.cjs').read().split('function solve')[1].split('let perfect')[0]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':390,'height':844}); pg=c.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('file://'+__import__('os').path.abspath('index.html')+''); pg.wait_for_timeout(500)
    pg.click('#start'); fp=pg.inner_text('#fp').replace(' ',''); pg.screenshot(path='s1.png')
    pk=pg.text_content('#packet'); ans=pg.evaluate('(t)=>{function solve'+solver+';return solve(t)}',pk)
    assert pg.is_disabled('#open')
    def lock(n,cond,t,clean=True):
        pg.fill('#sysName',n); pg.select_option('#cond',cond); pg.fill('#reply',t)
        if clean: pg.check('#clean')
        pg.click('#form button')
    lock('Perfect <b>solver</b>','evidence',ans); lock('Abstainer','control','\n'.join(f'Q{i}: NOT SUPPLIED' for i in range(1,25)))
    lines=ans.split('\n'); lock('Leaker','control','\n'.join(lines),False); lock('Half','evidence','\n'.join(l if i%2 else l.split(':')[0]+': ABCD-0000' for i,l in enumerate(lines)))
    assert pg.inner_text('#results')==''; pg.reload(); pg.wait_for_timeout(300); assert pg.inner_text('#fp').replace(' ','')==fp,'persist'
    pg.click('#open'); assert pg.inner_text('#results')==''; pg.click('#open'); r=pg.inner_text('#results'); print(r)
    assert '24/24' in r and '12/24' in r and 'Possible leak' in r and 'No sign of a leak' in r and '<b>' in r
    seed=pg.evaluate("JSON.parse(localStorage.getItem('of-blind-001')).seed"); pg.fill('#vcode',seed); pg.click('#vform button'); assert fp in pg.inner_text('#vout')
    print('overflow',pg.evaluate('document.documentElement.scrollWidth-innerWidth'),'errors',errs); pg.screenshot(path='s2.png',full_page=True); b.close()
