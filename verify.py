"""Confirm the uploaded file is gone and read usage for the record."""
import json, os, urllib.request, urllib.error
BASE='https://api.sign-speak.com/v1'
key=os.environ['SIGN_SPEAK_API_KEY']
def get(path):
    r=urllib.request.Request(BASE+path, headers={'Authorization':'Bearer '+key,'Accept':'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=20) as resp: return resp.status, json.load(resp)
    except urllib.error.HTTPError as e: return e.code, None
code, files = get('/files')
print('files status', code, 'count', len((files or {}).get('data', [])))
code, usage = get('/usage')
print('usage status', code)
if usage: print(json.dumps(usage)[:700])
