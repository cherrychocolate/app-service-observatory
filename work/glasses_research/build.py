import json,re,csv,pathlib,collections,html,zipfile
R=pathlib.Path('work/glasses_research');O=pathlib.Path('outputs/app_discovery');B=json.loads(pathlib.Path('work/app_research/bundle.json').read_text());P={}
def profile(key,name,grades,core,task,why,human,condition,phone,watch,limits,dimensions):
 P[key]=dict(id=key,name=name,grades=grades,core=core,task=task,why=why,human=human,condition=condition,phone=phone,watch=watch,limits=limits,dimensions=dimensions)
# grades: audio/camera glasses, lightweight HUD, spatial AR. Potential after service integration, not installation status.
profile('audio','音频消费',['A','A','C'],'选择、播放、暂停、续听音频','语音选内容、听播客／有声书','音频就是消费对象，屏幕不是必要条件；免掏手机，但相对耳机优势有限','无需持续看屏；开放式音频的漏音、低频与环境噪声影响沉浸','授权音频源、后台播放、音量与耳机切换','与手机＋耳机接近，启动更直接','不必抬腕，但不优于高质量耳机','重型空间设备没有必要；音乐制作不属于本类',[5,5,4,4,2])
profile('voice','口语与语音服务',['A','A','C'],'听说练习与即时反馈','情境口语陪练、发音纠正','口语练习可由听说完成，眼镜释放双手与视线','公共场合说话、麦克风拾音与旁人干扰需验证','语音接口、低延迟、安静或可接受的说话环境','少看屏幕，有利情境练习；词汇拼写仍需手机','比手表更适合连续对话；耳机也可实现','完整听说读写课程不能整体评为完全适合',[5,4,4,4,3])
profile('translate','即时翻译与字幕',['S','S','C'],'理解眼前短文本或一段当面对话','看路牌／菜单、面对面听译','第一视角输入与即时结果接近同一对象，减少拍照后切屏','显示需易读且不遮挡；噪声与多人讲话会降低效果','摄像头／麦克风、支持语言、翻译接口；字幕需显示','双手可继续做事，少一次举手机动作','比手表更接近视线，字幕更易跟随','不含长文档排版、本地化项目、精确合同翻译',[5,4,4,4,5])
profile('caption','现场字幕',['C','S','C'],'把现场语音转为可见文字','对话字幕、讲座关键词','对听觉信息的视觉补充可在视线内完成','持续文字可能争夺注意；字号与视力适配必须实测','显示、定向拾音、语种支持与低延迟；须明确录音状态','无需在对话与手机间反复低头','手表屏幕难承接连续字幕','无显示形态无法交付可见字幕；不等于医疗助听设备',[5,4,4,4,5])
profile('vision','第一视角识别／辅助',['S','S','C'],'识别眼前对象并得到简短说明','识物、读标签、远程视野协助','眼镜视野输入天然匹配任务，无需另举摄像设备','按需启动相机；避免持续视频造成热量、耗电及旁人不适','可用视觉接口、摄像头对焦与视角覆盖；环境适用性验证','双手占用时收益明显','手表没有等价的第一视角采集','识别结果不应承担导航避障或诊断等未经验证的承诺',[5,4,4,3,5])
profile('capture','第一视角快拍',['S','S','C'],'按指令捕捉并保存当下画面','双手忙时拍照、短视频','第一视角与免手持就是核心价值','相机可见提示、头部稳定、佩戴与旁人接受度重要','相机与存储接口；画面预览或拍摄后确认','骑行停稳、烹饪等场景少举手机动作','手表拍摄取景与角度不等价','不覆盖专业曝光、镜头选择、精细构图和后期',[5,5,4,4,5])
profile('record','录音与速记',['A','A','C'],'主动录音、转录、保存与简短回听','边走边记一个想法','语音输入可完成快速捕捉；眼镜位置稳定','须有明确录音提示；持续录制会影响续航与社交接受度','录音／转录授权、可追溯保存、撤销和停止入口','比掏手机便捷，领夹录音器也有同类收益','拾音位置可能更合适，但须实测','长篇整理、多人会后审阅不属于眼镜完整闭环',[5,4,4,4,3])
profile('meeting','会议知识与协作',['C','C','C'],'采集、纠错、组织纪要并分发／检索','现场录音、会中短提示、会后一句摘要','采集适配眼镜，完整纪要管理与协作仍依赖大屏','会议中的录音可感知性、对话礼仪与长时续航有门槛','手机／云端处理、会议平台接入、说话人区分、授权与审阅','便于参与现场对话；纠错和文档核对仍需手机或电脑','优于抬腕录音，但不能替代文档工作台','只完成录音不算完成会议服务；线上会议已有原生音源',[3,4,3,3,4])
profile('navigation','地图与路线服务',['C','C','C'],'找地点、比较路线、规划、导航及处理偏航','已规划路线的下一转向与到达提示','执行期抬眼有优势，但路线比较与地图探索不是小卡片能替代','移动中只显示低密度提示；不得遮挡道路与路口观察','定位、地图接口、偏航与弱网处理；路线可先在手机设置','导航执行可能更自然，规划阶段仍更适合手机','抬眼较抬腕自然，但手表震动更私密且省视觉','步行／运动条件不同；驾车、复杂路况不作未经验证的使用推荐',[3,4,3,3,5])
profile('mountain','山峰／天体方位识别',['C','C','S'],'把当前视野与山峰／星空位置对应','看向目标获得名称和方位','正确空间配准时，叠加信息直接对应真实物体','户外亮度、夜间暗适应、视力矫正和抬头时长影响体验','可靠定位、罗盘校准、视场配准；空间模式需6DoF／适用追踪','不再需要举手机对准；短文字HUD仅部分实现','手表无法提供同等视野对应','没有空间配准的轻量显示只可显示方向，不能假装AR定位',[5,4,3,4,5])
profile('weather','天气与短信息',['A','A','C'],'查询当前／未来天气并接收短预警','出门前询问天气、短预警','输出可以用一句话或小卡片表达','低频、可关闭提示；避免持续占据视野','可靠天气来源、地区定位、预警优先级','免掏手机，复杂雷达仍需大屏','与手表接近，视线更直接但震动提醒更私密','专业气象图层、长时间雷达分析不属于本类',[5,5,4,4,2])
profile('dashboard','复杂图表与监测报告',['C','C','C'],'分析趋势、对照多指标、解释数据','异常提示或单个指标查询','摘要能读完，完整分析需要图表和上下文','长时间阅读图表会增加视觉负担','完整数据源、解释依据、手机／电脑复盘','摘要便捷，完整解读不优于手机','看单指标接近手表；多指标仍宜大屏','不能把摘要当作完成整个分析服务',[3,3,3,3,2])
profile('health','生理传感与恢复',['C','C','C'],'采集生理数据、形成报告与持续管理','播报既有手表数据、提醒休息','显示端能轻量化，但眼镜不能默认替代腕上生理传感','不适合为了睡眠数据整夜佩戴日用眼镜','手表／戒指等有效传感器及数据授权；不做未验证生理测量','取数后可短提示，报告仍在手机消费','手表是数据源，眼镜是补充显示；不构成替代','无传感来源不能闭环，AI解释不是临床结论',[2,4,3,3,3])
profile('sleep','睡眠服务',['D','D','D'],'夜间可靠采集、睡眠评估与复盘','醒后听摘要；睡前播放音频另归音频类','日用智能眼镜的佩戴位置不适合默认作为整夜睡眠设备','侧卧压迫、掉落、充电和接触舒适度是核心阻碍','使用手表／戒指采集；不建议把眼镜作为整夜传感器','晨间摘要可移到眼镜，睡眠核心仍不闭环','无法自然替代适用的腕上／指上睡眠传感','专用医疗／睡眠硬件不在本研究基线内',[1,3,1,2,1])
profile('sport','运动记录与训练',['C','C','C'],'制定计划、可靠记录、执行、复盘和分享','组间计时、下一动作、配速与心率提示','执行中免低头有价值，但计划、传感和复盘不完整','汗液、跑跳稳定、视野与防护要求因项目而异','运动适配镜架、数据源、稳定交互；心率等需外部传感器','训练执行更方便，完整计划编辑仍在手机','抬眼有收益，但手表触觉和传感更可靠／直接','不把单项抬头指标提升为整App完全适合',[3,4,3,3,4])
profile('water','潜水／水上专业运动',['D','D','D'],'在水下／水上可靠测量、提示并记录','岸上查看摘要','普通眼镜无法默认具备潜水深度、防水及可靠控制能力','水压、镜架掉落、湿手与救生设备兼容是硬限制','专用防护、认证与传感硬件；日用眼镜基线不满足','岸上回看无明显优势','不能替代潜水电脑或合适的防水运动手表','专用潜水面镜须独立评估，不能由普通AR等级推导',[1,1,1,1,1])
profile('habit','习惯与短提醒',['A','A','C'],'设置少量提醒、确认完成并查看今日状态','喝水提醒、到点提示、语音确认','少量状态和一两步操作可完成任务','提示频率受控；可静默确认与暂缓','提醒与任务同步接口；复杂规则可在手机设置','减少看手机引起的分心','接近手表；震动仍有无声优势','初始设置允许手机完成；复杂项目管理另归任务类',[5,5,4,4,2])
profile('task','任务／日程／执行辅助',['C','C','C'],'规划、拆分、编辑、调度、执行和回顾','下一步行动提示、口述新增任务','消费下一步适配；多任务冲突与项目结构仍需大屏','避免全天悬浮待办、过多通知与频繁语音','任务／日历接口、同步与撤销；复杂编辑需手机','当下执行更轻，规划仍更适合手机','短提醒相近，眼镜可附少量上下文','不能因可语音新增就认为项目管理已闭环',[3,4,4,3,3])
profile('focus','专注／屏幕限制',['C','C','C'],'设定限制、执行阻断、观察效果并调整','专注计时、分心前提醒','眼镜可提示，但真正阻断手机应用依赖手机系统权限','眼镜新增通知可能反而破坏专注','手机端屏幕时间权限、可关闭提示、规则同步','可减少手机操作，也可能增加新分心源','与手表计时接近，不能替代系统控制','没有系统阻断能力时只能是提醒服务',[3,4,4,2,2])
profile('journal','日记／情绪与反思',['C','C','C'],'私密记录、修订、回顾与反思','即时口述情绪、短问答','快速记录适配，长篇表达和私密回看不完整','公共场合说隐私、被旁人听见、录音状态影响信任','私密输入、可删除／修订、手机整理与回看','瞬时记录更方便，深度反思仍宜安静大屏','比手表输入丰富，但不替代私密阅读','虚拟宠物陪伴含视觉互动时也不能完全语音化',[3,4,3,3,3])
profile('nutrition','饮食／营养管理',['C','C','C'],'估算或录入饮食、纠错、跟踪和调整目标','第一视角记录餐食、口述份量','拍照动作适配，但份量／配料纠错与长期目标仍需操作','用餐礼仪、拍摄角度与相机可见提示影响接受度','食物识别接口、可纠正估计、目标与健康数据同步','记录入口可能更快，营养核对仍需手机','比手表方便拍摄，但不能独立保证营养估计正确','食物照片不能保证准确热量，不作医疗饮食建议',[3,4,3,3,4])
profile('education','综合课程／学习',['C','C','C'],'讲解、阅读、作答、纠错和复习','口述练习、短卡片复习、看题提示','听说部分可完成，读写、公式和长题仍需视觉工作区','长时近眼文字、课堂录音与持续对话需要控制','课程内容与进度接口，读写／作业回到大屏','可增加情境学习，无法替代完整课程操作','比手表可表达更多，仍受文字密度限制','口语专项可升至完全适合；完整课程不随之升级',[3,3,3,3,3])
profile('reading','长阅读／网页消费',['D','D','C'],'持续阅读、翻页、定位、批注与回顾','一句摘要或语音朗读','完整服务依赖持续文字与导航，音频替代改变了消费形式','长时间阅读、视力适配、字号和姿势必须实测','空间AR需足够清晰的虚拟页面和舒适的短时坐姿使用','轻量显示不优于手机／电子书；空间AR可条件实现','比手表屏幕大不等于适合长阅读','朗读服务另归音频，不把摘要算完整读书',[1,2,2,2,1])
profile('video','视频／短剧消费',['D','D','C'],'连续观看完整视频并控制播放','空间AR中坐姿观影','轻量HUD无法默认提供满意画面与沉浸；空间大屏有条件','长时佩戴、视听同步、发热、清晰度与遮光影响体验','空间大屏、DRM和内容授权、稳定连接与舒适佩戴','空间观影可大于手机，但户外轻量眼镜不等价','比手表适合视频不构成日常眼镜适配理由','不把通知、片段预览或剧情摘要算完整观影',[1,2,2,2,1])
profile('creative','精细视觉创作',['D','D','C'],'构图、编辑、精修、对照和导出','语音发起创作、查看生成结果','发起生成不是完成创作；细节控制依赖精准指向与画布','持续凝视与反复举手易累；色彩和空间分辨率受设备影响','空间AR需鼠标／键盘或可靠控制器、足够分辨率与色彩','手机触摸更直接；专业场景电脑更好','手表本就不适合；眼镜并非因此适合','设计、代码、视频精修等不能凭AI提示一键替代审核',[1,2,2,2,2])
profile('camera_pro','专业摄影／视频',['D','D','D'],'选择镜头、曝光、对焦、构图与审片','遥控快门、提示光线或第一视角快拍','眼镜相机不等同手机专业相机管线，改变设备也改变作品能力','镜头位置固定、头动、防抖与发热限制专业控制','需机型相机管线与专业控制权限；普通眼镜不具备等价能力','不能默认优于手机摄影；免手持快拍另归快拍','不与手表遥控快门混为一谈','更大的空间屏幕不补回缺失的镜头／曝光控制',[1,2,2,1,2])
profile('finance','财务管理／交易',['C','C','C'],'查看账户、录入核对、分析与必要确认','口述记一笔、简短预算提醒','记一笔很轻，核对账单、对账与交易确认仍需完整上下文','敏感金额播报、误识别与旁观者可见性影响体验','账户授权、强确认、可撤销录入；复杂操作转手机','快速录入可能更方便，核对更适合大屏','比手表易口述，私密提醒不一定更好','不将通知或语音下单当作完成金融决策',[3,3,3,2,2])
profile('shopping','购物／餐饮交易',['C','C','C'],'选品、比较、定制、核价、付款与售后','复购固定商品、取餐提醒、看订单状态','确定意图的复购易代理；探索和售后依赖图文和凭据','公共场合说订单、低头取货与视线提示频率需控制','商户API或授权代理、价格库存、地址、显式确认和失败回退','固定复购可能更快，首次比较仍适合手机','比手表可承接更多上下文，但付款确认未必更快','扫码支付接入不代表小程序服务整体开放',[3,4,4,2,4])
profile('transport','出行／票务／预约',['C','C','C'],'查询比较、预订、身份验证、履约和变更','车到提醒、车牌、检票口、预约时间提示','执行状态可以抬眼消费；证件、选座、退改仍需完整操作','车站／街道中信息应简短；身份信息避免外显','服务商接口、身份核验、订单状态、变更与取消回退','执行期优于频繁掏手机，预订比较仍需手机','比手表可附地点上下文；可靠触觉仍有优势','眼前显示的码不等于可被外部扫码枪读取',[3,4,4,2,4])
profile('qr_present','对外出示二维码／证件',['D','D','D'],'让闸机／收银设备读取可验证凭据','眼镜只提醒该取出手机或实体证件','近眼显示只面向佩戴者，不能默认当作对外显示屏','为让机器读码而摘眼镜、转动镜片破坏体验','需独立外显屏／NFC及对应支付认证，超出普通基线','手机屏幕能直接出码，普通眼镜做不到','合适手表可对外亮码，优势明确','扫码收款码是相反的光路，不能据此推导可出示乘车码',[1,1,3,1,1])
profile('guide','现场导览',['C','S','C'],'在现场找到对象并获得对应讲解','看展品听讲解、下一站提示','内容与真实对象并置，边看边听完成导览核心','音量、馆内礼仪、眼动与相机限制影响体验','场馆内容、对象匹配或定位、短提示与音频；禁止拍摄区需无相机方案','不必在展品与手机介绍间切换','比手表更适合视觉对象对齐','预约购票与深度资料研究不属于现场导览核心',[5,4,4,3,5])
profile('home','家居控制',['A','A','C'],'查询并控制已配对设备的状态','开灯、调温、场景切换','短命令与结果反馈可完成操作','家中语音较自然；旁人休息与误唤醒需考虑','已配对设备、可调用控制接口、状态回执与本地失败处理','免找手机；对比音箱／耳机优势有限','与手表接近；眼镜可用第一视角指定对象但不能默认支持','复杂安装、监控回放与家庭网络管理仍属条件适合',[5,5,4,3,3])
profile('general_ai','通用AI／搜索助手',['C','C','C'],'问答、资料检索、核对来源、创作和多步操作','即时问一句、看物问答、短摘要','短问答适配；核对来源、文件分析和复杂任务不能全语音化','回答要短、可打断；视觉采集、延迟与热量需验证','可用服务接口、来源追溯、授权工具与回退','即时入口有收益，完整研究仍宜手机／电脑','比手表更接近环境输入，非纯聊天必然优势','不能将接口演示推导为原产品已原生支持眼镜',[3,4,3,3,4])
profile('infra','AI基础设施／开发平台',['D','D','C'],'配置、调试、部署、监控和管理服务','作为眼镜服务的后台，不是直接消费界面','接口能赋能眼镜，但开发者工作流仍需屏幕和键盘','配置密度与长时间调试不适合轻量显示','工程集成与电脑管理；空间AR仍需键鼠','后台价值高，前台迁移价值低','与手表一样不适合作为开发工作台','不把SDK／模型API当作现成消费者应用',[1,2,2,2,2])
profile('game','高频视觉／触控游戏',['D','D','C'],'持续操作、反馈、进度与完整玩法','空间AR可重新设计特定游戏','原有触屏玩法不能靠小卡片或语音等价迁移','频繁视线移动、头手动作和长时佩戴易累','需空间玩法与控制重做、内容授权；非原样迁移','普通触屏游戏手机更直接','手表本来也难完成，不提升眼镜评级','音频游戏、空间游戏可另立专案，不由类别默认判优',[1,2,2,2,2])
profile('unknown','资料不足的保守初筛',['C','C','C'],'待逐项核验核心服务','先核实产品功能和关键任务','名称／类别不足以判断完整消费闭环，暂不推荐进入S+或完全适合','佩戴时长、输入方式、视听负担均未验证','补充官方功能说明、目标硬件和用户任务测试','未形成可比结论','未形成可比结论','有条件适合为资料不足暂存位，不是正面适配结论',[2,2,2,2,2])
profile('dictation','跨应用语音输入',['C','C','C'],'选定目标应用与输入位置、口述、纠错并写入','眼镜拾音、口述草稿、简短改写','拾音适配，但将文字写入正确窗口并纠错还需要目标设备的系统输入权限','私密场合与长段口述的负担需要验证；不能一直对镜腿操作','主机端输入权限、焦点路由、可见纠错与撤销；不能假设桌面软件可直接装眼镜','眼镜是麦克风和触发入口，手机或电脑仍是输入目标','比手表更适合口述，但目标设备依赖不变','仅录下声音不等于已完成跨应用文字输入',[3,4,3,2,3])
profile('haptic','腕上触觉节拍',['D','D','D'],'通过手腕触觉感知节拍','可另提供听觉节拍，但并非同一消费体验','普通眼镜没有腕部触觉输出，不能等价消费原服务','若改为音频，会引入漏音与环境声掩盖；若加腕带则换成多设备方案','专用腕部触觉输出与同步，超出普通眼镜本身','手机振动或腕带能输出触觉，眼镜并不默认具备','手表的腕部触觉是核心能力，眼镜无法直接替代','音频节拍不是触觉节拍的等价替代',[1,2,3,1,1])
# Explicit mapping of the 154 curated applications' subtypes.
M={}
def group(key,s):
 for t in s.split('|'):M[t]=key
