import json,pathlib,re,collections,csv,zipfile,html
R=pathlib.Path('work/demand_research');O=pathlib.Path('outputs/app_discovery');boards=json.loads((R/'mini_boards.json').read_text())
# Functional grouping is a research taxonomy; it is not a claim about the publisher's industry labels.
patterns=[('本地生活／外卖',r'^美团$|美团外卖|美团拼好饭|美团点餐|大众点评|饿了么'),('合同／企业信息',r'电子签|企查查'),('公益／捐赠',r'腾讯公益'),('小游戏',r'无尽冬日|寻道大千|向僵尸|向末日|贪吃蛇|斗地主|躺平发育|元梦之星|羊了个羊|冰河时代|抓大鹅|跳一跳|鱼吃鱼|口袋奇兵|象棋|青云诀|地铁跑酷|消消乐|麻将|开炮|农场|快跑|收杂物|闯关|一箭|找找找|赵云|安静书|浪漫餐厅|冒险|消除|花园|征途|咸鱼'),('餐饮点单／会员',r'咖啡|瑞幸|蜜雪|古茗|茶姬|麦当劳|肯德基|喜茶|茶百道|沪上阿姨|华莱士|海底捞|星巴克|1点点|幸运咖|必胜客|益禾堂|塔斯汀'),('商超／即时零售',r'多多买菜|小象超市|歪马|京东到家|赵一鸣|零食|东鹏|康师傅'),('电商／团购',r'京东购物|拼多多|唯品会|快团团|京喜|得物|微商店|微店|安利|甩甩'),('文档／表单／调查',r'文档|WPS|表单|问卷|接龙|群投票|群报数|金数据'),('商家收款／财务',r'收钱|收款|微邮付|易扫|拉卡拉|发票|记账|转账|银豹|慧徕'),('出行／地图',r'滴滴|打车|哈啰|哈罗|乘车|地图|出行|公交'),('旅游／酒店／票务',r'同程旅行|去哪儿|携程|华住|12306|猫眼|大麦|途家|酒店'),('物流／寄取件',r'顺丰|丰巢|快递|邮政|EMS|申通|菜鸟'),('充值／缴费／能源',r'充值|缴费|加油|好客|国网|充电|电网'),('金融／借贷／保险',r'借钱|借条|微保|理财|银行|微服务|有钱花|有惠|工行|借贷|信用卡|保险|企查查'),('政务／公共服务',r'粤省事|随申办|京通|社保|国务院|12315|交管|医保|政务'),('医疗／健康',r'医保|健康|挂号|医院|好大夫|微医'),('教育／家校',r'班级|作业|打卡|教育|英语|辅导|公益'),('网盘／扫描／工具',r'网盘|扫描|二维码|号码通|电子签|渲染框架'),('内容／阅读／视频',r'票圈|短剧|视频|小年糕|读书|阅读|漫画|小说|小美篇'),('社交／通信',r'微博|腾讯QQ|微信|通讯'),('房产／招聘／专业服务',r'找房|直聘|贝壳|租房|招聘|货拉拉|家政|保洁'),('其他零售／服务',r'.')]
def category(name,game=False):
 if game:return '小游戏'
 return next(c for c,p in patterns if re.search(p,name,re.I))
def norm(n):return re.sub(r'\s+','',n).casefold()
mini={}
for b in boards:
 key=norm(b['name']);r=mini.setdefault(key,dict(id='mini-'+str(len(mini)+1),name=b['name'],ecosystem='微信小程序',category=category(b['name'],'小游戏' in b['kind']),evidence=[],source_urls=[],price='',price_source='',commercial=[],payment='未取得直接付费规模',demand='活跃／榜单证据',scope='微信入口，非App整体',note='按入口名称整理，未做appid级实体去重；同品牌不同小程序仍保留。'))
 r['evidence'].append(b)
 if b['url'] not in r['source_urls']:r['source_urls'].append(b['url'])
 if b['kind']=='小游戏畅销榜':r['payment']='相对付费榜证据';r['demand']='人气／付费榜证据'
 if 'skyline' in key:r['note']='来源将渲染框架列入榜单；不是消费者服务，作为口径异常保留，不纳入消费需求类别统计。';r['category']='框架／口径异常'
