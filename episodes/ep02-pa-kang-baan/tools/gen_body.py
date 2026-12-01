"""Generate src/body.html for video-1 (Athens sketch EP.02 ป้าข้างบ้านกับลูกคนเก่ง). Edit the SCENES list, then: python3 tools/gen_body.py && python3 tools/build.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARD = {"strip": (1000, 420), "mid": (720, 540), "small": (540, 460), "big": (880, 680), "tag": (500, 340), "sq": (440, 440)}

def card(id, kind, x, y, inner, rot=0, scale=1.0):
    w, h = CARD[kind]; w, h = int(w * scale), int(h * scale)
    imgs = "".join(f'<img class="b{i}" src="assets/props/{kind}/f{i}.png" alt="">' for i in range(3))
    return f'<div class="tc" id="{id}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">{imgs}<div class="ct" style="inset:{int(60*scale)}px">{inner}</div></div>'

def host(n, side, poses):
    """poses: list of (name, mirror)"""
    pz = ""
    for name, m in poses:
        imgs = "".join(f'<img class="b{i}" src="assets/host/{name}/f{i}.png" alt="">' for i in range(3))
        pz += f'<div class="pz{" m" if m else ""}">{imgs}</div>'
    return f'<div class="host {side}" id="s{n:02d}-host"><div class="br">{pz}</div></div>'

def svg(id, name, x, y, w, h, extra=""):
    return f'<div class="svg" id="{id}" data-svg="{name}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}"></div>'

def w(n, text, word=None, cls=""):
    dw = f' data-w="{word}"' if word else ""
    return f'<span class="w {cls}" data-n="{n}"{dw}>{text}</span>'

BD = {"acro": '<img class="bd" src="assets/bd/acropolis.svg" style="left:0;top:{top}px;width:1080px;opacity:{op}">',
      "cols": '<img class="bd" src="assets/bd/columns.svg" style="left:0;top:{top}px;width:1080px;opacity:{op}">'}
def bd(kind, top, op): return BD[kind].format(top=top, op=op)

S = []  # (comment, bg, content)
R_ = '<span style="color:#A8432A">'
# 01 hook
S.append(("01 HOOK ทำไมป้าข้างบ้านรู้เกรดลูกเรา ก่อนเราอีก", "pg", bd("acro", 760, .3) + f"""
  <div class="tz" style="top:220px;height:560px"><div class="lab w" data-t="0.05">LOGOS · II</div><div class="rule" id="s01-rule"><i></i><b></b><i></i></div>
    <div class="s">{w(1,"ทำไม")}</div><div class="h">{w(1,"ป้าข้างบ้าน")}</div><div class="h r">{w(1,"รู้เกรดลูกเรา")}</div><div class="s">{w(2,"ก่อนเราอีก?","ก่อนเราอีก")}</div></div>
  {card("s01-c","small",40,800,'<div class="lab" style="font-size:30px">GRADE · REPORT</div><div class="num" style="font-size:150px;color:#3A2A1E;line-height:1">4.00</div><div class="se" style="font-size:34px">fig. 1 — ลูกเรา</div>',-4,0.85)}
  {svg("s01-q","qmark",360,780,150,212)}
  {host(1,"R",[("02-questioning",False)])}"""))
# 02 aunt asks
S.append(("02 เจอหน้าทีไร ป้าต้องถามว่า ลูกเธอสอบได้ที่เท่าไหร่จ๊ะ", "pg", f"""
  <div class="tz" style="top:220px;height:330px"><div class="s">{w(3,"เจอหน้าทีไร")}</div><div class="h">{w(3,"ป้าต้องถามว่า")}</div></div>
  {card("s02-c","strip",60,560,'<div class="tt" style="font-size:76px">"ลูกเธอสอบได้</div><div class="tt" style="font-size:76px;color:#A8432A">ที่เท่าไหร่จ๊ะ?"</div>',-2,0.92)}
  {svg("s02-b1","bub",640,960,230,177)}{svg("s02-b2","bubq",820,1060,200,154)}
  {host(2,"L",[("04-skeptical",False)])}"""))
# 03 first place again
S.append(("03 ประโยคเด็ด ลูกป้าน่ะ ได้ที่หนึ่งอีกแล้ว", "pg", f"""
  <div class="tz" style="top:220px;height:440px">
    <div class="sw" id="s03-a"><div class="s">{w(5,"แล้วก็ตามด้วย")}</div><div class="h xl">{w(5,"ประโยคเด็ด","ประโยคเด็ด","r")}</div></div>
    <div class="sw" id="s03-b" style="opacity:0"><div class="s">{w(6,"ลูกป้าน่ะ")}</div><div class="h xl r">{w(6,"ได้ที่หนึ่ง")}</div><div class="s">{w(6,"อีกแล้ว")}</div></div></div>
  {svg("s03-lr","laurel",10,680,500,393)}
  {card("s03-c","sq",110,740,'<div class="lab" style="font-size:26px">PRIMUS</div><div class="num" style="font-size:150px;color:#A8432A;line-height:1">I</div><div class="se" style="font-size:30px">ที่หนึ่ง</div>',-3,0.68)}
  {host(3,"R",[("04-skeptical",True),("05-surprised",True)])}"""))
# 04 if Socrates heard
S.append(("04 ถ้าโสเครตีสได้ยิน เขาจะไม่เถียงเลย", "pg", bd("acro", 640, .34) + f"""
  <div class="tz" style="top:220px;height:440px"><div class="s">{w(7,"ถ้าโสเครตีสได้ยิน")}</div><div class="h">{w(8,"เขาจะ")}</div><div class="h xl r">{w(8,"ไม่เถียง")}</div></div>
  {card("s04-id","tag",470,700,'<div class="num" style="font-size:58px;color:#3A2A1E">SOKRATES</div><div class="se" style="font-size:30px">c. 470 – 399 BC</div>',3,0.9)}
  {svg("s04-b","bub",650,980,250,192)}{svg("s04-x","xmark",700,960,160,160)}
  {host(4,"L",[("01-thinking",False)])}"""))
# 05 what does smart mean
S.append(("05 แต่เขาจะถามกลับว่า คำว่าเก่ง หมายถึงอะไรครับ", "pg", f"""
  <div class="tz" style="top:220px;height:560px"><div class="s">{w(9,"แต่เขาจะถามกลับว่า")}</div><div class="h">{w(10,"คำว่า")}</div><div class="h xl r">{w(10,"“เก่ง”","เก่ง")}</div><div class="s">{w(10,"หมายถึงอะไรครับ?","หมายถึงอะไรครับ")}</div></div>
  {svg("s05-q","qmark",720,780,200,283)}{svg("s05-b","bubq",520,900,220,170)}
  {host(5,"L",[("02-questioning",True)])}"""))
# 06 scores vs thinking
S.append(("06 เก่งเพราะคะแนนสูง หรือเก่งเพราะคิดเองเป็น", "pg", f"""
  <div class="tz" style="top:220px;height:200px"><div class="lab" style="font-size:40px">{w(11,"เก่งเพราะ")}</div></div>
  {card("s06-c1","strip",30,410,'<div class="tt" style="font-size:84px">คะแนน<span style="color:#A8432A">สูง?</span></div><div class="se" style="font-size:32px">A+ · 100 / 100</div>',-2,0.9)}
  {card("s06-c2","strip",90,760,'<div class="se" style="font-size:32px">หรือ...</div><div class="tt" style="font-size:84px">คิด<span style="color:#A8432A">เองเป็น?</span></div>',1.5,0.95)}
  {svg("s06-sc","scales",780,1080,240,240)}
  {host(6,"L",[("01-thinking",False)])}"""))
# 07 aunt answers
S.append(("07 ป้าตอบทันที ก็ได้ที่หนึ่งไงจ๊ะ", "pg", f"""
  <div class="tz" style="top:220px;height:480px"><div class="s">{w(13,"ป้าตอบทันที")}</div><div class="h">{w(13,"ก็ได้ที่หนึ่ง")}</div><div class="h xl r">{w(13,"ไงจ๊ะ!","ไงจ๊ะ")}</div></div>
  <div class="seal" id="s07-seal" style="left:120px;top:760px;width:260px;height:260px"><span style="font-size:52px">ที่ ๑</span></div>
  {svg("s07-b","bub",160,1060,220,170)}
  {host(7,"R",[("04-skeptical",True)])}"""))
# 08 no exams
S.append(("08 แล้วถ้าวันหนึ่ง ไม่มีข้อสอบล่ะครับ", "pg", f"""
  <div class="tz" style="top:220px;height:480px"><div class="s">{w(14,"แล้วถ้าวันหนึ่ง")}</div><div class="h xl r">{w(14,"ไม่มีข้อสอบ")}</div><div class="s">{w(15,"ล่ะครับ?","ล่ะครับ")}</div></div>
  {card("s08-c","mid",400,700,'<div class="lab" style="font-size:28px;margin-bottom:10px">EXAMEN · I</div><div class="tt" style="font-size:52px;text-align:left;width:100%;padding-left:40px">1. ____ ____</div><div class="tt" style="font-size:52px;text-align:left;width:100%;padding-left:40px">2. ____ ____</div><div class="tt" style="font-size:52px;text-align:left;width:100%;padding-left:40px">3. ____ ____</div>',3,0.82)}
  {svg("s08-x","xmark",520,760,360,360)}
  {host(8,"L",[("03-explaining",True)])}"""))
# 09 silence
S.append(("09 ป้าเงียบไปเลย", "pg dk", f"""
  <div class="tz" style="top:300px;height:420px"><div class="h xl">{w(16,"ป้าเงียบ")}</div><div class="s">{w(16,"ไปเลย")}</div></div>
  {svg("s09-b","bub",270,820,540,415)}"""))
# 10 Socrates method
S.append(("10 นี่แหละ วิธีของโสเครตีส", "pg", bd("cols", 380, .24) + f"""
  <div class="tz" style="top:220px;height:480px"><div class="s">{w(17,"นี่แหละ")}</div><div class="h">{w(17,"วิธีของ")}</div><div class="h xl r">{w(17,"โสเครตีส")}</div></div>
  <div class="seal" id="s10-seal" style="left:700px;top:740px;width:240px;height:240px"><span style="font-family:Playfair,serif;font-weight:900;font-size:34px;letter-spacing:.08em">SOPHIA</span></div>
  {host(10,"L",[("03-explaining",False)])}"""))
# 11 not to win, to make people think
S.append(("11 ไม่ได้ทำให้ใครแพ้ แต่ทำให้ทุกคนหยุดคิด", "pg", f"""
  <div class="tz" style="top:220px;height:440px">
    <div class="sw" id="s11-a"><div class="s">{w(18,"ไม่ได้ทำให้ใคร")}</div><div class="h xl">{w(18,"แพ้")}</div></div>
    <div class="sw" id="s11-b" style="opacity:0"><div class="s">{w(19,"แต่ทำให้ทุกคน")}</div><div class="h xl r">{w(19,"หยุดคิด")}</div></div></div>
  {card("s11-c","sq",590,700,'<div class="lab" style="font-size:30px">VICTOR ?</div><div class="tt" style="font-size:60px">ชนะ / แพ้</div>',4,0.85)}
  {svg("s11-x","xmark",640,730,260,260)}{svg("s11-mg","magni",620,700,300,300)}
  {host(11,"L",[("04-skeptical",False),("01-thinking",False)])}"""))
# 12 real smart kid
S.append(("12 ลูกคนเก่งที่แท้จริง อาจไม่ใช่คนที่ได้ที่หนึ่ง", "pg", f"""
  <div class="tz" style="top:220px;height:460px">
    <div class="sw" id="s12-a"><div class="s">{w(20,"ลูกคนเก่ง")}</div><div class="h xl">{w(20,"ที่แท้จริง")}</div></div>
    <div class="sw" id="s12-b" style="opacity:0"><div class="s">{w(20,"อาจไม่ใช่คนที่")}</div><div class="h xl r">{w(20,"ได้ที่หนึ่ง")}</div></div></div>
  {card("s12-c","sq",80,720,'<div class="lab" style="font-size:26px">PRIMUS</div><div class="num" style="font-size:150px;color:#3A2A1E;line-height:1">I</div><div class="se" style="font-size:30px">ที่หนึ่ง</div>',-4,0.8)}
  {svg("s12-x","strike",60,820,420,90)}
  {host(12,"R",[("01-thinking",True),("04-skeptical",True)])}"""))
# 13 dare to ask why
S.append(("13 แต่เป็นคนที่กล้าถามว่า ทำไม", "pg", f"""
  <div class="tz" style="top:220px;height:480px"><div class="s">{w(21,"แต่เป็นคนที่")}</div><div class="h">{w(21,"กล้าถามว่า")}</div><div class="h xl r">{w(21,"ทำไม?","ทำไม")}</div></div>
  {svg("s13-lr","laurel",560,700,440,346)}{svg("s13-q","qmark",710,730,150,212)}
  {host(13,"L",[("02-questioning",True)])}"""))
# 14 next time ask back
S.append(("14 ครั้งหน้าถ้าป้าถามเกรดอีก ลองถามกลับสักข้อ", "pg", f"""
  <div class="tz" style="top:220px;height:460px">
    <div class="sw" id="s14-a"><div class="s">{w(22,"ครั้งหน้าถ้าป้า")}</div><div class="h xl">{w(22,"ถามเกรดอีก")}</div></div>
    <div class="sw" id="s14-b" style="opacity:0"><div class="s">{w(22,"ลอง")}</div><div class="h xl r">{w(22,"ถามกลับ")}</div><div class="s">{w(22,"สักข้อ")}</div></div></div>
  {svg("s14-b1","bub",60,760,250,192)}{svg("s14-b2","bubq",240,900,260,200)}{svg("s14-b3","bubq",80,1060,200,154)}
  {host(14,"R",[("03-explaining",True)])}"""))
# 15 CTA
S.append(("15 แล้วเจอกันใหม่ครับ", "pg", bd("acro", 640, .32) + f"""
  <div class="tz" style="top:240px;height:460px"><div class="s">{w(23,"แล้ว")}</div><div class="h xl">{w(23,"เจอกันใหม่")}</div><div class="lab" style="margin-top:10px">{w(23,"ครับ")}</div></div>
  {host(15,"C",[("02-questioning",False)])}"""))

out = ['  <body>\n    <!-- video-1: Athens sketch EP.02 "ป้าข้างบ้านกับลูกคนเก่ง". Generated by tools/gen_body.py -->',
       '    <svg width="0" height="0" style="position:absolute"><defs><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>'
       '<filter id="chalkf"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="5" result="t"/><feColorMatrix in="t" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.6 1.25" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="c"/><feDisplacementMap in="c" in2="t" scale="4"/></filter></defs></svg>',
       '    <div id="root" data-f="0" data-composition-id="main" data-start="0" data-duration="@DUR" data-width="1080" data-height="1920">',
       '      <div id="ground" class="clip full" style="background:#EFE4CC" data-start="0" data-duration="@DUR" data-track-index="0"></div>']
for i, (c, bg, content) in enumerate(S, 1):
    out.append(f'\n      <!-- {c} -->\n      <section id="s{i:02d}" class="clip scene" data-start="@S{i:02d}" data-duration="@D{i:02d}" data-track-index="@K{i:02d}"><div class="inner"><div class="{bg}"></div><svg class="scrib" data-seed="{i*13+7}"></svg><div class="cam">{content}\n      </div></div></section>')
out.append('''
      <!-- global overlays -->
      <div id="fiber" class="clip full" data-layout-allow-occlusion="" data-start="0" data-duration="@DUR" data-track-index="4"></div>
      <div id="blot" class="clip full" data-layout-allow-occlusion="" data-start="0" data-duration="@DUR" data-track-index="5"></div>
      <div id="grain" class="clip full" data-layout-allow-occlusion="" data-start="0" data-duration="@DUR" data-track-index="6"><i></i></div>
      <div id="burnedge" class="clip full" data-layout-allow-occlusion="" data-start="0" data-duration="@DUR" data-track-index="7"></div>
      <div id="sepia" class="clip" data-layout-allow-occlusion="" data-start="0" data-duration="@DUR" data-track-index="8"></div>
      <div id="flash" class="clip" data-layout-allow-occlusion="" data-start="0" data-duration="@DUR" data-track-index="9"></div>
      <audio id="soundtrack" src="assets/audio/derived/soundtrack.wav" data-start="0" data-duration="@DUR" data-track-index="10" data-volume="1"></audio>
    </div>''')
open(os.path.join(R, "src", "body.html"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(S), "scenes")
