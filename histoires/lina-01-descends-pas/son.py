# Son de l'épisode : python3 son.py sortie.wav bus.npy
import numpy as np, wave, sys, os
R=44100; F=62.5; n=int(F*R); o=np.zeros(n); D=os.path.dirname(os.path.abspath(__file__))+'/'; r=np.random.default_rng(3); u=lambda d:np.arange(int(d*R))/R
def p(x,a,g=1):
    i=int(a*R); x=x[:max(0,n-i)]; o[i:i+len(x)]+=x*g
def bp(x,lo,hi): f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); f*=(1/(1+(lo/np.maximum(q,1))**4))*(1/(1+(q/hi)**4)); return np.fft.irfft(f,len(x))
br=lambda d,lo,hi:bp(r.standard_normal(int(d*R)),lo,hi)*3
def rev(x,d=.9,g=.3): h=br(d,200,4000)*np.exp(-u(d)*5); L=len(x)+len(h); w=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L); w*=g*np.abs(x).max()/np.abs(w).max(); w[:len(x)]+=x; return w
boum=lambda f,d=.8:np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-u(d)*22)))/R)*np.exp(-u(d)*5)
def clac(a,g): p(rev(br(.06,700,7000)*np.exp(-u(.06)*70)+.0,1.2,.5),a,g); p(boum(70),a,g*.8)
def toc(a,g): x=u(.16); p(rev((np.sin(2*np.pi*310*x)+.6*np.sin(2*np.pi*790*x))*np.exp(-x*42),1.1,.45),a,g)
def nappe(a,b,f,g): x=u(b-a); p((np.sin(2*np.pi*f*x)+.7*np.sin(2*np.pi*f*1.059*x)+.3*np.sin(2*np.pi*f*2.1*x))*.14*np.minimum(1,(b-a-x)/.05)*np.minimum(1,x/.05),a,g)
def cri(a,d,g): x=u(d); p(np.tanh(3*sum(np.sin(2*np.pi*f*x*(1+.02*np.sin(2*np.pi*17*x))) for f in (740,784,1109,1480,2093)))*np.exp(-x*2.0)*.26,a,g); p(rev(boum(34,1.1)+.6*br(1.1,80,6000)*np.exp(-u(1.1)*5),1.0,.3),a,g)
def pas(a,g): p(rev(boum(58,.3)*.8+.25*br(.3,200,2200)*np.exp(-u(.3)*30),.8,.35),a,g)
def craque(a,g): [p(br(.03,900,7000)*np.exp(-u(.03)*120),a+.035*k0,g*(.5+.5*((k0*7)%3)/2)) for k0 in range(9)]
def coeur(a,b,e,g): [(p(boum(46,.2),x,g),p(boum(42,.2),x+.17,g*.7)) for x in np.arange(a,b,e)]
# boîte à musique fausse, présence, main, cœur dans le placard, pas dans le couloir, porte qui éclate
for k0,m in enumerate((81,78,74,78,81,85)): x=u(.9); f=440*2**((m-69)/12)*(1.02 if k0>3 else 1); p((np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*3*f*x))*np.exp(-x*5)*.16,.1+.30*k0,.55)
nappe(0,3.3,44,.55); craque(1.25,.35); x=u(1.1); p(br(1.1,250,1800)*(x/1.1)**2,.95,.10)
for a in (2.3,2.7,3.1): pas(a,.22)
p(br(.25,300,5000)*np.sin(np.pi*u(.25)/.25)**2,3.28,.6); toc(3.37,.9); p(rev(br(.5,200,4000)*np.sin(np.pi*u(.5)/.5),.7,.3),3.62,.35); toc(4.0,.8)
coeur(4.1,7.8,.86,.5); nappe(4.1,7.85,36,.6)
nappe(7.9,10.28,41,1.0); [pas(a,g) for a,g in ((8.2,.55),(8.8,.7),(9.4,.85),(10.0,1.0))]; craque(9.0,.5); [toc(a,.35) for a in (8.45,9.1,9.8)]
coeur(10.35,11.7,.44,.55); x=u(1.2); p(br(1.2,300,2400)*np.sin(np.pi*x/1.2)**2,10.4,.07)
cri(11.9,1.05,1.0); p(rev(br(.4,300,9000)*np.exp(-u(.4)*14),.8,.3),11.9,.8)
for a,f in ((12.98,392),(13.03,330)): x=u(.3); p(np.sin(2*np.pi*f*x)*np.exp(-x*16)*.25,a,.4)
# 15 s et la suite : couloir, lumière, deux mamies, plafond, claquette, chambre, téléphone
def fouet(a,g,d=.3): x=u(d); p(br(d,350,6500)*np.sin(np.pi*(x/d)**1.4)**2,a-d*.5,g)
def gresil(a,d,g): x=u(d); p(br(d,1800,9000)*(np.sin(2*np.pi*47*x)>.2)*np.exp(-x*4),a,g)
def griffes(a,b,e,g): [(toc(x,g),craque(x,g*.25)) for x in np.arange(a,b,e)]
def sonne(a): x=u(.5); p(sum(np.sin(2*np.pi*f*x) for f in (880,1109))*(np.sin(2*np.pi*11*x)>0)*.16*np.minimum(1,(.5-x)/.03),a,.9)
fouet(15.05,.5); pas(15.3,.5); pas(15.9,.5); craque(16.85,.9); craque(17.05,.7); [gresil(a,.2,.25) for a in (16.65,17.2,17.45)]; clac(17.55,.9)
gresil(18.15,.2,.3); gresil(18.35,.15,.25); fouet(20.35,.5); fouet(20.45,.4); fouet(27.45,.7)
[gresil(28.5+.08*k0,.1,.3) for k0 in range(5)]; craque(28.55,1.1); craque(28.75,1.0); cri(28.95,1.3,.75)
griffes(30.5,32.5,.105,.45); nappe(30.5,32.6,39,.7); fouet(32.95,.35); x=u(1.1); p(br(1.1,80,900)*(x/1.1)**2,34.6,.6); p(rev(boum(44,.9),1.2,.4),35.5,1.0)
x=u(1.5); p(br(1.5,200,5000)*(x/1.5)**2.5,36.6,.7); cri(36.6,1.2,.4); x=u(1.4); p(br(1.4,90,1400)*(.7+.3*np.sin(2*np.pi*9*x)),38.25,.35); fouet(39.7,1.2,.3)
p(rev(boum(36,1.3)*1.3+br(1.3,300,9000)*np.exp(-u(1.3)*12),1.6,.4),39.8,1.5); clac(39.81,1.3); [fouet(40.8+.17*k0,.55-.07*k0,.2) for k0 in range(6)]; pas(41.9,.8); x=u(1.9); p(br(1.9,120,700)*.5*np.sin(np.pi*x/1.9),42.45,.45)
fouet(44.65,.4); clac(46.85,1.1); [p(br(.02,2500,8000)*np.exp(-u(.02)*200),a,.10) for a in np.arange(47.2,51.2,.5)]
sonne(51.35); sonne(52.0); toc(52.4,.4); coeur(56.5,61.3,.62,.6); nappe(56.5,61.4,37,.55); craque(59.3,.6); craque(60.2,.7); craque(60.9,.8); cri(61.58,.75,1.1); clac(62.36,.5)
def voixf(f):
    v=wave.open(D+'voix/'+f+'.wav'); y=np.frombuffer(v.readframes(v.getnframes()),np.int16).astype(float).reshape(-1,v.getnchannels())[:,0]; y=np.interp(np.arange(int(len(y)*R/v.getframerate()))*v.getframerate()/R,np.arange(len(y)),y); y/=np.abs(y).max()
    if f=='t1': y=bp(y,420,2900); y=np.tanh(y/np.abs(y).max()*2.5)*.8
    if f in ('x1',): y=rev(y,1.0,.22)
    if f in ('x2','m1','h13'): y=rev(y+.35*np.interp(np.arange(len(y))*.84,np.arange(len(y)),y),1.0,.25); y/=np.abs(y).max()
    return y