# Previously documented services remain appendix entries, never promoted to "popular" from existence alone.
old=json.loads(pathlib.Path('work/glasses_research/dashboard_data.json').read_text())
for a in old['rows']:
 if a['ecosystem']!='微信小程序':continue
 if norm(a['name']) in mini:continue
 mini[norm(a['name'])]=dict(id='mini-'+str(len(mini)+1),name=a['name'],ecosystem='微信小程序',category=category(a['name']),evidence=[],source_urls=[a['source']],price='',price_source='',commercial=[],payment='未取得直接付费规模',demand='仅渠道存在',scope='微信入口',note='官方材料确认服务入口，但未取得可比活跃或付费数据，不据此认定热门。')
# Paying for merchandise/service fulfillment differs from paying for digital software/content.
for r in mini.values():
 c=r['category'];r['pay_object']='待核实'
 if c in ['餐饮点单／会员','商超／即时零售','电商／团购','本地生活／外卖']:r['pay_object']='商品／餐饮交易'
 elif c in ['出行／地图','旅游／酒店／票务','物流／寄取件','充值／缴费／能源']:r['pay_object']='线下履约／公共费用'
 elif c=='小游戏':r['pay_object']='数字内容／游戏内购或广告'
 elif c in ['金融／借贷／保险','商家收款／财务']:r['pay_object']='金融／商家服务；不等于软件订阅'
 elif c in ['文档／表单／调查','网盘／扫描／工具','内容／阅读／视频']:r['pay_object']='数字服务；各产品付费方式待核实'
 elif c in ['政务／公共服务','医疗／健康','教育／家校']:r['pay_object']='公共／专业服务；可能免费或按事项收费'
# Published list prices prove an offer, not conversion or willingness-to-pay.
for n,cat,p,url in [('草料二维码','网盘／扫描／工具','基础版 ¥780/年；高级版 ¥1,280/年；旗舰版 ¥2,680/年','https://cli.im/price'),('问卷星','文档／表单／调查','企业标准版 ¥2,999/年；企业测评版 ¥5,999/年','https://www.wjx.cn/app/themehtml/plan.aspx'),('金数据','文档／表单／调查','免费＋付费升级；数字价格未从公开正文稳定获取','https://jinshuju.net/plan_payment')]:
 k=norm(n)
 if k not in mini:mini[k]=dict(id='mini-'+str(len(mini)+1),name=n,ecosystem='微信小程序／Web',category=cat,evidence=[],source_urls=[url],price='',price_source='',commercial=[],payment='',demand='仅渠道／产品存在',scope='跨端产品整体，非小程序单端',note='金数据已核实表单产品和收费；本次未独立确认同名微信原生小程序身份。',pay_object='B端软件／服务')
 r=mini[k];r['price']=p;r['price_source']=url;r['payment']='仅收费方案，付费规模未披露';r['scope']='跨端产品整体收费，非微信单端收入';r['pay_object']='B端软件／服务'
for r in mini.values():
 if '瑞幸' in r['name']:
  r['commercial']=[dict(metric='平均每月交易客户',value=123019000,unit='人',period='2026Q3',scope='瑞幸全渠道，非微信小程序单端',source='公司财报／SEC披露',url='https://www.sec.gov/Archives/edgar/data/1767582/000110465926121665/tm2628441d1_ex99-1.htm')];r['payment']='全渠道实际交易证据'
# Web / PH product discovery, popularity signals and independent commercial facts are separate fields.
web={}
for a in old['rows']:
 if a['ecosystem']!='Web / Product Hunt':continue
 web[norm(a['name'])]=dict(id='web-'+str(len(web)+1),name=a['name'],ecosystem='Web / Product Hunt',category=a['category'],demand='PH分类页可见／社区评价',evidence=[dict(kind='PH评价',value=a['ph_reviews'] or '未获取',period='采集2026-11-17',source='Product Hunt',url=a['source'])],source_urls=[a['source']],price='',price_source='',commercial=[],payment='未取得直接付费规模',pay_object='软件／数字服务',scope='产品整体，不限定Web单端',note='PH可见性和评论只证明社区信号，不代表MAU、收入或续费。',product_type=a['product_type'])
for year in [2025,2026]:
 s=re.sub(r'^L\d+: ?','',(R/f'ph_{year}.txt').read_text(),flags=re.M).split('Launch Archive')[0]
 blocks=re.findall(r'【\d+†Image: ([^†]+)†[^】]+】\s*\n\s*【\d+†([^】]+)】(.*?)(?=【\d+†Image:|\Z)',s,re.S)
 for name,title,body in blocks:
  if 'Promoted' in body:continue
  votes=re.findall(r'^([\d,]+)$',body,re.M)
  if not votes:continue
  n=name.strip();k=norm(n)
  r=web.setdefault(k,dict(id='web-'+str(len(web)+1),name=n,ecosystem='Web / Product Hunt',category='年度发布榜／待细分',demand='PH年度发布榜可见',evidence=[],source_urls=[],price='',price_source='',commercial=[],payment='未取得直接付费规模',pay_object='软件／数字服务',scope='具体发布版本；不合并家族收入',note='年度榜公开首屏条目，不宣称取得全年全部发布产品。2026为截至采集日。',product_type='发布产品，AI属性待逐项确认'))
  u=f'https://www.producthunt.com/leaderboard/yearly/{year}';r['evidence'].append(dict(kind='PH年度榜票数',value=int(votes[-1].replace(',','')),period=str(year)+'（采集2026-11-17）',source='Product Hunt',url=u));r['source_urls'].append(u)
