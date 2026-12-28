import sys
from PIL import Image
ids=[int(x) for x in sys.argv[2:]]
ims=[Image.open(f'shots/c{i:03d}.png').resize((960,540)) for i in ids]
cols=2; rows=(len(ims)+1)//2
S=Image.new('RGB',(960*cols,540*rows),'white')
for k,im in enumerate(ims): S.paste(im,((k%cols)*960,(k//cols)*540))
S.save(sys.argv[1])
