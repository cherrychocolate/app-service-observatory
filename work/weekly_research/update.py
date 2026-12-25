"""Apply one reviewed round to an immutable predecessor; safe to rebuild without double-counting."""
import pathlib,json,re,collections,csv,hashlib
R=pathlib.Path('work/weekly_research');O=pathlib.Path('outputs/app_discovery');O.mkdir(parents=True,exist_ok=True)
config=json.loads((R/'round.json').read_text());DATE=config['date'];VERSION=config['version'];previous=config['previous_version']
d=json.loads((pathlib.Path('docs/releases')/previous/'demand.json').read_text());old=json.loads(json.dumps(d));index={r['name'].strip().casefold():r for r in d['mini']};raw=R/'raw'/VERSION
added=[];updated=[]
def upsert(name,category,url,core,group):
 k=name.strip().casefold();r=index.get(k)
 if r is None:
  r=dict(id='mini-'+hashlib.sha256(k.encode()).hexdigest()[:14],name=name,ecosystem='微信小程序',category=category,evidence=[],source_urls=[],price='',price_source='',commercial=[],payment='未取得直接付费规模',demand='公开一手／榜单证据',scope='微信小程序渠道；非同名App整体',note='',pay_object='软件／数字服务');index[k]=r;d['mini'].append(r);added.append(name)
 elif name not in updated:updated.append(name)
 if url not in r['source_urls']:r['source_urls'].append(url)
 r.update(service_core=core,supply_group=group,last_checked=DATE)
 return r
for i in config['items']:
 game=i['assessment_profile']=='game';r=upsert(i['name'],'小游戏' if game else '开发者小工具',i['url'],i['service_core'],'小游戏' if game else '开发者工具／效率服务')
 r.update(developer=i['developer'],developer_status='开发者一手自述；未核验微信后台注册主体',identity_evidence_url=i['url'],assessment_profile=i['assessment_profile'],usage_evidence=i['usage'],monetization=i['monetization'],price=i['price'],price_source=i['url'],historical=i['historical'],source_date=i['source_date'],verification_status='历史案例，当前在架及经营情况未核验' if i['historical'] else '开发者发布／复盘可核对；未端内实测与审计',payment=i['monetization'],note='一手自述不等同审计。'+('超过近两年，单列历史参考。' if i['historical'] else '')+'广告收入不证明用户直接付费意愿。')
 for u in i.get('related_urls',[]):
  if u not in r['source_urls']:r['source_urls'].append(u)
 r['evidence'].append(dict(kind='开发者一手披露',value=i['usage'] or '功能／发布证据，无规模证明',period=i['source_date'],source=i['developer'],url=i['url']))
 if i.get('verification_status'):r['verification_status']=i['verification_status']
 if i.get('demand_verdict'):r['demand_verdict']=i['demand_verdict']
 if i['price']:r['commercial'].append(dict(kind=i['monetization'],value=i['price'],period=i['source_date'],url=i['url'],scope='该产品；渠道拆分限制见说明'))
 r['demand_verdict']=i.get('demand_verdict') or ('历史经营参考' if i['historical'] else '小规模使用已披露' if i['usage'] and any(x in i['usage'] for x in ['1038','1114','DAU','1.19万','900多个','300多个','累计416']) else '功能候选，热度未证实')
 r['payment_verdict']='有标价，实付待证' if i['monetization'].startswith('仅定价') else '历史混合收入，付费未拆分' if i['monetization'].startswith('混合') else '广告变现，直接付费未证' if '广告' in i['monetization'] else '未取得付费证据'
