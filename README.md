# 苏州每日成交 · 内容包

App「苏州每日成交」(com.meng.suzhoudeals) 的联网更新内容包，经 jsDelivr CDN 分发。

## 更新流程
1. 改 `index.html` 里 `DEAL_DATA` 数据对象（每日滚动近30日、周度近8周、月度与热门小区）
2. `manifest.json` 的 `version` +1，`versionName` 更新
3. `git commit && git push`，手机打开 App 自动拉新版

## 数据口径
- 源头：苏州市房地产市场和交易管理中心网签公开信息（市区六区）
- 每日：房天下苏州网签日报；周/月：安易胜楼市数据汇总
- 双口径并列标注不混用；抓不到标待更新，不编造
