#!/usr/bin/env python3
import argparse,json,hashlib,html
from pathlib import Path

def render(data):
    ds=data.get('dishes',[])
    if not isinstance(ds,list) or not ds: raise ValueError('至少需要一道菜')
    for d in ds:
        if not isinstance(d.get('name'),str) or not d['name'].strip() or not d.get('ingredients') or not d.get('steps'): raise ValueError('每道菜须有名称、食材、步骤')
        for i in d['ingredients']:
            if not isinstance(i.get('name'),str) or not i['name'].strip(): raise ValueError('食材名称不能为空')
            q=i.get('quantity','适量')
            if isinstance(q,(int,float)) and (isinstance(q,bool) or q<0): raise ValueError('食材数量无效')
    raw=json.dumps(data,ensure_ascii=False,allow_nan=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    key=hashlib.sha256(raw.encode()).hexdigest()[:20]
    t=(Path(__file__).resolve().parents[1]/'assets/menu-template.html').read_text(encoding='utf-8')
    return t.replace('@@TITLE@@',html.escape(str(data.get('title','今日爱心备餐菜单')))).replace('@@KEY@@',key).replace('@@DATA@@',raw)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args();a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(render(json.loads(a.input.read_text(encoding='utf-8-sig'))),encoding='utf-8');print(a.output)