# Correct known identity without asserting legal registration type.
r=index.get('fun16工具集合');r.update(developer='石榴工坊',developer_status='Solo个人主页自述独立开发者；注册主体未核实',identity_evidence_url='https://solo.xin/product/1032',last_checked=DATE);updated.append(r['name'])
comparisons=[];snapshots=[];newboard=0
for cadence,file in [('日榜','gravity_day'),('周榜','gravity_week'),('月榜','gravity_month')]:
 s=(raw/(file+'.html')).read_text();state=json.loads(re.search(r'<script[^>]*id="rank-initial-state"[^>]*>(.*?)</script>',s,re.S)[1]);url='https://rank.gravity-engine.com/wechat/'+{'日榜':'day','周榜':'week','月榜':'month'}[cadence]+'/'
 if cadence=='周榜':period=re.search(r'value="(\d{4}-\d\d-\d\d 至 \d{4}-\d\d-\d\d)"',s)[1]
 elif cadence=='月榜':period=state['ranks'][0]['data']['list'][0]['stat_datetime'][:7]
 else:period=state['ranks'][0]['data']['list'][0]['stat_datetime']
 for board in state['ranks']:
  kind='小游戏'+board['title'];entries=board['data']['list'];assert len(entries)==20
  former=[b for b in old['boards'] if b.get('cadence')==cadence and b['kind']==kind];former=former[-20:];prevmap={b['name']:b['rank'] for b in former};currmap={x['app_info']['app_name']:x['ranking'] for x in entries}
  comparisons.append(dict(cadence=cadence,kind=kind,period=period,previous_version=previous,status='首次建立基线' if not former else '同日快照复核，非周环比' if any(b.get('collected_at')==DATE for b in former) else '同榜期复核，非周环比' if former[0]['period']==period else '相邻采集榜期比较（公开前20）',previous_period=former[0]['period'] if former else None,entered=[n for n in currmap if n not in prevmap] if former else [],exited=[n for n in prevmap if n not in currmap],moves=[dict(name=n,old=prevmap[n],new=v,delta=prevmap[n]-v) for n,v in currmap.items() if n in prevmap and prevmap[n]!=v],unchanged=sum(n in prevmap and prevmap[n]==v for n,v in currmap.items()),url=url))
  if former and former[0]['period']!=period:
   import datetime
   before=former[0]['period'].split(' 至 ')[0];after=period.split(' 至 ')[0]
   if cadence=='周榜' and (datetime.date.fromisoformat(after)-datetime.date.fromisoformat(before)).days!=7:comparisons[-1]['status']='跨周采样比较（非相邻周）'
   elif cadence=='日榜':comparisons[-1]['status']='两次采样日比较（非连续日环比）'
  for x in entries:
   info=x['app_info'];name=info['app_name'];b=dict(name=name,period=period,rank=x['ranking'],mau=None,growth=None,growth_kind='',source='引力引擎',url=url,kind=kind,cadence=cadence,collected_at=DATE,mini_app_id=info.get('mini_app_id',''),publisher=info.get('publisher_name',''),genre=info.get('game_type_main_name',''),note='公开前20；榜期来自页面选择器或公开初始数据；分数不当流水；发行商不等于研发者')
   snapshots.append(b)
   r=upsert(name,'小游戏',url,'按实际玩法核验；榜单分类'+(info.get('game_type_sub_name') or info.get('game_type_main_name','')),'小游戏');r.update(mini_app_id=b['mini_app_id'],publisher=b['publisher'],developer_status=r.get('developer_status') if r.get('developer') else '仅有榜单发行商，研发与独立身份未核实',verification_status='公开榜单确认名称、AppID与发行商；未核验端内付费')
   # Previously unknown period snapshots are corrected in place in this new version; old release stays immutable.
   existing=next((v for v in d['boards'] if v['name']==name and v['kind']==kind and v.get('cadence')==cadence and (v['period']==period or '榜期未核实' in v['period'])),None)
   if existing:existing.update(b)
   else:d['boards'].append(b);newboard+=1
   evidence=next((v for v in r['evidence'] if v.get('kind')==kind and v.get('cadence')==cadence and (v.get('period')==period or '榜期未核实' in v.get('period',''))),None)
   if evidence:evidence.update(b)
   else:r['evidence'].append(b)
   if '畅销' in kind:r['payment']='相对付费榜证据';r['payment_verdict']='畅销榜相对表现，非实付率／金额'
   r['assessment_profile']='game'
