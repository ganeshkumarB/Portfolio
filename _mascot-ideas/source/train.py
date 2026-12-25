exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/kit2.py').read())
a_,b_2=8.3,4.9
pts=[(a_*math.sin(t),-b_2*math.cos(t)) for t in [i*2*pi/1440 for i in range(1441)]]; cum=[0]
for p,q in zip(pts,pts[1:]): cum.append(cum[-1]+math.hypot(q[0]-p[0],q[1]-p[1]))
LN=cum[-1]; print('LEN',LN)
def at(s):
    s%=LN; i=next(k for k,v in enumerate(cum) if v>=s); i=max(1,i); p,q=pts[i-1],pts[i]; return p[0],p[1],math.atan2(q[1]-p[1],q[0]-p[0])
E_=grp((0,.1,0)); lip(E_,0,0,-.02,10.6,'9ed27c',2.0,.34); wall(E_,0,0,10.1,-.4,-1.3,1,(.8,1.6),(-.1,.02),.8,.92); wall(E_,0,0,8.6,-.9,-2.6,1,(.9,1.7),(-.2,.1),.9,.85); wall(E_,0,0,5.8,-1.8,-4.0,1,(1,1.8),(-.4,.2),.9,.8); E_.scale=(1,.68,1)
for i in range(round(LN/.62)): x,y,r_=at(i*LN/round(LN/.62)); box(None,x,y,-.03,.24,1.55,.12,'WOODV',.03,(0,0,r_),0)
for o_ in (-.5,.5): tube(None,[(lambda x,y,r_:(x-o_*math.sin(r_),y+o_*math.cos(r_),.15))(*at(k*LN/72)) for k in range(72)],.055,'STEEL',True)
def car(s,c,trim,fn,who):
    x,y,r_=at(s); e=grp((x,y,.12),(0,0,r_)); [ (cyl(e,wx,wy,.22,.27,.14,'SLATE',.27,.03,(pi/2,0,0),0),cyl(e,wx,wy*1.10,.24,.10,.10,'GOLD',.10,.02,(pi/2,0,0),0)) for wx in (-1.35,1.35) for wy in (-.62,.62)]
    box(e,0,0,.42,4.35,1.95,.24,'WOODH',.06,**nb); box(e,0,-.95,.60,4.35,.10,.42,c,.04,**nb); box(e,0,.95,.60,4.35,.10,.42,c,.04,**nb); [box(e,q*2.15,0,.60,.10,1.95,.42,c,.04,**nb) for q in (-1,1)]; box(e,0,-1.01,.76,4.1,.03,.09,trim,.01,**nb); box(e,2.5,0,.45,.75,.18,.12,'SLATE',.03,**nb); fn(e)
    for m,mx,my in who: mas(m,mx,my,.66,-r_ if abs(r_)<9 else 0,1.22,e)
R4=((-1.45,.18),(-.48,-.35),(.52,.22),(1.5,-.30))
def W(names): return [(n,*p) for n,p in zip(names.split(),R4)]
car(0,'VIOL','PAPER',lambda e:None,W('flare_excited pixi_excited minty_celebrate chroma_excited'))
car(-5.5,'STEELB','PAPER',lambda e:None,W('zipp_happy bouncy_celebrate aqua_happy ember_happy'))
car(-11.0,'GRN2','PAPER',lambda e:None,W('byte_happy tally_idle orbit_idle nex_idle'))
car(-16.5,'YEL2','PAPER',lambda e:None,W('cloudy_excited shelly_idle wisy_think lumi_happy'))
car(5.5,'CORAL','PAPER',lambda e:None,W('glitch_idle chaos_excited prism_idle nova_celebrate'))
# engine
x,y,r_=at(11.0); e=grp((x,y,.12),(0,0,r_)); [cyl(e,wx,wy,.2,.36,.16,'SLATE',.36,.03,(pi/2,0,0),0) for wx in (-1.2,-.2,.85) for wy in (-.66,.66)]; box(e,-.1,0,.45,3.6,1.7,.3,'SLATE',.06,**nb); cyl(e,.65,0,.35,.72,2.0,'RED2',.72,.08,(0,pi/2,0),0); cyl(e,1.72,0,1.25,.60,.12,'GOLD',.60,.03,(0,pi/2,0),0); cyl(e,1.0,0,1.95,.20,.75,'SLATE',.32,.04,**nb); box(e,-1.05,0,.7,1.4,1.7,.75,'RED2',.08,**nb); [box(e,-1.05+q*.62,w_*.76,1.4,.12,.12,1.65,'WOODV',.02,**nb) for q in (-1,1) for w_ in (-1,1)]; box(e,-1.05,0,3.02,1.8,2.0,.16,'TILEB',.06,**nb)
for k in range(5): puff(None,x-.1-.55*k,y+1.0+.3*k,3.2+.62*k,.20+.07*k,'ffffff')
s2=open(H+'/set2.py').read(); exec(s2[s2.index('def char('):s2.index('def sunny(')])
char(e,(-1.05,0,1.42),(0,0,-r_),1.15,True)
# middle
trees(None,((-1.5,.9,0,1.8,0),(2.9,1.0,0,1.8,0),(-4.4,-.3,0,1.4,1),(4.3,-.5,0,1.4,1),(1.4,1.7,0,1.6,1),(-3.0,.6,0,1.3,1))); pond(None,.1,-.9,1.35); [clump(None,x,y,.02,1.2) for x,y in ((-2.2,-1.4),(2.4,-1.3),(-9.6,-1.3),(9.7,-1.2),(-4.2,-6.6),(4.4,-6.6))]; [bloom(None,x,y,.02,c_,1.6) for x,y,c_ in ((-2.7,-.8,'PINKX'),(2.0,-1.9,'YEL2'),(-3.4,-6.7,'CORAL'),(3.6,-6.75,'PAPER'),(5.4,-6.1,'PINKX'))]
sun(2.7,(1,.92,.80),(rx(46),0,rx(-30)),.22); sun(.45,(.72,.8,1),(rx(65),0,rx(110)),.8); bg.inputs[1].default_value=1.0
shoot((0,-36,17),(0,-.2,.5),62,1440,820)
