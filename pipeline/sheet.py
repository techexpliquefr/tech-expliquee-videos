import json,subprocess,sys
from PIL import Image
v,l=sys.argv[1],sys.argv[2]
du=json.load(open(f'prev/{v}_{l}.dur.json'));ts=[];t=0
for d in du: ts.append(round(t+d*0.92,2)); t+=d
subprocess.run(['python3','shoot.py',f'/home/claude/te/pages/{v}_{l}.html',f'prev/{v}_{l}']+[str(x) for x in ts],check=True)
W=360;out=Image.new('RGB',(W*3,640*2),'white')
for i,x in enumerate(ts): out.paste(Image.open(f'prev/{v}_{l}_{x}.jpg').resize((W,640)),((i%3)*W,(i//3)*640))
out.save(f'prev/sheet_{v}_{l}.jpg',quality=85)
