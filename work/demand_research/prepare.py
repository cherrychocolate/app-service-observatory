import pathlib,re,json,html,collections
from html.parser import HTMLParser
R=pathlib.Path('work/demand_research')
class Tables(HTMLParser):
 def __init__(self):super().__init__();self.tables=[];self.table=None;self.row=None;self.cell=None
 def handle_starttag(self,t,a):
  if t=='table':self.table=[]
  if t=='tr' and self.table is not None:self.row=[]
  if t in ['td','th'] and self.row is not None:self.cell=[]
 def handle_data(self,s):
  if self.cell is not None:self.cell.append(s)
 def handle_endtag(self,t):
  if t in ['td','th'] and self.cell is not None:self.row.append(''.join(self.cell).strip());self.cell=None
  if t=='tr' and self.row is not None:self.table.append(self.row);self.row=None
  if t=='table' and self.table is not None:self.tables.append(self.table);self.table=None

def tables(name):
 p=Tables();p.feed((R/(name+'.html')).read_text());return p.tables
old=tables('moonfox')[-1];assert len(old)==101
names_aug='''美团|拼多多|京东购物|滴滴出行|同程旅行|腾讯手机充值|金山文档|luckincoffee瑞幸咖啡|腾讯文档|生活缴费|草料二维码|收钱吧|蜜雪冰城|美团外卖|腾讯出行服务|顺丰速运+|乘车码|腾讯地图+|百度网盘|收款小账本|美团点餐|古茗茶饮点单|腾讯健康|饿了么|唯品会特卖|大众点评|腾讯微保|多多买菜|去哪儿旅行|微邮付|携程|微粒贷借钱|霸王茶姬|农信易扫|美团充电宝|麦当劳|花小猪打车|票圈|肯德基+|易捷加油|快团团|微信记账本|班级小管家|哈啰｜单车助力车|赵一鸣零食|票圈视频|猫眼|茶百道点餐+|哈啰顺风车|小年糕+|美团拼好饭|群投票|微信发票助手|腾讯公益|丰巢智能柜|微博|WPS|得物App|同程乘车呗|喜茶GO|扫描全能王+|肯德基自助点餐|京喜|中通快递|塔斯汀+|中油好客e站|沪上阿姨点单|粤省事|1点点+|平安好车主|高德打车|搜狗号码通|小象超市|货拉拉|星巴克|京东快递|哈啰｜打车顺风车拼车|滴滴顺风车|腾讯理财通|拉卡拉收款宝|短剧|转账助手|EMS中国邮政|微商店Lite|接龙管家|怪兽充电|问卷星|华住会|东鹏饮料+|华莱士自助点餐|歪马送酒|和彩云网盘|度小满有钱花|农行微服务|微信读书|贝壳找房|铁路12306|海底捞|金山表单|快手短视频'''.split('|')
names_sep='''美团|京东购物|拼多多|同程旅行|滴滴出行|金山文档|腾讯手机充值|luckincoffee瑞幸咖啡|腾讯文档|生活缴费|蜜雪冰城|收钱吧|腾讯出行服务|草料二维码|美团外卖|顺丰速运+|收款小账本|饿了么|百度网盘|乘车码|美团点餐|腾讯地图+|大众点评|腾讯微保|腾讯健康|多多买菜|古茗茶饮点单|唯品会特卖|微邮付|去哪儿旅行|微粒贷借钱|票圈|携程|美团充电宝|腾讯公益|快团团|易捷加油|麦当劳|花小猪打车|霸王茶姬|哈啰|肯德基+|微信记账本|丰巢智能柜|班级小管家|群报数|赵一鸣零食|票圈视频|群投票|哈啰顺风车|WPS Office|微信发票助手|得物App|微博|肯德基自助点餐|小年糕+|扫描全能王+|同程乘车呗|京喜|茶百道点餐+|群接龙|中油好客e站|中通快递|哈啰｜打车顺风车拼车|粤省事|塔斯汀+|小象超市|喜茶GO|美团拼好饭|星巴克|高德打车|猫眼电影演出|沪上阿姨点单|京东快递|腾讯理财通|平安好车主|1点点+|货拉拉|华住会|微商店Lite|华莱士自助点餐|怪兽充电EnergyMonster|农行微服务|度小满有钱花|转账助手|微信读书|和彩云网盘|接龙管家|EMS中国邮政|滴滴顺风车|问卷星|群接龙统计|工行服务|企查查|京东到家|金山表单|歪马送酒|腾讯电子签|盛有惠|微信支付有优惠'''.split('|')
# Audited manual transcription of numerical columns against the published September image.
vals_sep=[25494,25122,24053,23258,22992,21311,20067,19184,16099,16005,12525,12175,11269,11247,10531,10110,9636,9230,9227,9103,8864,8765,7991,7455,7449,7000,6982,6867,6533,6529,6448,6287,6140,5922,5813,5563,5344,5138,4945,4935,4877,4855,4595,4054,3986,3930,3885,3820,3725,3716,3614,3537,3477,3471,3406,3364,3353,3261,3230,3228,3227,3188,3139,3088,3033,2995,2977,2971,2969,2953,2920,2907,2701,2695,2597,2561,2560,2542,2416,2341,2228,2217,2212,2196,2183,2157,2138,2103,2102,2086,2019,1855,1832,1821,1750,1737,1724,1658,1470,1427]
growth_sep=[-4.8,5.2,-5.6,13.7,-2.5,5.4,-1.5,3.1,10.5,19.0,8.5,2.3,2.1,-5.5,-8.1,-6.3,4.6,10.2,-1.2,-10.5,-1.4,-6.2,4.2,3.6,-11.7,-2.5,-17.2,-13.8,5.2,-3.8,11.2,20.9,3.2,7.8,60.4,11.5,5.6,-5.9,-8.2,-12.8,10.7,-5.4,-6.3,12,-14,-.8,-8,-2.3,1.8,-3.3,3.2,-3,-.4,-3.6,2.1,-12.2,-2,-5.4,-1,-16,-6.2,3.2,-2.5,16.2,3.2,-5.2,7.4,-13.8,-19.1,8.7,3.2,-25.4,-12.4,.1,1.1,-11.1,-11.5,-7.3,10.2,1.3,3.2,-3.6,7.4,4.7,-7.5,8.2,.9,-8.6,-10.4,-19.7,-10.4,6.8,13.6,5.1,-.9,-9.5,-18.9,1.8,11.2,7.3]
# August rows 4–100: signed values are explicit in the image. Header medallions omitted by OCR, supplied manually.
lines=[]
for l in (R/'aug_top100.txt').read_text().splitlines():
 l=l.replace(' ','');m=re.search(r'([\d,]+[.]?\d*)[TVv¥人A▲\s]+([+-]\d+\.\d+)%',l)
 if m:
  token=m.group(1).replace(',','');v=int(float(token)*1000) if '.' in token else int(token)
  lines.append((v,float(m.group(2))))
