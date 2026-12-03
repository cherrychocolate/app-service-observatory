import json,pathlib

def expand(d):
    demand=json.loads(pathlib.Path('work/demand_research/data.json').read_text())
    maps={'mini':{'小游戏':'game','餐饮点单／会员':'shopping','电商／团购':'shopping','本地生活／外卖':'shopping','商超／即时零售':'shopping','出行／地图':'transport','旅游／酒店／票务':'transport','物流／寄取件':'transport','商家收款／财务':'finance','金融／借贷／保险':'finance','充值／缴费／能源':'finance','文档／表单／调查':'task','网盘／扫描／工具':'task','合同／企业信息':'task','教育／家校':'education','框架／口径异常':'unknown'},'web':{'通用AI':'general_ai','会议纪要':'meeting','会议／语音转写':'meeting','语言学习':'voice','语音输入':'dictation','翻译本地化':'translate','搜索知识':'general_ai','AI代理':'general_ai','AI编程':'infra','自动化／AI工作流':'infra','AI编程／应用生成':'creative','AI建站／应用生成':'creative','演示创作':'creative','演示／文档创作':'creative','生成媒体':'creative','企业视频创作':'creative','音乐生成':'creative','语音生成':'creative','语音生成／语音代理':'general_ai'}}
    index={(r['ecosystem'],r['name'].strip().casefold()):r for r in d['rows']}
    for kind,eco in [('mini','微信小程序'),('web','Web / Product Hunt')]:
        for v in demand[kind]:
            key=(eco,v['name'].strip().casefold());r=index.get(key)
            if r is None:
                profile=maps[kind].get(v['category'],'unknown')
                r=dict(id='expanded-'+v['id'],appid='',name=v['name'],ecosystem=eco,category=v['category'],subtype=v['category'],core='按服务画像暂定，需核实产品核心任务',profile=profile,detailed=True,evidence='需求库量化／渠道证据；适配仅按类别初筛',confidence='低：类别映射，未逐项验证适配',source=(v['source_urls'] or [''])[0],source2='',status='纳入评估；尚未逐项验证运行时、接口、控制器映射与硬件兼容',business=v['payment'],downloads_low=None,downloads_high=None,revenue_low=None,revenue_high=None,metric_period='需求证据各自期间，见独立报告',metric_source='',arr='',users='',watch='',ph_reviews='',product_type=v.get('product_type','小程序／相关服务入口'),notes='新增覆盖条目：服务分类不代表完整核心功能；评级为画像级初筛。'+v['note'])
                d['rows'].append(r);index[key]=r
            r['supply_group']=v.get('supply_group','');r['verification_status']=v.get('verification_status','');r['last_checked']=v.get('last_checked','');r['service_core']=v.get('service_core','');
            if v.get('assessment_profile'):r['profile']=v['assessment_profile']
            if v.get('service_core') and '尚未逐项核实' not in v['service_core']:r['core']=v['service_core'];r['task_override']=v['service_core']
            r['demand_record_id']=v['id'];r['demand_category']=v['category'];r['payment_evidence']=v['payment'];r['demand_evidence']=v['evidence'];r['commercial_evidence']=v['commercial'];r['price_evidence']=v['price']
    counts={eco:sum(r['ecosystem']==eco for r in d['rows']) for eco in ['iOS / watchOS','微信小程序','Web / Product Hunt']}
    d['meta']['coverage_counts']=counts
    d['meta']['weixin']=counts['微信小程序'];d['meta']['ph']=counts['Web / Product Hunt']
    d['meta']['detailed_count']=sum(bool(r['detailed']) for r in d['rows'])
    d['meta']['scope']='所有既有iOS/watchOS条目＋原生态样本＋扩充需求库全部小程序与Web条目；名称级匹配，非唯一appid普查；适配深度逐项标识'
    return d
