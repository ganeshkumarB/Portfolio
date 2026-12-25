exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/kit2.py').read())
part=ARG[3]
def isl(i,m,x,y,z,s,prop,mx=0,my=-.35,mz=.04):
    e=grp((x,y,z),(0,0,-x*.03),s); lip(e,0,0,.02,1.75,'9ed27c',i*1.7,.20); wall(e,0,0,1.60,-.24,-.75,1,(.40,.85),(-.10,.02),.5,.92)
    for rr,z0,z1,wd in ((.66,-.5,-1.35,(.5,.8)),(.34,-.9,-2.0,(.45,.7))):
        n=max(3,round(2*pi*1.6*rr/(sum(wd)/2)))
        for k in range(n): t=2*pi*k/n+rr*5+i; q=1.6*rr; stone(e,q*math.cos(t),q*math.sin(t),z1+Q.uniform(-.3,.3),z0,Q.uniform(*wd),Q.uniform(.5,.7),Q.choice(ROCKS),t+pi/2,1.0,.58)
    prop(e); mas(m,mx,my,mz,-x*.02,1.35,e); clump(e,1.25,-.95,.04,.9); clump(e,-1.3,-.85,.04,.8); bloom(e,-.95,-1.25,.04,('PAPER','PINKX','YEL2')[i%3],1.3)
T=lambda *p:(lambda e:trees(e,p))
P=[('near','cloudy_sleep',3.7,-5,-1.8,1.55,lambda e:(bed(e,-.1,.35,.04,1.0),trees(e,((1.15,.6,0,1.1,1),))),-.1,.55,.52),
 ('near','bouncy_celebrate',-3.0,-3,-3.2,1.12,lambda e:tramp(e,0,-.1,.04),0,-.1,.40),
 ('near','pixi_think',10.4,-1,-0.4,1.10,lambda e:easel(e,-.75,.35,.04,.2),.35,-.35,.04),
 ('near','aqua_happy',-9.1,-1,-2.5,1.08,lambda e:(pond(e,-.55,.2),trees(e,((.95,.7,0,1.0,0),))),.45,-.4,.04),
 ('near','ember_happy',-0.5,0,0.4,1.0,lambda e:fire(e,-.85,-.35,.04,.95),.35,-.2,.04),
 ('far','wisy_think',-6.6,5,-1.7,1,lambda e:(bookpile(e,-.75,.1,.04),trees(e,((.9,.8,0,.9,1),))),.3,-.35),('far','nova_celebrate',3.8,8,3.2,1,lambda e:charts(e,9,9,-99)),('far','tally_idle',7,7,0.7,1,lambda e:charts(e,-1.2,.35,.04),.45,-.4),
 ('far','minty_celebrate',16.1,9,1.6,1,T((-.9,.6,0,1.2,0),(.9,.7,0,.9,0))),('far','zipp_move',-2.9,10,2.1,1,lambda e:walk(e,[(-1.0,.3),(-.4,.1),(.5,.2)])),('far','nex_power',11.9,10,4.1,1,lambda e:portal(e,0,.35,.04)),('far','chaos_excited',-14.6,6,-1.9,1,lambda e:toys(e,-.7,.4,.04),.4,-.35),
 ('far','byte_happy',1.2,13,5.7,1,lambda e:(table(e,-.5,.7,1.4,.6,.7),monitor(e,-.5,.75,.7,.8,.5)),.4,-.4),('far','chroma_excited',8.1,13,6.2,1,lambda e:pots(e,-1.0,-.6,.04),.3,.1),('far','orbit_idle',-12.3,14,-0.2,1,lambda e:planets(e,-.8,.3,.04),.4,-.3),('far','lumi_happy',18,15,6.4,1,lambda e:lamp(e,-.8,.1,.04)),
 ('far','shelly_idle',-6.8,12,1.0,1,T((.8,.7,0,1.1,1))),('far','flare_excited',14,16,8.4,1,lambda e:fire(e,-.9,.2,.04,.6),.3),('far','prism_idle',5,17,9.4,1,T((-.9,.8,0,1,1))),('far','glitch_idle',-18.6,16,-0.3,1,lambda e:toys(e,-.6,.6,.04),.3)]
for i,p in enumerate(P):
    if p[0]==part: isl(i,p[1],*p[2:6],p[6],*p[7:])
if part=='near': [puff(None,*p,'ffffff') for p in ((-7.2,-4,-4.4,1.15),(8.6,-3,-3.4,1.1),(1.2,-1,-4.6,.9))]
else: [puff(None,*p,'ffffff') for p in ((-5.6,6,-.2,.8),(7.2,8,2.6,.8),(1.6,9,3.6,.7),(10.5,10,7.2,.6))]
sun(2.6,(1,.92,.80),(rx(48),0,rx(-32)),.22); sun(.5,(.72,.8,1),(rx(65),0,rx(110)),.8); bg.inputs[1].default_value=1.0
shoot((0,-30,6),(0,0,1.9),40,1440,900)
