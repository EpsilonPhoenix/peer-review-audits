# Standalone comparison of the Original NMS and Cluster-NMS rows for the
# retrained YOLACT model. Metric values copied directly from that table.
labels = ["AP","AP50","AP75","AP_S","AP_M","AP_L","AR1","AR10","AR100","AR_S","AR_M","AR_L"]
original = [29.7,48.3,31.0, 9.4,32.2,49.8, 27.5,40.1,41.7, 18.7,45.8,62.8]
cluster  = [29.7,48.3,31.0, 9.4,32.2,49.7, 27.5,40.1,41.7, 18.8,45.8,62.8]
for lab, o, c in zip(labels, original, cluster):
    mark = "" if o == c else "   <-- differs"
    print(f"{lab:6s} Original={o:5.1f} Cluster={c:5.1f} diff={c-o:+.1f}{mark}")