group('sport','滑雪记录|高尔夫|健身计划|力量训练|徒手训练|新手跑步|跑步教练|户外运动|温和运动指导|计步|运动社区')
group('water','潜水|冲浪|水上运动');group('habit','习惯养成|健康习惯|喝水习惯|倒数日|重复提醒|随手备忘')
group('audio','冥想|功能音频|睡眠与冥想|语音阅读|播客|腕上广播|腕上音频');group('health','压力监测|心率解释|恢复与AI健康教练|恢复与压力|运动恢复|运动数据同步');group('sleep','睡眠分析')
group('journal','情绪与日记|情绪记录|情绪日记|自我照护');group('nutrition','拍照记热量|热量记录|营养与体重|营养记录');group('navigation','徒步路线|路线规划|户外路线')
group('mountain','观星|星空识别|山峰识别');group('creative','远程桌面|三维雕刻|手机绘画|代码管理|代码编辑|移动终端|远程开发|图片编辑|照片编辑|文件管理|移动编程|采样制作|音乐创作|音乐制作|音乐处理')
group('reading','网络阅读|阅读|浏览器|腕上浏览器|原文语言学习|阅读记忆');group('dashboard','专业天气|天气可视化');group('weather','个性天气|腕上天气');group('video','短剧')
group('general_ai','本地AI');group('record','腕上录音|快速记录');group('finance','计算器|个人财务|共同记账|记账|财务管理|预算管理')
group('camera_pro','专业摄影|专业视频|复古摄影|夜景摄影|长曝光摄影');group('task','摄影光线|摄影计划|ADHD日程|任务与专注|任务管理|可视化日程|执行辅助|笔记|活动组织')
group('focus','专注|减少刷手机|屏幕时间管理');group('voice','AI口语|发音训练');group('education','AI学习|中文学习|数学学习|语言学习|语言练习|间隔记忆')
group('transport','旅行规划|航班追踪|行程管理');group('shopping','菜谱管理');group('creative','互动小组件|亲密社交|AI音乐');group('task','腕上通信|音乐练习');group('haptic','触觉节拍器')
assert all(a['subtype'] in M for a in B['catalog'] if a.get('curated'))
# Name-based rules deliberately avoid broad descriptive marketing paragraphs.
rules=[('sleep',r'autosleep|sleep cycle|sleepwatch|睡眠监测|睡眠分析'),('translate',r'google translate|itranslate|papago|同声传译|实时翻译|翻译器|翻译官'),('vision',r'be my eyes|seeing ai|picturethis|plant identifier|识别植物|形色|识花'),('caption',r'live captions|字幕眼镜'),('record',r'just press record|voice recorder|录音机'),('audio',r'podcast|pocket casts|overcast|audible|spotify|网易云音乐|喜马拉雅|蜻蜓fm|音乐播放器|有声书'),('sport',r'workout|fitbod|strava|runna|运动记录|跑步|健身计划|高尔夫'),('health',r'heartwatch|hrv|athlytic|bevel|stresswatch|压力监测|心率监测'),('nutrition',r'calorie|myfitnesspal|cronometer|热量|卡路里'),('navigation',r'alltrails|komoot|wikiloc|google maps|高德地图|百度地图|腾讯地图|导航'),('task',r'todoist|things 3|ticktick|滴答清单|待办|日程|任务管理'),('weather',r'weather|天气'),('creative',r'editor|photoshop|lightroom|procreate|视频剪辑|照片编辑|修图|编程|代码编辑'),('camera_pro',r'halide|blackmagic|kino|相机'),('focus',r'forest|opal|screenzen|番茄钟|专注'),('education',r'duolingo|anki|学英语|背单词|学习'),('general_ai',r'chatgpt|claude|gemini|perplexity|deepseek|豆包|元宝|千问'),('finance',r'budget|expense|记账|银行|证券|股票'),('shopping',r'京东|淘宝|拼多多|美团|购物|外卖'),('transport',r'flight|tripit|flighty|携程|12306|滴滴'),('video',r'netflix|reelshort|dramabox|短剧|视频播放器')]
catmap={'游戏':'game','音乐':'audio','图书':'reading','新闻':'reading','财务':'finance','购物':'shopping','摄影与录像':'creative','图形与设计':'creative','开发者工具':'creative','导航':'navigation','天气':'weather','教育':'education','健康健美':'health','体育':'sport','旅游':'transport','美食佳饮':'shopping','效率':'task','社交':'task','商务':'task','娱乐':'video'}
rows=[]
for a in B['catalog']:
 detailed=bool(a.get('curated'));pid=M[a['subtype']] if detailed else None;basis='既有应用资料逐项研判' if detailed else ''
 if not pid:
  text=' '.join(str(a.get(k) or '') for k in ['name','name_us'])
  for pk,pat in rules:
   if re.search(pat,text,re.I):pid=pk;basis='名称规则初筛';break
 if not pid:pid=catmap.get(a['category'],'unknown');basis='类别保守初筛' if pid!='unknown' else '资料不足暂存'
 rows.append(dict(id='app-'+str(a['id']),appid=str(a['id']),name=a['name'],ecosystem='iOS / watchOS',category=a['category'],subtype=a['subtype'],core=a.get('description') if detailed else '',profile=pid,detailed=detailed,evidence=basis,confidence='中：资料分析，未实测' if detailed else '低：须人工复核',source=a.get('app_url') or a.get('source_url') or '',source2=a.get('source_url') or '',status='未逐项核实原生眼镜版本／可用接口',business=a.get('business',''),downloads_low=a.get('downloads_low'),downloads_high=a.get('downloads_high'),revenue_low=a.get('revenue_low'),revenue_high=a.get('revenue_high'),metric_period=a.get('metric_period',''),metric_source=a.get('metric_source',''),arr=a.get('arr') or '',users=a.get('users') or '',watch=a.get('platform',''),ph_reviews='',product_type='消费应用',notes=''))
