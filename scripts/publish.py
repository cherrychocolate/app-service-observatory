"""Push a reviewed release without force, preserving all main/tag/site history."""
import pathlib,json,subprocess
root=pathlib.Path(__file__).resolve().parents[1]
v=json.loads((root/'docs/latest.json').read_text())['version']
for args in [['git','push','origin','main'],['git','push','origin',v],['git','subtree','push','--prefix','docs','origin','gh-pages']]:subprocess.run(args,cwd=root,check=True)
print('Pushed main, immutable release tag, and gh-pages. Verify online latest.json before reporting success.')
