"""Scratch PT-BR dialogue, original procedural Foley, and captions for EP-001 V3."""
from pathlib import Path
import math, os, shlex, subprocess, sys, wave
import numpy as np
from scipy.signal import butter,sosfilt
OUT=Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
SR=48000
DURATION=63
N=SR*DURATION
T=np.arange(N)/SR
R=np.random.default_rng(47)
LINES=[
 ("ln-005",2.20,5.30,"Vou brincar com a minha lanterna nova!"),
 ("ln-010",22.00,24.20,"Olha! Sua sombra ficou menor."),
 ("ln-020",27.10,30.30,"E se você chegar mais perto da luz?"),
 ("ln-030",45.30,48.10,"Longe da lanterna, a sombra fica menor."),
 ("ln-040",50.70,53.50,"Perto da lanterna, a sombra fica maior."),
]
def filt(x,edges):
    return sosfilt(butter(2,edges,'bandpass',fs=SR,output='sos'),x)
def clock(t):
    m,s=divmod(round(t*1000),60000);s,ms=divmod(s,1000)
    return f"00:{m:02d}:{s:02d},{ms:03d}"
def stereo(buf,x,start,p=0):
    i=round(start*SR);x=x[:N-i]
    if not len(x):return
    buf[i:i+len(x),0]+=x*math.sqrt((1-p)/2)
    buf[i:i+len(x),1]+=x*math.sqrt((1+p)/2)
amb=np.zeros((N,2),np.float32);voice=np.zeros_like(amb)
for side in (-.66,.66):
    x=filt(R.normal(0,1,N),(100,620))
    stereo(amb,x*(.017+.008*np.sin(T*.80+side)),0,side)
for a in (1.34,6.95,10.8,15.08,24.8,32.5,37.31,43.14,48.8,55.71,60.78):
    for j in range(2):
        u=np.arange(round((.07+j*.023)*SR))/SR
        hz=2240+j*260+450*np.sin(math.pi*u/u[-1])
        x=np.sin(2*np.pi*np.cumsum(hz)/SR)*np.sin(math.pi*u/u[-1])**2*.024
        stereo(amb,x,a+j*.13,-.60 if j else .49)
def foot(t,volume,p,boy=False):
    x=np.arange(round(.115*SR))/SR
    f=filt(R.normal(0,1,len(x)),(135,1650 if boy else 1150))
    f=(f*.7+np.sin(x*math.tau*(113 if boy else 138))*.3)*np.minimum(1,x*280)*np.exp(-x*35)
    stereo(amb,f*volume,t,p)
for a,b,k,p,isboy in ((.23,4.52,.35,-.53,True),(7.17,9.53,.28,-.22,False),(17.91,21.30,.33,.34,False),(34.18,38.00,.35,.16,False),(43.55,45.90,.32,.24,False),(48.77,52.08,.33,.08,False),(55.41,56.24,.36,.28,False)):
    for t in np.arange(a,b,k):foot(t,R.uniform(.047,.081),p,isboy)
foot(5.30,.129,-.24,True)
foot(12.16,.096,.14)
# Exact switch click and delayed, soft closing musical punctuation.
u=np.arange(round(.084*SR))/SR
stereo(amb,(filt(R.normal(0,1,len(u)),(900,4700))*.16+np.sin(u*math.tau*1200)*.15)*np.minimum(1,u*600)*np.exp(-100*u),6.30,-.32)
for start,hz in ((57.85,523.25),(58.03,659.25),(58.26,783.99)):
    u=np.arange(round(.72*SR))/SR
    stereo(amb,(np.sin(u*math.tau*hz)+np.sin(u*math.tau*hz*2)*.23)*np.minimum(1,115*u)*np.exp(-5.0*u)*.046,start,.20)
takes=[]
speech_args=shlex.split(os.environ.get("PIPOLE_ESPEAK","espeak-ng"))
for i,(line,a,b,text) in enumerate(LINES,1):
    wav=OUT/(line+'.scratch.wav')
    fit=OUT/(line+'.fit.wav')
    subprocess.run(speech_args+['-v','pt-br','-s','157','-p','59','-w',str(wav),text],check=True)
    with wave.open(str(wav)) as w: raw=w.getnframes()/w.getframerate()
    speed=max(.92,min(1.94,raw/(b-a-.04)))
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(wav),'-af',
                    f'atempo={speed:.7f},highpass=f=105,lowpass=f=5200',
                    '-ac','1','-ar',str(SR),str(fit)],check=True)
    with wave.open(str(fit)) as w: x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(np.float32)/32768
    x=x[:round((b-a)*SR)]
    edge=min(len(x)//4,round(SR*.025))
    if edge: x[:edge]*=np.linspace(0,1,edge); x[-edge:]*=np.linspace(1,0,edge)
    peak=np.max(np.abs(x))
    if peak>0: x*=.66/peak
    stereo(voice,x,a,-.10)
    i0=round(a*SR);i1=i0+len(x)
    amb[i0:i1]*=.52
    takes.append((line,round(a,3),round(a+len(x)/SR,3),round(speed,3)))
def write(path,buf):
    with wave.open(str(path),'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
        w.writeframes(np.clip(buf*32767,-32768,32767).astype('<i2').tobytes())
env=(np.clip(T/.35,0,1)*np.clip((DURATION-T)/.55,0,1))[:,None]
write(OUT/'EP001_v3_voz_guia.wav',voice)
write(OUT/'EP001_v3_ambiente.wav',amb*env)
write(OUT/'EP001_v3_mix_guia.wav',(amb+voice)*env)
(OUT/'EP001_v3.srt').write_text('\n'.join(f'{i}\n{clock(a)} --> {clock(b)}\n{text}\n' for i,(_,a,b,text) in enumerate(LINES,1)),encoding='utf-8')
(OUT/'scratch_timing.tsv').write_text("line_id\tstart_seconds\tend_seconds\tspeed_factor\n"+''.join('\t'.join(map(str,x))+'\n' for x in takes))
print(takes)
