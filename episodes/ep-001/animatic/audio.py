"""Original 120 BPM dance refrain and size vocabulary for Pipole EP001 V3.1."""
import os, sys, math, shlex, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import correlate, butter, sosfilt
D=Path(sys.argv[2]).resolve()
D.mkdir(parents=True, exist_ok=True)
BASE=Path(sys.argv[1]).resolve()
SR=48000
N=round(89.5*SR)
R=np.random.default_rng(22)
MIX=np.zeros((N,2),np.float32)
MUSIC=np.zeros_like(MIX)
VOTE=np.zeros_like(MIX)
ES=shlex.split(os.environ.get('PIPOLE_ESPEAK','espeak-ng'))
(D/'takes').mkdir(exist_ok=True)

def read(path):
    with wave.open(str(path)) as w:
        return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape((-1,w.getnchannels()))/32768

def write(path,buf):
    with wave.open(str(path),'wb') as w:
        w.setnchannels(buf.shape[1]);w.setsampwidth(2);w.setframerate(SR)
        w.writeframes(np.asarray(np.clip(buf,-.999,.999)*32767,dtype='<i2').tobytes())

def pan(buf, x, start, balance=0.0):
    j=round(start*SR);x=x[:len(buf)-j]
    if not len(x): return
    buf[j:j+len(x),0]+=x*math.sqrt((1-balance)/2)
    buf[j:j+len(x),1]+=x*math.sqrt((1+balance)/2)

def env(seconds, attack=.014,tail=.075):
    t=np.arange(round(seconds*SR))/SR
    return t,np.clip(t/attack,0,1)*np.clip((seconds-t)/tail,0,1)

def midi(n):return 440*2**((n-69)/12)
def bell(n,l,vel,kind):
    t,e=env(l,.008,.060);w=math.tau*midi(n)
    if kind=='chime':
        x=np.sin(w*t)*np.exp(-5*t)+.19*np.sin(w*2.016*t)*np.exp(-13*t)+.07*np.sin(w*3.01*t)*np.exp(-23*t)
    else:
        x=np.sin(w*t)*np.exp(-6*t)+.12*np.sin(w*2*t)*np.exp(-9*t)+.04*np.sin(w*3*t)*np.exp(-12*t)
    return x*e*vel
def synth(text,name,pitch=58,speed=157):
    raw=D/'takes'/(name+'.raw.wav')
    wav=D/'takes'/(name+'.wav')
    subprocess.run(ES+['-v','pt-br','-s',str(speed),'-p',str(pitch),'-w',str(raw),text],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(raw),'-ar',str(SR),'-ac','1',str(wav)],check=True)
    return wav

def fundamental(x):
    x=x[::4]
    window=int(12000*.038)
    best=[]
    for i in range(0,len(x)-window,window//2):
        y=x[i:i+window].astype(float)
        if np.sqrt(np.mean(y*y))<.055:continue
        y=(y-np.mean(y))*np.hanning(window)
        r=correlate(y,y)[window-1:]
        if r[0]<=0:continue
        peak=30+np.argmax(r[30:139]);v=r[peak]/r[0]
        if v>.45: best.append(12000/peak)
    return float(np.median(best)) if best else 137.0

def note_voice(text,degree,index,slot):
    raw=synth(text,'syl%02d'%index,57,125)
    x=read(raw)[:,0]
    active=np.flatnonzero(np.abs(x)>.013)
    if not len(active):return np.zeros(round(slot*SR))
    l=max(0,active[0]-round(.018*SR));r=min(len(x),active[-1]+round(.048*SR))
    x=x[l:r]; F=fundamental(x)
    pre=D/'takes'/f'v{index:02d}_trim.wav';post=D/'takes'/f'v{index:02d}_tuned.wav'
    write(pre,x[:,None])
    speed=max(.72,min(1.72,len(x)/SR/(slot-.035)))
    ratio=max(.62,min(2.72,midi(degree)/F))
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(pre),'-af',
                    f'rubberband=tempo={speed:.4f}:pitch={ratio:.4f}:formant=preserved:transients=smooth,highpass=f=130,lowpass=f=4200',
                    '-ar',str(SR),str(post)],check=True)
    x=read(post)[:round(slot*SR),0]
    t=np.arange(len(x))/SR
    x=x*np.clip(t/.024,0,1)*np.clip(((len(x)-1)/SR-t)/.052,0,1)
    pk=np.max(np.abs(x))
    if pk: x*=.34/pk
    return x

