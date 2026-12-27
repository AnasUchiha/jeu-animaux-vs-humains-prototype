import json,sys,glob
import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','index.html')
s=open(F,encoding='utf-8').read()
i=s.index('const I18N=')+len('const I18N=')
obj,end=json.JSONDecoder().raw_decode(s,i)
L=['en','es','pt','ru','zh']
n=0
for f in sys.argv[1:]:
  for l in open(f,encoding='utf-8'):
    p=l.rstrip('\n').split('|')
    if len(p)!=6: 
      if l.strip(): print('BAD',f,l[:50])
      continue
    for j,lg in enumerate(L):
      if p[j+1]: obj[lg][p[0]]=p[j+1]
    n+=1
s=s[:i]+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+s[end:]
open(F,'w',encoding='utf-8').write(s)
print('merged',n,'entries; dict size',len(obj['en']))
