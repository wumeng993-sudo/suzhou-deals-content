#!/usr/bin/env python3
"""苏州官方即时成交：二手 clf + 新房 spf（均http）+ 房哨兵，输出JSON"""
import re, html, json, urllib.request
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(req,timeout=20).read().decode('utf-8',errors='ignore')
def text(s):
    t=re.sub(r'<script.*?</script>','',s,flags=re.S)
    t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
out={}
try:
    t=text(get('http://clf.zfcjj.suzhou.gov.cn/xsinfo.aspx'))
    m=re.search(r'即时成交信息【([\d-]+)】(.*?)2007',t)
    out['official_clf_used']={'date':m.group(1),'text':m.group(2).strip()[:600]} if m else {'error':'parse fail'}
except Exception as e:
    out['official_clf_used']={'error':str(e)}
try:
    t=text(get('http://spf.szfcweb.com/szfcweb/DataSerach/XSFWINFO.aspx'))
    out['official_spf_new']={'text':t[:600]}
except Exception as e:
    out['official_spf_new']={'error':str(e)}
try:
    out['sentinel']=json.loads(get('https://api.housingsentinel.cn/api/v1/cities/suzhou/card'))
except Exception as e:
    out['sentinel']={'error':str(e)}
print(json.dumps(out,ensure_ascii=False,indent=1))
