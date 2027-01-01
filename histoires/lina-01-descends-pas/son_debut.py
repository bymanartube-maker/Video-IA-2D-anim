# Son de l'essai du début : python3 son_debut.py sortie.wav
import numpy as np, wave, sys, os
R=44100; F=15.0; n=int(F*R); o=np.zeros(n); D=os.path.dirname(os.path.abspath(__file__))+'/'; r=np.random.default_rng(3); u=lambda d:np.arange(int(d*R))/R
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
vo=np.zeros(n)
for f,a,g in (('x1',.1,.9),('l1',2.15,.95),('h1',4.4,1.),('l2',5.25,.9),('h2',6.3,1.),('x2',7.95,1.),('m1',10.95,1.),('h3',13.1,1.)):
    v=wave.open(D+'voix/'+f+'.wav'); y=np.frombuffer(v.readframes(v.getnframes()),np.int16).astype(float).reshape(-1,v.getnchannels())[:,0]; y=np.interp(np.arange(int(len(y)*R/v.getframerate()))*v.getframerate()/R,np.arange(len(y)),y); y*=g/np.abs(y).max(); i=int(a*R); y=y[:n-i]; vo[i:i+len(y)]+=y
du=np.convolve(np.abs(vo),np.ones(3000)/3000,'same')>.02; m=np.tanh(o*(1-.45*du)+np.tanh(vo*2.4)*.85)*.92; m[-900:]*=np.linspace(1,0,900)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((m*25500).astype('<i2').tobytes())
