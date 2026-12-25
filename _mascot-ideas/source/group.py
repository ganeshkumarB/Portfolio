exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/base.py').read())
kind=ARG[3]
rows=(('bouncy zipp aqua flare chroma tally byte',1.25,1.75),('cloudy prism orbit nova chaos glitch',.6,.55),('nex shelly minty pixi lumi ember wisy',0,-.75))
E3=('excited','happy','celebrate'); ids='pixi flare minty chroma zipp bouncy aqua ember byte nex orbit tally cloudy shelly wisy lumi glitch prism chaos nova'.split()
for w_,z,y in rows:
    n=w_.split(); d=1.30 if len(n)==6 else 1.36
    for k,i in enumerate(n): x=(k-(len(n)-1)/2)*d; mas(f"{i}_{'sleep' if kind=='sleep' else E3[ids.index(i)%3]}",x,y,z,x*.035,1.12)
[box(None,0,y,-.02,w_,1.25,h+.02,'WHT',.06,**nb) for y,h,w_ in ((.55,.6,9.0),(1.80,1.25,9.9))]
catcher(-.02); bg.inputs[0].default_value=(1,.99,.98,1); bg.inputs[1].default_value=.95
sun(2.3,(1,.94,.86),(rx(42),0,rx(-34)),.35); sun(.5,(.8,.84,1),(rx(65),0,rx(120)),.8)
shoot((0,-19,3.6),(0,.4,1.42),58,1440,620)
