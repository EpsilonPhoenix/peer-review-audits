import math
# Independent recomputation for meta ticket tkt_9ef761c6e293 (Tables 3-4).
# Hardcoded Table 1 means/SDs/correlations and Tables 3-4 coefficients.
# Generous rounding: -0.001 (3dp) gets 0.0005 half-width even in Model VI.
n=520
factor=(n-1)/n
means={"ESG":59.624,"E":53.688,"S":61.158,"G":66.189,"Lev":3.937,"LogSales":3.449,"GDP":3.017,"C1":0.471,"C2":0.173,"C3":0.115,"C4":0.202,"S21":0.096,"S22":0.115,"S23":0.058,"S31":0.221,"S44":0.212,"S48":0.048,"Slack":1.750,"GID":0.883}
# text sector shares as alternative to Table 1 sector means
alt_means=dict(means)
alt_means.update({"S21":0.0962,"S22":0.1538,"S23":0.0577,"S31":0.221,"S44":0.2115,"S48":0.0673})
sds={"ESG":10.323,"E":14.047,"S":10.688,"G":13.177,"Slack":1.826,"GID":0.479}
corr={("ESG","Slack"):-0.130,("E","Slack"):-0.043,("S","Slack"):-0.184,("G","Slack"):-0.116,("ESG","GID"):0.103,("E","GID"):0.103,("S","GID"):0.050,("G","GID"):0.117}
def cov(a,b): return factor*corr[(a,b)]*sds[a]*sds[b]
def cov_half(a,b): return 0.0005*sds[a]*sds[b]+abs(corr[(a,b)])*0.0005*(sds[a]+sds[b])
def eprod(a,b): return means[a]*means[b]+cov(a,b)
def eprod_half(a,b): return cov_half(a,b)+0.0005*abs(means[a])+0.0005*abs(means[b])
models=[
 ("Table3_V",-0.178,{"S21":0.011,"S22":-0.023,"S23":-0.061,"S31":-0.085,"S44":-0.028,"S48":-0.023,"C1":-0.115,"C2":-0.014,"C3":-0.035,"C4":-0.059,"LogSales":0.041,"Lev":-0.009,"GDP":0.122,"Slack":-0.011,"ESG":-0.001},0.001,0.0005,"ESG","Slack",{}),
 ("Table3_VI",-0.161,{"S21":0.073,"S22":0.017,"S23":-0.001,"S31":-0.004,"S44":0.028,"S48":0.008,"C1":-0.071,"C2":-0.001,"C3":-0.012,"C4":-0.027,"LogSales":0.039,"Lev":-0.009,"GDP":0.124,"Slack":-0.010,"E":-0.001},0.0005,0.00005,"E","Slack",{}),
 ("Table3_VII",-0.189,{"S21":-0.004,"S22":-0.026,"S23":-0.066,"S31":-0.094,"S44":-0.037,"S48":-0.034,"C1":-0.128,"C2":-0.020,"C3":-0.044,"C4":-0.073,"LogSales":0.041,"Lev":-0.009,"GDP":0.124,"Slack":-0.007,"S":-0.001},0.0001,0.00005,"S","Slack",{}),
 ("Table3_VIII",-0.239,{"S21":0.018,"S22":-0.026,"S23":-0.065,"S31":-0.077,"S44":-0.027,"S48":-0.030,"C1":-0.143,"C2":-0.020,"C3":-0.047,"C4":-0.077,"LogSales":0.032,"Lev":-0.009,"GDP":0.139,"Slack":0.014,"G":-0.0006},0.0005,0.00005,"G","Slack",{"G":0.00005}),
 ("Table4_9",-0.212,{"S21":-0.004,"S22":-0.029,"S23":-0.029,"S31":-0.081,"S44":-0.021,"S48":-0.016,"C1":-0.129,"C2":-0.021,"C3":-0.039,"C4":-0.072,"LogSales":0.043,"Lev":-0.009,"GDP":0.124,"GID":0.015,"ESG":-0.001},0.001,0.0005,"ESG","GID",{}),
 ("Table4_10",-0.254,{"S21":0.0,"S22":-0.030,"S23":-0.030,"S31":-0.070,"S44":-0.018,"S48":-0.015,"C1":-0.134,"C2":-0.025,"C3":-0.045,"C4":-0.076,"LogSales":0.045,"Lev":-0.009,"GDP":0.123,"GID":0.021,"E":-0.0007},0.001,0.0005,"E","GID",{"E":0.00005}),
 ("Table4_11",-0.208,{"S21":-0.008,"S22":-0.026,"S23":-0.045,"S31":-0.080,"S44":-0.026,"S48":-0.019,"C1":-0.139,"C2":-0.027,"C3":-0.047,"C4":-0.082,"LogSales":0.046,"Lev":-0.009,"GDP":0.120,"GID":-0.022,"S":-0.001},-0.0001,0.00005,"S","GID",{}),
 ("Table4_12",-0.288,{"S21":-0.006,"S22":-0.037,"S23":-0.027,"S31":-0.077,"S44":-0.024,"S48":-0.021,"C1":-0.168,"C2":-0.031,"C3":-0.057,"C4":-0.101,"LogSales":0.040,"Lev":-0.009,"GDP":0.144,"GID":0.019,"G":-0.0004},0.001,0.0005,"G","GID",{"G":0.00005}),
]
for label,const,coefs,inter,inter_hw,f,m,special in models:
    base=const+sum(c*means[k] for k,c in coefs.items())
    alt_base=const+sum(c*alt_means[k] for k,c in coefs.items())
    half0=0.0005+sum(special.get(k,0.0005)*abs(means[k])+abs(c)*0.0005 for k,c in coefs.items())
    ep=eprod(f,m); cv=cov(f,m)
    raw=base+inter*ep; half_raw=half0+inter_hw*abs(ep)+abs(inter)*eprod_half(f,m)
    cent=base+inter*cv; half_cent=half0+inter_hw*abs(cv)+abs(inter)*cov_half(f,m)
    full_cent=base-coefs[f]*means[f]-coefs[m]*means[m]+inter*cv
    raw_contains=(raw-half_raw<=0.0695) and (raw+half_raw>=0.0685)
    cent_contains=(cent-half_cent<=0.0695) and (cent+half_cent>=0.0685)
    full_contains=(full_cent-half_cent<=0.0695) and (full_cent+half_cent>=0.0685)
    alt_raw=alt_base+inter*ep
    print(f"{label}: raw_pred={raw:.4f} raw_interval=[{raw-half_raw:.4f},{raw+half_raw:.4f}] contains={raw_contains} centred_hybrid_pred={cent:.4f} interval=[{cent-half_cent:.4f},{cent+half_cent:.4f}] contains={cent_contains} fully_centred_mains_pred={full_cent:.4f} contains={full_contains} alt_sector_raw_pred={alt_raw:.4f}")
