from pathlib import Path
from math import sin,cos,pi
import random
folder=Path(__file__).parent
art=folder/'art'
def path(d,c,stroke='none',width=1,extra=''):
 return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ellipse(x,y,rx,ry,c,extra=''):
 return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def group(s,t):
 return '<g transform="'+t+'">'+s+'</g>'
brown='#8d3f1a';dark='#59280f';light='#ffdc8a';gold='#d97a24';glow='#ffe8ad'
def vector(id,body,v='0 0 300 178'):
 defs=''
 for i,n in enumerate([['#ffce68','#e0922b','#ab4d13','#793311'],['#fff0b6','#ffcb61','#e0771c','#9f4210'],['#ffdc86','#d27e28','#903c12','#6c2a0b'],['#fff2c8','#ffe2a3','#ffc175','#eba153']]):
  defs+=f'<linearGradient id="{id}g{i}" x1=".3" y1="0" x2=".6" y2="1">'+''.join(f'<stop offset="{p}" stop-color="{color}"/>' for p,color in zip([0,.43,.8,1],n))+'</linearGradient>'
 s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v}" aria-hidden="true"><defs>{defs}</defs>'+body.replace('url(#g','url(#'+id+'g')+'</svg>'
 (art/(id+'.svg')).write_text(s,encoding='utf8')
def grain(x,y,rx,ry,num,seed,colors):
 r=random.Random(seed)
 out=''
 for i in range(num):
  a=r.random()*pi*2;rad=r.random()**.5
  tx=round(x+cos(a)*rx*rad,1);ty=round(y+sin(a)*ry*rad,1)
  out+=ellipse(tx,ty,round(r.uniform(.7,2.4),1),round(r.uniform(.55,1.4),1),r.choice(colors),f'transform="rotate({r.randrange(180)} {tx} {ty})" opacity="{round(r.uniform(.3,.85),2)}"')
 return out
shade=ellipse(155,146,101,9,'#7c411d','opacity=".14"')+ellipse(155,143,77,7,'#663817','opacity=".10"')
A=path('M43 102C39 68 80 27 146 27C206 23 255 51 255 97Q257 139 192 144C124 153 51 141 43 102Z','url(#g2)',brown,2)
A+=path('M45 93C44 50 110 19 174 29C230 36 259 68 251 97C232 126 152 138 90 122Q48 112 45 93Z','url(#g0)')
A+=grain(148,78,94,46,115,0,[brown,gold,light,glow])
A+=path('M66 110Q107 54 206 35C158 59 122 104 66 110Z','#733217')
A+=path('M69 107Q112 53 205 35C163 51 121 96 69 107Z','#f8dc97')
A+=path('M84 102Q130 61 184 43Q135 73 84 102',glow)
for j in range(5):
 x=118+j*20;y=105-j*10
 A+=group(path('M0 1Q6 -20 24 -25Q18 -9 0 1M0 3Q24 -6 34 3Q22 10 0 3','#ffd683'),f'translate({x} {y}) rotate(10)')
A+=path('M85 116Q162 108 232 41','none','#ffdfa2',2.8)
A+=path('M56 110Q88 145 202 132M61 99Q80 126 133 131','none','#ffbf57',1.7)
vector('B01',shade+group(A,'rotate(-5 150 88)'))
def lobe(m,n,a,s):
 data=path('M-28 -28Q-9 -47 27 -32Q34 -10 19 35Q1 46 -18 38Q-23 32 -28 -28Z','url(#g0)',brown,2.6)
 data+=path('M-25 -25Q-7 -40 23 -30L14 22Q-6 35 -17 26Z','url(#g1)')
 data+=path('M-25 -25Q-8 -35 24 -30M-23 -19Q-6 -28 24 -25M-20 -12Q-5 -18 19 -17M-17 17Q-5 22 18 15M-14 25Q-7 29 12 25','none',light,2)
 return group(data,f'translate({m} {n}) rotate({a}) scale({s})')
B=path('M39 132Q36 55 131 38Q234 21 261 110Q266 141 243 137Q212 92 161 106Q100 90 55 140Q37 149 39 132Z','url(#g1)',brown,3)
B+=lobe(63,110,-51,.55)+lobe(236,110,51,.55)+lobe(80,86,-39,.8)+lobe(219,86,39,.8)+lobe(106,69,-24,1)+lobe(194,69,24,1)
B+=path('M103 37Q148 12 195 38C193 63 175 114 156 122Q147 126 136 117C117 99 104 59 103 37Z','url(#g0)',brown,3)
B+=path('M110 40Q148 18 190 39Q185 77 153 106Q136 114 110 40Z','url(#g1)')
for i in range(9):
 w=39-i*3;y=40+i*8
 B+=path(f'M{149-w} {y}Q147 {y-14+i*2.7} {149+w} {y-1}','none',glow if i%2 else '#e88627',2.2)
