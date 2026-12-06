"""Generate the EP001 V4 review mix from scratch (no network, paid voices or source audio)."""
import os, sys, math, shlex, subprocess, wave
from pathlib import Path
import numpy as np
D=Path(sys.argv[1]).resolve();D.mkdir(parents=True,exist_ok=True)
SR=48000; duration=68; buf=np.zeros((SR*duration,2),np.float32);rng=np.random.default_rng(601)
def put(x,t,pan=0):
 j=round(t*SR);x=x[:len(buf)-j]
 buf[j:j+len(x),0]+=x*math.sqrt((1-pan)/2);buf[j:j+len(x),1]+=x*math.sqrt((1+pan)/2)
def time(n):return np.arange(round(n*SR))/SR
def colored(n,win):
 x=rng.normal(0,1,n+win-1)
 y=np.convolve(x,np.hanning(win)/max(1,np.hanning(win).sum()),'valid')
 return y/max(.001,np.sqrt(np.mean(y*y)))
def toc(t,amp=.16,pan=.35):
 u=time(.31); main=np.sin(2*np.pi*(195*u+22*(1-np.exp(-31*u))/31))
 x=(main+.34*np.sin(2*np.pi*610*u)*np.exp(-25*u)+.09*colored(len(u),9))*np.exp(-23*u)
 put(x*np.minimum(u/.002,1)*amp,t,pan)
def foot(t,amp,pan):
 u=time(.14);noise=colored(len(u),28)
 x=(.64*noise+.24*np.sin((105*u+29*(1-np.exp(-33*u))/33)*2*np.pi))*np.exp(-32*u)*np.minimum(u/.009,1)
 put(amp*x,t,pan)
def roll(a,b,pan):
 u=time(b-a);w=colored(len(u),23)
 env=np.sin(np.pi*np.minimum(1,u/(b-a)))**.73
 roll=.013*w*env*(.64+.36*np.sin(2*np.pi*(13*u-3*u*u/max(.1,b-a)))**2)
 put(roll,a,pan)
def bell(t, f, amp, pan):
 u=time(.58);p=2*np.pi*f*u
 x=(np.sin(p)+.15*np.sin(2.01*p)*np.exp(-7*u))*np.minimum(u/.014,1)*np.exp(-7*u)
 put(x*amp,t,pan)
# Low patio air plus occasional distant insects, with no cue at the instant of discovery.
for k in (0,1):
 n=len(buf);raw=colored(n,60);u=np.arange(n)/SR
 buf[:,k]+=.0040*raw*np.minimum(u/.5,1)*np.minimum((duration-u)/.32,1)
for t in [4.9,12.7,24.3,33.3,50.0,59.3]:
 u=time(.39);x=.008*np.sin(2*np.pi*(2320*u+82*u*u))*np.sin(np.pi*u/.39)**2*np.sin(2*np.pi*11*u)**2
 put(x,t,-.47)
for a,b,p in [(0,1.19,.34),(42.20,45.9,-.09),(62.25,66.08,.22)]:roll(a,b,p)
toc(1.19,.17);toc(42.15,.087,.18);toc(46.0,.075,-.37);toc(66.05,.17,.35)
for a,b,step,amp,pan in [(1.79,3.11,.19,.065,-.27),(3.18,3.92,.25,.061,-.14),(6.26,7.63,.36,.049,-.34),(10.55,12.08,.41,.048,-.17),(28.6,31.1,.51,.054,-.19),(31.3,39.7,.31,.052,.03),(47.6,53.65,.26,.051,-.03),(55.15,55.75,.31,.047,-.3),(62.25,65.7,.29,.053,.01)]:
 for i,t in enumerate(np.arange(a,b,step)):foot(t,amp*(.82+.18*(i%2)),pan+.13*((i%2)-.5))
for t,f,v in [(44.86,523,.026),(45.12,659,.024),(55.40,523,.025),(55.68,784,.023),(60.1,659,.016),(67.00,523,.022),(67.25,659,.015)]:
 bell(t,f,v,-.16)
es=shlex.split(os.environ.get('PIPOLE_ESPEAK','espeak-ng'))
voices=[(7.48,'Ô, grandão… dá licença?',149,-.31),(44.05,'Pegou!',161,-.24)]
if '--no-voice' not in sys.argv:
 for i,(t,words,speed,pan) in enumerate(voices):
  src=D/f'take_{i+1}.wav'
  subprocess.run(es+['-v','pt-br','-s',str(speed),'-p','66','-w',str(src),words],check=True)
  raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(src),'-ac','1','-ar',str(SR),'-f','s16le','-'])
  a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
  put(a*(.32/max(.20,float(abs(a).max()))),t,pan)
with wave.open(str(D/'Pipole_EP001_V4_Guia.wav'),'wb') as f:
 f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR)
 f.writeframes(np.round(np.clip(buf,-.99,.99)*32767).astype('<i2').tobytes())
(D/'legendas.srt').write_text('1\n00:00:07,480 --> 00:00:10,600\nÔ, grandão… dá licença?\n\n2\n00:00:44,050 --> 00:00:45,100\nPegou!\n',encoding='utf-8')
