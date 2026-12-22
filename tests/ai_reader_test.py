import asyncio,threading,http.server,functools,sys,json,re,base64,io
from playwright.async_api import async_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a,**k):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/vip-demo'));PORT=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
LAY=sys.argv[1]; T=json.load(open(LAY.rsplit('.',1)[0]+'.json')); OW=Image.open(LAY).size[0]
async def run(b,prov,mode='ok'):
    pg=await b.new_page(viewport={'width':1440,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); calls=[]; saved=[]
    async def models(route):
        h=route.request.headers; calls.append(('models',bool(h.get('x-api-key') or h.get('authorization'))))
        await route.fulfill(status=200,content_type='application/json',body=json.dumps({'data':[{'id':'claude-sonnet-5-5'},{'id':'claude-opus-5-5'}] if prov=='claude' else [{'id':'gpt-6-astra'},{'id':'whisper-1'}]}))
    async def msg(route):
        rq=route.request; h=rq.headers; body=json.loads(rq.post_data)
        if mode=='401': return await route.fulfill(status=401,content_type='application/json',body=json.dumps({'error':{'type':'authentication_error','message':'invalid x-api-key'}}))
        c=body['messages'][0]['content']; text=[x for x in c if x['type']=='text'][0]['text']; im=[x for x in c if x['type']!='text'][0]
        b64=im['source']['data'] if prov=='claude' else im['image_url']['url'].split(',')[1]; img=Image.open(io.BytesIO(base64.b64decode(b64)))
        m=re.search(r'part (\d+) of (\d+)',text); i=int(m.group(1))-1 if m else 0
        if len(saved)<2: img.save(f'/tmp/aitile_{prov}_{len(saved)}.jpg'); saved.append(1)
        dbg=await pg.evaluate("i=>({d:P(S.pid).real.aiDbg[i],W:P(S.pid).real.W})",i); sc=OW/dbg['W']; areas=[]
        for t in dbg['d']['tags']:
            x,y=t['cx']*sc,t['cy']*sc; best=min(T.items(),key=lambda kv:(kv[1][0]-x)**2+(kv[1][1]-y)**2); d=((best[1][0]-x)**2+(best[1][1]-y)**2)**.5
            if d>70: areas.append({'tag':t['id'],'kind':'park','no':None,'size':None,'unit':None,'size_text':None}); continue
            n=int(best[0]); a={'tag':'#%d'%t['id'],'kind':'plot','no':str(n),'size':200,'unit':'sqyd','size_text':'200 SY'}
            if n==5: a.update(size=180,unit=None,size_text='180')
            if n==7: a.update(size=None,unit=None,size_text=None)
            if n==9: a.update(size=1800,unit='sqft',size_text='1800 SFT')
            if n==11: a.update(no=None)
            areas.append(a)
        out=json.dumps({'areas':areas,'untagged_plots':['999'] if i==0 else []})
        calls.append(('msg',img.size,len(dbg['d']['tags']),h.get('anthropic-dangerous-direct-browser-access'),h.get('anthropic-version'),body.get('model'),'max_tokens' in body,'max_completion_tokens' in body))
        if prov=='claude': rsp={'content':[{'type':'text','text':'Here is the JSON:\n```json\n'+out+'\n```'}],'usage':{'input_tokens':2100,'output_tokens':900}}
        else: rsp={'choices':[{'message':{'content':out}}],'usage':{'prompt_tokens':1800,'completion_tokens':850}}
        await route.fulfill(status=200,content_type='application/json',body=json.dumps(rsp))
    host='api.anthropic.com' if prov=='claude' else 'api.openai.com'
    await pg.route(f'https://{host}/v1/models**',models); await pg.route(f'https://{host}/v1/messages',msg); await pg.route(f'https://{host}/v1/chat/completions',msg)
    await pg.goto(f'http://127.0.0.1:{PORT}/index.html')
    # settings through the screen
    await pg.evaluate("go('rules')"); await pg.select_option('#aiProv',prov); await pg.fill('#aiKey','sk-test-ABCdef123'); await pg.locator('#aiKey').dispatch_event('change')
    await pg.click('#aiTest'); await pg.wait_for_selector('#aiSt:not(:has-text("Checking"))'); st=await pg.inner_text('#aiSt')
    await pg.select_option('#aiOn','1')
    print(prov,mode,'| status:',st[:110],'| pill:',await pg.inner_text('#aiPill'),'| key kept as typed:',await pg.evaluate("AI.key==='sk-test-ABCdef123'"),'| in backup:',await pg.evaluate("JSON.stringify(snap()).includes('sk-test')"),'| stored:',await pg.evaluate("!!localStorage.getItem('vip-demo-ai-v1')"))
    await pg.evaluate("()=>{S.np=NP0();Object.assign(S.np,{name:'Layout test',addr:'X',rate:9000,area:200,ceil:20,auto:true});npSave()}")
    print('   note:',(await pg.inner_text('#rlAiNote'))[:90])
    await pg.set_input_files('.card input[type=file]',LAY); await pg.wait_for_function("!L.busy&&P(S.pid).real&&P(S.pid).real.sum",timeout=900000)
    r=await pg.evaluate("""()=>{const p=P(S.pid),R=p.real;if(!R)return{fail:1};const live=R.regions.filter(r=>!r.dead),u=n=>p.units.find(x=>String(x.no)===String(n));
      return{ai:R.ai&&{parts:R.ai.parts,tok:R.ai.inTok+R.ai.outTok,skip:R.ai.skip,missed:R.ai.missed,model:R.ai.model},aiFail:R.aiFail,live:live.length,numbered:live.filter(r=>r.num!=null).length,sum:R.sum&&{found:R.sum.found,read:R.sum.read,area:R.sum.area,pend:R.sum.pend},units:p.units.length,
       u1:u(1)&&[u(1).area,u(1).rev||''],u5:u(5)&&[u(5).area,u(5).rev||''],u7:u(7)&&[u(7).area,u(7).rev||''],u9:u(9)&&[u(9).area,u(9).rev||''],toast:document.querySelector('#toast').innerText.slice(0,150)}}""")
    print('   result:',r); print('   by:',(await pg.inner_text('#rlBy')) if await pg.locator('#rlBy').count() else '-', '| missed line:',(await pg.inner_text('#rlMiss'))[:70] if await pg.locator('#rlMiss').count() else '-')
    ms=[c for c in calls if c[0]=='msg']; print('   calls:',len(ms),'first:',ms[0] if ms else None,'| errs',errs[:2]); await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        await run(b,'claude'); await run(b,'openai'); await run(b,'claude','401'); await b.close()
asyncio.run(main())
