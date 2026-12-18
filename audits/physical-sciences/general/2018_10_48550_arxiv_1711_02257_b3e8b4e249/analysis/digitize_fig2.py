import struct, zlib, numpy as np, json, os

def read_png(path):
    data=open(path,'rb').read()
    pos=8; idat=b''; w=h=None
    while pos<len(data):
        ln=struct.unpack('>I',data[pos:pos+4])[0]; typ=data[pos+4:pos+8]; chunk=data[pos+8:pos+8+ln]
        if typ==b'IHDR':
            w,h,bd,ct,comp,filt,inter=struct.unpack('>IIBBBBB',chunk)
            assert bd==8 and ct==2 and inter==0, (bd,ct,inter)
        elif typ==b'IDAT':
            idat+=chunk
        pos+=12+ln
    raw=zlib.decompress(idat)
    stride=w*3
    out=np.zeros((h,stride),dtype=np.uint8)
    prev=np.zeros(stride,dtype=np.uint8)
    p=0
    for y in range(h):
        f=raw[p]; p+=1
        line=np.frombuffer(raw[p:p+stride],dtype=np.uint8).astype(np.int16); p+=stride
        if f==0:
            rec=line
        elif f==1:
            rec=line.copy()
            for i in range(3,stride):
                rec[i]=(line[i]+rec[i-3])%256
        elif f==2:
            rec=(line+prev.astype(np.int16))%256
        elif f==3:
            rec=line.copy()
            for i in range(stride):
                a=int(rec[i-3]) if i>=3 else 0
                rec[i]=(line[i]+(a+int(prev[i]))//2)%256
        elif f==4:
            rec=line.copy()
            for i in range(stride):
                a=int(rec[i-3]) if i>=3 else 0
                b=int(prev[i])
                c=int(prev[i-3]) if i>=3 else 0
                pp=a+b-c
                pa,pb,pc=abs(pp-a),abs(pp-b),abs(pp-c)
                pr=a if (pa<=pb and pa<=pc) else (b if pb<=pc else c)
                rec[i]=(line[i]+pr)%256
        else:
            raise ValueError(f)
        out[y]=rec.astype(np.uint8)
        prev=out[y]
    return out.reshape(h,w,3)

def find_axes(img):
    # black pixels approx
    black = (img[:,:,0]<80)&(img[:,:,1]<80)&(img[:,:,2]<80)
    # axis box: long horizontal/vertical lines. Search rows with many black, cols with many black
    rows=np.where(black.sum(axis=1)>300)[0]
    cols=np.where(black.sum(axis=0)>250)[0]
    print("rows>300", rows[:20], rows[-20:])
    print("cols>250", cols[:20], cols[-20:])
    # top/bottom rows are extremes, left/right cols extremes among those
    return rows[0], rows[-1], cols[0], cols[-1]

def extract(path, y_top_label, y_bot_label, x_right=25000):
    img=read_png(path)
    print("\n",path,img.shape)
    top,bottom,left,right=find_axes(img)
    print("box top,bottom,left,right",top,bottom,left,right)
    # colors: blue equal (0,0,255-ish), green gradnorm (0,128,0), orange uncertainty (255,165,0?)
    # Identify by sampling distinct saturated colors clustering: classify pixels
    R=img[:,:,0].astype(int); G=img[:,:,1].astype(int); B=img[:,:,2].astype(int)
    blue=(B>150)&(R<100)&(G<100)
    green=(G>80)&(G<200)&(R<120)&(B<120)&(G>R+20)&(G>B+20)
    orange=(R>200)&(G>80)&(G<200)&(B<100)
    curves={'blue_equal':blue,'green_gradnorm':green,'orange_uncertainty':orange}
    result={}
    for name,mask in curves.items():
        xs=[]; ys=[]
        for x in range(left+1,right):
            yy=np.where(mask[top+1:bottom,x])[0]
            if len(yy):
                # exclude legend area: legend is top right approx x > right-180 and y < top+90 in these figs; handle by skipping that region
                med=np.median(yy)+top+1
                xs.append(x); ys.append(med)
        xs=np.array(xs); ys=np.array(ys)
        # convert to data coords
        xd=(xs-left)/(right-left)*x_right
        yd=y_bot_label + (ys-bottom)/(top-bottom)*(y_top_label-y_bot_label)  # careful: at pixel top -> y_top_label
        # Actually yd = y_bot + (bottom-ys)/(bottom-top)*(y_top-y_bot)
        yd=y_bot_label + (bottom-ys)/(bottom-top)*(y_top_label-y_bot_label)
        result[name]=(xd,yd)
        print(name, "n",len(xd), "x range",xd.min(),xd.max(), "y at start", yd[:3], "y at end median last 20", np.median(yd[-20:]))
    # legend contamination: for x near right but y near top legend contains horizontal sample lines causing median jumps.
    # We'll filter outliers: legend region approximate: if x > right-200 and pixel y < top+100 -> unreliable. Recompute crossings excluding x>right-200? But crossing may be < that anyway.
    # Simpler: compute diff green-orange per common x, smoothed median filter size 21, excluding legend x range for final values we take median before legend?
    # Find common grid
    gx=result['green_gradnorm'][0]; gy=result['green_gradnorm'][1]
    ox=result['orange_uncertainty'][0]; oy=result['orange_uncertainty'][1]
    bx=result['blue_equal'][0]; by=result['blue_equal'][1]
    def interp(x,y,grid):
        return np.interp(grid,x,y)
    grid=np.arange(0,25001,50)
    g=interp(gx,gy,grid); o=interp(ox,oy,grid); b=interp(bx,by,grid)
    # smooth with median-ish moving average 11 points (550 steps)
    def smooth(v,k=11):
        return np.convolve(v,np.ones(k)/k,mode='same')
    gs,os_,bs=smooth(g),smooth(o),smooth(b)
    # exclude legend region impact: legend x_start approx? print values at grid steps
    for step in [0,1000,5000,10000,15000,18000,19000,20000,22000,24000,25000]:
        i=int(step//50)
        print(f" step {step}: equal={bs[i]:.2f} gradnorm={gs[i]:.2f} uncert={os_[i]:.2f}  G-U={gs[i]-os_[i]:+.2f}")
    # crossings G vs U where sign changes, ignoring first 500 steps
    diff=gs-os_
    crossings=[]
    for i in range(10,len(grid)-1):
        if diff[i]==0 or diff[i]*diff[i+1]<0:
            crossings.append((float(grid[i]),float(diff[i]),float(diff[i+1])))
    print("G-U crossings (step,diff,diffnext):",crossings)
    frac_u_better=np.mean(diff[10:][os_[10:]<gs[10:]])
    print("fraction steps>500 where uncertainty < gradnorm:",frac_u_better)
    # final values: use median of last 500 steps before legend contamination? legend is top area, curve at bottom so at x near right legend samples at top will pull median? Our per-x median of all orange/green pixels includes both legend line (top) and curve (bottom) if both in column -> median may be between. That's contamination for x in legend x-range.
    # Estimate legend x range from image: look for orange pixels in top 15% rows
    return result, (top,bottom,left,right)

# T2 fig_p5_4: y axis? ticks 50 to 100. Top of box corresponds slightly above 100, bottom slightly below 50. Need calibration from tick labels positions unknown.
# Instead estimate box mapping using tick marks: small ticks on left axis. Find tick rows: black pixels just left of axis.
# We'll print axis tick detection in extract2
def tick_rows(path):
    img=read_png(path)
    top,bottom,left,right=find_axes(img)
    black=(img[:,:,0]<80)&(img[:,:,1]<80)&(img[:,:,2]<80)
    # ticks extend left of axis ~5px and right? count black in columns left-6:left
    counts=black[:,left-7:left].sum(axis=1)
    rows=np.where(counts>=5)[0]
    print(path,"tick candidate rows",rows)
    return top,bottom,left,right,rows

if __name__=="__main__":
    for f in ["parsed/figures/fig_p5_4.png","parsed/figures/fig_p5_7.png"]:
        tick_rows(f)
    print("\n--- T2 (fig_p5_4) y 50(bottom tick?) to 100(top tick?) calibration approx using box as 47.5..102.5 guess ---")
    extract("parsed/figures/fig_p5_4.png",102.5,47.5)
    print("\n--- T10 (fig_p5_7) y ticks 86..100 approx box 85.5..100.8 ---")
    extract("parsed/figures/fig_p5_7.png",100.8,85.4)