# Additional complete non-game month is a distinct source/kind; never mixed with game ranks.
monthly=[]
if config.get('monthly_snapshot'):
 monthly=json.loads((raw/config['monthly_snapshot']).read_text())
 assert len(monthly)==100 and {v['rank'] for v in monthly}==set(range(1,101))
 period=monthly[0]['period'];kind=monthly[0]['kind']
 previous_month=max((b['period'] for b in old['boards'] if b['kind']==kind and b['period']<period and re.fullmatch(r'\d{4}-\d{2}',b['period']) and b.get('source','').startswith('月狐')),default='')
 former=[b for b in old['boards'] if b['kind']==kind and b['period']==previous_month and b.get('source','').startswith('月狐')]
 prevmap={b['name']:b['rank'] for b in former};currmap={b['name']:b['rank'] for b in monthly}
 comparisons.append(dict(cadence='月榜',kind=kind,period=period,previous_period=previous_month,previous_version=previous,status='相邻月度榜期比较（同机构完整前100，名称级）',entered=[n for n in currmap if n not in prevmap],exited=[n for n in prevmap if n not in currmap],moves=[dict(name=n,old=prevmap[n],new=v,delta=prevmap[n]-v) for n,v in currmap.items() if n in prevmap and prevmap[n]!=v],unchanged=sum(n in prevmap and prevmap[n]==v for n,v in currmap.items()),url=monthly[0]['url']))
 for b in monthly:
  name=b['name'];existing=index.get(name.casefold());category=existing['category'] if existing else 'AI助手' if name=='Kimi 智能助手' else '餐饮点单／会员' if 'COFFEE' in name else '待核实服务'
  if not existing:
   category={'视频直播':'内容／阅读／视频','生活服务':'生活服务','移动购物':'电商／团购','金融理财':'金融／借贷／保险','实用工具':'网盘／扫描／工具','汽车服务':'出行／地图','旅游出行':'旅游／酒店／票务','休闲娱乐':'内容／阅读／视频','办公商务':'文档／表单／调查','教育学习':'教育／家校'}.get(b.get('source_category'),category)
  group=existing['supply_group'] if existing else '品牌／商业服务'
  r=upsert(name,category,b['url'],existing.get('service_core','') if existing else '按来源名称初筛，尚未逐项核实',group)
  if name=='Kimi 智能助手':r['assessment_profile']='general_ai'
  if name=='绿泡泡短剧':r['assessment_profile']='video'
  if b.get('note') and b['note'] not in r.get('note',''):r['note']=(r.get('note','')+' '+b['note']).strip()
  if not any(v['name']==name and v['kind']==kind and v['period']==period for v in d['boards']):d['boards'].append(b);newboard+=1
  r['evidence'].append(b);r['demand_verdict']='有月度MAU量化证据（'+period+'）'
 d['macro_evidence']=config.get('macro_evidence',[])
# Commercial platform pricing strengthens pricing evidence only, not conversion.
r=index.get('草料二维码')
if r:
 r['commercial'].append(dict(kind='官方定价',value='基础版780元/年，含无标识小程序、H5打开；跨端套餐',period=DATE,url='https://cli.im/price',scope='跨端产品套餐，不能分配为单个小程序收入'));r['price']='基础版780元/年（跨端套餐）';r['price_source']='https://cli.im/price';r['payment_verdict']='官方定价，实付规模未披露';r['last_checked']=DATE;updated.append(r['name'])
