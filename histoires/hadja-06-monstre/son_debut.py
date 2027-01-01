# Son de l'essai du début : python3 son_debut.py sortie.wav
import numpy as np, wave, sys, os
R=44100; F=8.2; n=int(F*R); o=np.zeros(n); D=os.path.dirname(os.path.abspath(__file__))+'/'; r=np.random.default_rng(3); u=lambda d:np.arange(int(d*R))/R
def p(x,a,g=1):
    i=int(a*R); x=x[:max(0,n-i)]; o[i:i+len(x)]+=x*g
def bp(x,lo,hi): f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); f*=(1/(1+(lo/np.maximum(q,1))**4))*(1/(1+(q/hi)**4)); return np.fft.irfft(f,len(x))
br=lambda d,lo,hi:bp(r.standard_normal(int(d*R)),lo,hi)*3
def rev(x,d=.9,g=.3): h=br(d,200,4000)*np.exp(-u(d)*5); L=len(x)+len(h); w=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L); w*=g*np.abs(x).max()/np.abs(w).max(); w[:len(x)]+=x; return w
boum=lambda f,d=.8:np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-u(d)*22)))/R)*np.exp(-u(d)*5)
def clac(a,g): p(rev(br(.06,700,7000)*np.exp(-u(.06)*70)+.0,1.2,.5),a,g); p(boum(70),a,g*.8)
def toc(a,g): x=u(.16); p(rev((np.sin(2*np.pi*310*x)+.6*np.sin(2*np.pi*790*x))*np.exp(-x*42),1.1,.45),a,g)
# nappe grave, souffle, cœur, claquette, canne, sursaut, cri
t=u(F); e=np.interp(t,[0,.1,1.95,2.05,2.9,4.35,4.45,4.88,4.9,6.9,7.0,8.2],[.9,1,1,.2,.9,1,.2,.1,.4,.25,1,.9]); p((np.sin(2*np.pi*49*t)+.7*np.sin(2*np.pi*51.9*t)+.3*np.sin(2*np.pi*104*t))*.13*e,0)
p(rev(boum(36,1.2),1.6,.4),0,.9); x=u(1.95); p(sum(np.sin(2*np.pi*f*x*(1+.003*np.sin(7*x+f))) for f in (311,329,349))*np.minimum(1,x/1.4)**2*.05,0); p(br(1.9,500,3500)*(.5+.5*np.sin(2*np.pi*.9*u(1.9)))*.5,0,.06)
clac(2.12,1.1)
for a in np.arange(2.95,4.3,.40): p(boum(50,.4),a,.5); p(boum(45,.4),a+.13,.34)
for a in (3.15,3.75): toc(a,.6)
x=u(.5); p(br(.5,300,2200)*np.sin(np.pi*x/.5)**1.5,4.45,.22)
p(rev(boum(40,1.2),1.5,.4),4.95,.8); x=u(.9); p(sum(np.sin(2*np.pi*f*x) for f in (1480,1568,2093,2217))*np.exp(-x*5)*.09,4.95)
x=u(1.15); p(rev(boum(34,1.15)+.6*br(1.15,80,6000)*np.exp(-x*4),1.2,.3),7.0,1.1); p(np.tanh(3*sum(np.sin(2*np.pi*f*x*(1+.02*np.sin(2*np.pi*17*x))) for f in (740,784,1109,1480)))*np.exp(-x*1.6)*.28,7.0)
vo=np.zeros(n)
for f,a,g in (('j1',.08,1.),('h1',5.25,1.),('j2',7.02,1.)):
    v=wave.open(D+'voix/'+f+'.wav'); y=np.frombuffer(v.readframes(v.getnframes()),np.int16).astype(float).reshape(-1,v.getnchannels())[:,0]; y=np.interp(np.arange(int(len(y)*R/v.getframerate()))*v.getframerate()/R,np.arange(len(y)),y); y*=g/np.abs(y).max(); i=int(a*R); y=y[:n-i]; vo[i:i+len(y)]+=y
du=np.convolve(np.abs(vo),np.ones(3000)/3000,'same')>.02; m=np.tanh(o*(1-.45*du)+np.tanh(vo*2.4)*.85)*.92; m[-900:]*=np.linspace(1,0,900)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((m*32000).astype('<i2').tobytes())
