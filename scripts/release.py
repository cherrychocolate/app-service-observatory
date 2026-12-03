"""Build locally, validate, archive an immutable data snapshot, and prepare docs/ for Pages."""
import argparse,pathlib,subprocess,json,hashlib,shutil,datetime,html,re,zipfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--version',required=True);ap.add_argument('--notes',required=True);a=ap.parse_args()
 assert re.fullmatch(r'v\d{4}\.\d{2}\.\d{2}\.\d+',a.version)
 archive=ROOT/'docs/releases'/a.version
 if archive.exists():raise SystemExit('Version already exists: immutable archives cannot be overwritten. Use a new revision.')
 for file in ['work/weekly_research/update.py','work/weekly_research/render.py','work/glasses_research/render.py','work/demand_research/render.py']:
  subprocess.run(['python3',file],cwd=ROOT,check=True)
 out=ROOT/'outputs/app_discovery';data=json.loads((ROOT/'work/demand_research/data.json').read_text());assess=json.loads((out/'智能眼镜_四形态评估数据.json').read_text())
 names={(r['ecosystem'],r['name'].casefold()) for r in assess['rows']}
 assert sum(r['ecosystem']=='iOS / watchOS' for r in assess['rows'])==17366
 for key,eco in [('mini','微信小程序'),('web','Web / Product Hunt')]:assert all((eco,r['name'].casefold()) in names for r in data[key])
 assert all(len(p['grades'])==4 for p in assess['profiles'].values())
 for k in ['reading','video','infra','game']:assert assess['profiles'][k]['grades'][3]=='C'
 # Bundle must contain the current evidence, not the previous release's archive.
 with zipfile.ZipFile(out/'小程序与Web产品_需求证据数据包.zip','w',zipfile.ZIP_DEFLATED) as z:
  for name in ['小程序_完整榜单证据.csv','小程序_服务需求库.csv','Web与ProductHunt_服务需求库.csv','小程序与Web产品_需求证据数据.json']:z.write(out/name,name)
 docs=ROOT/'docs';docs.mkdir(exist_ok=True)
 for f in out.iterdir():
  if f.is_file() and '三形态' not in f.name:shutil.copy2(f,docs/f.name)
 archive.mkdir(parents=True)
 for source,target in [(ROOT/'work/demand_research/data.json','demand.json'),(ROOT/'work/weekly_research/source_registry.json','sources.json'),(ROOT/'work/weekly_research/changes.json','changes.json'),(ROOT/'work/weekly_research/round.json','round.json')]:shutil.copy2(source,archive/target)
 manifest=dict(version=a.version,released_at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),data_check_date=data['stats']['date'],counts=assess['meta']['coverage_counts'],rank_records=len(data['boards']),notes=a.notes,hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in archive.iterdir()})
 (archive/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 latest=docs/'versions.json';versions=json.loads(latest.read_text()) if latest.exists() else [];versions.insert(0,manifest);latest.write_text(json.dumps(versions,ensure_ascii=False,indent=2))
 (docs/'latest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 mainfile=docs/'智能眼镜应用适配评估与生态研究.html';text=mainfile.read_text();text=re.sub(r'当前版本 v\d{4}\.\d{2}\.\d{2}\.\d+', '当前版本 '+a.version,text);mainfile.write_text(text)
 (docs/'index.html').write_text('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=智能眼镜应用适配评估与生态研究.html"><title>应用服务研究</title><a href="智能眼镜应用适配评估与生态研究.html">打开应用筛选与评估</a> · <a href="微信小程序_生态全景与持续榜单.html">小程序研究</a>')
 rows=''.join('<li><b>'+html.escape(v['version'])+'</b> · '+html.escape(v['released_at'])+'<p>'+html.escape(v['notes'])+'</p><a href="releases/'+v['version']+'/manifest.json">版本清单与哈希</a> · <a href="releases/'+v['version']+'/demand.json">该版需求数据</a> · <a href="https://github.com/cherrychocolate/app-service-observatory/tree/'+v['version']+'">该版完整源码与网页</a></li>' for v in versions)
 (docs/'versions.html').write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>研究版本历史</title><style>body{font:16px/1.8 system-ui;max-width:1000px;margin:40px auto;padding:20px}li{padding:18px;border-bottom:1px solid #ddd}a{color:#007a72}</style><a href="index.html">返回筛选首页</a> · <a href="微信小程序_生态全景与持续榜单.html">小程序全景</a><a href="每周更新.html">每周新增与榜单变化</a><h1>研究版本历史</h1><p>每周五巡检；数据期间与发布日分别记录。发布版本不可覆盖；修正使用新的尾号。Git标签保留整版网页，快照保留当版数据与哈希。在线地址固定，版本可追溯。</p><ul>'+rows+'</ul>')
 (docs/'.nojekyll').touch();(ROOT/'CHANGELOG.md').write_text('# 更新记录\n\n'+'\n\n'.join('## '+v['version']+'\n\n'+v['notes'] for v in versions)+'\n')
 print(json.dumps(manifest,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