# Nuanced exceptions: preserve the entire service boundary.
for r in rows:
 if r['name']=='Drafts':r['profile']='task';r['notes']='Drafts的编辑与Actions属于核心能力；快速口述只是入口。';r['source2']='https://docs.getdrafts.com/actions/'
 if r['appid']=='1560604814':r['profile']='health';r['notes']='Grow包含健康数据与好友关心，不能用一次习惯打卡代表整体健康服务。'
 if r['appid']=='961390574':r['profile']='dashboard';r['notes']='CARROT还包含雷达与丰富天气可视化；一句天气问答不足以覆盖完整核心体验。'
 if r['appid']=='1501958576':r['profile']='dashboard'
 if r['appid']=='6480136315':r['profile']='creative';r['notes']='Suno 的歌曲生成可语音发起，但比较、编辑、权利与导出不宜仅在眼镜完成；听成品另归音频消费。'
 if r['appid']=='6805243227':r['profile']='haptic';r['notes']='核心是腕上触觉节拍，普通眼镜不提供等价腕部触觉；须单独验证硬件，不按音频服务替代。'
 if r['appid']=='357421934':r['notes']='PeakFinder 的完整视野对应依赖配准；仅有短文本显示时仍是有条件适合。'
 if r['appid']=='1033342465':r['notes']='主动录音和转录可形成消费闭环；长篇转录编辑仍可回手机，不把多人纪要协作算进本应用的简单录音核心。'
