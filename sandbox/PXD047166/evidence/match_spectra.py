# Matches tryptic peptides to MS2 spectra in the deposited PEAKS spectrum stores 1.p, 2.p, 3.p.
# Usage: python -I match_spectra.py 1.p 2.p 3.p
import sys,re,zlib,struct,bisect
def load(f):
    d=open(f,'rb').read()
    n=(int(d[d.find(b'<total_spectra>')+15:d.find(b'</total_spectra>')]))
    out=[]
    for i in range(n):
        r=d[4096+71*i:4096+71*(i+1)]
        ID,par,scan,ms=struct.unpack('>iiii',r[:16]); pmz,pint,iso,rt=struct.unpack('>ffff',r[16:32]); ch=struct.unpack('>i',r[32:36])[0]
        off,ln,npk=struct.unpack('>qii',r[42:58]); mn,mx,mi=struct.unpack('>fff',r[59:71])
        out.append(dict(scan=scan,ms=ms,pmz=pmz,rt=rt,z=ch,off=off,ln=ln,n=npk,mn=mn,mx=mx,mi=mi))
    return d,out

AA=dict(G=57.02146,A=71.03711,S=87.03203,P=97.05276,V=99.06841,T=101.04768,C=160.03065,L=113.08406,I=113.08406,N=114.04293,D=115.02694,Q=128.05858,K=128.09496,E=129.04259,M=131.04049,H=137.05891,F=147.06841,R=156.10111,Y=163.06333,W=186.07931)
W=18.010565;H=1.007276
def fa(s): return ''.join(s.split())
S=fa('''MCSTMSAPTCLAHLPPCFLLLALVLVPSDASGQSSRNDWQVLQPEGPMLVAEGETLLLRC
MVVGSCTDGMIKWVKVSTQDQQEIYNFKRGSFPGVMPMIQRTSEPLNCDYSIYIHNVTRE
HTGTYHCVRFDGLSEHSEMKSDEGTSVLVKGAGDPEPDLWIIQPQELVLGTTGDTVFLNC
TVLGDGPPGPIRWFQGAGLSREAIYNFGGISHPKETAVQASNNDFSILLQNVSSEDAGTY
YCVKFQRKPNRQYLSGQGTSLKVKAKSTSSKEAEFTSEPATEMSPTGLLVVFAPVVLGLK
AITLAALLLALATSRRSPGQEDVKTTGPAGAMNTLAWSKGQE''')
def tryp(s):
    out=[];st=0
    for m in re.finditer(r'[KR](?!P)',s):
        out.append((st,m.end()));st=m.end()
    out.append((st,len(s)))
    return out
# Q5JXA9 tryptic peptides of 7-35 residues. "long-only" peptides overlap residues 53-150, absent from the
# short isoform (UniProt VSP_034065). Longer peptides of interest are listed explicitly.
peps={}
for a,b in tryp(S):
    p=S[a:b]
    if 7<=len(p)<=35:
        peps[p]='long-only' if (a<150 and b>52) else 'shared'
for p in ['FEGDTLVNR','SAMPEGYVQER','FSVSGEGEGDATYGK','AEVKFEGDTLVNR','LEYNYNSHNVYIMADK']: peps[p]='GFP'
for p in ['ITETESPYQELQGQR','SDVYSDLNTQRPYYK','LVPRGRGAAEAATR']: peps[p]='TYROBP'
for f in sys.argv[1:]:
    d,o=load(f)
    ms2=sorted((x for x in o if x['ms']==2),key=lambda x:x['pmz'])
    keys=[x['pmz'] for x in ms2]
    print('==',f.split('/')[-1],len(o),len(ms2))
    for p,dom in peps.items():
        M=sum(AA[c] for c in p)+W
        hits=[]
        for z in (2,3,4):
            mz=M/z+H
            for x in ms2[bisect.bisect_left(keys,mz*(1-10e-6)):bisect.bisect_right(keys,mz*(1+10e-6))]:
                if x['z']!=z: continue
                b=d[x['off']:x['off']+x['ln']]
                if b[:2]==b'\x78\x01': b=zlib.decompress(b)
                n=x['n']; mzs=struct.unpack('>%df'%n,b[:4*n]); its=struct.unpack('>%df'%n,b[4*n:8*n])
                frags=[]
                acc=H
                for c in p[:-1]: acc+=AA[c]; frags.append(acc)
                acc=W+H
                for c in p[:0:-1]: acc+=AA[c]; frags.append(acc)
                got=0;inten=0
                for fm in frags:
                    j=bisect.bisect_left(mzs,fm-0.02)
                    if j<n and mzs[j]<=fm+0.02: got+=1; inten+=its[j]
                frac=inten/(sum(its) or 1)
                if got>=max(6,len(p)*0.5) and frac>0.15: hits.append((got,round(frac,2),x['scan'],round(x['rt'],1),z))
        if hits:
            print(f'{dom:18s} {p:36s} n={len(hits)} best={max(hits)}')
