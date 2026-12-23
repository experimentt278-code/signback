"""A consent-gated Sign-Speak API adapter for short asynchronous ASL clips."""
import argparse, json, mimetypes, os, pathlib, time, urllib.error, urllib.parse, urllib.request, uuid
BASE = 'https://api.sign-speak.com/v1'

def request(key, path, method='GET', data=None, content_type=None, once=None):
    # No credentials or raw upstream errors go into the display, logs or result file.
    headers = {'Authorization': 'Bearer '+key, 'Accept': 'application/json'}
    if content_type: headers['Content-Type'] = content_type
    if once: headers['Idempotency-Key'] = once
    req = urllib.request.Request(BASE+path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return json.load(r)
    except urllib.error.HTTPError as ex:
        raise RuntimeError(f'Sign-Speak returned HTTP {ex.code}. No automatic POST retry.') from None

def wait_for(key, path, good, max_seconds=120):
    deadline = time.monotonic()+max_seconds
    while time.monotonic()<deadline:
        state=request(key,path)
        if state.get('status') in good: return state
        if state.get('status') in ('rejected','failed','canceled','expired'):
            raise RuntimeError('Sign-Speak could not process this clip. Nothing is approved.')
        time.sleep(3)
    raise TimeoutError('The job did not finish in time. Nothing is approved.')

def upload(key, clip):
    size=clip.stat().st_size
    if not 0 < size <= 12*1024*1024 or clip.suffix.lower() not in {'.mp4','.mov','.webm'}:
        raise ValueError('Choose an MP4, MOV or WebM up to 12 MB.')
    boundary='signback'+uuid.uuid4().hex
    mime=mimetypes.guess_type(clip.name)[0] or 'application/octet-stream'
    safe='input'+clip.suffix.lower()
    body=(f'--{boundary}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\ninput\r\n'
          f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{safe}"\r\n'
          f'Content-Type: {mime}\r\n\r\n').encode() + clip.read_bytes() + f'\r\n--{boundary}--\r\n'.encode()
    return request(key,'/files','POST',body,'multipart/form-data; boundary='+boundary)

def translate(key, clip, no_person=False):
    elapsed=time.monotonic()
    item=upload(key,clip)
    file_id=item['id']
    path='/files/'+urllib.parse.quote(file_id,safe='')
    try:
        if item.get('status')!='ready': wait_for(key,path,{'ready'})
        payload={'model':'iris.5.glance','input':{'file_id':file_id},'response_format':'srt'}
        job=request(key,'/sign/translations','POST',json.dumps(payload).encode(),'application/json',str(uuid.uuid4()))
        finished=wait_for(key,'/sign/translations/'+urllib.parse.quote(job['id'],safe=''),{'completed'})
        text=str(finished.get('text') or '').strip()
        return {'kind':'live model output', 'clip_kind':'avatar' if no_person else 'human signer', 'model':'iris.5.glance', 'status':'needs signer review', 'text':text, 'segments':finished.get('segments') or [],'elapsed_seconds':round(time.monotonic()-elapsed,1)}
    finally:
        try: request(key,path,'DELETE')
        except (RuntimeError, ValueError, OSError): pass

def main():
    p=argparse.ArgumentParser(); p.add_argument('video',type=pathlib.Path); p.add_argument('--signer-consented',action='store_true'); p.add_argument('--no-person-in-clip',action='store_true',help='The clip is a generated avatar, so no person appears in it.'); p.add_argument('--output',type=pathlib.Path,default=pathlib.Path('draft-result.json')); a=p.parse_args()
    if not (a.signer_consented or a.no_person_in_clip): p.error('Confirm the signer agreed to send this clip to Sign-Speak before uploading.')
    key=os.environ.get('SIGN_SPEAK_API_KEY');
    if not key: p.error('SIGN_SPEAK_API_KEY is not configured.')
    result=translate(key,a.video,a.no_person_in_clip); a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Draft saved to {a.output.name}. The signer still needs to confirm it.')
if __name__=='__main__':
    import sys
    try: main()
    except (RuntimeError,TimeoutError,FileNotFoundError) as ex:
        print('Stopped: '+str(ex)); print('Nothing was approved and no caption was handed over.'); sys.exit(2)
