from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
RUST=(43,18,11); RUST2=(92,35,18); BLACK=(8,8,10); CREAM=(246,231,198)
PAPER=(255,248,225); INK=(24,18,14); TURQ=(45,212,191); TURQD=(13,84,80)
ORANGE=(249,115,22); GOLD=(250,204,21); RED=(220,38,38); MUT=(210,180,150)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
def fb(s): return F("DejaVuSans-Bold.ttf",s)
def fr(s): return F("DejaVuSans.ttf",s)
def fs(s): return F("DejaVuSerif-Bold.ttf",s)
img=Image.new("RGB",(W,H),RUST); d=ImageDraw.Draw(img)
# rust texture bands
for i in range(0,W,64):
    d.rectangle([i,70,i+30,H],fill=(52,22,13))
for y in range(90,H,90):
    d.line([(0,y),(W,y)],fill=(70,30,16),width=1)
def wrap(t,font,width):
    words=t.split(); lines=[]; cur=""
    for w in words:
        x=(cur+" "+w).strip()
        if d.textlength(x,font=font)<=width: cur=x
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill,width,lh=None,maxlines=9):
    lh=lh or int(font.size*1.18)
    for ln in wrap(t,font,width)[:maxlines]:
        d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def badge(x,y,n,fill=TURQ,fg=BLACK,r=13):
    d.ellipse([x-r,y-r,x+r,y+r],fill=fill,outline=PAPER,width=2)
    t=str(n); d.text((x-d.textlength(t,font=fb(13))/2,y-8),t,font=fb(13),fill=fg)
def chip(x,y,t,fill):
    w=d.textlength(t,font=fb(10))+14
    d.rounded_rectangle([x,y,x+w,y+18],5,fill=fill)
    d.text((x+7,y+3),t,font=fb(10),fill=BLACK); return x+w+6
# masthead black
d.rectangle([0,0,W,72],fill=BLACK)
d.rectangle([0,72,W,78],fill=TURQ)
d.text((16,8),"THE RUST WIRE",font=fs(38),fill=PAPER)
d.text((420,14),"FRIDAY 4 DECEMBER 2026",font=fb(22),fill=TURQ)
d.text((420,42),"30 verified stories  •  scenes 1-13 mapped  •  ALSO 14-30",font=fr(13),fill=MUT)
d.rounded_rectangle([884,12,1008,58],8,fill=ORANGE)
d.text((900,18),"WORLD",font=fb(20),fill=BLACK)
d.text((900,40),"EDITION",font=fb(13),fill=BLACK)

# HERO right column
heroes=[
 (1,"INDONESIA · PAPUA","64 DEAD IN UNREST TOLL","62 Papua +2 Kendari; 69 hurt. Wamena 39; unrest 1-2 Dec.","Reuters · AP","OFFICIAL","11,111 displaced"),
 (5,"IRAN · HORMUZ","3 TANKERS 'HIT MINES'","2 N of Khasab, 1 nr Musandam; burned. Unverified claim.","AP · Arab News","CLAIM","UNVERIFIED"),
 (7,"UNITED STATES · JOBS","PAYROLLS FALL 6,000","Vs +90,000 forecast; jobless 4.0%. Oct +144,000.","Reuters · BLS","OFFICIAL","-6,000 jobs"),
]
hy=86
for n,reg,title,body,src,status,big in heroes:
    d.rounded_rectangle([700,hy,1012,hy+134],12,fill=PAPER,outline=TURQ,width=3)
    d.rectangle([700,hy,1012,hy+26],fill=RUST2)
    badge(722,hy+13,n,fill=GOLD)
    d.text((742,hy+5),reg,font=fb(13),fill=PAPER)
    chip(930,hy+4,status,GOLD if status!="CLAIM" else RED)
    # mini scene strip
    d.rectangle([710,hy+32,782,hy+96],fill=TURQD)
    if n==1:
        d.polygon([(716,hy+92),(742,hy+44),(760,hy+70),(772,hy+50),(782,hy+92)],fill=ORANGE)
        d.ellipse([752,hy+36,770,hy+54],fill=GOLD)
    elif n==5:
        d.polygon([(712,hy+82),(780,hy+82),(768,hy+94),(722,hy+94)],fill=BLACK)
        d.rectangle([738,hy+58,754,hy+82],fill=RED)
        for dx in (724,746,766): d.polygon([(dx,hy+62),(dx+7,hy+38),(dx+14,hy+62)],fill=ORANGE)
    else:
        for i,h in enumerate((34,48,26,12)): d.rectangle([716+i*16,hy+94-h,728+i*16,hy+94],fill=TURQ if i<3 else RED)
    text(790,hy+31,title,fb(19),INK,214,21,2)
    text(790,hy+72,body,fr(10),INK,214,12,2)
    d.text((710,hy+102),big,font=fb(16),fill=RUST2)
    d.text((710,hy+122),src,font=fb(10),fill=TURQD)
    hy+=141
