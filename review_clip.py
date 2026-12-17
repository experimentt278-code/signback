"""Render a machine draft back into signing, so the signer reviews it in ASL, not English."""
import json, os, pathlib, sys, time, urllib.request, uuid
BASE='https://api.sign-speak.com/v1'

def call(key, path, method='GET', body=None, ctype=None, once=None):
    h={'Authorization':'Bearer '+key,'Accept':'application/json'}
    if ctype: h['Content-Type']=ctype
    if once: h['Idempotency-Key']=once
    r=urllib.request.Request(BASE+path, data=body, headers=h, method=method)
    with urllib.request.urlopen(r, timeout=30) as resp:
        return json.load(resp)

def main():
    src=sys.argv[1] if len(sys.argv)>1 else 'avatar-result.json'
    draft=json.load(open(src))['text']
    key=os.environ.get('SIGN_SPEAK_API_KEY')
    if not key: sys.exit('SIGN_SPEAK_API_KEY is not set.')
    job=call(key,'/sign/generations','POST',json.dumps({'model':'slg.3.md','input':{'text':draft},'avatar':'default-female'}).encode(),'application/json',str(uuid.uuid4()))
    jid=job['id']
    for _ in range(40):
        st=call(key,'/sign/generations/'+jid)
        if st.get('status')=='completed': break
        if st.get('status') in ('failed','canceled'): sys.exit('Generation failed.')
        time.sleep(3)
    else: sys.exit('Timed out.')
    url=(st.get('output') or {}).get('url')
    out=pathlib.Path('review-clip.mp4')
    with urllib.request.urlopen(url, timeout=60) as r, open(out,'wb') as f: f.write(r.read())
    print(f'Draft rendered back to signing: {out} ({out.stat().st_size} bytes).')

if __name__=='__main__': main()
