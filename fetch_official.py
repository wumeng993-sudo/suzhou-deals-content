#!/usr/bin/env python3
"""抓苏州官方二手房即时成交（住建局/交易管理中心，http）+ 房哨兵，输出JSON"""
import re, html, json, urllib.request
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(req,timeout=20).read().decode('utf-8',errors='ignore')
out={}
try:
    s=get('http://clf.zfcjj.suzhou.gov.cn/xsinfo.aspx')
    t=re.sub(r'<script.*?</script>','',s,flags=re.S)
    t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    m=re.search(r'即时成交信息【([\d-]+)】(.*?)2007',t)
    out['official_clf']={'date':m.group(1),'text':m.group(2).strip()[:600]} if m else {'error':'parse fail'}
except Exception as e:
    out['official_clf']={'error':str(e)}
try:
    out['sentinel']=json.loads(get('https://api.housingsentinel.cn/api/v1/cities/suzhou/card'))
except Exception as e:
    out['sentinel']={'error':str(e)}
print(json.dumps(out,ensure_ascii=False,indent=1))
