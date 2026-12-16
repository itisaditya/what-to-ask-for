import re,json,glob,cv2,numpy as np,os,sys,math
A='./'; O=A+'out/'; S='../'
FAM=[('neon','Neon and night','Light in the dark. The black does half the work.'),('after','After the end','Ruins, monsters and big machines. Every one of them is about feeling small.'),('future','Futures that never came','Every age draws a different tomorrow. You can date a picture by the future in it.'),('strange','Strange','Your eyes tell you one thing and your gut says another.'),('film','Film light','The camera decides how you feel before anybody speaks.'),('poster1','Posters, 1890 to 1960','Paper, ink and one second to stop a stranger in the street.'),('poster2','Posters, 1960 to now','The same street, louder. The rules are now something to break.'),('hand','By hand','Brush, knife and burin. The tool decides the line.'),('india','India','You grew up around these. Now they have names.'),('toys','Toys and games','Pictures made from pieces: squares, cubes, clay, card.'),('screens','Screens','One music player, twelve times. Only the style changes.')]
W={'neonsign':'TLLY','neonnoir':'LLOL','cyberpunk':'-MLO','synthwave':'-SO-','vaporwave':'---Y','blacklight':'OS-C','noir':'LLOL','acid':'TTYY','wasteland':'S-OM','overgrown':'L-S-','dieselpunk':'ST-T','grimdark':'SMLM','cosmic':'OMCS','biomech':'-S-T','concrete':'OOCT','gothic':'LS--','atomic':'--YM','steampunk':'MT-T','cassette':'YT-S','solarpunk':'---S','spaceage':'-COL','hud':'CTTY','y2k':'L--T','indofuture':'S---','surreal':'MLMS','psychedelic':'YCTO','liminal':'LS-S','dreamcore':'M--T','opart':'-SOS','glitch':'CTTO','analog':'MTM-','impossible':'-SLO','symmetry':'SSSC','onepoint':'SSSS','tealorange':'C-CL','bleach':'LLT-','giallo':'LC-S','golden':'LLL-','amber':'CLCC','chiaro':'LLOL','nouveau':'TOTY','artdeco':'STTY','constructivism':'STYC','bauhaus':'TCSY','destijl':'STCO','swiss':'YMYS','midcentury':'TMTY','travel':'CLOC','popart':'TYCS','punk':'YTTY','memphis':'TT--','grunge':'YYYT','collage':'MTTO','riso':'CTTC','maximal':'CSOS','minimal':'OOS-','ukiyoe':'CTSY','inkwash':'OTCO','watercolour':'TTLT','impression':'CTCT','expression':'CMTS','cubism':'TSYS','linocut':'TTC-','engraving':'TTTY','stained':'TLTT','madhubani':'T-SS','warli':'MSOC','gond':'TM-S','miniature':'S-TS','ajrakh':'TSS-','trucks':'YT--','filmposter':'TCYM','matchbox':'O-Y-','kolam':'--TS','pixel':'T-TC','voxel':'TSC-','lowpoly':'T--O','isometric':'SSMS','cel':'LTLM','clay':'TS-S','papercraft':'LSTL','dither':'T-TC','skeuo':'OOT-','aero':'L-LL','flat':'TCCL','neumorph':'L-CC','glass':'TLOS','neobrutalism':'LTYC','brutalist':'SY-Y','bento':'OOSC','darktool':'O-YS','win95':'LO-Y','terminal':'TT--','editorial':'YSYS'}
FF={'neonsign':'Yellowtail','neonnoir':'Big Shoulders Display:800','cyberpunk':'Rubik Glitch','synthwave':'Monoton','vaporwave':'Noto Serif JP:600','blacklight':'Shrikhand','noir':'Special Elite','acid':'New Rocker','wasteland':'Rubik Distressed','overgrown':'Spectral:400i','dieselpunk':'Saira Stencil One','grimdark':'Pirata One','cosmic':'IM Fell English','biomech':'Metamorphous','concrete':'Anton','gothic':'UnifrakturCook:700','atomic':'Lobster','steampunk':'Rye','cassette':'VT323','solarpunk':'Baloo 2:700','spaceage':'Michroma','hud':'Orbitron:500','y2k':'Audiowide','indofuture':'Yatra One','surreal':'Bodoni Moda:500i','psychedelic':'Shrikhand','liminal':'Courier Prime','dreamcore':'EB Garamond:500','opart':'Rubik Mono One','glitch':'Rubik Glitch','analog':'VT323','impossible':'Josefin Sans:600','symmetry':'Jost:700','onepoint':'Gravitas One','tealorange':'Bebas Neue','bleach':'League Gothic','giallo':'Creepster','golden':'Playfair Display:500i','amber':'Playfair Display:700','chiaro':'Cormorant Garamond:600','nouveau':'Federo','artdeco':'Limelight','constructivism':'Big Shoulders Display:900','bauhaus':'Jost:700','destijl':'Archivo Black','swiss':'Inter:700','midcentury':'Londrina Solid:900','travel':'League Gothic','popart':'Bowlby One','punk':'Permanent Marker','memphis':'Bowlby One','grunge':'Special Elite','collage':'Special Elite','riso':'Sigmar One','maximal':'Abril Fatface','minimal':'Inter:400','ukiyoe':'Noto Serif JP:700','inkwash':'Ma Shan Zheng','watercolour':'Caveat:700','impression':'Cormorant Garamond:600i','expression':'Londrina Solid:900','cubism':'Bodoni Moda:900','linocut':'Londrina Solid:400','engraving':'Bodoni Moda:800','stained':'Cinzel Decorative:700','madhubani':'Yatra One','warli':'Kalam:700','gond':'Baloo 2:800','miniature':'Rozha One','ajrakh':'Rozha One','trucks':'Alfa Slab One','filmposter':'Modak','matchbox':'Rozha One','kolam':'Kalam:400','pixel':'Press Start 2P','voxel':'Silkscreen:700','lowpoly':'Josefin Sans:600','isometric':'Baloo 2:700','cel':'Dela Gothic One','clay':'Londrina Solid:900','papercraft':'Baloo 2:700','dither':'Pixelify Sans:600','skeuo':'Oswald:500','aero':'Baloo 2:600','flat':'Jost:700','neumorph':'Inter:600','glass':'Inter:600','neobrutalism':'Archivo Black','brutalist':'','bento':'Inter:700','darktool':'Inter:600','win95':'VT323','terminal':'VT323','editorial':'Bodoni Moda:800'}
# the paints actually used, where I mixed them by hand
PAL={k:v.split() for k,v in dict(neonsign='#120406 #8a1a1c #ff4fa0 #ff9a5a #7ff2ff',blacklight='#08070c #ff2f9e #ff8a1f #e8f01f #2fe84a',acid='#08080a #3a3a44 #8a7fd0 #c8f50a #f4f4f8',cosmic='#0d1f1e #1f4a44 #3f7a6c #d9882a #f2b04a',concrete='#2e2e30 #5a5b5e #8a8c90 #b4b9bf #e0402a',gothic='#080a18 #1f2a52 #5a6aa0 #c9cbb8 #ffd23f',cassette='#17150f #57544c #cfc3a6 #d4561d #ffb02e',hud='#050b10 #12303a #3f8fb0 #9fe8ff #ff8a2a',psychedelic='#1b0838 #ff1463 #ff7a00 #18b7a6 #ffd400',opart='#0b0b0c #f5f3ec',nouveau='#2b2a1c #1f6a6b #7b4a56 #c8973f #efe3c2',artdeco='#0b0f12 #0d2b2b #8a5f20 #d9b45a #fff0b4',constructivism='#16130f #d3261b #ece0c4',bauhaus='#171717 #1f4f9c #cf3a26 #f0b41c #efe8d8',destijl='#121212 #1c4aa0 #cc2418 #f2c118 #f1eee4',swiss='#e4291b #f4f2ec',midcentury='#2b2723 #2f8d88 #e2603f #e0a52a #f1e6cf',travel='#17557d #5b9fab #8f4d36 #d9381e #f2dca6',popart='#111111 #1c5fc4 #e3202a #ffd21f #ffffff',punk='#0d0d0d #ff2f6e #ffe04a #f3f1ea',memphis='#111111 #2746d8 #16b5a8 #ff5a3c #ffd12e',riso='#2b5fd9 #ff4c82 #ffd400 #f5f0e1',maximal='#12332c #1f6b52 #ff4f6d #f4b52e #fbe9cf',minimal='#1d1a17 #e8501e #eeebe3',ukiyoe='#1b2233 #1f3f66 #c8432f #8fb6b8 #f6eecb',inkwash='#15161a #6f6d68 #b92f22 #bdb6a8 #efe8d8',linocut='#15171c #f0a51e #efe6d0',engraving='#1d4a3c #b5563f #e9eedd',madhubani='#1a1512 #24539c #c22f22 #e8a91c #efe2c0',warli='#7a3420 #9c4a2c #f7efe2',gond='#1b1714 #c4302b #1f8a8a #f0b429 #f4e8cc',ajrakh='#130f10 #14285e #8f1a12 #e6d4b0',trucks='#140f10 #1546a0 #d8201f #0f7a3c #ffc815',matchbox='#1b3f78 #d42a1e #f5b81c #f3e6c4',kolam='#3d1a12 #6e2f20 #f2a01f #f7f1e6',pixel='#1a1238 #4a2468 #b5406e #f78f4a #ffe9a0',cel='#1a1238 #b5264a #ff5a3c #ffc42e #2f9fd8',isometric='#22395c #2f8f87 #f0643c #f7b733 #fbf3e2',clay='#5f6f8c #9a5fa8 #d9694a #f2c14a #fbf6ea',papercraft='#0c1838 #23699a #e8503a #8fcdc8 #ffc24a',dither='#14121f #f2e6c8',skeuo='#3a1c0c #d8401f #8f8d87 #d9d7d1 #f0cf86',aero='#0b62a8 #2fb4ee #7fd01f #d8f4ff #ffffff',flat='#1d2b4f #1fb5a8 #ff5a4f #ffcf3f #ffffff',neumorph='#4a5874 #5a7cf0 #b3bccb #e3e8f0 #ffffff',glass='#4a1f8a #ff3e73 #ff8c26 #10bdf2 #ffffff',neobrutalism='#000000 #ff5b4a #7fd8ff #ffe14a #b9a2ff',brutalist='#000000 #0000ee #551a8b #ffff00 #ffffff',bento='#2a2320 #ff6a3d #ffb27a #ffd9c2 #f3efe9',darktool='#0d0e11 #22242b #7d818c #7c6cff #e6e7ea',terminal='#140c02 #ffb52e',editorial='#191512 #c4321f #6b6258 #d9cfbb #f4efe4',win95='#000080 #008080 #808080 #c0c0c0 #ffffff').items()}
BG=dict(blacklight='#0b0a10',glass='#1b0f38',stained='#0c1c48',aero='#e2f5fd',neobrutalism='#b9a2ff',psychedelic='#ffd400',concrete='#17181a',isometric='#fbf3e2',golden='#fbe9b4',overgrown='#dfe9d2',opart='#f5f3ec',atomic='#f4dfb4',y2k='#dff1ff',minimal='#eeebe3',solarpunk='#f3e6bd',impression='#1e1a3c',cubism='#2a2014',skeuo='#e7e4dd',win95='#c0c0c0',terminal='#140c02',dither='#14121f',swiss='#e4291b',popart='#ffd21f',vaporwave='#f7dff2',voxel='#cfe9f2',clay='#f6e3bd',cel='#ffe9c4',surreal='#1d3440',engraving='#e9eedd',hud='#050b10',papercraft='#fff3d0',flat='#ffcf3f',memphis='#f9cfe0',neumorph='#e3e8f0',editorial='#f4efe4',lowpoly='#fbe0d6',dreamcore='#fbe3f4')
FIRST=dict(O='Negative space|Single focal point|Scale|Silhouette|Affordance|Scale cue|Focal contrast|Figure and ground|Hero tile|Calm spot',L='Hard light|Rim light|Light spill|Cast shadow|Falloff|Volumetric light|Motivated light|Diffuse light|Contre-jour|Two-tone shading',C='Accent colour|Complementary contrast|Limited palette|Value steps|Monochrome|Overprint|Vibrating colours|Colour blocking|Split toning|Warm against cold',S='Vanishing point|Leading lines|Frame within a frame|Atmospheric perspective|Symmetry|Asymmetrical balance|Repetition|Rhythm|Cropping|Layering',T='Film grain|Key line|Misregistration|Ben-Day dots|Line weight|Dry brush|Cross-hatching|Patina|Overprint|Paper grain',Y='Scale contrast|Flush left|High-contrast serif|Script lettering|Reversed-out type|System type|Drop cap|Ransom-note type|Distressed type|Microcopy',M='Juxtaposition|Environmental storytelling|Partial reveal|Lived-in detail|Motif|Metamorphosis|Uncanny element')
MOVE=dict(neonsign={2:(50,58),4:(88,75)},neonnoir={3:(60.5,72)},cyberpunk={3:(45,81)},vaporwave={2:(59.5,79.5),4:(83,22)},blacklight={1:(67,18)},noir={2:(68,47)},wasteland={1:(40,42),3:(18,79),4:(21,91)},overgrown={2:(66,68),4:(30,88)},cosmic={2:(44.5,48.5),3:(60,70)},concrete={3:(43,75)},gothic={1:(54.5,21),2:(60,7),3:(72,30)},atomic={1:(37,55.5),3:(84,6)},steampunk={3:(14,84)},cassette={1:(60,29),3:(81,35)},solarpunk={2:(19.5,90)},spaceage={3:(43.3,37)},hud={1:(57.5,30),4:(92,40)},indofuture={4:(12,93)},surreal={1:(17,52)},psychedelic={1:(50,76),4:(42,70)},dreamcore={1:(30,31),3:(59,5),4:(50,96.5)},analog={1:(41,47),3:(90,72),4:(36,87)},symmetry={1:(50,22),2:(74.5,47)},tealorange={2:(56,88),3:(16,81)},giallo={2:(40,50)},golden={2:(36.5,57)},amber={1:(43,50)},chiaro={3:(53,77),4:(17.5,30)},nouveau={4:(84,92)},artdeco={4:(82,93)},constructivism={3:(95,42),4:(46,8)},bauhaus={3:(11.5,28),4:(64,85)},swiss={1:(49.5,80),3:(3.8,90.5),4:(47,94)},travel={3:(70,85)},popart={2:(73,14)},punk={1:(91,8),2:(46,64),4:(73,73)},collage={1:(30,38),4:(60.5,86)},maximal={3:(71,47)},minimal={2:(71,73),4:(60,55)},ukiyoe={4:(17,10)},inkwash={4:(31,81)},expression={1:(60,80)},cubism={3:(16,92)},linocut={4:(8,95)},engraving={4:(91,87)},madhubani={2:(22,27)},warli={3:(61,56)},gond={4:(74.5,51.5)},miniature={2:(46,46.5)},trucks={1:(18,15.5),3:(84,76.5)},filmposter={1:(50,22),3:(8,80)},matchbox={3:(91,76)},pixel={2:(43.5,84)},isometric={3:(37.5,40.5)},clay={2:(37,27)},dither={2:(80,31)},skeuo={2:(41,92),3:(50,30),4:(49.2,53)},aero={1:(57,72)},flat={2:(80,60),3:(60,79)},neumorph={1:(40.5,78.5),3:(64,63.5),4:(59.5,78.5)},glass={3:(58,78.5)},neobrutalism={3:(50,95.5),4:(79,57)},brutalist={1:(65,4),2:(64,20),3:(86,67),4:(94,56)},bento={2:(93.5,31),4:(92,22)},darktool={2:(75,32),3:(93,92.5)},win95={3:(88,21),4:(15.5,81)},terminal={2:(94.5,69),4:(89,94)},editorial={1:(65,15),3:(3.8,54)})
GEN={k:v for k,v in [l.split(' = ',1) for l in """noir:2 = The empty part of the picture. Here the black does all the work.
cosmic:0 = How big one thing feels beside another. The boat is smaller than one eyelid.
neonnoir:2 = A person or thing shown only as a dark shape.
travel:2 = One small thing you know, so you can tell how big the rest is.
opart:2 = The thing, and what is behind it. Here they keep swapping, so it flickers.
bento:0 = The biggest box gets the biggest idea.
maximal:2 = One quiet place for your eye to land in a busy picture.
cyberpunk:3 = Too many things, on purpose, so the place feels crowded.
blacklight:0 = The spot your eye goes to first.
concrete:1 = People used as a ruler. Without them, big means nothing.
spaceage:2 = A tiny person, put there to show the size of the room.
psychedelic:3 = One flat quiet area, so all that noise has a home.
glitch:3 = The one part you keep readable. Without it there is only noise.
destijl:3 = Empty areas treated as shapes, chosen as carefully as the red.
collage:3 = Sizes that make no sense together. A building smaller than a bird.
warli:2 = The point that everything else turns around.
bento:1 = One number in the box, and no chart.
darktool:0 = The line you are on. A lighter grey and a thin edge are enough.
tealorange:3 = How quickly light gets weaker as it travels.
spaceage:3 = Soft light from everywhere. No visible lamp, no hard shadows.
neonnoir:0 = A lamp you can see inside the picture.
neonnoir:3 = A wet or shiny surface acting like a mirror.
liminal:0 = Light with no direction and no sun, so no time of day.
golden:2 = Light coming through a thin thing, so it glows from inside.
travel:1 = Each side of a thing gets one flat tone: sun side, shade side.
flat:3 = A shadow drawn as one plain darker shape, with no blur.
aero:2 = A faint mirror image under a thing, as if it stands on glass.
hud:0 = One different colour, used once, so you look there first.
symmetry:3 = A few chosen colours, and nothing else allowed in.
warli:3 = One colour only. The shapes do all the talking.
riso:0 = One see-through ink on top of another makes a third colour.
cosmic:2 = One warm light in a cold picture. It looks easy to put out.
concrete:2 = One small spot of colour in a grey picture.
glitch:0 = The red, green and blue layers of a screen slide apart.
giallo:1 = Each area gets its own pure light, so each feels like another place.
amber:0 = One strong colour in a picture where everything else agrees.
amber:2 = A little blue that keeps a warm picture from turning to soup.
maximal:0 = One colour repeated around the picture, to sew it together.
impression:0 = Small strokes side by side, unmixed. Your eye does the mixing.
expression:0 = Colour chosen for the mood and not for the truth.
filmposter:1 = Shadows painted green or blue, so the warm side burns.
voxel:2 = Slightly different shades of one colour, so it stops looking like plastic.
flat:2 = One colour that always means the same thing, like "tap here".
neumorph:2 = Text nearly the same shade as the page. Real people cannot read it.
bento:3 = Loud colours feel heavier, so a small loud box can win.
giallo:3 = A door, arch or window that frames the subject a second time.
grimdark:0 = Both halves match. It is the pose of kings and idols.
liminal:1 = The same thing again and again, until you lose your place.
popart:3 = Cutting in close, so close that a thumb becomes the hero.
overgrown:2 = Something near the edges that pushes your eye to the middle.
dieselpunk:0 = The camera stands right in the way of the thing.
liminal:3 = One thing hiding part of another. You always want to check.
onepoint:2 = The same shape getting smaller. That is how you feel distance.
swiss:3 = Things far apart, lined up on one invisible line.
minimal:2 = One line turns a blank page into a place.
expression:3 = Buildings that lean in on you. No wall is safe.
cubism:1 = The top and the side of one thing, shown together.
miniature:0 = The floor is tipped up towards you, so you see its whole pattern.
clay:1 = Two sides that do not match. It makes a face feel alive.
maximal:1 = Fear of empty space. Every gap gets filled.
isometric:1 = Walls taken away so you can see inside.
editorial:1 = One thing steps on another, and that ties them together.
psychedelic:2 = An outline repeated outwards, like ripples.
engraving:0 = Lines that wrap around a form like string, so you feel the curve.
flat:0 = A thing drawn in as few shapes as it needs.
kolam:2 = One unbroken line, from start to finish.
riso:1 = One ink printed slightly off its place. That slip is the charm.
neonsign:3 = Joined-up letters, like handwriting.
win95:3 = The small words on buttons and errors. They carry the personality.
vaporwave:3 = Words used for their shape more than their meaning.
nouveau:3 = Letters drawn as part of the picture.
cubism:2 = A few real letters left in, so you know where you are.
grunge:1 = A word in pieces, so its shape says what the word says.
filmposter:2 = Thick letters with sides, lit like a real object.
neobrutalism:2 = A button that shouts its own name.
bauhaus:3 = No capitals at all. Half the keyboard, same meaning.
wasteland:3 = The objects tell the story. No caption needed.
cosmic:1 = Show a part and hide the rest. The viewer builds the body.
cyberpunk:1 = Small signs that somebody really lives here.
grimdark:3 = One shape that keeps coming back until it means something.
gond:1 = One thing turning into another, and nobody explains it.
dreamcore:0 = A familiar thing in a place it should not be.
surreal:2 = Things the wrong size, in places they could never stay.
analog:0 = Nearly right. You notice before you know why.
analog:2 = A polite, formal voice where it should not be.
swiss:1 = The information is the picture. Each bar is one day of rain.
expression:1 = Shapes stretched to match the feeling.
filmposter:3 = One object treated like a star.
isometric:2 = Small things that tell you who lives here.
cel:3 = Straight streaks that mean movement.""".split('\n')]}
GRP=dict(O='What you see first',L='Light',C='Colour',S='Space and layout',T='Line, texture, material',Y='Letters',M='Tricks with meaning')
def hx(c): return np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
def th(v): return '#%02x%02x%02x'%tuple(int(round(min(255,max(0,q)))) for q in v)
def lu(c): v=np.array(c,float)/255; v=np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4); return float(v@[.2126,.7152,.0722])
def cr(a,b): a,b=lu(a),lu(b); return (max(a,b)+.05)/(min(a,b)+.05)
def mix(a,b,t): return np.array(a)*(1-t)+np.array(b)*t
def palette(im):
    s=cv2.resize(im,(120,150),interpolation=cv2.INTER_AREA).reshape(-1,3); lab=cv2.cvtColor(np.uint8(s).reshape(-1,1,3),cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32); cv2.setRNGSeed(7); _,l,c=cv2.kmeans(lab,14,None,(3,60,.2),4,cv2.KMEANS_PP_CENTERS); n=np.bincount(l.ravel(),minlength=14)/len(l); rgb=cv2.cvtColor(np.uint8(np.clip(np.round(c),0,255)).reshape(-1,1,3),cv2.COLOR_LAB2RGB).reshape(-1,3).astype(float); ch=np.hypot(c[:,1]-128,c[:,2]-128); sc=n**.42*(1+ch/48); pk=[int(np.argmax(sc))]
    while len(pk)<5:
        d=np.min([np.linalg.norm((c-c[p])*[.8,1.25,1.25],axis=1) for p in pk],0); q=sc*np.clip(d/46,0,1.5)*(n>.004); q[pk]=-1; pk.append(int(np.argmax(q)))
    pk=sorted(pk,key=lambda i:c[i][0]); return [rgb[i] for i in pk],[float(n[i]) for i in pk],float((lab[:,0]).mean())
