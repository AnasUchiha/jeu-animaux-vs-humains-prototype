"""Prépare la page de test : vérifie la syntaxe du jeu et écrit outils/t.html,
une copie de index.html qui expose les variables internes aux scripts de test."""
import os,re,subprocess
D=os.path.dirname(os.path.abspath(__file__));s=open(os.path.join(D,'..','index.html'),encoding='utf-8').read()
chk=os.path.join(D,'chk.js');open(chk,'w',encoding='utf-8').write('\n'.join(re.findall(r'<script>([\s\S]*?)</script>',s)))
subprocess.run(['node','--check',chk],check=True)
N='S HU HSPR SPR GX A W HN SFX SND MTR INS OPT AMB CHT CODES NVK FPSM BXT SLOT GQ LEVELS DM cv bk eatSty DTT NEK audioGraph mstep CRI CRK COU AFN AACC AFAM thumb FUS persist evYear ORC musDen musApp bkSong insS drS ins0 DRM'.split()
g=','.join(f'{n}:()=>{n}' for n in N)
h=("for(const [n,g] of Object.entries({"+g+"}))try{Object.defineProperty(window,n,{get:g,configurable:true})}catch(e){}"
"window.T={get S(){return S},update,render,SAVE,levelDef,setCUR:o=>CUR=o,start,cx,cy,X0,put,mkH,spawn,roofAmbush,draw,SPR,HSPR,get G(){return G},get INK(){return INK},MG,WN,ui,cell};")
k="setLang(OPT.lang||'fr');menu();";assert s.count(k)==1
open(os.path.join(D,'t.html'),'w',encoding='utf-8').write(s.replace(k,k+h));print('ok')