# CARDS left-top grid 10
cards=[
 (2,"RUSSIA · NUCLEAR","5 dead at Sarov","Died Thu night 3 Dec, disclosed Fri. Powder charge blew; radiation normal.","Reuters · AP","OFFICIAL"),
 (3,"UKRAINE · WAR","Explosives plant hit","Ukraine struck Sverdlov plant overnight into Fri; 53rd GRAU Arsenal targeted.","Reuters · Ukraine GS","REPORTED"),
 (4,"GAZA · AID","Camps 'disaster zones'","Fri: move to higher ground. 22,500 tents flooded/damaged was Thu figure.","Anadolu · ANTARA","REPORTED"),
 (6,"RUSSIA · UK/FRANCE","Transcript row deepens","Nigel Casey called transcript fake Fri; France summoned Russian official.","Reuters · AP","CONFIRMED"),
 (8,"INDIA · RATES","RBI hikes to 6.00%","Up 50bp from 5.50%, MPC 5-1. Oct inflation 6.09% > 6% cap.","RBI · Reuters","OFFICIAL"),
 (9,"MARKETS · CRYPTO","Bitcoin tests $50,000","Fri ~$51,100, lowest since Aug 2024. Spot ETFs -$715.6m Thu.","CoinDesk · Reuters","TODAY"),
 (10,"TECH · OPENAI","Revenue flat ~$50bn","WSJ: ~$50bn annualised, flat ~2mo, ~20% below Q4 target. Nvidia ~-4%.","WSJ · Investopedia","REPORTED"),
 (11,"S. KOREA · COURTS","Yoon term cut 30 to 23y","Seoul court Fri: Yoon drone case; Kim also 23y, Yeo 10y.","Reuters · Yonhap","CONFIRMED"),
 (12,"N. KOREA · SUBMARINE","8,700t sub near finish","Intel Fri: exterior in final stage; reactor status unclear.","Reuters · Yonhap","REPORTED"),
 (13,"SAUDI · HOUTHI","Cruise missile intercepted","Intercepted toward Riyadh Fri, 2nd night. 4 hurt by debris was Thu.","Al Jazeera · SPA","REPORTED"),
]
for idx,(n,reg,title,body,src,status) in enumerate(cards):
    col=idx%2; row=idx//2; x=12+col*344; y=86+row*85
    d.rounded_rectangle([x,y,x+336,y+79],9,fill=(255,241,214),outline=(180,90,40),width=2)
    d.rectangle([x,y,x+336,y+20],fill=TURQD if idx%2==0 else RUST2)
    badge(x+15,y+10,n,r=10)
    d.text((x+30,y+3),reg,font=fb(11),fill=PAPER)
    tw=d.textlength(status,font=fb(9)); d.text((x+330-tw,y+4),status,font=fb(9),fill=GOLD)
    # icon
    d.ellipse([x+8,y+28,x+42,y+62],fill=TURQ)
    d.text((x+15,y+36),str(n),font=fb(16),fill=BLACK)
    text(x+50,y+23,title,fb(15),INK,278,17,1)
    text(x+50,y+41,body,fr(10),INK,278,11,2)
    d.text((x+50,y+66),src,font=fb(9),fill=TURQD)

