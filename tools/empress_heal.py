"""Empress line heal, step 2: clone texture along the traced path.

Draws the traced path as a one-pixel line, builds a feathered band around it
(fully replaced within r_in px of the path, fading out by r_out px), and fills
the band with the picture's own texture from `offset` px below. Nothing is
painted or generated; every new pixel is a pixel from the same render.

Usage  python empress_heal.py [r_in] [r_out] [offset]     (defaults 4 7 15)

Input  EMPRESS_SRC   the unhealed Empress render, 832x1392 RGB
                     (default: empress_script_a_s7.png in the current folder)
       EMPRESS_PATH  the line as (x, y) points
                     (default: empress_path_fixed.npy next to this script)
Output EMPRESS_OUT   the healed render (default: empress_healed.png in the current folder)
"""
import os
import numpy as np, sys
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("EMPRESS_SRC", "empress_script_a_s7.png")
PATH = os.environ.get("EMPRESS_PATH", os.path.join(HERE, "empress_path_fixed.npy"))
OUT = os.environ.get("EMPRESS_OUT", "empress_healed.png")

im=np.asarray(Image.open(SRC).convert("RGB")).astype(float); H,W=im.shape[:2]
P=np.load(PATH)
line=Image.new("L",(W,H),0); ImageDraw.Draw(line).line([tuple(p) for p in P],fill=255,width=1)
d=distance_transform_edt(np.asarray(line)==0)
r_in,r_out=float(sys.argv[1]) if len(sys.argv)>1 else 4.0, float(sys.argv[2]) if len(sys.argv)>2 else 7.0
a=np.clip((r_out-d)/(r_out-r_in),0,1); a=gaussian_filter(a,0.6)
off=int(sys.argv[3]) if len(sys.argv)>3 else 15
src=np.roll(im,-off,axis=0)   # pixel (y) takes the pixel from (y+off)
out=im*(1-a[...,None])+src*a[...,None]
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(OUT)
print("masked px (a>0.5):",int((a>0.5).sum()))
