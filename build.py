import re,base64,os
s=open('src/index.html',encoding='utf-8').read()
s=re.sub(r'@@([\w.]+)@@',lambda m:base64.b64encode(open('assets/'+m[1],'rb').read()).decode(),s)
os.makedirs('dist',exist_ok=True)
open('dist/index.html','w',encoding='utf-8').write(s)
open('dist/check.js','w',encoding='utf-8').write(s[s.rindex('<script>')+8:s.rindex('</script>')])