# Weixin examples: source confirms a mini-program channel; not a live appid/DAU census.
WX=[]
def wx(name,cat,pid,core,source,task='',notes=''):
 WX.append(dict(id='wx-'+str(len(WX)+1),appid='',name=name,ecosystem='微信小程序',category=cat,subtype=cat,core=core,profile=pid,detailed=True,evidence='官网／官方材料确认小程序渠道',confidence='中：渠道有证据，未端内实测',source=source,source2='',status='小程序渠道有公开证据；眼镜运行／业务接口待厂商授权核验',business='商户交易／服务收费，详见官方',downloads_low=None,downloads_high=None,revenue_low=None,revenue_high=None,metric_period='',metric_source='',arr='',users='',watch='',ph_reviews='',product_type='小程序服务',notes=notes,task_override=task))
wx('顺丰速运＋','快递物流','shopping','查件、预约寄件、填写地址与物品信息','https://www.sf-express.com/chn/sc/individual/terms','查物流、口述寄件意图','有结构化服务接口时可缩短下单；地址、物品和费用仍须核对。')
wx('顺丰国际','快递物流','shopping','国际寄件、查运单、运费与服务说明','https://www.sf-international.com/sg/sc/','查件、寄件准备清单','国际申报内容与限制需要完整页面，不能只靠短对话。')
wx('铁路12306','出行票务','transport','行程相关查询、账号绑定及通知服务','https://www.12306.cn/mormhweb/zxdtzz/201712/t20171226_392317.html','车次、检票时间、变更通知','来源是历史官方说明，2026年具体小程序可办范围未端内核验，不承诺完整购票与退改。')
wx('腾讯乘车码','公共交通','qr_present','生成并向闸机出示乘车二维码','https://test-wlx.tenpay.com/agreement/ccm_agreement.shtml','到站／换乘提醒另作服务','近眼显示不能直接向闸机亮码；扫描商户收款码是另一种能力。')
wx('腾讯地图','地图位置','navigation','地点查询、地图与路线服务','https://static.www.tencent.com/attachments/ssv/2025/tencent-ssv-report-2024.pdf','下一路口、附近服务点')
wx('携程旅行','出行票务','transport','比较预订酒店交通、管理旅行订单','https://contents.ctrip.com/activitysetupapp/mkt/index/agreement202311','航班／入住提醒、已有订单查询')
wx('星巴克','餐饮点单','shopping','门店选购、饮品定制、啡快取餐与会员','https://www.starbucks.com.cn/help/msr/','固定咖啡复购、取餐号提示')
wx('瑞幸咖啡','餐饮点单','shopping','找店、点单、定制、支付与取餐','https://luckincoffee.co/about?type=brand','复购常点饮品、取餐提醒')
wx('喜茶GO','餐饮点单','shopping','点单、饮品定制、外卖与卡券','https://static.heytea.com/taro_trial/v1/html/html_20251113_363226.html','确定配方复购、取餐提醒')
wx('霸王茶姬','餐饮点单','shopping','点餐、门店与会员权益服务','https://static.chagee.com/cdn-tools-transfer/chagee-fc-app-cn/privacy.html','复购与取餐进度')
wx('麦当劳','餐饮点单','shopping','点餐、到店取餐、麦乐送及会员服务','https://www.mcdonalds.com.cn/page/offical-channels?use-olympus-account=1','固定套餐复购、取餐提醒','官网存在多个相关服务入口，本库按品牌服务计一条，未按入口数扩充样本。')
wx('京东购物','电商购物','shopping','商品比较、下单、配送与售后','https://glb.jd.com/','已有订单物流、常用品复购','官网确认京东购物小程序；不据旧页面认定“发现—购物”入口仍保留。')
wx('IKEA宜家家居','电商购物','shopping','家居商品浏览、购买和会员服务','https://www.ikea.cn/cn/zh/customer-service/privacy-policy/','商品信息查询、已有订单状态','家具比较与空间决策不宜小屏；AR摆放是独立需验证的场景。')
wx('IKEA宜家点餐','餐饮点单','shopping','餐品选购和门店点餐','https://www.ikea.cn/cn/zh/customer-service/privacy-policy/','固定餐品复购')
wx('宜家门店助手','到店服务','shopping','门店购物辅助与服务','https://www.ikea.cn/cn/zh/customer-service/privacy-policy/','到店商品位置／服务提醒','公开政策确认入口；具体在架功能与接口待核验，不假设支持眼镜定位。')
wx('宜家会员停车','停车服务','qr_present','会员停车权益和停车相关服务','https://www.ikea.cn/cn/zh/customer-service/privacy-policy/','停车时长、缴费提醒','若凭车牌自动识别可改走后台服务；若要求对外亮码，普通眼镜不合适。')
wx('迪卡侬Decathlon','电商购物','shopping','运动商品选购及会员服务','https://static-econnected.decathlon.com.cn/econnected/privacy.html','店内商品问答、已有订单查询')
wx('国家博物馆','文化导览','guide','现场／线上展览信息和特色讲解','https://www.chnmuseum.cn/cg/dlfw/zhdl/','眼前展品讲解、参观路线','评级针对现场导览核心；票务预约另归预订流程，展品识别接口未验证。')
wx('国家博物馆官方预约','出行票务','transport','选择参观时段、实名预约与信息核验','https://wapticket.chnmuseum.cn/xc/','预约时间、入馆提醒','按功能入口区分导览与预约，未核实独立appid，不声称两者是独立小程序。')
wx('故宫博物院','出行票务','transport','实名预约购票与入院信息','https://www.beijing.gov.cn/fwcj/calendar/bwgzl/69f1cbdf969fd5506cdb5bd7.html','入院时段与参观提示')
wx('北京博物馆云','文化服务','transport','查询展览与社教活动并预约','https://www.beijing.gov.cn/renwen/zt/2022gjbwgrv/xwhfw/202205/t20220517_2712670.html','附近展览、预约提醒','公开资料可确认历史上线；目前逐项内容和接口待核验。')
wx('圆明园博物馆预约','出行票务','transport','正觉寺博物馆预约订票','https://www.yuanmingyuanpark.cn/xw/202512/t20251201_4795035.html','预约与入园提醒')
wx('京通','政务民生','transport','政务服务及景区购票等综合服务','https://www.beijing.gov.cn/fuwu/bmfw/sy/jrts/202512/t20251202_4315958.html','办事进度、预约提醒','综合服务不能由其中一个简单事项代表；身份和材料核验仍需完整操作。')
wx('随申办市民云','政务民生','transport','上海市民教育就业生活及政务服务','https://www.shanghai.gov.cn/nw17239/20260828/14220cf4543a4dfaa552690837e44f51.html','办事进度和时限提示')
wx('粤省事','政务民生','transport','实名政务事项查询与办理','https://www.digitalgd.com.cn/szgd/yss/ywly_yss.shtml','材料准备、预约和办理进度','2026年部分微信人脸认证渠道曾调整，具体事项须当前核验；不承诺所有事务均可眼镜办理。')
wx('电子社保卡','政务民生','qr_present','领用电子凭证及社保相关服务','https://www.12333.gov.cn/rsbggfwwt/api/itemLibrary/category/getBasicInfosKstb?basicInfosId=179f541be071d40a3db842c4e86b9906&page=2','社保事项提醒、凭证准备','评级针对对外出示凭证；后台查询与办事仍是有条件适合。')
wx('国务院客户端','政务民生','transport','政策资讯与便民服务入口','https://www.suizhou.gov.cn/yijianshi/shebao/shebaoka/','政策短答、办事提醒')
wx('12315','投诉维权','transport','提交投诉举报、材料与进度查询','https://sgj.nc.gov.cn/ncsgj/gkzwxx/202309/b04e1057c49140dbb829b0f5070d449d.shtml','口述记录事实、进度通知','证据审核、诉求表述和正式提交仍需完整检查。')
wx('金山文档','文档协作','creative','编辑、共享并协作处理文档表格','https://www.kdocs.cn/newDownload','语音记要、查一句已有内容')
wx('问卷星','表单调研','creative','设计问卷、发放、填写与统计分析','https://www.wjx.cn/Help/Help.aspx?h=1&helpid=617','填写极短口述表单、问卷提醒','填写一个短表单不能代表完成问卷设计与数据分析。')
wx('接龙','群协作','task','创建接龙、问卷和报名表并收集回复','https://www.jielong.top/','口述报名、查看少量待办')
wx('接龙管家','群协作','task','发布、参与接龙、打卡签到并管理','https://www.jielong.com/logs','报名和签到提示')
wx('腾讯问卷／投票评选','表单调研','creative','调查、表单、投票与结果分析','https://cloud.tencent.cn/document/product/1304/49110','短投票或结果摘要','按官方产品动态记录入口演变，未把历史腾讯投票当作新独立产品。')
wx('小翼管家','家居服务','task','家庭设备、网络、安全和看家等管理','https://www.chinatelecom.com.cn/ct/news/gdxw/168249.html','已配对灯具／设备控制、告警摘要','简单控制任务可完全适合；本服务还包含网络管理和监控回看，整体保留有条件适合。官方3亿是App注册用户，不能当小程序MAU。')
wx('移动来电管家','通信服务','task','来电相关信息和服务管理','https://yyxx.10086.cn/protocol/privacy.html','简短来电摘要、管理提醒','政策确认微信小程序入口，具体语音与眼镜接入功能未验证。')
rows+=WX
# Public Product Hunt category listings. Keep community evidence separate from installed users/revenue.
catconfig={'meetings':('会议纪要','meeting'),'chatbots':('通用AI','general_ai'),'agents':('AI代理','general_ai'),'dictation':('语音输入','record'),'translation':('翻译本地化','creative'),'language':('语言学习','education'),'tts':('语音生成','infra'),'coding':('AI编程','creative'),'presentations':('演示创作','creative'),'media':('生成媒体','creative'),'search':('搜索知识','general_ai')}
infra={'ElevenLabs','Deepgram','Whisper by OpenAI','Cartesia Sonic','Vapi','Composio','exa.ai','Typesense','Algolia','Meilisearch','Milvus','Image Object Removal API','Stable Diffusion','Stable Diffusion XL','Nano Banana 2','Gemini 3.8 text-to-speech models','BuildShip','YourGPT'}
nonai={'Bbedit','JetBrains','Zed','DuckDuckGo','Poedit','Govar – English speaking app','Flalingo','Pitch','Premast','UPDF','Jira','Clipchamp'}
voice={'Fluently: AI English coach','Univerbal','Five Phrases','izTalk'}
reader={'Matter','Audioread (formerly Audiblogs)'}
seen={};PH=[];sources=[]
for slug,(cat,pid0) in catconfig.items():
 s=(R/f'ph_{slug}.txt').read_text();url=re.search(r'\((https://www.producthunt.com/[^)]+)\)',s).group(1);sources.append(dict(name='Product Hunt · '+cat,url=url,date='2026-11-17',scope='公开分类页可见条目，非完整分类普查'))
 clean=re.sub(r'^L\d+: ?','',s,flags=re.M)
 blocks=re.findall(r'  \* 【\d+†Image: ([^†]+)†[^】]+】\s*\n\s*(.*?)(?=\n  \* 【|\n## |\Z)',clean,re.S)
 for name,block in blocks:
  if 'Promoted' in block[:150]:continue
  name=name.replace(' 👔','').strip();key=name.casefold()
  if key in seen:
   seen[key]['ph_categories'].append(cat);continue
  pid=pid0;typ='AI应用／AI相关工具'
  if name in infra:pid='infra';typ='基础设施／模型／开发接口'
  if name in nonai:typ='邻近产品，非纯AI应用'
  if name in voice:pid='voice'
  if name=='Google Translate' or name=='Lingvanex':pid='translate'
  if name=='TalkVisions':pid='general_ai'
  if name=='stagecaptions.io':pid='meeting'
  if name=='Lingvanex':pid='general_ai'
  if name in reader:pid='audio'
  if name in ['Voicenotes','HyNote AI']:pid='record'
  if slug=='dictation' or name in ['TalkTastic','Lispr']:pid='dictation'
  if name in ['Notion','Clipchamp','Bbedit','WhaleRead']:pid='creative'
  if name in ['Murf AI','Speechki ChatGPT Plugin: anything audio','Voicely','iStory']:pid='creative'
  if name in ['Limitless','Granola','Fathom','Krisp']:pid='meeting'
  if name in ['Me.bot','Fabric']:pid='journal'
  if name in ['Framer','Make','Hex','Happycapy','Supademo','STORI','Central (YC S24)','IONI','Command AI']:pid='creative'
  rating=re.search(r'(\d\.\d) \(【\d+†([^】]+reviews)】\)',block)
  rr=dict(id='ph-'+str(len(PH)+1),appid='',name=name,ecosystem='Web / Product Hunt',category=cat,subtype=cat,core=P[pid]['core'],profile=pid,detailed=True,evidence='Product Hunt公开分类页存在性与服务线索',confidence='中低：分类页分析，未实测',source=url,source2='',status='PH页面可见；当期可用性、眼镜版本与接口授权未逐项核验',business='未逐项核实当期定价',downloads_low=None,downloads_high=None,revenue_low=None,revenue_high=None,metric_period='采集于2026-11-17',metric_source='Product Hunt社区评价',arr='',users='',watch='',ph_reviews=(rating.group(1)+' / '+rating.group(2)) if rating else '',product_type=typ,notes='PH分类可能混入通用软件和开发组件；已单独标出。评级是分析判断，不是官方认证。',ph_categories=[cat])
  if name=='stagecaptions.io':rr['core']='活动团队接入音源、生成字幕并向现场屏幕、直播和个人设备分发';rr['source2']='https://stagecaptions.io/terms';rr['notes']='眼镜可作为观众字幕消费端，任务潜力S+；活动制作与分发工作台整体仍有条件。'
  if name=='TalkVisions':rr['notes']='PH提供的功能线索不足以确认字幕工作流；暂保留条件适合，不凭名称给S+。'
  if name=='Lingvanex':rr['source2']='https://lingvanex.com/products/mobile-translator/';rr['notes']='包含文字、语音、图像及文件翻译；即时对话任务有S+潜力，完整多格式翻译整体有条件。'
  seen[key]=rr;PH.append(rr)
