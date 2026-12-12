import json,sys,os
here=os.path.dirname(os.path.abspath(__file__))
imgs=json.load(open(os.path.join(here,'imgs.json')))
t=open(os.path.join(here,'template.html'),encoding='utf-8').read()
out=t.replace('/*__IMG__*/',json.dumps(imgs))
open(os.path.join(here,'..','index.html'),'w',encoding='utf-8').write(out)
print('index.html',len(out)//1024,'KB')
