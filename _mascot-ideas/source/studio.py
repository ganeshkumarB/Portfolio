exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/base.py').read())
_m=mas
def mas(n,x,y,z=0,rz=0,s=1.32,g=None): return _m(n,x,y,z,rz,s,g)
g=None; F=.62   # the way the camera sits, so faces stay in view
# room
box(g,0,0,-.55,15.4,10.4,.5,'STONEC',.10,**nb); 
for i in range(13): box(g,0,-4.8+i*.8,-.06,15.0,.785,.06,'FLOOR' if i%2 else 'FLOOR2',.01,**nb)
box(g,0,5.1,-.05,15.3,.22,5.3,'WALL',.03,**nb); box(g,-7.6,0,-.05,.22,10.4,5.3,'WALL2',.03,**nb); box(g,0,4.96,0,15,.06,.2,'WHT',.01,**nb); box(g,-7.46,0,0,.06,10,.2,'WHT',.01,**nb)
box(g,0,5.1,5.22,15.5,.34,.16,'WOODH',.03,**nb); box(g,-7.6,0,5.22,.34,10.6,.16,'WOODV',.03,**nb)
# upstairs corner
box(g,-4.5,3.35,2.55,6.0,3.3,.20,'WOODH',.04,**nb); [box(g,x,1.85,0,.18,.18,2.6,'WOODV',.03,**nb) for x in (-7.3,-4.5,-1.62)]
[box(g,x,1.80,2.75,.08,.08,.75,'WOODV',.02,**nb) for x in (-7.2,-6.3,-5.4,-4.5,-3.6,-2.7,-1.6)]; box(g,-4.4,1.80,3.46,5.8,.12,.09,'WOODH',.02,**nb)
for k in range(9): box(g,-1.25+k*.36,4.25,0,.37,1.3,2.62-k*.29,'WHT' if k%2 else 'WALL2',.02,**nb)
easel(g,-6.35,3.5,2.75,.45); mas('pixi_think',-5.35,2.75,2.75,-.1+F); tube(g,[(-6.5,3.33,3.75),(-6.35,3.36,3.95),(-6.15,3.4,3.7),(-6.0,3.45,3.95)],.02,'VIOX')
table(g,-3.9,4.0,1.2,.7,.75,0,2.75); lampf(g,-4.75,4.4,2.75,1.7,14); mas('lumi_happy',-3.95,2.85,2.75,F)
mas('nova_celebrate',-2.35,2.85,2.75,F)
tube(g,[(-7.4,4.7,5.0),(-5.8,4.4,4.65),(-4.3,4.6,4.85),(-2.8,4.4,4.6),(-1.5,4.9,5.0)],.015,'SLATE')
for x,z in ((-6.6,4.72),(-5.6,4.60),(-4.9,4.70),(-3.6,4.66),(-2.8,4.52),(-2.1,4.70)): q=grp((x,4.45,z),(0,0,0),.16,g); star_=None; ball(q,0,0,-.8,.8,'WARM',emit=1.6,**nb)
# under it: library and screens
shelf(g,-7.2,3.3,2.7,2.3,4,pi/2,4); shelf(g,-5.7,4.75,2.2,2.3,4,0,9); mas('wisy_think',-6.05,2.65,0,F); lampl(-5.6,2.6,2.2,18); lampl(-2.9,2.6,2.2,16)
table(g,-3.0,3.7,2.5,.95,.80); monitor(g,-3.45,3.8,.8,.95,.6); monitor(g,-2.45,3.8,.8,.85,.6,-.2); box(g,-3.0,3.42,.80,.7,.22,.04,'WHT',.01,**nb); mas('byte_happy',-3.55,2.05,0,F+.1)
# back wall: window, portal, charts
windowp(g,.9,4.95,3.3,1.9,1.3); windowp(g,-10,-10,0,1,1)
mas('nex_power',3.15,3.75,0,F-.1); 
box(g,5.75,4.92,1.15,2.7,.08,1.9,'WHT',.03,**nb); [box(g,5.75,4.92,z,2.9,.14,.12,'WOODH',.03,**nb) for z in (1.05,3.0)]; [box(g,5.75+a*1.4,4.92,1.05,.12,.14,2.05,'WOODV',.03,**nb) for a in (-1,1)]
[box(g,4.85+k*.36,4.85,1.4,.22,.05,h,c_,.01,**nb) for k,(h,c_) in enumerate(((.4,'BLUEP'),(.65,'LAV'),(.5,'BLUEP'),(.95,'LAV'),(1.2,'VIOL')))]
mas('tally_power',5.6,3.2,0,F-.15)
# left wall: painting and kiln
box(g,-7.40,.35,1.0,.08,2.5,1.9,'WHT',.03,**nb); [ball(g,-7.33,.35+a,1.95+b_,r_,c_,(.12,1,1),**nb) for a,b_,r_,c_ in ((-.6,.2,.42,'CORAL'),(.1,-.25,.5,'YEL2'),(.65,.3,.36,'GRN2'),(-.05,.45,.28,'STEELB'))]
[cyl(g,-6.9+.1*k,-.55+k*.42,0,.16,.26,'WHT',.17,.02,**nb) or cyl(g,-6.9+.1*k,-.55+k*.42,.25,.15,.03,c_,.14,.005,**nb) for k,c_ in enumerate(('CORAL','YEL2','GRN2','STEELB'))]
mas('chroma_excited',-5.75,.35,0,F)
cyl(g,-6.7,-2.0,0,.62,1.2,'STONEB',.56,.06,**nb); ball(g,-6.7,-2.0,1.15,.58,'STONEB',(1,1,.7),**nb); tube(g,[(-6.7,-2.0,1.45),(-6.7,-2.0,2.05),(-6.95,-2.0,2.3),(-7.6,-2.0,2.32)],.14,'SLATE'); q=grp((-6.7,-2.0,0),(0,0,.95),1,g); box(q,0,-.58,.32,.6,.12,.55,'INKK',.12,**nb); ball(q,0,-.60,.52,.2,'F3',(1,.3,1),emit=1.5,**nb); lampl(-5.9,-2.6,.6,14,(1,.55,.2))
mas('ember_happy',-5.4,-2.35,0,F)
box(g,-7.45,-3.95,0,.14,1.3,2.35,'WOODV',.03,**nb); box(g,-7.38,-3.95,.05,.10,1.08,2.15,'SAGE',.03,**nb); ball(g,-7.28,-3.55,1.05,.06,'GOLD',**nb); mas('shelly_idle',-6.0,-4.1,0,F)
# middle: the work table
cyl(g,-.6,-.5,-.0,3.0,.03,'RUG',3.0,.01,**nb); cyl(g,-.6,-.5,.02,2.6,.02,'RUG2',2.6,.005,**nb); table(g,-.7,-.35,3.2,1.5,.72)
[box(g,-1.7+k*.55,-.45+.15*(k%2),.73,.42,.32,.012,'WHT',.004,(0,0,.3*k),0) for k in range(4)]; [cyl(g,.35+.12*k,-.1+.07*k,.72,.018,.30,c_,.018,.003,(.2,.1,0),0) for k,c_ in enumerate(('CORAL','VIOX','GRN2'))]
[ (cyl(g,x,y,0,.26,.42,'WOODV',.28,.03,**nb),cyl(g,x,y,.42,.31,.08,c_,.31,.03,**nb)) for x,y,c_ in ((-1.5,-1.65,'ROSE'),(.15,-1.7,'SAGE'))]
mas('flare_power',-.75,.95,0,F-.2); mas('orbit_power',1.25,.75,0,F-.2); mas('glitch_power',-3.35,-.9,0,F+.1)
mas('zipp_move',2.35,-.75,0,F+.55); box(g,2.75,-1.25,.42,.42,.36,.32,'WOODH',.03,(0,0,.6),0)
mas('prism_power',3.05,1.45,0,F-.1)
# right: sofa, plants, play
q=grp((5.8,.75,0),(0,0,F-.35),1,g); cyl(q,0,-.5,0,1.7,.03,'RUG2',1.7,.01,**nb); box(q,0,0,.12,2.5,1.05,.42,'SOFA',.12,**nb); box(q,0,.45,.3,2.5,.35,1.0,'SOFA',.14,**nb); [box(q,a*1.22,0,.12,.34,1.1,.72,'SOFA',.12,**nb) for a in (-1,1)]; [box(q,a*.52,-.08,.52,1.0,.85,.16,'SOFA2',.07,**nb) for a in (-1,1)]; mas('cloudy_sleep',-.35,-.12,.66,0,1.15,q); box(q,.62,.12,.68,.5,.2,.42,'ROSE',.09,(-.25,.1,0),0)
for x,y in ((6.55,-1.35),(6.55,-3.3)): box(g,x,y,0,1.1,1.5,.42,'WOODH',.05,**nb); box(g,x,y,.34,.92,1.32,.10,'WOODV',.01,**nb)
plant(g,6.4,-1.0,.10,1.15,'WOODH'); plant(g,6.75,-1.65,.10,.9,'WOODH'); [clump(g,6.4+.3*(k%2),-3.75+k*.3,.44,1.5) for k in range(4)]; [bloom(g,6.35+.35*(k%2),-3.7+k*.32,.46,c_,1.8) for k,c_ in enumerate(('PAPER','CORAL','YEL2','PINKX'))]
mas('minty_celebrate',5.1,-1.6,0,F-.1); mas('aqua_happy',5.0,-3.75,0,F+.1)
cyl(g,2.45,-3.35,.34,1.05,.08,'SLATE',1.05,.02,**nb); tube(g,[(2.45+1.05*math.cos(t),-3.35+1.05*math.sin(t),.40) for t in [i*pi/8 for i in range(16)]],.09,'STEELB',True); [cyl(g,2.45+.95*math.cos(t),-3.35+.95*math.sin(t),0,.05,.38,'STEEL',.05,.01,**nb) for t in (0,1.05,2.1,3.14,4.2,5.2)]; mas('bouncy_jump',2.45,-3.35,.42,F)
box(g,-1.9,-3.55,0,1.25,.8,.62,'WOODH',.06,(0,0,.2),0); box(g,-1.9,-3.55,.5,1.05,.6,.13,'INKK',.02,(0,0,.2),0); [ball(g,-2.2+.3*k,-3.5+.1*(k%2),.72,.17,c_,**nb) for k,c_ in enumerate(('CORAL','STEELB','YEL2'))]; mas('chaos_power',-.25,-3.95,0,F)
plant(g,-3.6,-4.5,0,1.2,'WHT'); plant(g,7.0,4.4,0,1.5,'WHT')
sun(2.6,(1,.92,.80),(rx(44),rx(0),rx(28)),.22); sun(.35,(.75,.8,1),(rx(60),0,rx(-60)),.8); catcher(-.56)
k=1.0; shoot((21,-29,23),(0.0,0,2.2),100,1440,1000,19.9)
