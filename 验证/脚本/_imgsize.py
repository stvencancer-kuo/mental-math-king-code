from PIL import Image
import glob, os
base=r"C:\Users\Vision\Desktop\DSH\王者口算\assets\hero"
for n in ("04_yase.png","04_yase.webp","sp04_yase.png","sp04_yase.webp"):
    p=os.path.join(base,n)
    if not os.path.exists(p): continue
    im=Image.open(p)
    print("%-16s %s %s  %s  %.0f KB" % (n, im.size, im.mode, os.path.splitext(n)[1], os.path.getsize(p)/1024))
# 再抽一个别的英雄做对照
for n in ("03_zhugeliang.webp","sp03_zhugeliang.webp"):
    p=os.path.join(base,n); im=Image.open(p)
    print("%-16s %s %s  %.0f KB" % (n, im.size, im.mode, os.path.getsize(p)/1024))