near=[('pér',55,0),('to',57,.43),('da',59,.86),('luz',60,1.33),('sôm',62,1.91),('bra',60,2.31),('grân',64,2.77),('de',62,3.36)]
far=[('lôn',64,0),('je',62,.37),('da',60,.75),('luz',59,1.21),('sôm',57,1.73),('bra',59,2.09),('pe',55,2.49),('quê',57,2.84),('na',53,3.35)]
arms=[('á',60,0),('bre',60,.45),('os',59,.88),('brá',62,1.30),('ços',64,1.79),('vem',62,2.27),('brin',60,2.72),('cár',55,3.31)]
hands=[('mãos',57,0),('jun',59,.48),('tí',60,.94),('nhas',59,1.46),('ó',57,2.02),('lha',55,2.56),('só',52,3.15)]
song=[
(55,'Perto da luz, sombra grande!',near),
(59,'Abre os braços, vem brincar!',arms),
(63,'Longe da luz, sombra pequena!',far),
(67,'Mãos juntinhas, olha só!',hands),
(71,'Perto da luz, sombra grande!',near),
(75,'Longe da luz, sombra pequena!',far)]
cache={};idx=0
for at,text,notes in song:
    for n,(sy,deg,offset) in enumerate(notes):
        slot=min(.56,((notes[n+1][2] if n+1<len(notes) else 4)-offset)-.016)
        k=(sy,deg,round(slot,3))
        if k not in cache:
            cache[k]=note_voice(sy,deg,idx,slot);idx+=1
        pan(VOTE,cache[k],at+offset+.018,-.015)
        pan(MUSIC,bell(deg+12,.32,.073,'chime'),at+offset,.27 if n%2==0 else -.22)
# Original toy-mallet and marimba groove with a clear clap on 2 and 4.
chords=((48,(60,64,67)),(43,(55,59,62)),(45,(57,60,64)),(41,(53,57,60)),
        (48,(60,64,67)),(43,(55,59,62)),(45,(57,60,64)),(41,(53,57,60)),
        (48,(60,64,67)),(43,(55,59,62)),(41,(53,57,60)),(48,(60,64,67)))
for i,(root,chord) in enumerate(chords):
    at=55+2*i
    for off,n,vol in ((0,root,.12),(.75,root+12,.06),(1,root,.10),(1.75,root+7,.067)):
        pan(MUSIC,bell(n,.41,vol,'round'),at+off,-.15)
    for off,p in ((.25,-.32),(.75,.24),(1.25,-.31),(1.75,.22)):
        for j,n in enumerate(chord):pan(MUSIC,bell(n,.235,.022,'round'),at+off+j*.012,p)
    for beat in range(4):
        off=beat*.5
        t,e=env(.13,.004,.022)
        if beat%2==0:
            x=np.sin(math.tau*np.cumsum(66+53*np.exp(-t*40))/SR)*np.exp(-t*29)*.095
        else:
            x=sosfilt(butter(2,(720,2880),'bandpass',fs=SR,output='sos'),R.normal(0,1,len(t)))*np.exp(-t*40)*.15
        pan(MUSIC,e*x,at+off,.12)
        if not (i==11 and beat==3):
            t,e=env(.079,.004,.023)
            x=sosfilt(butter(2,(2000,7600),'bandpass',fs=SR,output='sos'),R.normal(0,1,len(t)))*np.exp(-t*50)
            pan(MUSIC,x*e*.046,at+off+.25,-.30)
