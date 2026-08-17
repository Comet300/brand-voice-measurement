import math
print("="*100)
print("10. HOW MANY REAL MARKETING ASSETS DOES EACH THRESHOLD COST?")
print("    Asset lengths from the brief: tagline 5, product description 60, landing page 300, blog post 900")
print("="*100)
mix = {"tagline":5,"product description":60,"landing page":300,"blog post":900}
targets = [("50 (vendor floor, LIWC summary/linguistic)",50),
           ("100 (LIWC Test Kitchen eligibility floor)",100),
           ("200 (Receptiviti floor, psych processes)",200),
           ("300",300),("1,000",1000),
           ("3,000 (tier-b median-ish entry)",3000),
           ("5,000 (Eder stylometric floor)",5000),
           ("9,000 (tier-b median)",9000),
           ("25,000",25000),("29,000 (tier-c median)",29000),("99,000 (tier-d median)",99000)]
print(f"{'total words needed':<42}"+"".join(f"{k:>22}" for k in mix))
for lab,N in targets:
    line=f"{lab:<42}"
    for k,L in mix.items():
        line+=f"{math.ceil(N/L):>22,}"
    print(line)

print("\nA 'realistic' balanced brand corpus: 20 taglines + 50 product descriptions + 10 landing pages + 5 blog posts")
tot = 20*5+50*60+10*300+5*900
print(f"  = {20*5} + {50*60} + {10*300} + {5*900} = {tot:,} words   ({tot/900:.1f} blog-post-equivalents)")
print("  -> clears 5,000 (Eder) and the entry of tier (b); does NOT clear tier (b) median (~9,000),")
print("     tier (c) median (~29,000) or anything in tier (d).")
big = 100*5 + 300*60 + 40*300 + 30*900
print(f"\nA LARGE brand corpus: 100 taglines + 300 product descriptions + 40 landing pages + 30 blog posts = {big:,} words")
print("  -> clears tier (b) fully and the median of tier (c). Tier (d) still out of reach.")

print("\n"+"="*100)
print("11. MULTIPLE COMPARISONS on a two-brand full-output comparison")
print("="*100)
for m in (117,113,102,30):
    print(f"  m={m:>4} tests at alpha=.05: expected false positives = {m*0.05:>5.2f}; P(>=1) = {1-0.95**m:.4f}; Bonferroni alpha = {0.05/m:.5f} (z={1.96 if m==1 else 0:.2f}->{__import__('statistics').NormalDist().inv_cdf(1-0.025/m):.2f})")
print("\n  Bonferroni z inflation over 117 tests: 3.48/1.96 = %.2f -> N must rise by %.2fx for the same MDD"%(3.48/1.96,(3.48/1.96)**2))
