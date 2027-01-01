# Son de l'essai du début : python3 son_debut.py sortie.wav
import numpy as np, wave, sys, os
R=44100; F=12.7; n=int(F*R); o=np.zeros(n); D=os.path.dirname(os.path.abspath(__file__))+'/'; r=np.random.default_rng(3); u=lambda d:np.arange(int(d*R))/R
def p(x,a,g=1):
    i=int(a*R); x=x[:max(0,n-i)]; o[i:i+len(x)]+=x*g
def bp(x,lo,hi): f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); f*=(1/(1+(lo/np.maximum(q,1))**4))*(1/(1+(q/hi)**4)); return np.fft.irfft(f,len(x))
br=lambda d,lo,hi:bp(r.standard_normal(int(d*R)),lo,hi)*3
def rev(x,d=.9,g=.3): h=br(d,200,4000)*np.exp(-u(d)*5); L=len(x)+len(h); w=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L); w*=g*np.abs(x).max()/np.abs(w).max(); w[:len(x)]+=x; return w
boum=lambda f,d=.8:np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-u(d)*22)))/R)*np.exp(-u(d)*5)
def clac(a,g): p(rev(br(.06,700,7000)*np.exp(-u(.06)*70)+.0,1.2,.5),a,g); p(boum(70),a,g*.8)
def toc(a,g): x=u(.16); p(rev((np.sin(2*np.pi*310*x)+.6*np.sin(2*np.pi*790*x))*np.exp(-x*42),1.1,.45),a,g)
# noir et souffle, hurlement, lumière, goutte, sonnette, colère, stylo, attaque, silence de mamie
ding=lambda a,g: p(rev(sum(k*np.sin(2*np.pi*f*u(1.6))*np.exp(-u(1.6)*d) for f,k,d in ((2093,1,3),(4190,.5,5),(5600,.25,8),(8370,.12,12)))*.5,1.2,.25),a,g)
def nappe(a,b,f,g): x=u(b-a); p((np.sin(2*np.pi*f*x)+.7*np.sin(2*np.pi*f*1.059*x)+.3*np.sin(2*np.pi*f*2.1*x))*.14*np.minimum(1,(b-a-x)/.04)*np.minimum(1,x/.01),a,g)
def cri(a,d,g): x=u(d); p(np.tanh(3*sum(np.sin(2*np.pi*f*x*(1+.02*np.sin(2*np.pi*17*x))) for f in (740,784,1109,1480)))*np.exp(-x*2.2)*.26,a,g); p(rev(boum(34,1.1)+.6*br(1.1,80,6000)*np.exp(-u(1.1)*5),1.0,.3),a,g)
nappe(0,2.52,49,1.1); p(rev(boum(36,1.2),1.6,.4),0,.9); p(br(1.4,400,3000)*(u(1.4)/1.4)**2,.1,.16); cri(1.5,1.0,.9)
toc(2.55,.8); x=u(.09); p(rev(np.sin(2*np.pi*np.cumsum(900+1400*x/.09)/R)*np.exp(-x*30),.6,.4),2.95,.6)
ding(3.35,.9)
nappe(4.75,6.82,41,1.3); cri(4.75,.9,.45); x=u(2.0); p(br(2.0,60,500)*.5,4.8,.25)
for i,a in enumerate(np.arange(7.0,7.85,.085)): p(br(.06,2500,7000)*np.hanning(int(.06*R)),a,.10+.03*(i%3))
x=u(5.8)
nappe(9.0,10.68,46,1.3); cri(9.05,1.3,.75)
for a,f in ((10.72,392),(10.90,330)): x=u(.35); p(np.sin(2*np.pi*f*x)*np.exp(-x*14)*.3,a,.5)
vo=np.zeros(n)
for f,a,g in (('c1',.05,1.),('l1',3.6,.95),('c2',4.8,1.),('h1',6.95,1.),('c3',9.05,1.),('l2',10.8,.95)):
    v=wave.open(D+'voix/'+f+'.wav'); y=np.frombuffer(v.readframes(v.getnframes()),np.int16).astype(float).reshape(-1,v.getnchannels())[:,0]; y=np.interp(np.arange(int(len(y)*R/v.getframerate()))*v.getframerate()/R,np.arange(len(y)),y); y*=g/np.abs(y).max(); i=int(a*R); y=y[:n-i]; vo[i:i+len(y)]+=y
du=np.convolve(np.abs(vo),np.ones(3000)/3000,'same')>.02; m=np.tanh(o*(1-.45*du)+np.tanh(vo*2.4)*.85)*.92; m[-900:]*=np.linspace(1,0,900)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((m*32000).astype('<i2').tobytes())
