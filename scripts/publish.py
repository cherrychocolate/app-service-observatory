"""Push a reviewed release without force, preserving all main/tag/site history."""
import pathlib,json,subprocess,urllib.request,time
root=pathlib.Path(__file__).resolve().parents[1]
v=json.loads((root/'docs/latest.json').read_text())['version']
for args in [['git','push','origin','main'],['git','push','origin',v],['git','subtree','push','--prefix','docs','origin','gh-pages']]:subprocess.run(args,cwd=root,check=True)
url='https://cherrychocolate.github.io/app-service-observatory/latest.json'
last_error=None
for attempt in range(8):
    try:
        request=urllib.request.Request(url+'?version='+v+'&check='+str(time.time_ns()),headers={'Cache-Control':'no-cache'})
        with urllib.request.urlopen(request,timeout=25) as response:
            remote=json.load(response)
            final_url=response.url
        if remote.get('version') != v:
            raise RuntimeError(f"Online version {remote.get('version')} differs from {v}; deployment is still propagating")
        break
    except Exception as exc:
        last_error=exc
        print(f'Pages verification {attempt+1}/8: {exc}',flush=True)
        if attempt<7:time.sleep(10)
else:
    raise SystemExit(f'Git pushes completed, but website verification FAILED: {last_error}. Do not report website success.')
print(f'Online latest.json verified: {v} at {final_url}. Check the homepage and filters before reporting completion.')
