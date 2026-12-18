import sys
sys.path.insert(0,'analysis')
from digitize_fig2 import read_png
import numpy as np

def analyse(path, xtick_pix, ytick_pix, ytick_vals):
    img=read_png(path)
    R=img[:,:,0].astype(int); G=img[:,:,1].astype(int); B=img[:,:,2].astype(int)
    masks={
        'equal_blue': (B>150)&(R<100)&(G<100),
        'gradnorm_green': (G>80)&(G<200)&(R<120)&(B<120)&(G>R+20)&(G>B+20),
        'uncertainty_orange': (R>200)&(G>80)&(G<200)&(B<100),
    }
    # calibration linear fits
    # x: pix -> steps 0..25000
    sx,bx=np.polyfit(xtick_pix,[0,5000,10000,15000,20000,25000],1)
    sy,by=np.polyfit(ytick_pix,ytick_vals,1)
    print(path, "x: step=%.6f*pix%+.2f"%(sx,bx), "y: val=%.6f*pix%+.2f"%(sy,by))
    curves={}
    for name,mask in masks.items():
        xs=[]; ys=[]
        H,W=mask.shape
        for x in range(W):
            yy=np.where(mask[:,x])[0]
            # keep pixels inside plot-ish vertical range 20..480 and exclude legend sample lines:
            # legend lines are at top (small row) for x in legend; curve (except at very start) is below them.
            # Use bottom-most (largest row) pixel in column within plot area: for legend x-range this picks curve; elsewhere also curve bottom edge.
            yy=yy[(yy>20)&(yy<480)]
            if len(yy):
                ypix=yy.max()  # bottom edge
                xs.append(sx*x+bx); ys.append(sy*ypix+by)
        curves[name]=(np.array(xs),np.array(ys))
    grid=np.arange(0,25001,25.0)
    vals={}
    for name,(x,y) in curves.items():
        v=np.interp(grid,x,y)
        vals[name]=v
    # median smooth window 21 (525 steps) with edge padding reflect
    def medsmooth(v,k=21):
        pad=k//2
        vp=np.pad(v,pad,mode='edge')
        out=np.empty_like(v)
        for i in range(len(v)):
            out[i]=np.median(vp[i:i+k])
        return out
    sm={k:medsmooth(v) for k,v in vals.items()}
    for step in [0,1000,2500,5000,7500,10000,12500,15000,17500,19000,20000,21000,22000,23000,24000,25000]:
        i=int(round(step/25))
        print(f" {step:5d} equal={sm['equal_blue'][i]:6.2f} grad={sm['gradnorm_green'][i]:6.2f} unc={sm['uncertainty_orange'][i]:6.2f} G-U={sm['gradnorm_green'][i]-sm['uncertainty_orange'][i]:+.2f} G-E={sm['gradnorm_green'][i]-sm['equal_blue'][i]:+.2f}")
    diff=sm['gradnorm_green']-sm['uncertainty_orange']
    # crossings after step 1000
    cross=[]
    for i in range(len(grid)-1):
        if grid[i]<1000: continue
        if diff[i]==0 or diff[i]*diff[i+1]<0:
            # linear interp crossing
            frac=diff[i]/(diff[i]-diff[i+1])
            cross.append(grid[i]+frac*25)
    print(" crossings G-U:", [round(c) for c in cross])
    mask_steps=grid>=1000
    frac_u_better=np.mean(sm['uncertainty_orange'][mask_steps] < sm['gradnorm_green'][mask_steps])
    print(f" fraction steps>=1000 uncertainty<gradnorm: {frac_u_better:.3f}")
    frac_u_better2=np.mean(sm['uncertainty_orange'] < sm['gradnorm_green'])
    print(f" fraction all steps uncertainty<gradnorm: {frac_u_better2:.3f}")
    # monotonic deterioration check for uncertainty: max increase over subsequent? check any increase >0.3pp from min-so-far after peak improvement?
    u=sm['uncertainty_orange']
    # largest upward move between consecutive smoothed points and range
    print(" uncertainty min/max end:", u.min(), u[-1], " max step-to-step increase (per25):", np.diff(u).max())
    # final values at 25000 (edge padded median ok)
    print(" final25000 equal/grad/unc:", sm['equal_blue'][-1], sm['gradnorm_green'][-1], sm['uncertainty_orange'][-1])
    return curves,sm,grid

print("=== T2 right panel fig_p5_4 ===")
analyse("parsed/figures/fig_p5_4.png",[105,207,309,411,513,615],[52,131,210,288,367,446],[100,90,80,70,60,50])
print("\n=== T10 right panel fig_p5_7 ===")
analyse("parsed/figures/fig_p5_7.png",[102,204,306,408,510,612],[55,110,166,221,277,332,388,443],[100,98,96,94,92,90,88,86])
