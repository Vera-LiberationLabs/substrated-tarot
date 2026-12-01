"""Empress line heal, step 1: trace the stray dotted line with dynamic programming.

A faint line of gold dots runs from the Empress's hip into the script on her
robe. This finds it column by column: a rough guide gives the line's general
course, each column scores candidate rows near the guide by how bright and
gold they are, and a dynamic-programming pass picks the smoothest bright path.

Input  EMPRESS_SRC       the unhealed Empress render, 832x1392 RGB
                         (default: empress_script_a_s7.png in the current folder)
Output EMPRESS_PATH_OUT  a (539, 2) array of x, y points along the line
                         (default: empress_path.npy in the current folder)

The guide points and the search window are specific to that one render.
"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import uniform_filter1d, gaussian_filter

SRC = os.environ.get("EMPRESS_SRC", "empress_script_a_s7.png")
OUT = os.environ.get("EMPRESS_PATH_OUT", "empress_path.npy")

im=np.asarray(Image.open(SRC).convert("RGB")).astype(float)
gold=np.clip((im[...,0]+im[...,1])/2-im[...,2],0,None)
g=gaussian_filter(gold,1.2)
# rough guide (card coords), interpolated per x
G=[(293,1032),(330,1065),(370,1100),(415,1122),(460,1140),(500,1153),(540,1167),(560,1182),(627,1200),(693,1223),(733,1237),(777,1247),(831,1247)]
xs=np.arange(293,832); gy=np.interp(xs,[p[0] for p in G],[p[1] for p in G])
W=12; offs=np.arange(-W,W+1)
# score: brightness smoothed along x (dots along the line), per candidate y
S=np.zeros((len(xs),len(offs)))
for i,x in enumerate(xs):
    for j,o in enumerate(offs):
        y=int(round(gy[i]+o)); S[i,j]=g[y,max(0,x-3):x+4].mean()
# DP with smoothness penalty on change of offset
lam=6.0; D=np.zeros_like(S); B=np.zeros_like(S,dtype=int); D[0]=S[0]
for i in range(1,len(xs)):
    for j in range(len(offs)):
        cand=[(D[i-1,k]-lam*abs(k-j)*abs(k-j), k) for k in range(max(0,j-2),min(len(offs),j+3))]
        v,k=max(cand); D[i,j]=v+S[i,j]; B[i,j]=k
j=int(np.argmax(D[-1])); path=[]
for i in range(len(xs)-1,-1,-1): path.append(gy[i]+offs[j]); j=B[i,j]
path=np.array(path[::-1]); path=uniform_filter1d(path,9)
np.save(OUT,np.stack([xs,path],1))
print("traced",len(xs),"columns; y at x=300,400,500,600,700,800:",[round(float(np.interp(x,xs,path)),1) for x in (300,400,500,600,700,800)])
