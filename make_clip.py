"""Make a signing clip with Sign-Speak's own avatar so no person's face is involved."""
import json, os, pathlib, sys, time, urllib.request, uuid
BASE='https://api.sign-speak.com/v1'
TEXT='Hello. I would like to return these books, please.'

def call(key, path, method='GET', body=None, ctype=None, once=None):
    h={'Authorization':'Bearer '+key,'Accept':'application/json'}
    if ctype: h['Content-Type']=ctype
    if once: h['Idempotency-Key']=once
    r=urllib.request.Request(BASE+path, data=body, headers=h, method=method)
    with urllib.request.urlopen(r, timeout=30) as resp:
        return json.load(resp)

def main():
    key=os.environ.get('SIGN_SPEAK_API_KEY')
    if not key: sys.exit('SIGN_SPEAK_API_KEY is not set.')
    job=call(key,'/sign/generations','POST',json.dumps({'model':'slg.3.md','input':{'text':TEXT},'avatar':'default-female'}).encode(),'application/json',str(uuid.uuid4()))
    jid=job['id']
    for _ in range(40):
        state=call(key,'/sign/generations/'+jid)
        if state.get('status')=='completed': break
        if state.get('status') in ('failed','canceled'): sys.exit('Avatar generation failed.')
        time.sleep(3)
    else: sys.exit('Avatar generation timed out.')
    url=(state.get('output') or {}).get('url')
    if not url: sys.exit('No output url in the completed generation.')
    out=pathlib.Path('avatar-clip.mp4')
    with urllib.request.urlopen(url, timeout=60) as r, open(out,'wb') as f:
        f.write(r.read())
    pathlib.Path('avatar-clip.txt').write_text(TEXT+'\n', encoding='utf-8')
    print(f'Wrote {out} ({out.stat().st_size} bytes). Intended text is in avatar-clip.txt.')

if __name__=='__main__': main()