def theme(p,n,mean,force=None):
    dark=mean<128; o=sorted(p,key=lu); bg=np.array(o[0] if dark else o[-1])
    if force: bg=hx(force); dark=lu(bg)<.22
    if force and dark: fg=mix(o[-1],[255,255,255],.6)
    elif force: fg=mix(o[0],[0,0,0],.45)
    elif dark:
        while lu(bg)>.030: bg=bg*.90
        fg=mix(o[-1],[255,255,255],.45)
        while cr(fg,bg)<11 and min(fg)<254: fg=mix(fg,[255,255,255],.2)
    else:
        while lu(bg)<.60: bg=mix(bg,[255,255,255],.12)
        fg=mix(o[0],[0,0,0],.35)
        while cr(fg,bg)<10 and max(fg)>2: fg=fg*.85
    for _ in range(60):
        if cr(fg,bg)>=(7 if force else 9.5): break
        fg=mix(fg,[255,255,255] if dark else [0,0,0],.12)
    sat=lambda c:max(c)-min(c); ac=sorted(p,key=lambda c:-sat(c)*(1 if cr(c,bg)>2 else .6))[0]
    for _ in range(40):
        if cr(ac,bg)>=4.5: break
        ac=mix(ac,[255,255,255] if dark else [0,0,0],.07)
    if sat(ac)<24: ac=fg
    di=mix(fg,bg,.28)
    for k in(.2,.12,.05,0):
        if cr(di,bg)>=4.6: break
        di=mix(fg,bg,k)
    return dict(bg=th(bg),fg=th(fg),ac=th(ac),di=th(di),li=th(mix(fg,bg,.80)))