vo=np.zeros(n); G=dict(x1=.9,l1=.9,l2=.85,l3=.9,g5=.6,h5=.6,h6=.75,g6=.65,m2=1.,t1=.85)
for f,a in {'x1': 0.1, 'l1': 2.15, 'h1': 4.4, 'l2': 5.25, 'h2': 6.3, 'x2': 7.95, 'm1': 10.95, 'h3': 13.1, 'h4': 15.1, 'l3': 18.9, 'h5': 19.55, 'g5': 19.62, 'h6': 20.35, 'g6': 20.43, 'l4': 22.05, 'g7': 24.3, 'h7': 26.05, 'l5': 27.5, 'm2': 28.95, 'h8': 32.7, 'l6': 34.2, 'h9': 35.0, 'h10': 38.25, 'm3': 42.6, 'h11': 44.7, 'l7': 47.3, 'h12': 49.1, 'l8': 52.5, 't1': 53.25, 'h13': 58.75}.items(): y=voixf(f)*G.get(f,1.); i=int(a*R); y=y[:n-i]; vo[i:i+len(y)]+=y
du=np.convolve(np.abs(vo),np.ones(3000)/3000,'same')>.02; m=np.tanh(o*(1-.45*du)+np.tanh(vo*2.2)*.85)*.92; m[-900:]*=np.linspace(1,0,900)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((m*25500).astype('<i2').tobytes())
q=vo[::4]*.6; np.save(sys.argv[2],np.stack([q*0,q,np.where(np.convolve(du.astype(float),np.ones(9000),'same')[::4]>0,13.,99.)]))