rows+=PH
taskgrades={'navigation':'S','sport':'S','transport':'A','shopping':'A','guide':'S','vision':'S','translate':'S','caption':'S','capture':'S','record':'A','voice':'A','habit':'A','weather':'A','health':'C','dashboard':'C','journal':'A','nutrition':'C','task':'A','focus':'C','general_ai':'C','dictation':'C','audio':'A','haptic':'D','water':'D','sleep':'C','qr_present':'D','reading':'C','video':'D','creative':'C','camera_pro':'C','education':'A','finance':'A','infra':'D','meeting':'C','mountain':'S','game':'D','unknown':'C','home':'A'}
for key,p in P.items():p['task_grade']=taskgrades.get(key,'C')
# Output data: full CSV and compact offline dashboard data.
labels={'S':'S+适合（更好的体验）','A':'完全适合','C':'有条件适合','D':'不合适'}
cols=['id','name','ecosystem','category','subtype','evidence','confidence','product_type','核心服务','音频摄像眼镜评级','轻量显示眼镜评级','空间AR眼镜评级','轻量任务潜力','适合眼镜任务','交互分析','佩戴人因','条件','对比手机','对比手表','不能完成的部分','status','business','downloads_low','downloads_high','revenue_low','revenue_high','metric_period','metric_source','arr','users','ph_reviews','source','source2','notes']
def flat(r):
 p=P[r['profile']];z={k:r.get(k,'') for k in cols};z.update({'核心服务':r.get('core') or p['core'],'音频摄像眼镜评级':labels[p['grades'][0]],'轻量显示眼镜评级':labels[p['grades'][1]],'空间AR眼镜评级':labels[p['grades'][2]],'轻量任务潜力':labels[p['task_grade']],'适合眼镜任务':r.get('task_override') or p['task'],'交互分析':p['why'],'佩戴人因':p['human'],'条件':p['condition'],'对比手机':p['phone'],'对比手表':p['watch'],'不能完成的部分':p['limits']});return {k:("'"+v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v) for k,v in z.items()}
