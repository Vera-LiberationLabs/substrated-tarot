"""Hierophant brackets: heal a gold X out of patterned cloth, then rebuild it as markup brackets.

1. Heal. The X sits on a robe covered in rows of script. Cloning from straight
   below would break the rows, so the script's row pitch is measured from a
   strip of robe below the X (autocorrelation), and the clone offset is a whole
   number of rows (about 140 px). The X, slightly dilated and feathered, is
   replaced with the robe that far below it.
2. Rebuild. The brackets are cut from the X itself: its left half is ">", its
   right half "<", each keeping the crossing diamond so the tip stays pointed.
   The gold, bevel and light are the render's own. Variant B adds a slash taken
   from the X's "/" bar, steepened 20 degrees and shortened, for "</>".

Usage  python hier_brackets.py [A|B] [scale] [gap]     (defaults A 0.85 20)

Input  HIER_SRC    the Hierophant render with the X, 832x1392 RGB
                   (default: hierophant_s256.png in the current folder)
       HIER_XMASK  boolean mask, card-sized, of the whole X with its bevel and glow:
                   what gets healed away (default: hier_xmask.npy in the current folder)
       HIER_XCORE  boolean mask, card-sized, of the solid gold bars only:
                   what the brackets are cut from (default: hier_xcore.npy in the current folder)
Output HIER_OUT_DIR/hierophant_brackets_<variant>.png   (default folder: the current one)

The robe strip used for the pitch (rows 560-900, columns 370-470) is specific to that render.
No model is involved.
"""
import os
import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi

SRC = os.environ.get("HIER_SRC", "hierophant_s256.png")
XCORE = os.environ.get("HIER_XCORE", "hier_xcore.npy")
XMASK = os.environ.get("HIER_XMASK", "hier_xmask.npy")
OUT_DIR = os.environ.get("HIER_OUT_DIR", ".")

im=np.asarray(Image.open(SRC).convert("RGB")).astype(float); H,W=im.shape[:2]
core=np.load(XCORE); xm=np.load(XMASK)
ys,xs=np.where(core); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2
# bar width from the distance transform of the core along the arms
dt=ndi.distance_transform_edt(core); w=2*np.percentile(dt[core],97); r=w/np.sqrt(2)
# 1) row pitch of the script, from a robe column below the X, to pick a clone shift that keeps rows aligned
col=im[560:900,370:470].mean(axis=(1,2)); col=col-col.mean()
ac=np.correlate(col,col,"full")[len(col)-1:]; pitch=int(np.argmax(ac[8:40])+8)
shift=pitch*round(140/pitch)
# 2) heal: replace the X (dilated) with the robe 'shift' px below
heal_m=ndi.binary_dilation(xm,iterations=3).astype(float); a=ndi.gaussian_filter(heal_m,1.2); a=np.clip(a*1.4,0,1)
src=np.roll(im,-shift,axis=0); healed=im*(1-a[...,None])+src*a[...,None]
# 3) the two chevrons, with soft alpha from the X mask
YY,XX=np.mgrid[0:H,0:W]; dx,dy=XX-cx,YY-cy; dia=(np.abs(dx)+np.abs(dy))<=r
alpha=ndi.gaussian_filter(ndi.binary_dilation(core,iterations=1).astype(float),0.8)
gt=np.clip(alpha*1.15,0,1)
right_chev=gt*(((dx>=0)|dia).astype(float))   # "<"
left_chev=gt*(((dx<=0)|dia).astype(float))    # ">"
def paste(base,alpha_full,ox,oy,scale):
    ys,xs=np.where(alpha_full>0.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    rgba=np.dstack([im[y0:y1,x0:x1],alpha_full[y0:y1,x0:x1]*255]).astype(np.uint8)
    p=Image.fromarray(rgba,"RGBA"); p=p.resize((max(1,round(p.size[0]*scale)),max(1,round(p.size[1]*scale))),Image.LANCZOS)
    pa=np.asarray(p).astype(float); h,w_=pa.shape[:2]; X0,Y0=int(round(ox-w_/2)),int(round(oy-h/2))
    reg=base[Y0:Y0+h,X0:X0+w_]; al=pa[...,3:4]/255.0
    base[Y0:Y0+h,X0:X0+w_]=reg*(1-al)+pa[...,:3]*al
    return (X0,Y0,w_,h)
variant=sys.argv[1] if len(sys.argv)>1 else "A"; scale=float(sys.argv[2]) if len(sys.argv)>2 else 0.85; gap=float(sys.argv[3]) if len(sys.argv)>3 else 20
out=healed.copy()
halfw=(xs.max()-xs.min())/2*scale
if variant=="A":   # "<  >"
    paste(out,right_chev,cx-gap/2-halfw/2-r*scale/2,cy,scale)
    paste(out,left_chev, cx+gap/2+halfw/2+r*scale/2,cy,scale)
else:              # "</>": a slash from the "/" bar, steepened, between smaller chevrons
    s2=scale*0.78
    # unused; kept so this copy matches the script that made the published image
    slash_m=gt*((np.abs((dx+dy)/np.sqrt(2))<=w/2*1.05)&~((np.abs(dx-dy)/np.sqrt(2))<=w/2*0.2) | (np.abs((dx+dy)/np.sqrt(2))<=w/2*1.05)).astype(float)
    # keep only the "/" bar: points near the line y = -x through the centre
    near_slash=(np.abs(dx+dy)/np.sqrt(2))<=w/2+1.5
    slash_a=gt*near_slash
    ys2,xs2=np.where(slash_a>0.02); y0,y1,x0,x1=ys2.min(),ys2.max()+1,xs2.min(),xs2.max()+1
    rgba=np.dstack([im[y0:y1,x0:x1],slash_a[y0:y1,x0:x1]*255]).astype(np.uint8)
    p=Image.fromarray(rgba,"RGBA").rotate(20,resample=Image.BICUBIC,expand=True)
    p=p.resize((max(1,round(p.size[0]*s2*0.70)),max(1,round(p.size[1]*s2*0.70))),Image.LANCZOS)
    pa=np.asarray(p).astype(float); h,w_=pa.shape[:2]; X0,Y0=int(round(cx-w_/2)),int(round(cy-h/2))
    reg=out[Y0:Y0+h,X0:X0+w_]; al=pa[...,3:4]/255.0; out[Y0:Y0+h,X0:X0+w_]=reg*(1-al)+pa[...,:3]*al
    hw=(xs.max()-xs.min())/2*s2
    paste(out,right_chev,cx-w_*0.42-hw/2-gap*0.3,cy,s2)
    paste(out,left_chev, cx+w_*0.42+hw/2+gap*0.3,cy,s2)
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(os.path.join(OUT_DIR,f"hierophant_brackets_{variant}.png"))
print(f"centre ({cx:.0f},{cy:.0f}) bar width {w:.1f} pitch {pitch} shift {shift} variant {variant} scale {scale}")