def main():
    L=json.load(open(A+'looks.json')); by={q['id']:q for q in L}; os.makedirs(S+'l',exist_ok=True); os.makedirs(S+'w',exist_ok=True); tot=0
    for q in L:
        a=cv2.imread(f"{O}{q['id']}_a.png"); b=cv2.imread(f"{O}{q['id']}_b.png"); p,n,me=palette(a); p=[hx(c) for c in PAL[q['id']]] if q['id'] in PAL else p; q['p']=[th(c) for c in p]; q['t']=theme(p,n,me,BG.get(q['id'])); q['ff']=FF[q['id']]; q['c']=W[q['id']]
        for k,im in(('',a),('-b',b)): f=f"{S}l/{q['id']}{k}.webp"; cv2.imwrite(f,im,[cv2.IMWRITE_WEBP_QUALITY,82 if k=='' else 74]); tot+=os.path.getsize(f)
    for f,_,_ in FAM:
        I=[q for q in L if q['fam']==f]; m=len(I)-1; cols=math.ceil(m/2); sp=np.zeros((750,600+cols*300,3),np.uint8); sp[:,:600]=cv2.resize(cv2.imread(f"{O}{I[0]['id']}_a.png"),(600,750),interpolation=cv2.INTER_AREA)
        for i,q in enumerate(I[1:]): x,y=600+(i%cols)*300,(i//cols)*375; sp[y:y+375,x:x+300]=cv2.resize(cv2.imread(f"{O}{q['id']}_a.png"),(300,375),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{S}w/{f}.webp',sp,[cv2.IMWRITE_WEBP_QUALITY,80]); tot+=os.path.getsize(f'{S}w/{f}.webp')
    # word crops: one per distinct term, cut out of the picture around its dot
    words={k:[] for k in GRP}; seen={}
    for q in L:
        im=None
        for j,(x,y,t,d) in enumerate(q['d']):
            g=q['c'][j]
            if g=='-': continue
            k=t.lower()
            if k in seen: continue
            seen[k]=1; im=cv2.imread(f"{O}{q['id']}_a.png") if im is None else im; r=165; cx=min(max(int(x*9),r),900-r); cy=min(max(int(y*11.25),r),1125-r); words[g].append((t,d,q['id'],j,cv2.resize(im[cy-r:cy+r,cx-r:cx+r],(260,260),interpolation=cv2.INTER_AREA)))
    out={}
    for g,l in words.items():
        pr=[z.lower() for z in FIRST[g].split('|')]; l.sort(key=lambda w:pr.index(w[0].lower()) if w[0].lower() in pr else 99)
        c=6; r=math.ceil(len(l)/c); sp=np.zeros((r*260,c*260,3),np.uint8)
        for i,w in enumerate(l): sp[i//c*260:i//c*260+260,i%c*260:i%c*260+260]=w[4]
        cv2.imwrite(f'{S}w/{g}.webp',sp,[cv2.IMWRITE_WEBP_QUALITY,80]); tot+=os.path.getsize(f'{S}w/{g}.webp'); out[g]=dict(n=GRP[g],r=r,w=[[w[2],w[3]]+([GEN[f'{w[2]}:{w[3]}']] if f'{w[2]}:{w[3]}' in GEN else []) for w in l])
    # the number sits beside the thing it names; the word crops above keep looking straight at it
    for q in L:
        for j,xy in MOVE.get(q['id'],{}).items(): q['d'][j-1][:2]=list(xy)
    json.dump(dict(fam=FAM,looks=L,words=out),open(A+'atlas.json','w'),ensure_ascii=False,separators=(',',':')); print('MB',round(tot/1e6,1),{g:len(l) for g,l in words.items()},os.path.getsize(A+'atlas.json'))
    # palette proof sheet
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype(A+'fonts/inter-latin-600-normal.ttf',15); I=Image.new('RGB',(1920,94//6*62+90),'#222'); d=ImageDraw.Draw(I)
    for i,q in enumerate(L):
        x,y=(i%6)*320,(i//6)*62; t=q['t']; d.rectangle([x,y,x+318,y+60],fill=t['bg']); d.text((x+6,y+4),q['id']+' aA',font=f,fill=t['fg']); d.text((x+6,y+22),'dim text',font=f,fill=t['di']); d.text((x+6,y+40),'accent',font=f,fill=t['ac']); [d.rectangle([x+130+k*37,y+6,x+164+k*37,y+54],fill=c) for k,c in enumerate(q['p'])]
    I.save('/tmp/pal.png')
if __name__=='__main__': main()
