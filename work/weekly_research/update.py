import pathlib,json,re,collections,csv,html,hashlib
R=pathlib.Path('work/weekly_research');O=pathlib.Path('outputs/app_discovery');DATE='2026-12-03'
d=json.loads((R/'baseline.json').read_text());index={r['name'].strip().casefold():r for r in d['mini']}
def add(name,cat,url,core,group='开发者工具／效率服务',status='官网确认渠道；未核验端内在架与唯一appid',note=''):
 key=name.strip().casefold();r=index.get(key)
 if not r:
  r=dict(id='weekly-'+str(len(index)+1),name=name,ecosystem='微信小程序',category=cat,evidence=[],source_urls=[],price='',price_source='',commercial=[],payment='未取得直接付费规模',demand='官方渠道／开发者披露',scope='微信入口或小程序项目；不等于App整体',note=note,pay_object='软件／数字服务');index[key]=r;d['mini'].append(r)
 if url not in r['source_urls']:r['source_urls'].append(url)
 r.update(service_core=core,supply_group=group,verification_status=status,last_checked=DATE)
 if not r['evidence']:r['evidence'].append(dict(kind='官方功能／渠道',value='确认存在；非热度证明',period='核查'+DATE,source='开发者或运营机构官网',url=url))
 return r
# All visible rows in the publisher's structured public rankings, no paid history bypass.
for filename,cadence in [('gravity_week','周榜'),('gravity_month','月榜')]:
 s=(R/'raw'/f'{filename}.html').read_text();blocks=re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',s,re.S)
 for block in blocks:
  obj=json.loads(block)
  for board in obj.get('mainEntity',[]):
   if board.get('@type')!='ItemList':continue
   kind='小游戏'+board['name'].split('·')[-1].strip();entries=board['itemListElement'];assert len(entries)==20
   for v in entries:
    b=dict(name=v['name'],period='采集'+DATE+'，榜期未核实',rank=v['position'],mau=None,growth=None,growth_kind='',source='引力引擎',url=obj['url'],kind=kind,note='公开前20；'+cadence+'；页面未提供可确认起止日，不当作2026-12-03当天榜',cadence=cadence,collected_at=DATE)
    d['boards'].append(b)
    r=add(v['name'],'小游戏',obj['url'],'以实际游戏玩法为准；需核实操作、回合与付费设计','小游戏','榜单确认名称；厂商与玩法尚待逐项核实')
    r['evidence'].append(b)
    if '畅销' in kind:r['payment']='相对付费榜证据'
# Supply coverage: primary channel evidence and developer projects are separate.
for row in [
('接龙管家','文档／表单／调查','https://www.jielong.com/','通知、填表、打卡、签到、签字、作业及预约收集'),
('群报数接龙网','文档／表单／调查','https://www.qunbaoshu.com/','社群收集、报名与统计导出'),
('报名管家','活动／报名／投票','https://www.bmguanjia.com/scene/community','活动报名、签到、表单与投票衔接'),
('全能工具箱（LittleWhite1995）','开发者工具项目','https://github.com/LittleWhite1995/tools-applet','开源工具箱小程序项目；源码存在不代表已发布可用'),
('fun16工具集合','开发者工具项目','https://solo.xin/product/1032','开发者披露日历、倒数日、笔记等工具集合；未独立核实运行状态'),
('小猫补光灯（DCloud插件21945）','开发者工具项目','https://ext.dcloud.net.cn/plugin?id=21945','微信小程序补光灯开源插件示例；不能与同名iOS商业应用合并')]:
 add(*row,status='开发者／官网证据；无独立MAU与付费规模披露')
for row in [
('国家政务服务平台','政务／公共服务','https://gjzwfw.www.gov.cn/col/col790/','全国政务查询与办理入口'),
('电子社保卡','政务／公共服务','https://rsj.gz.gov.cn/ywzt/shbz/gzsshbzk/ywxx/content/post_9737528.html','社保权益查询与认证；历史官方渠道证据'),
('12333','政务／公共服务','https://12333.gov.cn/ggfwstatic/hrss-service-window/','人社查询与公共服务入口')]:add(*row,group='官方／公共服务',status='官方渠道资料；2026-12端内功能未逐项核验')
# Reclassify by service function, never infer personal developer identity from small scale.
tool_re=r'问卷|草料|文档|接龙|投票|抽奖|报名|群报数|班级|WPS|金数据|打卡|识字|扫描|网盘|小年糕|小美篇'
for r in d['mini']:
 r.setdefault('supply_group','小游戏' if r['category']=='小游戏' else '开发者工具／效率服务' if re.search(tool_re,r['name'],re.I) else '官方／公共服务' if r['category']=='政务／公共服务' else '品牌／商业服务')
 r.setdefault('verification_status','榜单／渠道证据；未独立核实主体类型与唯一appid')
 r.setdefault('last_checked','2026-11-17')
 r.setdefault('service_core','以来源和实际产品功能为准，尚未逐项核实')
 # Correct generic-category errors rather than transplant unrelated travel workflows.
 if r['name']=='乘车码':r['assessment_profile']='qr_present';r['service_core']='对外展示乘车凭据并通过闸机'
 if r['name']=='12315':r['assessment_profile']='task';r['service_core']='提交投诉材料、补充信息及查询处理进度'
 if r['name']=='草料二维码':r['assessment_profile']='task';r['service_core']='制作与管理二维码、收集表单及现场业务数据'
 if r['name']=='百度网盘':r['assessment_profile']='task';r['service_core']='文件保存、查找、阅读或播放与分享'
 if r['name']=='班级小管家':r['assessment_profile']='task';r['service_core']='家校通知、作业与信息收集，非口语课程'
 if '短剧' in r['name'] or '视频' in r['name']:r.setdefault('assessment_profile','video')
# Preserve IDs and provider time series; no invented MAU or revenue.
d['stats'].update(date=DATE,mini_products=len(d['mini']),mini_board_records=len(d['boards']),weekly_check_date=DATE)
d['coverage']=dict(groups=dict(collections.Counter(r['supply_group'] for r in d['mini'])),new_board_records=len(d['boards'])-480,baseline_mini_count=232,developer_identity='未取得主体证明时不标记个人独立开发者',limits='非微信全生态普查；公开MAU仍以2026-09月狐三期榜为主；2026-12QuestMobile新报告仅搜索索引可见、原链接重定向，未合入未核验数字。')
(R/'current.json').write_text(json.dumps(d,ensure_ascii=False));pathlib.Path('work/demand_research/data.json').write_text(json.dumps(d,ensure_ascii=False));(O/'小程序与Web产品_需求证据数据.json').write_text(json.dumps(d,ensure_ascii=False))
for filename,rows in [('小程序_完整榜单证据.csv',d['boards']),('小程序_服务需求库.csv',d['mini'])]:
 keys=list(dict.fromkeys(k for r in rows for k in r))
 with (O/filename).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
  for r in rows:w.writerow({k:(json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else "'"+v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v) for k,v in r.items()})
print(d['stats']);print(d['coverage'])
