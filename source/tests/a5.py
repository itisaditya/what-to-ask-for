from t3 import *
build()
with Site() as s:
    g=s.page(init=OLD)
    for q in ['glowing signs in rain','broken world','old computer game','indian truck','looks like a spy film','cheap newspaper dots','sad robot','apple glass','crowded','looks cheap','wedding','dark app for coders','scary hallway','gold','my grandmother saree','light coming through mist','empty space','shadow','neon','post apocalyptic','post-apocalyptic','japanese','wes anderson','retro','kol','bollywood','trippy','चाय','minimal','cute','luxury','old phone','horror','90s','rounded boxes','thick black lines','blurry background','text on a curve','see through','letters cut from newspaper','lonely','nostalgia','tv static','holi','temple','comic','magazine','hacker','windows','anime','red light','small person big place','cafe menu','old','hallway','lonely','diwali','manga','netflix','kubrick','minecraft','apple','horror poster','graffiti']:
        g.fill('#dq',q); g.wait_for_timeout(120); print(f"{q} -> {g.inner_text('#din').split('. B')[0]} | "+g.evaluate("[...document.querySelectorAll('#wall .k .n')].slice(0,5).map(e=>e.textContent).join(', ')")+' || '+g.evaluate("[...document.querySelectorAll('#wall .c .n')].slice(0,5).map(e=>e.textContent).join(', ')")+' || '+g.evaluate("[...document.querySelectorAll('#dgrid .f .n')].slice(0,4).map(e=>e.textContent).join(', ')"))
    print(s.er,s.c404)
