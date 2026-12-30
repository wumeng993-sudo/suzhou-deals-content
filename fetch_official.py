#!/usr/bin/env python3
"""苏州官方即时成交：二手 clf + 新房 spf（均http）+ 房哨兵，输出JSON"""
import re, html, json, urllib.request, http.cookiejar
from urllib.parse import urlparse
def get(url):
    cj=http.cookiejar.CookieJar()
    op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    for _ in range(5):
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        raw=op.open(req,timeout=20).read().decode('utf-8',errors='ignore')
        m=re.search(r'v=v\+"(\d+)"',raw)
        if not m or len(raw)>2000:
            return raw
        # clf 站点 JS Cookie 校验：把后缀追加到 __hs_cc_cookie_ 后重载
        existing=next((c.value for c in cj if 'hs_cc' in c.name),'')
        host=urlparse(url).hostname
        cj.set_cookie(http.cookiejar.Cookie(version=0,name='__hs_cc_cookie_',value=existing+m.group(1),port=None,port_specified=False,domain=host,domain_specified=True,domain_initial_dot=False,path='/',path_specified=True,secure=False,expires=None,discard=True,comment=None,comment_url=None,rest={},rfc2109=False))
    return raw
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
