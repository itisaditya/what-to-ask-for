"""Puts the content into the template and writes ../index.html. Run: python3 make_page.py"""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__))
rd=lambda n:open(os.path.join(H,n),encoding='utf8').read()
cj=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def build():
    h=rd('page.html').replace('/*DATA*/',cj({'styles':[],'voices':[]})).replace('/*ATLAS*/',cj(json.loads(rd('atlas.json')))).replace('/*DESIGN*/',rd('design.js'))
    # this public version has only the Design room
    h=h.replace('<div class="rooms" id="rooms">','<div class="rooms" id="rooms" hidden style="display:none">').replace("if(localStorage.getItem(K+'-room')==='reels')R0='reels'","")
    h=re.sub(r' The Reels room shows[^"]*?(?= Also: )','',h)
    h=h.replace('<title>','<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta name="theme-color" content="#131211">\n<title>',1)
    h='<!doctype html>\n<html lang="en">\n'+h if not h.lstrip().lower().startswith('<!doctype') else h
    open(os.path.join(H,'..','index.html'),'w',encoding='utf8').write(h); return len(h)
if __name__=='__main__': print(build(),'characters written')
