"""Push a reviewed release without force, preserving all main/tag/site history."""
import pathlib,json,subprocess,urllib.request
root=pathlib.Path(__file__).resolve().parents[1]
v=json.loads((root/'docs/latest.json').read_text())['version']
for args in [['git','push','origin','main'],['git','push','origin',v],['git','subtree','push','--prefix','docs','origin','gh-pages']]:subprocess.run(args,cwd=root,check=True)
url='https://cherrychocolate.github.io/app-service-observatory/latest.json'
try:
    with urllib.request.urlopen(url,timeout=30) as response:
        remote=json.load(response)
        final_url=response.url
    if remote.get('version') != v:
        raise RuntimeError(f"Online version {remote.get('version')} differs from {v}; deployment may still be running")
except Exception as exc:
    raise SystemExit(f'Git pushes completed, but website verification FAILED: {exc}. Do not report website success. Check Pages deployment, inherited custom domain, and retry after deployment.')
print(f'Online latest.json verified: {v} at {final_url}. Check the homepage and filters before reporting completion.')
