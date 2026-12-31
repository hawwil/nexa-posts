# Dec 31 carousel: 5 things you never give anyone (wraps up the month's scam reels). Look ورق. 1080x1350.
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__))
HEAD='''<html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>
body{height:1350px}
.top{top:70px}
.wrap{position:absolute;left:80px;right:80px;top:260px}
.it{display:flex;align-items:center;gap:30px;margin-bottom:46px;padding:44px 38px}
.it .e{flex:none;width:150px;height:150px;border-radius:34px;background:#ffc20e;border:4px solid #14202e;display:flex;align-items:center;justify-content:center;font-size:84px}
.it .n{font-size:36px;font-weight:900;color:#55657a}
.it .ct{font-size:56px}.it .cs{font-size:37px;line-height:1.5}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:700;color:#55657a}
.big{font-size:250px;line-height:1;text-align:center}
.tip{background:#14202e;color:#fff;border-radius:30px;padding:26px 34px;font-size:42px;font-weight:900;line-height:1.5}
.st{display:flex;align-items:center;gap:24px;background:#fff;border:4px solid #14202e;box-shadow:10px 10px 0 #14202e;border-radius:30px;padding:28px 34px;margin-bottom:34px;font-size:46px;font-weight:900;line-height:1.4}
.st span{flex:none;width:80px;height:80px;border-radius:50%;background:#ffc20e;border:4px solid #14202e;display:flex;align-items:center;justify-content:center;font-size:42px}
</style><link rel="stylesheet" href="../theme-paper.css"></head><body><div class="bg"></div>
<div class="top"><div class="pill" style="direction:ltr">PAGE</div><div class="chip" style="font-size:52px"><img class="chev" style="width:66px;height:66px" src="../chev-paper.svg">حوّل</div></div>
'''
FOOT='<div class="foot"><span>NOTE</span><span style="direction:ltr">@hawwil.ps</span></div></body></html>'
def it(n,e,t,s): return f'<div class="card it"><div class="e">{e}</div><div><div class="n">{n}</div><div class="ct">{t}</div><div class="cs">{s}</div></div></div>'
S=[
('1 / 4','''<div class="wrap" style="top:280px;text-align:center"><div class="big">✋ 5</div>
<div class="h" style="font-size:88px;margin-top:30px">أشياء <span class="y">ما بتعطيها</span><br>لأي حدا</div>
<div class="h" style="font-size:44px;color:#55657a;margin-top:24px">ولا لو حكالك «أنا من الشركة»<br>ولا لو قال «ضروري هلأ»</div></div>''','اسحب للتالي ←'),
('2 / 4','<div class="wrap">'+it('01','🔑','الرقم السري لمحفظتك','إنت بس بتعرفه… ولا شركة بتطلبه منك')
 +it('02','💬','كود الرسالة','«رمز التحقق» اللي بيوصلك برسالة')
 +'<div class="tip">💡 حوّل ما بيطلب الرقم السري أبداً</div></div>','كمّل ←'),
('3 / 4','<div class="wrap" style="top:230px"><style>.it{padding:34px 36px;margin-bottom:36px}</style>'+it('03','🪪','صورة هويتك','لرقم غريب؟ لا… سجّل من الرابط الرسمي')
 +it('04','📱','جوالك وهو مفتوح','بدو يتصل؟ إنت اطلب الرقم والجوال بإيدك')
 +it('05','🔐','كلمة سر حساباتك','عشان ما حدا يطلب نقود من أهلك باسمك')+'</div>','كمّل ←'),
('4 / 4','''<div class="wrap" style="top:250px"><div class="h" style="font-size:62px;text-align:center;margin-bottom:50px">حدا طلب منك وحدة منهم؟ 👇</div>
<div class="st"><span>1</span>سكّر الخط أو ما ترد</div>
<div class="st"><span>2</span>اتصل إنت بالرقم الرسمي للشركة</div>
<div class="st"><span>3</span>حذّر أهلك… وخصوصاً الكبار</div>
<div class="h" style="font-size:48px;text-align:center;margin-top:46px">📌 احفظ البوست وابعته لأهلك</div></div>''','حوّل أداة مساعدة وليست جهة مالية'),
]
for i,(pg,body,note) in enumerate(S,1):
    f=f'{D}/s{i}.html'; open(f,'w').write(HEAD.replace('PAGE',pg)+body+FOOT.replace('NOTE',note))
    out=f'{D}/../../posts/2026-12-31-never-give-post-{i}.png'
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={out}','--window-size=1080,1350','file://'+f],stderr=subprocess.DEVNULL)
