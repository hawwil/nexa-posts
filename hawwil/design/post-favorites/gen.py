# Dec 24 carousel: 5 numbers to keep starred in favorites. Look ليل. 1080x1350.
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__))
HEAD='''<html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>
body{height:1350px}
.top{top:70px}
.wrap{position:absolute;left:80px;right:80px;top:250px}
.it{display:flex;align-items:center;gap:30px;margin-bottom:44px;padding:36px 36px;border:2px solid #2a3c58}
.it .e{flex:none;width:120px;height:120px;border-radius:30px;background:#1b2d47;display:flex;align-items:center;justify-content:center;font-size:66px}
.it .n{font-size:30px;font-weight:900;color:#ffc20e}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:700;color:#8fa1ba}
.big{font-size:230px;line-height:1;text-align:center;color:#ffc20e}
.box{display:inline-block;border:4px dashed #ffc20e;border-radius:34px;padding:22px 40px;font-size:44px;font-weight:900;line-height:1.5}
.warn{margin-top:10px;background:#2a1620;border:3px solid #e5484d;border-radius:30px;padding:26px 34px;font-size:40px;font-weight:800;line-height:1.5}
</style></head><body><div class="bg"></div>
<div class="top"><div class="pill" style="direction:ltr">PAGE</div><div class="chip" style="font-size:52px"><img class="chev" style="width:66px;height:66px" src="../chev.svg">حوّل</div></div>
'''
FOOT='<div class="foot"><span>NOTE</span><span style="direction:ltr">@hawwil.ps</span></div></body></html>'
def it(n,e,t,s): return f'<div class="card it"><div class="e">{e}</div><div><div class="n">{n}</div><div class="ct">{t}</div><div class="cs">{s}</div></div></div>'
S=[
('1 / 4','''<div class="wrap" style="top:290px;text-align:center"><div class="big">⭐ 5</div>
<div class="h" style="font-size:90px;margin-top:30px">أرقام خلّيها<br><span class="y">بالمفضلة</span> عندك</div>
<div class="h" style="font-size:42px;color:#8fa1ba;margin-top:20px">وفّر على حالك كتابة الرقم كل مرة…<br>وغلطة رقم واحد ✋</div></div>''','اسحب للتالي ←'),
('2 / 4','<div class="wrap">'+it('01','👨‍👩‍👧','أهلك بالدار','أمك وأبوك وإخوتك… بأسماء واضحة')
 +it('02','💧','بيّاع المي','تنك المي ما بيستنّى حدا يدوّر على فكة')
 +it('03','🚕','السوّاق اللي بتركب معه','الأجرة بكبسة، حتى لو ما معه فكة')+'</div>','كمّل ←'),
('3 / 4','<div class="wrap">'+it('04','🏪','الدكانة اللي جنبك','الخبز والغاز وأغراض كل يوم')
 +it('05','💊','الصيدلية','وقت الدوا ما في وقت تدوّر على رقم')
 +'<div class="warn">🚩 رقم وصلك برسالة أو من حدا غريب؟<br>لا تحطّه بالمفضلة… ولا تحوّله</div></div>','كمّل ←'),
('4 / 4','''<div class="wrap" style="top:230px;text-align:center"><div class="h" style="font-size:80px">📌 احفظه<br><span class="y">وابعته لأهلك</span></div>
<div class="h" style="font-size:42px;margin-top:34px;line-height:1.6">بحوّل: اكتب الرقم مرة، سمّيه،<br>واكبس ⭐… والمرة الجاية بكبسة وحدة</div>
<div style="margin-top:50px"><div class="box">مين أول رقم بتحطه بالمفضلة؟ 👇</div></div></div>''','حوّل أداة مساعدة وليست جهة مالية'),
]
for i,(pg,body,note) in enumerate(S,1):
    f=f'{D}/s{i}.html'; open(f,'w').write(HEAD.replace('PAGE',pg)+body+FOOT.replace('NOTE',note))
    out=f'{D}/../../posts/2026-12-24-favorites-5-post-{i}.png'
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={out}','--window-size=1080,1350','file://'+f],stderr=subprocess.DEVNULL)
