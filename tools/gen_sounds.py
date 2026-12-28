"""Sinh 16 file chuông WAV vào native-sounds/ (cùng thông số với bản web). Dùng cho CI và build cục bộ."""
import math, os, struct, wave
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'native-sounds')
os.makedirs(OUT, exist_ok=True)
RATE, RING = 22050, 8.0
PRESETS = {
 'bowl':  (440, [(1,1,9),(2.76,.45,5),(5.4,.2,3),(8.93,.08,1.8)]),
 'temple':(262, [(1,1,10),(2,.6,7),(3,.4,5),(4.2,.25,3),(5.4,.12,2)]),
 'chime': (880, [(1,1,6),(2.4,.5,4),(4.1,.3,2.5),(6.3,.15,1.5)]),
 'gong':  (165, [(1,1,11),(1.5,.6,8),(2.3,.4,6),(3.7,.25,4)]),
}
PAT = {'start':[(1,0)],'end':[(.75,0)],'next':[(1,0),(1.26,2.2)],'complete':[(.75,0),(1,2.2),(1.26,4.4)]}
for pn,(base,parts) in PRESETS.items():
  for tn,strikes in PAT.items():
    n = int(RATE*(max(d for _,d in strikes)+RING)); buf = [0.0]*n
    for k,d in strikes:
      s0 = int(d*RATE); f = base*k
      for r,a,dec in parts:
        if f*r >= RATE/2: continue
        w = 2*math.pi*f*r/RATE
        for i in range(min(int(min(dec,RING)*RATE), n-s0)):
          t = i/RATE
          buf[s0+i] += a*(t/0.03 if t<0.03 else 1)*math.exp(-t*math.log(1e4)/dec)*math.sin(w*i)
    pk = max(abs(x) for x in buf); fade = int(RATE*0.5)
    for i in range(fade): buf[n-1-i] *= i/fade
    with wave.open(os.path.join(OUT, f'bell_{pn}_{tn}.wav'),'wb') as wf:
      wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(RATE)
      wf.writeframes(b''.join(struct.pack('<h',int(x/pk*0.7*32767)) for x in buf))
print('OK', len(os.listdir(OUT)), 'files')
