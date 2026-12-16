import cv2,numpy as np,sys
O='out/'
def g(names,f,cols=4,w=480):
    T=[]
    for n in names:
        a=cv2.resize(cv2.imread(f'{O}{n}_a.png'),(w,int(w*1.25)),interpolation=cv2.INTER_AREA); h=a.shape[0]
        for i in range(1,10):
            for (p,q) in(((int(w*i/10),0),(int(w*i/10),h)),((0,int(h*i/10)),(w,int(h*i/10)))): o=a.copy(); cv2.line(o,p,q,(255,255,255),1); cv2.line(o,(p[0]+1,p[1]+1),(q[0]+1,q[1]+1),(0,0,0),1); a=cv2.addWeighted(o,.42,a,.58,0)
            for t,(x,y) in((str(i*10),(int(w*i/10)-9,11)),(str(i*10),(1,int(h*i/10)+4))): cv2.putText(a,t,(x,y),0,.36,(0,0,0),3,cv2.LINE_AA); cv2.putText(a,t,(x,y),0,.36,(0,255,255),1,cv2.LINE_AA)
        cv2.putText(a,n,(26,30),0,.6,(0,0,0),4,cv2.LINE_AA); cv2.putText(a,n,(26,30),0,.6,(255,255,255),1,cv2.LINE_AA); T.append(a)
    while len(T)%cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(f,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,86])
F=dict(neon='neonsign neonnoir cyberpunk synthwave vaporwave blacklight noir acid',after='wasteland overgrown dieselpunk grimdark cosmic biomech concrete gothic',future='atomic steampunk cassette solarpunk spaceage hud y2k indofuture',strange='surreal psychedelic liminal dreamcore opart glitch analog impossible',film='symmetry onepoint tealorange bleach giallo golden amber chiaro',poster1='nouveau artdeco constructivism bauhaus destijl swiss midcentury travel',poster2='popart punk memphis grunge collage riso maximal minimal',hand='ukiyoe inkwash watercolour impression expression cubism linocut engraving',india='stained madhubani warli gond miniature ajrakh trucks filmposter',toys='matchbox kolam pixel voxel lowpoly isometric cel clay',screens='papercraft dither skeuo aero flat neumorph glass neobrutalism',s2='brutalist bento darktool win95 terminal editorial')
for k,v in F.items(): g(v.split(),f'/tmp/g_{k}.jpg')
