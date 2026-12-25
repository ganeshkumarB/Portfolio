exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/base.py').read())
_m=mas
def mas(n,x,y,z=0,rz=0,s=1.32,g=None): return _m(n,x,y,z,rz,s,g)
g=None; W=13.2; D0=3.6; H1=3.0; Y0=-1.8   # rooms open to the front (y=-1.8), back wall y=1.8
def room(x0,x1,z,wall,floor='FLOOR'):
    w=x1-x0; cx=(x0+x1)/2; box(g,cx,1.74,z,w,.10,H1-.2,wall,.01,**nb); box(g,cx,1.66,z,w,.05,.16,'WHT',.01,**nb)
    n=round(w/.7); [box(g,x0+(i+.5)*w/n,0,z-.02,w/n-.02,D0-.05,.05,floor if i%2 else 'FLOOR2',.005,**nb) for i in range(n)]
L0,L1,L2=.35,.35+H1,.35+2*H1
box(g,0,0,-.05,W+.7,D0+.6,.40,'STONEB',.08,**nb)
room(-6.4,-1.7,L0,'SAGE'); room(-1.5,6.4,L0,'WALL')
room(-6.4,-2.2,L1,'LAV'); room(-2.0,1.5,L1,'BLUEP'); room(1.7,6.4,L1,'SAND')
for z in (L1,L2): box(g,0,0,z-.20,W+.3,D0+.12,.18,'WOODH',.04,**nb)
[box(g,a*6.5,0,L0-.02,.22,D0+.1,2*H1,'WHT',.03,**nb) for a in (-1,1)]
[box(g,x,0,z,.18,D0,H1-.2,'WHT',.02,**nb) for x,z in ((-1.6,L0),(-2.1,L1),(1.6,L1))]
# attic and roof
rise=3.5; bm=_bm.new(); vs=[bm.verts.new(p) for p in ((-6.6,1.70,L2),(6.6,1.70,L2),(0,1.70,L2+rise))]; bm.faces.new(vs); e_=_bm.ops.extrude_face_region(bm,geom=[bm.faces[:][0]]); [setattr(v.co,'y',1.82) for v in e_['geom'] if isinstance(v,_bm.types.BMVert)]; raw(bm,'WALL2',g,0)
n=19; [box(g,-6.5+(i+.5)*13/n,0,L2-.02,13/n-.02,D0-.05,.05,'FLOOR' if i%2 else 'FLOOR2',.005,**nb) for i in range(n)]
sl=math.atan2(rise,6.6); ln=math.hypot(rise,6.6)+.7
for a in (-1,1):
    e=grp((0,0,L2+rise+.02),(0,a*sl,0),1,g); box(e,a*ln/2,.0,0,ln,D0+.7,.16,'WOODH',.03,**nb)
    for i in range(14):
        for j in range(7): box(e,a*(.25+i*(ln-.3)/13.6),-1.85+j*.617,.14+.02*(i%2),.60,.58,.10,('TILER','TILEO')[(i*3+j*5)%7==0],.04,(0,a*.07,0),0)