# ALSO cream strip middle
also=[
 "OECD lifts global growth to 3.2% in 2026, 3.3% in 2027-28 — OECD·Reuters",
 "EU anti-subsidy duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5y — Reuters·MLex",
 "Mercosur leaders meet Montevideo amid Milei-Lula tension — Reuters·CNA",
 "Abby Choi ex-husband + 2 ex-in-laws guilty, life jail, Hong Kong — AP·BBC",
 "Ethiopia parliament: amended constitution effective 8 Dec — Abay/Fana·EBC",
 "Paris 'shadow fleet' talks: France/UK + ~40 states — Reuters·Le Monde",
 "Estonia warns it could close Baltic to Russia if EU/NATO attacked — RND·DW",
 "Kyiv day of mourning; sometimes 700MW vs 1,600MW needed — Reuters·SRN",
 "4 Syrian officers' bodies reach Damascus Fri; died Thu in Saudi — SANA·MEE",
 "Trump: Putin unlikely at Florida G20 14-15 Dec — AP·NY Post",
 "Bolton sentencing Fri 09:30 EST; prosecutors seek 5y + $2.25m — Reuters·AP",
 "Japan weighs ¥70tn / $439bn 5y defence budget vs ¥43tn plan — Reuters",
 "France backs EU Tesla assisted-driving authorisation, vote 15 Dec — Reuters",
 "6 EU public banks plan ≥€500m defence infrastructure funds — Reuters",
 "Tesla sends assisted-driving upgrade to some China models Fri — Reuters",
 "Kioxia files US listing draft; buyback up to 25%, ¥2.2tn — Reuters",
 "AirAsia carbon surcharge RM2-RM15 intl from 15 Jan — Reuters·AFP",
]
d.rounded_rectangle([12,512,1012,728],12,fill=CREAM,outline=TURQ,width=3)
d.rectangle([12,512,1012,540],fill=BLACK)
d.text((22,517),"ALSO TODAY  14-30",font=fb(18),fill=TURQ)
d.text((250,521),"17 more verified Friday developments — numbers kept exact",font=fr(12),fill=PAPER)
for i,t in enumerate(also):
    col=0 if i<9 else 1; row=i if i<9 else i-9
    x=22+col*500; y=546+row*20
    badge(x+9,y+8,14+i,fill=ORANGE,r=10)
    # fit one line shrink
    sz=11
    while d.textlength(t,font=fr(sz))>462 and sz>8: sz-=1
    d.text((x+24,y),t,font=fr(sz),fill=INK)
# MAP wide bottom-middle + DATE CHECK
d.rounded_rectangle([12,736,690,946],12,fill=(24,122,116),outline=TURQ,width=3)
d.text((22,742),"WORLD MAP — PINS 1-13",font=fb(16),fill=TURQ)
# continents rough polygons in map coords
land=(217,164,110)
polys=[
 [(35,795),(70,772),(125,765),(175,778),(190,800),(160,818),(145,838),(118,842),(105,862),(82,850),(60,828),(38,820)],
 [(112,862),(145,855),(168,878),(158,918),(138,938),(122,905),(108,882)],
 [(292,792),(322,768),(368,762),(405,775),(398,798),(430,805),(405,822),(360,820),(322,815),(298,808)],
 [(318,826),(362,822),(388,845),(382,892),(360,925),(340,905),(328,862)],
 [(408,778),(480,762),(565,768),(635,790),(648,818),(605,842),(555,838),(520,858),(485,845),(448,852),(425,825),(400,805)],
 [(552,882),(610,872),(652,888),(640,916),(588,922),(558,905)],
 [(590,852),(612,845),(625,862),(605,875),(588,868)],
]
for p in polys: d.polygon(p,fill=land,outline=(120,70,35))
pins={1:(618,862),2:(468,782),3:(408,798),4:(432,828),5:(480,840),6:(362,788),7:(108,815),8:(515,832),9:(155,788),10:(88,832),11:(602,824),12:(592,808),13:(456,854)}
for n,(x,y) in pins.items(): badge(x,y,n,fill=RED,fg=PAPER,r=11)
d.text((22,922),"1 Papua · 5 Hormuz CLAIM · 7 US jobs · 9/10 markets-tech pins at source region",font=fr(10),fill=PAPER)
# date check
d.rounded_rectangle([700,736,1012,946],12,fill=BLACK,outline=GOLD,width=3)
d.text((714,744),"DATE CHECK",font=fb(20),fill=GOLD)
dc=["Friday = 4 Dec developments only.",
"3 Dec quarantine — NOT Friday news:",
"• Sarov blast Thu night, disclosed Fri",
"• Gaza 22,500 tents announced Thu",
"• Houthi debris hurt 4 on Thu",
"• Hormuz 1-tanker claim was 3 Dec;",
"  similar 3-tanker claim also 1 Dec",
"• Papua main unrest 1-2 Dec",
"• Ethiopia amendment passed 3 Dec",
"Do not redate Thursday events."]
yy=770
for ln in dc:
    d.text((714,yy),ln,font=fb(12) if yy<800 else fr(12),fill=PAPER); yy+=17
# ticker
d.rectangle([0,954,W,1024],fill=ORANGE)
d.rectangle([0,954,W,960],fill=BLACK)
text(14,966,"TICKER  BTC ~$51,100 Fri snapshot  •  RBI 6.00%  •  US payrolls -6,000  •  Hormuz = CLAIM, unverified  •  Papua toll 64  •  Yoon 23 years",fb(15),BLACK,996,18,2)
d.text((14,1002),"Sources on every card. Snapshot prices are Friday, not closes.",font=fr(11),fill=BLACK)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"),optimize=True)
print("saved entry.png 1024x1024")
