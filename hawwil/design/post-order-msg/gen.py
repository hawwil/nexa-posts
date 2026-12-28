# Dec 28 carousel: 4 lines for a complete WhatsApp order message. Look ليل. 1080x1350.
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
.msg{margin-top:40px;background:#dcf8c6;color:#0f1c2e;border-radius:40px 40px 10px 40px;padding:40px 46px;font-size:44px;font-weight:800;line-height:1.9}
.it{padding:50px 40px;margin-bottom:40px}
.it .ct{font-size:58px}.it .cs{font-size:38px;line-height:1.5}.it .n{font-size:38px}.it .e{width:150px;height:150px;font-size:84px}
.tip{margin-top:10px;background:#ffc20e;color:#0f1c2e;border-radius:30px;padding:26px 34px;font-size:42px;font-weight:900;line-height:1.5}
</style></head><body><div class="bg"></div>
<div class="top"><div class="pill" style="direction:ltr">PAGE</div><div class="chip" style="font-size:52px"><img class="chev" style="width:66px;height:66px" src="../chev.svg">حوّل</div></div>
'''
FOOT='<div class="foot"><span>NOTE</span><span style="direction:ltr">@hawwil.ps</span></div></body></html>'
def it(n,e,t,s): return f'<div class="card it"><div class="e">{e}</div><div><div class="n">{n}</div><div class="ct">{t}</div><div class="cs">{s}</div></div></div>'
S=[
('1 / 4','''<div class="wrap" style="top:290px;text-align:center"><div class="big">💬 4</div>
<div class="h" style="font-size:86px;margin-top:30px">سطور بطلبك…<br><span class="y">والمحل ما بيرجع يسألك</span></div>
<div class="h" style="font-size:42px;color:#8fa1ba;margin-top:20px">قبل ما تبعت طلبك واتساب لأي محل،<br>خلّي الرسالة كاملة من أول مرة</div></div>''','اسحب للتالي ←'),
('2 / 4','<div class="wrap">'+it('01','👤','اسمك ورقم بيرد','رقم بيرد عليه حدا… حتى لو النت قطع')
 +it('02','📍','المنطقة وأقرب معلم','«جنب المسجد الكبير» أوضح من اسم شارع')
 +'<div class="tip">💡 النت ضعيف؟ المحل بيقدر يتصل فيك على الرقم عادي</div></div>','كمّل ←'),
('3 / 4','<div class="wrap">'+it('03','🧾','الطلب بالعدد والحجم','«2 وسط + 1 كبير» مش «بيتزا للعيلة»')
 +it('04','💳','كيف بتدفع','كاش ولا تحويل؟ اسأل المحل أول إذا بيقبل التحويل')
 +'<div class="tip">💡 طلب واضح = ما في غلط بالطلب ولا بالحساب</div></div>','كمّل ←'),
('4 / 4','''<div class="wrap" style="top:220px"><div class="h" style="font-size:66px;text-align:center">انسخها وعبّيها 👇</div>
<div class="msg"><div class="l">مرحبا 👋 بدي أطلب:</div><div class="l">🧾 الطلب: …………</div><div class="l">👤 الاسم والرقم: …………</div><div class="l">📍 المنطقة وأقرب معلم: …………</div><div class="l">💳 الدفع: كاش / تحويل</div></div>
<div class="h" style="font-size:46px;text-align:center;margin-top:40px">📌 احفظ البوست… وأرقام المحلات بـ«الدليل» بحوّل</div></div>''','حوّل أداة مساعدة وليست جهة مالية'),
]
for i,(pg,body,note) in enumerate(S,1):
    f=f'{D}/s{i}.html'; open(f,'w').write(HEAD.replace('PAGE',pg)+body+FOOT.replace('NOTE',note))
    out=f'{D}/../../posts/2026-12-28-order-msg-post-{i}.png'
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={out}','--window-size=1080,1350','file://'+f],stderr=subprocess.DEVNULL)