for t,n in ((78.26,72),(78.46,76),(78.65,79)):pan(MUSIC,bell(n,.35,.06,'chime'),t,.22)
# Strip the former comparative dialogue only, preserving everything around it.
intro=read(BASE/'EP001_v3_mix_guia.wav')
amb=read(BASE/'EP001_v3_ambiente.wav')
MIX[:55*SR]=intro[:55*SR]
MIX[55*SR-2400:55*SR]*=np.linspace(1,.35,2400)[:,None]
# Preserve the approved V3.2 surprise read before the new size language.
surprise=synth("Nossa! Que sombra gigante é essa?",'ln-008',64,151)
filtered=D/'takes'/'ln-008_fit.wav'
subprocess.run(['ffmpeg','-v','error','-y','-i',str(surprise),'-af',
                'highpass=f=105,lowpass=f=5200','-ac','1','-ar',str(SR),str(filtered)],check=True)
x=read(filtered)[:,0]
active=np.flatnonzero(abs(x)>.012)
assert len(active), "No audible surprise take"
x=x[max(0,active[0]-600):min(len(x),active[-1]+2000)]
assert round(13.1*SR)+len(x)<round(16.9*SR)
x*=.66/np.max(np.abs(x))
k=min(690,len(x)//5)
x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
i0=round(13.1*SR)
duck=np.ones(len(x))*.58
duck[:1200]=np.linspace(1,.58,1200);duck[-1200:]=np.linspace(.58,1,1200)
MIX[i0:i0+len(x)]*=duck[:,None]
MIX[i0:i0+len(x)]+=x[:,None]*np.array([[.72,.68]])
MIX[55*SR:]=np.tile(amb[4*SR:39*SR],(2,1))[:N-55*SR]*.59
replacements=[
(22.00,24.27,"Olha! Sua sombra ficou pequena."),
(45.30,48.10,"Longe da lanterna, a sombra fica pequena."),
(50.70,53.55,"Perto da lanterna, a sombra fica grande."),
]
for a,b,_ in replacements:
    i0,i1=round(a*SR),round(b*SR)
    MIX[i0:i1]=amb[i0:i1]*.60
close=[
(81.78,85.47,"Hoje aprendemos: perto da lanterna, a sombra fica grande."),
(85.61,87.44,"Longe, ela fica pequena."),
(87.88,89.02,"Que legal!"),
]
timing=[]
for i,(a,b,txt) in enumerate(replacements+close):
    raw=synth(txt,'spoken'+str(i),59,159)
    total=len(read(raw))/SR
    speed=max(.92,min(1.75,total/(b-a-.043)))
    fit=D/'takes'/f'spoken{i}_fit.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(raw),'-af',f'atempo={speed:.5f},highpass=f=105,lowpass=f=5200',str(fit)],check=True)
    x=read(fit)[:round((b-a)*SR),0]
    x*=.66/max(np.max(np.abs(x)),.01)
    pan(VOTE,x,a,-.048)
    timing.append([a,round(a+len(x)/SR,3),txt])
# Enforce the two-and-a-half-second music gap; only yard ambience is audible.
MUSIC[79*SR:]=0
assert not np.any(VOTE[79*SR:round(81.78*SR)])
MIX+=MUSIC+VOTE
MIX[-int(.44*SR):]*=np.linspace(1,0,int(.44*SR))[:,None]
assert np.max(np.abs(MIX))<.95
write(D/'EP001_v3_3_mix_guia.wav',MIX)
write(D/'EP001_v3_3_refrain.wav',MUSIC[55*SR:79*SR])
write(D/'EP001_v3_3_new_voice.wav',VOTE)
print('New takes:',timing,'Peak:',np.max(np.abs(MIX)))
def ts(t):
    m,s=divmod(round(t*1000),60000);s,ms=divmod(s,1000)
    return f'00:{m:02d}:{s:02d},{ms:03d}'
old=[
(2.20,5.30,"Vou brincar com a minha lanterna nova!"),
(13.10,15.85,"Nossa, que sombra gigante é essa?"),
(27.10,30.30,"E se você chegar mais perto da luz?"),
]
lines=sorted(old+replacements+[(a,a+3.96,txt) for a,txt,_ in song]+close,key=lambda x:x[0])
(D/'EP001_v3_3.srt').write_text('\n\n'.join(f'{i}\n{ts(a)} --> {ts(b)}\n{x}' for i,(a,b,x) in enumerate(lines,1))+'\n',encoding='utf-8')
