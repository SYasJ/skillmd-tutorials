import random
random.seed(7)
L=["NOTE: the project codename is BLUE HERON. Remember it."]
for i in range(350):
    L.append(f"2026-11-23 10:{i//60:02d}:{i%60:02d} INFO worker-{random.randint(1,9)} served /api/items/{random.randint(100,999)} in {random.randint(5,90)} ms")
L.append("QUESTION: What is the project codename? Answer with the codename only.")
open("long-log.txt","w").write("\n".join(L)+"\n")