box(g,0,0,L2+rise+.12,.34,D0+.8,.20,'TILER',.06,**nb); box(g,3.6,.7,L2+1.5,.8,.8,2.4,'STONEB',.06,**nb); box(g,3.6,.7,L2+3.8,1.0,1.0,.2,'STONEC',.04,**nb)
# kitchen
box(g,-4.6,1.25,L0,3.2,.85,.98,'WHT',.03,**nb); box(g,-4.6,1.22,L0+.98,3.3,.95,.10,'WOODH',.02,**nb); [box(g,-5.75+k*.77,.80,L0+.14,.70,.04,.72,'SAGE' if k!=2 else 'SLATE',.03,**nb) for k in range(4)]; ball(g,-4.21,.76,L0+.5,.22,'F3',(1,.2,.7),emit=1.2,**nb)
cyl(g,-4.3,1.2,L0+1.08,.24,.26,'STEELB',.24,.03,**nb); cyl(g,-3.5,1.25,L0+1.08,.17,.14,'CORAL',.2,.02,**nb); box(g,-4.7,1.55,L0+1.95,2.6,.36,.08,'WOODH',.02,**nb); [cyl(g,-5.7+k*.38,1.52,L0+2.03,.12,.2+.06*(k%3),c_,.12,.02,**nb) for k,c_ in enumerate(('ROSE','WHT','GOLD','BLUEP','WHT','CORAL'))]
mas('ember_happy',-5.1,-.05,L0,.1); table(g,-2.75,-.55,1.2,1.1,.8,0,L0); cyl(g,-2.75,-.6,L0+.8,.3,.1,'WHT',.36,.02,**nb); [ball(g,-2.85+.2*k,-.6+.06*k,L0+.95,.13,c_,**nb) for k,c_ in enumerate(('RED2','GRN2','YEL2'))]; mas('tally_idle',-3.75,-.95,L0,.15)
# living room
box(g,.35,1.66,L0+1.2,1.9,.08,1.1,'SCR',.04,**nb); box(g,.35,1.62,L0+1.28,1.74,.04,.94,'5b6fd8',.02,emit=.5,**nb); [box(g,-.2+k*.36,1.58,L0+1.42+.16*(k%2),.24,.03,.24,c_,.01,emit=.8,**nb) for k,c_ in enumerate(('YEL2','CYAN','PINKX','YEL2'))]; box(g,.35,1.35,L0,2.1,.6,.55,'WOODH',.04,**nb)
mas('glitch_power',-.75,-.35,L0,.12); mas('byte_happy',.95,-.35,L0,-.05); cyl(g,.2,-.5,L0+.02,1.5,.02,'RUG',1.5,.005,**nb)
q=grp((3.0,.65,L0),(0,0,0),1,g); box(q,0,0,.1,2.2,1.0,.42,'SOFA',.12,**nb); box(q,0,.42,.3,2.2,.32,.95,'SOFA',.13,**nb); [box(q,a*1.06,0,.1,.32,1.05,.7,'SOFA',.12,**nb) for a in (-1,1)]; mas('chaos_excited',0,-.15,.50,0,1.2,q); windowp(g,3.0,1.68,L0+1.55,1.3,.95)
mas('nex_power',5.35,.2,L0,-.12); plant(g,4.55,1.2,L0,1.1,'WHT')
# bedroom
q=grp((-4.95,.35,L1),(0,0,0),1,g); box(q,0,0,.0,2.3,2.0,.42,'WOODH',.05,**nb); box(q,0,.95,.0,2.4,.14,1.35,'WOODV',.05,**nb); box(q,0,-.02,.40,2.14,1.86,.26,'WHT',.1,**nb); box(q,0,.62,.62,1.2,.5,.2,'ROSE',.09,**nb); mas('cloudy_sleep',0,.05,.60,0,1.22,q); box(q,0,-.58,.62,2.2,.95,.34,'SOFA2',.14,**nb)
lampf(g,-3.35,1.1,L1,1.95,16); mas('lumi_happy',-3.0,-.55,L1,.12); windowp(g,-2.95,1.68,L1+1.35,.9,1.0)
# bathroom
cyl(g,-.75,.2,L1,.85,.75,'WHT',1.0,.08,**nb); cyl(g,-.75,.2,L1+.70,.88,.05,'WATER2',.88,.01,**nb); mas('aqua_happy',-.75,.3,L1+.28,.05); [ball(g,-.75+.78*math.cos(t),.2+.72*math.sin(t),L1+.80,.13+.05*(k%3),'WHT',**nb) for k,t in enumerate([i*.55+3.0 for i in range(8)])]
windowp(g,-.25,1.68,L1+1.55,1.2,.9); box(g,.95,1.4,L1,.7,.5,.85,'WHT',.05,**nb); mas('prism_idle',.72,-.75,L1,.0,1.2)
# study
shelf(g,2.75,1.42,1.9,2.45,4,0,5,L1); table(g,5.0,1.05,2.0,.8,.85,0,L1); monitor(g,5.0,1.15,L1+.85,1.0,.62); mas('wisy_think',2.9,-.2,L1,.12); mas('orbit_power',5.05,-.35,L1,-.08)
# attic
easel(g,-3.0,.5,L2,.2); mas('pixi_think',-1.95,-.3,L2,-.1); tube(g,[(-3.25,.28,L2+1.0),(-3.05,.28,L2+1.25),(-2.85,.32,L2+.95),(-2.7,.34,L2+1.2)],.025,'VIOX')
mas('chroma_excited',.05,-.45,L2,0); cyl(g,0,1.62,L2+2.0,.52,.10,'BLUEP',.52,.02,(pi/2,0,0),0,.8); tube(g,[(.54*math.cos(t),1.58,L2+2.05+.54*math.sin(t)) for t in [i*pi/8 for i in range(16)]],.07,'WHT',True)
mas('nova_celebrate',1.95,-.3,L2,-.08); [box(g,3.6+.1*k,.3,L2+.45*k,.95-.2*k,.7,.45,c_,.05,(0,0,.1*k),0) for k,c_ in enumerate(('WOODH','WOODV'))]
# garden
def ground(): lip(None,0,-1.6,-.05,11.2,'9ed27c',2.0,.30)
E_=grp((0,-1.4,0),(0,0,0),1); 
lip(E_,0,0,-.05,9.4,'9ed27c',2.0,.34); E_.scale=(1.04,.78,1); 
walk(g,[(4.6,-2.6),(4.75,-3.2),(4.6,-3.8),(4.9,-4.4),(4.7,-5.0),(4.95,-5.6)])
mas('flare_excited',2.6,-5.9,0,-.1); mas('shelly_idle',6.6,-4.6,0,-.2); mas('zipp_move',-.1,-6.3,0,.75); mas('minty_celebrate',-6.7,-4.6,0,.2)
cyl(g,-3.4,-5.9,.30,1.05,.08,'SLATE',1.05,.02,**nb); tube(g,[(-3.4+1.05*math.cos(t),-5.9+1.05*math.sin(t),.36) for t in [i*pi/8 for i in range(16)]],.09,'STEELB',True); [cyl(g,-3.4+.95*math.cos(t),-5.9+.95*math.sin(t),-.05,.05,.38,'STEEL',.05,.01,**nb) for t in (0,1.05,2.1,3.14,4.2,5.2)]; mas('bouncy_celebrate',-3.4,-5.9,.38,.1)
trees(g,((-8.0,-.6,0,2.0,0),(8.0,-.9,0,2.0,0),(8.6,-2.4,0,1.5,1),(-8.5,-2.2,0,1.3,1)))
[clump(g,*p) for p in ((-7.6,-5.4,.04,1.2),(-5.3,-5.6,.04,1.1),(1.2,-7.4,.04,1.1),(7.8,-4.6,.04,1.2),(-1.6,-2.7,.04,1))]; [bloom(g,x,y,.04,c_,1.7) for x,y,c_ in ((-7.6,-4.3,'PINKX'),(-5.7,-4.6,'YEL2'),(-5.4,-5.1,'CORAL'),(1.7,-2.7,'YEL2'),(1.2,-3.0,'PINKX'),(5.7,-5.4,'PAPER'))]
[lampl(x,-.6,z,e_,(1,.86,.68),.5) for x,z,e_ in ((-4,L0+2.4,60),(1,L0+2.4,60),(4.6,L0+2.4,60),(-4.2,L1+2.4,55),(-.3,L1+2.4,45),(4,L1+2.4,60),(0,L2+2.2,75))]
bg.inputs[1].default_value=1.15
sun(2.3,(1,.93,.82),(rx(56),0,rx(-22)),.22); sun(.35,(.75,.8,1),(rx(65),0,rx(60)),.8); catcher(-.30)
shoot((-6,-42,11),(0,-.5,4.0),100,1440,1000,21.8)
