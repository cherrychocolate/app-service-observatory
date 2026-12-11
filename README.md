# 应用服务需求研究

覆盖全部既有iOS/watchOS研究，以及微信小程序、小游戏和Web产品。默认首页仅展开服务筛选，分析折叠；主要眼镜评估对象为600×800全彩、30°FOV＋类似肌电手环控制器。客观需求证据独立呈现。

- 稳定页面（已验证可访问）：https://cherrychocolate.github.io/app-service-observatory/
- 小程序研究：https://cherrychocolate.github.io/app-service-observatory/微信小程序_生态全景与持续榜单.html
- 每轮新增、榜单变化与付费证据：https://cherrychocolate.github.io/app-service-observatory/每周更新.html
- 历史版本：在线versions.html；每版数据在docs/releases/；全站历史由Git标签追溯。
- 更新：每周五09:00（Asia/Taipei）由当前Codex会话的定时研究任务执行。

## 更新和版本管理

1. 以`docs/latest.json`为前版，更新`work/weekly_research/round.json`的version/date/previous_version与经过核查的items；按版本新建raw目录。检查`work/weekly_research/source_registry.json`中的公开来源，保存本次原文与访问状态。不能绕过登录、付费或反爬限制。
2. 修改本轮新增证据与服务功能，保留原统计期间。`weekly_research/update.py`当前仅对引力公开HTML中的rank-initial-state榜单进行确定性解析；其他来源需研究核验，不能宣称全自动数据库接入。
3. `python3 scripts/release.py --version vYYYY.MM.DD.N --notes '具体新增、变化、限制与失败来源'`
4. 检查页面、数据覆盖、筛选与导出；确认无凭据、私人文件或本地路径进入发布内容。
5. `git add . && git commit`；创建同名Git标签；正常推送main和该标签，再运行`python3 scripts/publish.py`更新gh-pages。禁止force push、删除旧版本、改写历史。
6. GitHub Pages使用gh-pages分支根目录；内容由main的docs目录通过`git subtree push --prefix docs origin gh-pages`发布，推送后检查部署结果并访问稳定链接；部署失败时报告失败，不宣称已上线。

已发布版本不可覆盖。每周无新榜单时记录“来源未更新”与核查状态，不把旧MAU改成本周。没有确认具体榜期时不计算周增幅。用户量、付费人数、收入、GMV、价格分列，禁止凭流量估算收入。

## 证据与边界

全部条目覆盖不等于逐项实测。量化榜单、官网渠道、开发者自述、开源源码分别标记。源码存在不证明在架。类别初筛不代表已实现眼镜服务闭环。官方/品牌与个人开发者身份未核实时不推定。

第三方数据保留来源和期间，未获得第三方内容的再许可；研究整理不代表对来源图片、商标或底层数据库拥有权利。本站不分发私人账号与认证信息。

## 首次部署历史（2026-12-03）

GitHub Pages使用gh-pages根目录。经用户确认旧博客域名已停用，已从账号站点移除`blog.cherrychocolate.wang`，项目恢复默认HTTPS地址。已验证首页正常呈现v2026.12.03.1，全彩600×800／30°＋控制器为默认对象，生态分析默认折叠；小程序全景、versions.html和latest.json均返回HTTP 200，在线版本与本地一致。每周更新继续使用稳定github.io链接，并在发布后验证版本。

部署修复只改变域名配置与说明，不覆盖v2026.12.03.1的数据快照或版本标签。

## 每轮变更展示

每周更新页按版本读取不可覆盖的changes.json，列新增、补证、榜单进退与位置变化；初次基线、同日复核与相邻榜期分开。榜单原始公开字段包括AppID、发行商和stat_datetime，周起止日取页面选择器。发行商不能当作独立研发身份。不同机构、不同榜种和窗口不合成增长率。

开发者产品记录developer/source_date/usage_evidence/monetization/payment_verdict/historical等字段；定价、广告、混合收入与用户直接付费分别呈现。旧案例的日期不改成本轮，标为历史。未取得付费人数或实付规模时，高付费意愿保持未证实。新版档案同时保存round.json和changes.json；每轮仍需研究和核验，不能只重复构建。

## 2026-12-11研究与排序

新增10月非游戏完整TOP100，小游戏日／周榜保留真实期间。商业化排序按证据分层；MAU取每个产品最新月度，不取历史峰值；畅销取每种周期最新一期。11项新开发者案例及点点合数新周收入纳入本轮；广告收入、标价、赠码均不等同实际付费人数。QuestMobile原报告本轮恢复访问，行业数单列，不拼接月狐监测。
