# Dec 14 carousel: 5 phone lines -> hang up. Look ليل (base.css only). 1080x1350.
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__))
HEAD='''<html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>
body{height:1350px}
.top{top:70px}
.wrap{position:absolute;left:80px;right:80px;top:220px}
.call{background:#16263d;border-radius:36px;padding:32px 38px;margin-bottom:34px;border-right:12px solid #e5484d}
.call .q{font-size:54px;font-weight:900;line-height:1.4}
.call .q b{color:#e5484d;font-size:40px;margin-left:12px}
.call .a{font-size:36px;font-weight:600;color:#8fa1ba;line-height:1.45;margin-top:6px}
.call .a span{color:#ffc20e;font-weight:800}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:700;color:#8fa1ba}
.big{font-size:330px;font-weight:900;line-height:1;color:#ffc20e;text-align:center}
.ok{display:flex;gap:26px;align-items:center;background:#16263d;border-radius:34px;padding:26px 34px;margin-bottom:24px;font-size:42px;font-weight:900;line-height:1.35}
.ok i{font-style:normal;flex:none;width:84px;height:84px;border-radius:50%;background:#ffc20e;color:#0f1c2e;display:flex;align-items:center;justify-content:center;font-size:44px}
.ok small{display:block;font-size:30px;font-weight:600;color:#8fa1ba}
</style></head><body><div class="bg"></div>
<div class="top"><div class="pill" style="direction:ltr">PAGE</div><div class="chip" style="font-size:52px"><img class="chev" style="width:66px;height:66px" src="../chev.svg">حوّل</div></div>
'''
FOOT='<div class="foot"><span>NOTE</span><span style="direction:ltr">@hawwil.ps</span></div></body></html>'
def call(n,q,a): return f'<div class="call"><div class="q"><b>{n}</b>«{q}»</div><div class="a">{a}</div></div>'
S=[
('1 / 4','''<div class="wrap" style="top:230px;text-align:center"><div class="big">5</div>
<div class="h" style="font-size:86px;margin-top:10px">جمل بالتلفون…<br>لو سمعتها <span class="y">سكّر الخط</span> ☎️✋</div>
<div class="h" style="font-size:40px;color:#8fa1ba;margin-top:24px">احفظها وابعتها لأهلك قبل ما يتصل فيهم حدا</div></div>''','اسحب للتالي ←'),
('2 / 4','<div class="wrap">'+call(1,'بعتنالك كود بالغلط… اقرأه إلي','الكود اللي بيوصلك برسالة <span>ما بينعطى لحدا</span>، ولا لموظف')
 +call(2,'مبروك ربحت جائزة… بس ادفع رسوم','الجائزة الحقيقية <span>ما بتطلب منك نقود</span>')
 +call(3,'أنا من الشركة، حسابك رح يتسكّر هلأ','الشركة ما بتستعجلك بالتلفون. <span>سكّر واتصل إنت</span> بالرقم الرسمي')+'</div>','كمّل ←'),
('3 / 4','<div class="wrap">'+call(4,'اسمك طلع بالمساعدات… ابعتلي الكود','سجّل بس من <span>روابط موثوقة</span>، وما حدا بيطلب كودك عالتلفون')
 +call(5,'حوّلتلك بالغلط… رجّعلي ياهم','افتح محفظتك وشوف الرصيد <span>بنفسك</span>. صورة أو رسالة من رقم عادي مش دليل')+'''
<div class="h" style="font-size:44px;text-align:center;margin-top:30px">والقاعدة وحدة: <span class="y">الاستعجال = خطر</span></div></div>''','كمّل ←'),
('4 / 4','''<div class="wrap" style="top:210px"><div class="h" style="font-size:76px;margin-bottom:34px">سمعت وحدة منهم؟<br><span class="y">اعمل هيك</span></div>
<div class="ok"><i>1</i><div>سكّر الخط بهدوء<small>ما في إشي بيستاهل تستعجل عليه</small></div></div>
<div class="ok"><i>2</i><div>لا كود ولا رقم سري<small>لا بالتلفون ولا بالواتساب، لأي حدا</small></div></div>
<div class="ok"><i>3</i><div>اتصل إنت بالرقم الرسمي<small>رقم الشركة اللي بتعرفه، مش اللي اتصل فيك</small></div></div>
<div class="h" style="font-size:42px;text-align:center;margin-top:16px">📌 احفظ البوست · 📤 ابعته لأهلك</div></div>''','حوّل ما بيطلب الرقم السري أبداً'),
]
for i,(pg,body,note) in enumerate(S,1):
    f=f'{D}/s{i}.html'; open(f,'w').write(HEAD.replace('PAGE',pg)+body+FOOT.replace('NOTE',note))
    out=f'{D}/../../posts/2026-12-14-scam-lines-post-{i}.png'
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={out}','--window-size=1080,1350','file://'+f],stderr=subprocess.DEVNULL)