# Safer capture anchors the numeric column at the right hand end, regardless of OCR'd arrow.
lines=[]
for l in (R/'aug_top100.txt').read_text().splitlines():
 m=re.search(r'([\d,]+(?:\.\d+)?)\s+[TVv¥A]+\s+([+-]\d+\.\d+)%',l)
 if m:
  t=m.group(1).replace(',','');v=round(float(t)*1000) if '.' in t else int(t);lines.append((v,float(m.group(2))))
assert len(lines)==97,len(lines)
vals_aug=[26771,25474,23871]+[v for v,g in lines];growth_aug=[-5.5,-2,-13.6]+[g for v,g in lines]
assert len(names_aug)==len(names_sep)==len(vals_aug)==len(vals_sep)==len(growth_sep)==100
assert all(vals_aug[i]>=vals_aug[i+1] for i in range(99));assert all(vals_sep[i]>=vals_sep[i+1] for i in range(99))
# July's rounded hundred-million values mean derived month-on-month changes are approximate.
names_july='''美团|京东购物|拼多多|滴滴出行|腾讯手机充值|同程旅行|金山文档|luckincoffee瑞幸咖啡|腾讯文档|生活缴费|收钱吧|美团外卖|草料二维码|腾讯出行服务|顺丰速运+|蜜雪冰城|乘车码|饿了么|百度网盘|腾讯地图+|收款小账本|美团点餐|腾讯健康|唯品会特卖|大众点评|多多买菜|腾讯微保|去哪儿旅行|班级小管家|美团充电宝|麦当劳|霸王茶姬|花小猪打车|携程|微邮付|快团团|农信易扫|易捷加油|微信记账本|肯德基+|票圈|票圈视频|哈啰|美团拼好饭|腾讯公益|赵一鸣零食|小年糕+|猫眼|丰巢智能柜|微信发票助手|微粒贷借钱|群投票|微博|同程乘车呗|WPS|喜茶GO|扫描全能王+|得物App|中通快递|京喜|肯德基自助点餐|中油好客e站|塔斯汀+|滴滴顺风车|高德打车|小象超市|平安好车主|搜狗号码通|腾讯理财通|货拉拉同城拉货搬家|1点点+|粤省事|拉卡拉收款宝|星巴克|短剧|京东快递|沪上阿姨点单|转账助手|哈啰顺风车|怪兽充电EnergyMonster|微商店Lite|农行微服务|东鹏饮料+|幸运咖咖啡|华住会|金山表单|和彩云网盘|歪马送酒|海底捞|交管12123|BOSS直聘|腾讯QQ|微信读书|网上国网|快手短视频|铁路12306|益禾堂手机点单|必胜客|中国建设银行|腾讯视频'''.split('|')
vals_july=[28300,27600,26000,24500,23000,20900,20600,18500,15300,14500,14000,13300,12600,12100,11500,11400,11000,10200,9756,9501,9316,9282,8873,8189,8029,7843,7362,6855,6190,5931,5918,5860,5723,5713,5687,5566,5550,5429,5324,5193,5181,5125,4782,4652,4543,4516,4442,4210,4037,4005,3973,3905,3786,3678,3644,3602,3563,3545,3499,3405,3398,3397,3372,3297,3292,3105,3044,2968,2905,2899,2875,2873,2865,2729,2577,2569,2563,2453,2395,2393,2344,2342,2331,2322,2259,2234,2220,2182,2161,2101,2065,2050,2027,2020,2013,2009,2007,1935,1925,1890]
assert len(names_july)==len(vals_july)==100
# Product-level metrics retain source and date. No population sums across overlapping applications.
boards=[]
for period,names,vals,growth,url,source in [('2026-07',names_july,vals_july,[None]*100,'https://www.moonfox.cn/insight/article/2098','月狐原图'),('2026-08',names_aug,vals_aug,growth_aug,'https://www.moonfox.cn/insight/trending/2120','月狐原图'),('2026-09',names_sep,vals_sep,growth_sep,'https://finance.sina.com.cn/roll/2026-10-28/doc-iniwukpu6651411.shtml','月狐原图／新浪转载')]:
 for i,(n,v,g) in enumerate(zip(names,vals,growth),1):boards.append(dict(name=n,period=period,rank=i,mau=v*10000,growth=g,growth_kind='月环比' if g is not None else '',source=source,url=url,kind='非游戏月榜',note='7月亿级数字在原图中经四舍五入' if period=='2026-07' else '原图读取并核对；厂商估算，非微信后台实数'))
