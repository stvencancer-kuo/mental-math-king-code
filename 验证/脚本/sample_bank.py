import re,random,sys
sys.path.insert(0,r"C:\Users\Vision\Desktop\DSH\_extract\assets\bank")
from _check_quality import load
data,_=load()
random.seed(3)
for t in ("addsub","mul","unit","factor","letter"):
    print("=== "+t)
    for s,a,ws in random.sample(data[t],6):
        print("  %-34s a=%-9s w=%s"%(s,a,ws))
