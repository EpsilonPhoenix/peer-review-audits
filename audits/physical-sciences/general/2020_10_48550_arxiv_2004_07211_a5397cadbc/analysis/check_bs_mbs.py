# Standalone check of MNIST-360 batch-size tuning (no file reads).
# Selected values hardcoded from Table 9 (MNIST-360 column): (bs, mbs) by buffer.
# Appendix B states stream batch size B = 16 in the experiments.
selected = {
    "ER":      {200: (1, 16),  500: (1, 16),  1000: (4, 16)},
    "A-GEM-R": {200: (16, 128), 500: (16, 128), 1000: (4, 128)},
    "GSS":     {200: (1, 16),  500: (1, 16),  1000: (4, 16)},
    "DER":     {200: (16, 64), 500: (16, 16), 1000: (8, 16)},
    "DER++":   {200: (16, 16), 500: (16, 16), 1000: (16, 128)},
}
N = 16000  # illustrative fixed stream length (examples shown once from the stream)

def updates(bs):
    return N // bs

def buffer_draws(bs, mbs):
    return updates(bs) * mbs

print(f"Stream length N={N} examples; Appendix B stream batch B=16")
for buf in (200, 500, 1000):
    er_bs, er_mbs = selected["ER"][buf]
    der_bs, der_mbs = selected["DER"][buf]
    print(
        f"buffer {buf}: ER bs={er_bs} mbs={er_mbs} updates={updates(er_bs)} "
        f"buffer_draws={buffer_draws(er_bs, er_mbs)} | "
        f"DER bs={der_bs} mbs={der_mbs} updates={updates(der_bs)} "
        f"buffer_draws={buffer_draws(der_bs, der_mbs)} | "
        f"update ratio ER/DER={updates(er_bs)/updates(der_bs):.1f}x"
    )
derpp_bs, derpp_mbs = selected["DER++"][1000]
print(
    f"buffer 1000 DER++: bs={derpp_bs} mbs={derpp_mbs} "
    f"updates={updates(derpp_bs)} buffer_draws={buffer_draws(derpp_bs, derpp_mbs)}"
)
non16 = [(m, b, v[0]) for m, d in selected.items() for b, v in d.items() if v[0] != 16]
print(f"method-buffer settings with bs != 16: {len(non16)} of 15")
print(f"settings: {non16}")