for rank,name,cat,mau,growth in old[1:]:
 boards.append(dict(name=name,period='2025年度报告',rank=int(rank),mau=int(mau.replace(',',''))*10000,growth=float(growth.strip('%')) if re.match(r'^-?\d',growth) else None,growth_kind='年增长率',source='月狐2025年度公开表',url='https://www.moonfox.cn/insight/report/1925',kind='年度参考',note='年度表的MAU聚合方式未说明，不与月榜直接计算增长；框架类条目单独标记'))
games=next(t for t in tables('moonfox_games') if len(t)==21);print('games table',len(games),games[:2])
for rank,name,cat,mau,g in games[1:]:
 boards.append(dict(name=name,period='2025年度报告',rank=int(rank),mau=int(mau.replace(',',''))*10000,growth=float(g.strip('%')),growth_kind='年增长率',source='月狐2025游戏榜',url='https://www.moonfox.cn/insight/trending/1927',kind='小游戏活跃榜',note=cat+'；活跃榜不能证明IAP收入或付费率'))
# Public rank site has three sequential sections, twenty products each. Date not exposed in retrieved text.
s=re.sub(r'^L\d+: ?','',(R/'games_rank.txt').read_text(),flags=re.M);parts=s.split('仅展示前20条')
for index,part in enumerate(parts[:3]):
 blocks=re.findall(r'【\d+†Image: ([^†]+)†[^】]+】\s*\n\s*([^\n]+)\s*\n\s*([^\n]+)',part)
 for rank,(imgname,name,cat) in enumerate(blocks,1):
  if name!=imgname:continue
  boards.append(dict(name=name,period='采集2026-11-17，榜期未核实',rank=rank,mau=None,growth=None,growth_kind='',source='引力引擎公开月榜',url='https://rank.gravity-engine.com/wechat/month/',kind=['小游戏人气榜','小游戏畅销榜','小游戏畅玩榜'][index],note='仅公开前20条；其余需登录，未绕过；畅销排名不能转换流水或付费用户数'))
print('boards',collections.Counter(b['kind'] for b in boards))
(R/'mini_boards.json').write_text(json.dumps(boards,ensure_ascii=False))