# Official self-disclosures. ARR is kept distinct from annualized revenue, paying users and registered users.
proofs=[
('ElevenLabs','语音生成／语音代理','ARR',500000000,'USD','2026年前4个月','公司自披露，未审计','https://elevenlabs.io/blog/500m-arr-and-new-investors','全平台服务；不是纯消费语音订阅收入'),
('Gamma','演示／文档创作','ARR',100000000,'USD','2025-11-10','公司自披露，未审计','https://gamma.app/insights/how-we-built-a-usd100m-business-differently','历史里程碑，不冒充2026最新值'),
('Lovable','AI建站／应用生成','ARR',200000000,'USD','2025-11-18','公司自披露，未审计','https://lovable.dev/blog/one-year-of-lovable','历史官方里程碑；未用融资额代替收入'),
('Replit','AI编程／应用生成','年化收入运行率',150000000,'USD','2025-09-10','公司自披露，未审计','https://replit.com/news/funding-announcement-series-c','不是已实现的全年收入，也不自动等于ARR'),
('Otter','会议／语音转写','ARR',100000000,'USD','2025-03-25','公司自披露，未审计','https://otter.ai/blog/otter-ai-breaks-100m-arr-barrier-and-transforms-business-meetings-launching-industry-first-ai-meeting-agent-suite','跨平台会议服务，非Web单端收入'),
('Synthesia','企业视频创作','ARR',140000000,'USD','2026-02-10','公司工程文章自披露，约数','https://www.synthesia.io/post/how-we-scaled-our-billing-system-from-40m-to-140m-arr','约$140M；不与估值、融资额混淆'),
('Cursor','AI编程','经常性收入披露',100000000,'USD','2025-01，Series B官方文章','公司自披露，周期需核验','https://www.cursor.com/blog/series-b','官方称超过$100M recurring revenue；本表不擅自写为已审计年收入或精确ARR'),
('Suno.ai','音乐生成','付费订阅用户',2000000,'人','2026-02-26','媒体引述公司，非独立审计','https://www.musicbusinessworldwide.com/suno-hits-2m-paid-subscribers-300m-annual-revenue/','直接付费人数证据；另有$300M ARR媒体披露，未作官方独立核验')]
for name,cat,metric,val,unit,period,src,url,note in proofs:
 k=norm(name)
 if k not in web:web[k]=dict(id='web-'+str(len(web)+1),name=name,ecosystem='Web / SaaS',category=cat,demand='有商业规模披露',evidence=[],source_urls=[url],price='',price_source='',commercial=[],payment='',pay_object='软件／数字服务',scope='公司／产品全平台',note='',product_type='AI应用／工具')
 r=web[k];r['category']=cat;r['commercial'].append(dict(metric=metric,value=val,unit=unit,period=period,scope='公司／产品全平台，非仅Web',source=src,url=url));r['payment']='有实际收入／付费人数披露';r['note']+=' '+note
# Adoption counts, deliberately not promoted to paid subscriber counts.
for name,cat,metric,val,period,url,note in [
('n8n','自动化／AI工作流','月活开发者／构建者',1800000,'2026-06-09','https://blog.n8n.io/n8n-uk-international-expansion/','其中包含免费与自托管，不能视为180万付费用户'),
('Fireflies.ai','会议／语音转写','使用者累计口径披露',20000000,'2025-06，官方融资文章','https://fireflies.ai/blog/fireflies-1-billion-valuation','非MAU，非付费人数；公司披露50万组织也不等于付费组织'),
('Photoroom','商品图／商业设计','用户口径披露',300000000,'页面采集2026-11-17','https://play.google.com/store/apps/details?id=com.photoroom.app','开发者宣称用户数，非MAU；Google Play 1亿+下载也非全平台付费人数')]:
 k=norm(name)
 if k not in web:web[k]=dict(id='web-'+str(len(web)+1),name=name,ecosystem='Web / SaaS',category=cat,demand='有用户规模披露',evidence=[],source_urls=[url],price='',price_source='',commercial=[],payment='未取得直接付费规模',pay_object='软件／数字服务',scope='全平台服务',note='',product_type='AI相关工具')
 r=web[k];r['commercial'].append(dict(metric=metric,value=val,unit='人',period=period,scope='全平台，非付费人数',source='公司／开发者自披露',url=url));r['note']+=' '+note