for r in d['mini']:
 r.setdefault('first_seen_version',previous if r['name'] not in added else VERSION)
 r.setdefault('demand_verdict','有历史量化榜证据' if any(e.get('mau') is not None for e in r['evidence']) else '榜单／渠道候选')
 r.setdefault('payment_verdict','相对付费榜证据' if '付费榜' in r['payment'] else '未取得可归属本小程序的直接付费规模')
 r['round_change']='本轮新增' if r['name'] in added else '本轮补证／复核' if r['name'] in updated else '沿用前版'
 dups=set();r['evidence']=[e for e in r['evidence'] if not ((k:=json.dumps(e,sort_keys=True,ensure_ascii=False)) in dups or dups.add(k))]
# Classify actual advertising income separately from a business model or eligibility.
for r in d['mini']:
 mon=r.get('monetization','')
 if '广告' not in mon:continue
 verdict=('广告收入自述，直接付费未证' if mon=='广告收入自述' else '广告模式自述，收入未披露' if mon=='广告模式自述' else '广告接入条件自述，收入未披露' if '开广告条件' in mon else '无广告自述，未取得付费证据' if '无广告' in mon else '无强制广告自述，收入未披露' if '无强制广告' in mon else '广告相关描述，变现待证')
 if r.get('payment_verdict')!=verdict:
  r['payment_verdict']=verdict;r['round_change']='本轮新增' if r['name'] in added else '本轮补证／复核';r['last_checked']=DATE;updated.append(r['name'])

# Select paid-demand candidates on comparable bestseller snapshots; no fabricated indie success.
paid=collections.defaultdict(list)
for b in snapshots:
 if '畅销' in b['kind']:paid[b['name']].append(b)
shortlist=[dict(name=n,periods=[{'cadence':v['cadence'],'period':v['period'],'rank':v['rank'],'url':v['url']} for v in vals],publisher=vals[0]['publisher'],reason='日／周／月畅销榜均前10' if len(vals)==3 and max(v['rank'] for v in vals)<=10 else '多周期畅销榜上榜',identity='公司发行；独立开发者身份未证实',payment='相对付费需求候选；无可核实金额／付费率') for n,vals in paid.items() if len(vals)>=2]
shortlist.sort(key=lambda r:(-len(r['periods']),sum(x['rank'] for x in r['periods'])))
changes=dict(version=VERSION,date=DATE,previous_version=previous,week_key=__import__('datetime').date.fromisoformat(DATE).strftime('%G-W%V'),round_label=config.get('round_label','每周五巡检'),added=added,updated=list(dict.fromkeys(updated)),added_count=len(added),curated_count=len(config['items']),curated_tools=sum(i['assessment_profile']!='game' for i in config['items']),curated_games=sum(i['assessment_profile']=='game' for i in config['items']),new_board_records=newboard,new_game_board_records=newboard-len(monthly),new_non_game_board_records=len(monthly),macro_evidence=config.get('macro_evidence',[]),comparisons=comparisons,shortlist=shortlist,indie_high_pay_confirmed=0,limits=config['limits'],source_checks=json.loads((raw/'fetch.json').read_text()))
d['macro_evidence']=config.get('macro_evidence',d.get('macro_evidence',[]));d['weekly_changes']=changes;d['stats'].update(date=DATE,mini_products=len(d['mini']),mini_board_records=len(d['boards']),weekly_check_date=DATE);d['coverage'].update(groups=dict(collections.Counter(r['supply_group'] for r in d['mini'])),new_board_records=newboard,baseline_mini_count=len(old['mini']),limits=changes['limits'])
for p in [R/'current.json',pathlib.Path('work/demand_research/data.json'),O/'小程序与Web产品_需求证据数据.json']:p.write_text(json.dumps(d,ensure_ascii=False))
(R/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2));(O/'每周更新_变更数据.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
for filename,rows in [('小程序_完整榜单证据.csv',d['boards']),('小程序_服务需求库.csv',d['mini'])]:
 keys=list(dict.fromkeys(k for r in rows for k in r))
 with (O/filename).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
  for r in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else "'"+v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v for k,v in r.items()})
print('mini',len(d['mini']),'added',len(added),'board',len(d['boards']),'curated',len(config['items']))
