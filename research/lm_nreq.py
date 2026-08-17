"""What N actually resolves the between-document effect? Effect ~0.3 bits, per-window sd ~0.37-0.44."""
import math
for N,sd in [(100,0.4152),(336,0.3736),(654,0.3603),(1000,0.3471)]:
    for eff in (0.30,0.40):
        # two-sample: need 1.96*sqrt(2)*sd/sqrt(K) < eff
        K=math.ceil((1.96*math.sqrt(2)*sd/eff)**2)
        print(f"  window={N:>5} sd={sd:.3f}  effect={eff:.2f} bits -> need K={K:>3} windows = {K*N:>6,} tokens")
    print()