B+=grain(149,61,37,26,31,1,[brown,gold,glow])
vector('B02',shade+group(B,'rotate(5 150 89)'))
C=path('M61 73C61 27 127 15 189 27Q251 40 236 111Q233 153 141 154Q59 154 61 73Z','url(#g2)',brown,2)
C+=ellipse(148,78,88,57,'url(#g0)')
def spiral(offset,c,w):
 points=[]
 for i in range(340):
  a=i/20;rad=3+.229*i
  points.append(('M' if i==0 else 'L')+str(round(150+rad*cos(a+.1),1))+' '+str(round(82+(rad+offset)*sin(a+.1)*.67,1)))
 return path(''.join(points),'none',c,w)
C+=spiral(0,dark,13)+spiral(0,'#8b410e',9)+spiral(-4,'#f7a540',4)
C+=grain(150,72,78,42,65,2,['#fff6da',glow,'#773917'])
C+=path('M76 124Q134 166 218 126','none','#d76e20',4)
vector('B03',shade+group(C,'rotate(-7 150 80)'))
D=path('M24 91Q25 48 158 45Q271 45 278 71Q292 128 169 131Q44 137 24 91Z','url(#g0)',brown,2.5)
D+=path('M31 86Q45 49 161 47Q260 43 275 70Q271 96 173 106Q70 118 31 86Z','url(#g1)')
D+=grain(149,78,113,28,107,4,[glow,'#e68020',brown])
for x in range(51,254,41):
 s=path('M0 3Q30 -6 45 48Q17 42 0 3Z',brown)+path('M4 4Q31 0 45 47Q28 25 4 4Z','#fff3c8')+path('M4 4L41 43Q19 35 4 4','#ffda86')
 D+=group(s,f'translate({x} {55-(x-51)/41})')
vector('B04',shade+group(D,'rotate(-19 150 88)'))
E=path('M45 107Q37 58 103 56Q133 31 178 48Q252 35 257 97Q255 132 181 137Q77 144 45 107Z','url(#g0)',brown,2)
E+=path('M61 116Q51 90 77 68Q108 43 126 69L180 60Q241 30 253 88Q250 114 177 113Q90 134 61 116Z','url(#g1)')
E+=path('M85 65C113 14 169 27 200 48C219 70 203 119 183 134Q161 149 135 139Q109 140 85 65Z','url(#g0)',brown,2)
E+=path('M90 65Q123 14 193 46Q213 73 185 110Q165 132 125 100Z','url(#g1)')
E+=path('M88 73Q124 22 198 53M104 97Q127 138 180 127','none','#ffe7a1',3)
r=random.Random(87)
for i in range(22):
 E+=group(path('M-2 -2L2 -3L3 2L-3 3Z','#fff9e6','#f4c475',.6),f'translate({r.randrange(112,190)} {r.randrange(54,90)}) rotate({r.randrange(100)})')
vector('B05',shade+group(E,'rotate(-10 150 90)'))
F=path('M52 122L49 63Q47 20 96 30Q127 5 153 27Q195 4 231 41L247 124L171 157Z','url(#g0)',brown,2)
for i in range(3):
 F+=group(path('M0 118V66Q-2 30 29 30Q67 28 80 60L84 129L43 142L41 78Q38 44 0 50Z','url(#g1)','#a74c19',1.2),f'translate({50+i*29} {-i*7})')
F+=path('M155 146L141 83Q131 41 178 39Q192 17 226 31Q259 41 248 86L248 131L176 156Z','url(#g0)',brown,2)
F+=path('M164 144L150 79Q144 51 183 47Q208 21 235 48Q246 57 240 85L239 126L176 146Z','url(#g3)','#ed9b40',2)
F+=grain(198,89,34,46,44,5,['#c78b50','#f6b552'])
F+=path('M181 88Q170 51 207 53C243 56 242 113 215 124Q184 135 174 103Q167 76 194 72Q220 67 215 101Q199 117 188 93','none','#a4686a',8)
vector('B06',shade+group(F,'rotate(-5 150 80)'))