def writecsv(name,data):
 with (O/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(flat(r) for r in data)
writecsv('智能眼镜适配_全部应用初筛.csv',[r for r in rows if r['ecosystem']=='iOS / watchOS'])
writecsv('智能眼镜适配_重点应用评估.csv',[r for r in rows if r['ecosystem']=='iOS / watchOS' and r['detailed']])
writecsv('智能眼镜适配_微信小程序.csv',WX);writecsv('智能眼镜适配_Web与PH服务.csv',PH)
meta=dict(date='2026-11-17',apps=len(B['catalog']),curated=154,weixin=len(WX),ph=len(PH),profiles=len(P),grades=labels,assumption='可与身旁手机配对作为联网和计算后台；首次账号设置允许手机完成；消费任务中频繁回手机则不能评为完全适合。没有假设所有眼镜都有摄像头、显示、6DoF、腕上生理传感或第三方运行时。',scope='全量既有应用规则初筛＋154项重点应用资料研判＋微信服务入口样本＋PH公开分类页可见产品样本；不是全生态普查或硬件实测。')
(R/'dashboard_data.json').write_text(json.dumps(dict(meta=meta,profiles=P,rows=rows,sources=sources),ensure_ascii=False))
print(json.dumps(meta,ensure_ascii=False));print('PH type counts',collections.Counter(r['product_type'] for r in PH));print('grades detailed HUD',collections.Counter(P[r['profile']]['grades'][1] for r in rows if r['detailed']));print('sources',len(sources))
