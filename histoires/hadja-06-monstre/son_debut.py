# Son de l'essai du début : python3 son_debut.py sortie.wav
import numpy as np, wave, sys, os
R=44100; F=7.9; n=int(F*R); o=np.zeros(n); D=os.path.dirname(os.path.abspath(__file__))+'/'; r=np.random.default_rng(3); u=lambda d:np.arange(int(d*R))/R
def p(x,a,g=1):
    i=int(a*R); x=x[:max(0,n-i)]; o[i:i+len(x)]+=x*g
def bp(x,lo,hi): f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); f*=(1/(1+(lo/np.maximum(q,1))**4))*(1/(1+(q/hi)**4)); return np.fft.irfft(f,len(x))
br=lambda d,lo,hi:bp(r.standard_normal(int(d*R)),lo,hi)*3
def rev(x,d=.9,g=.3): h=br(d,200,4000)*np.exp(-u(d)*5); L=len(x)+len(h); w=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L); w*=g*np.abs(x).max()/np.abs(w).max(); w[:len(x)]+=x; return w
boum=lambda f,d=.8:np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-u(d)*22)))/R)*np.exp(-u(d)*5)
def clac(a,g): p(rev(br(.06,700,7000)*np.exp(-u(.06)*70)+.0,1.2,.5),a,g); p(boum(70),a,g*.8)
def toc(a,g): x=u(.16); p(rev((np.sin(2*np.pi*310*x)+.6*np.sin(2*np.pi*790*x))*np.exp(-x*42),1.1,.45),a,g)
# nappe grave, cœur qui bat
t=u(F); e=np.interp(t,[0,.2,3.6,3.75,4.5,4.64,4.66,6.7,6.75,7.9],[.6,1,1,.25,.15,.0,.35,.25,1,.9]); p((np.sin(2*np.pi*55*t)+.7*np.sin(2*np.pi*58.3*t)+.25*np.sin(2*np.pi*116*t*(1+.002*np.sin(t*5))))*.10*e,0)
for a in np.arange(.55,3.5,.46): p(boum(48,.4),a,.30); p(boum(44,.4),a+.14,.20)
p(br(.3,300,3000)*np.linspace(0,1,int(.3*R))**2,0,.12); clac(.24,.95)
for a in (2.20,2.80): toc(a,.55)
clac(2.5,.22); clac(3.1,.28)
x=u(.75); p(br(.75,300,2200)*np.sin(np.pi*x/.75)**1.5,3.85,.20)   # soupir
p(rev(boum(40,1.2),1.5,.4),4.66,.9); x=u(.9); p(sum(np.sin(2*np.pi*f*x) for f in (1480,1568,2093,2217))*np.exp(-x*5)*.09,4.66,1)   # sursaut
p(rev(boum(38,1.1)+.5*br(1.1,80,5000)*np.exp(-u(1.1)*9),1.2,.3),6.75,.9)
vo=np.zeros(n)
for f,a,g in (('j1',1.05,.95),('h1',5.0,1.),('j2',6.76,.95)):
    v=wave.open(D+'voix/'+f+'.wav'); y=np.frombuffer(v.readframes(v.getnframes()),np.int16).astype(float).reshape(-1,v.getnchannels())[:,0]; y=np.interp(np.arange(int(len(y)*R/v.getframerate()))*v.getframerate()/R,np.arange(len(y)),y); y*=g/np.abs(y).max(); i=int(a*R); y=y[:n-i]; vo[i:i+len(y)]+=y
du=np.convolve(np.abs(vo),np.ones(3000)/3000,'same')>.02; m=np.tanh(o*(1-.45*du)+np.tanh(vo*1.6)*.75)*.9; m[-900:]*=np.linspace(1,0,900)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((m*32000).astype('<i2').tobytes())