prices=[
('Cursor','Plus $8/月（仅Grok）；Premium $30/月；第三方模型另计费','https://cursor.com/pricing'),
('Lovable','已确认付费套餐＋credits计费；数字价格未稳定取得','https://lovable.dev/pricing'),
('Gamma','Free / Plus / Pro / Ultra；数字价格未稳定取得','https://gamma.app/pricing'),
('ElevenLabs','Starter续费$6/月（首月促销$1）；Creator续费$22/月','https://elevenlabs.io/pricing'),
('Otter','Pro $16.99/人/月；年付折算$8.33/人/月，地区促销另列','https://otter.ai/pricing'),
('Fireflies.ai','Pro年付折算$10/席位/月；Business年付折算$19/席位/月','https://fireflies.ai/pricing'),
('Suno.ai','Pro $10/月；年付$96（折算$8/月）；付费含商业使用权','https://suno.com/pricing'),
('Granola','Business $14/人/月；Enterprise $35/人/月','https://www.granola.ai/pricing'),
('RunwayML','Standard $15/月；年付折算$12/月，625 credits/月','https://runway.com/pricing'),
('n8n','Starter年付折算€20/月；Pro年付折算€50/月，按工作流执行量计费','https://n8n.io/pricing/'),
('Synthesia','Starter续费$19/月（首月$9）；年付$168（折算$14/月）','https://www.synthesia.io/pricing'),
('Photoroom','有免费与付费套餐；数字价格未稳定取得','https://www.photoroom.com/pricing'),
('Replit','有订阅＋按使用付费；数字价格未稳定取得','https://replit.com/pricing'),
('Wispr Flow','有付费方案；公开正文未稳定取得数字价格','https://wisprflow.ai/pricing')]
for name,price,url in prices:
 k=norm(name)
 if k not in web:continue
 r=web[k];r['price']=price;r['price_source']=url
 if r['payment']=='未取得直接付费规模':r['payment']='仅收费方案，付费规模未披露'
# Keep legacy nearby/non-AI entries visible but filterable.
mini=list(mini.values());web=list(web.values());stats=dict(mini_products=len(mini),web_products=len(web),mini_board_records=len(boards),mini_monthly_records=300,latest_month='2026-09',latest_month_count=100,web_commercial_disclosures=sum(r['payment']=='有实际收入／付费人数披露' for r in web),date='2026-11-17')
# All evidence records remain available, rather than cherry-picking one app per category.
D=dict(stats=stats,mini=mini,web=web,boards=boards,proofs=proofs)
(R/'data.json').write_text(json.dumps(D,ensure_ascii=False));(O/'小程序与Web产品_需求证据数据.json').write_text(json.dumps(D,ensure_ascii=False))
# CSVs are flat evidence exports; no workbook formulas or assumed financial model.
def export(name,rr):
 with (O/name).open('w',encoding='utf-8-sig',newline='') as f:
  keys=list(rr[0]);w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
  for r in rr:w.writerow({k:("'"+str(v) if str(v).startswith(('=','+','@','-')) else v) for k,v in r.items()})
export('小程序_完整榜单证据.csv',boards)
def flatten(r):return dict(名称=r['name'],生态=r['ecosystem'],需求类别=r['category'],热度证据=r['demand'],付费证据=r['payment'],购买对象=r['pay_object'],价格=r['price'],价格来源=r['price_source'],证据范围=r['scope'],原始指标=json.dumps(r.get('commercial',[]),ensure_ascii=False),来源=' | '.join(r['source_urls']),备注=r['note'])
export('小程序_服务需求库.csv',[flatten(r) for r in mini]);export('Web与ProductHunt_服务需求库.csv',[flatten(r) for r in web])
with zipfile.ZipFile(O/'小程序与Web产品_需求证据数据包.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ['小程序_完整榜单证据.csv','小程序_服务需求库.csv','Web与ProductHunt_服务需求库.csv','小程序与Web产品_需求证据数据.json']:z.write(O/n,n)
print(stats);print('latest categories',collections.Counter(category(n) for n in {b['name'] for b in boards if b['period']=='2026-09'}))
