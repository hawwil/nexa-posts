# Dec 17 carousel: emergency bag before the next winter storm. Look ورق. 1080x1350.
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__))
HEAD='''<html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>
body{height:1350px}
.top{top:70px}
.wrap{position:absolute;left:80px;right:80px;top:270px}
.it{display:flex;align-items:center;gap:30px;margin-bottom:50px;padding:38px 36px}
.it .e{flex:none;width:120px;height:120px;border-radius:30px;background:#ffc20e;border:4px solid #14202e;display:flex;align-items:center;justify-content:center;font-size:66px}
.it .n{font-size:30px;font-weight:900;color:#55657a}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:700;color:#55657a}
.big{font-size:250px;line-height:1;text-align:center}
.box{display:inline-block;border:5px dashed #14202e;border-radius:34px;padding:22px 40px;font-size:44px;font-weight:900;line-height:1.5;background:#fff}
</style><link rel="stylesheet" href="../theme-paper.css"></head><body><div class="bg"></div>
<div class="top"><div class="pill" style="direction:ltr">PAGE</div><div class="chip" style="font-size:52px"><img class="chev" style="width:66px;height:66px" src="../chev-paper.svg">حوّل</div></div>
'''
FOOT='<div class="foot"><span>NOTE</span><span style="direction:ltr">@hawwil.ps</span></div></body></html>'
def it(n,e,t,s): return f'<div class="card it"><div class="e">{e}</div><div><div class="n">{n}</div><div class="ct">{t}</div><div class="cs">{s}</div></div></div>'
S=[
('1 / 4','''<div class="wrap" style="top:300px;text-align:center"><div class="big">🎒</div>
<div class="h" style="font-size:88px;margin-top:20px">شنطة <span class="y">المنخفض</span><br>جهّزها من هلأ</div>
<div class="h" style="font-size:42px;color:#55657a;margin-top:20px">6 أشياء لازم تكون جاهزة<br>قبل ما تيجي الشتوة الجاية 🌧️</div></div>''','اسحب للتالي ←'),
('2 / 4','<div class="wrap">'+it('01','🪪','الهويات والأوراق','بكيس نايلون مسكّر ومعلّق فوق')
 +it('02','🔋','باور بنك مشحون + كبل','اشحنه أول ما تيجي الكهربا')
 +it('03','🔦','كشّاف صغير وبطاريات','الضو بيقطع أول إشي بالليل')+'</div>','كمّل ←'),
('3 / 4','<div class="wrap">'+it('04','💊','أدوية العيلة لكم يوم','خصوصاً أدوية الكبار والصغار')
 +it('05','📝','أرقام مهمة على ورقة','إذا الجوال تبلّل أو طفى')
 +it('06','💵','شوية فكة + محفظة الجوال','حوّل بيجهّز كود التحويل بدون نت')+'</div>','كمّل ←'),
('4 / 4','''<div class="wrap" style="top:250px;text-align:center"><div class="h" style="font-size:80px">جهّزتها؟ ✅<br><span class="y">ابعتها لأهلك</span></div>
<div class="h" style="font-size:44px;margin-top:34px;line-height:1.6">📌 احفظ البوست وارجعله<br>قبل كل منخفض</div>
<div style="margin-top:50px"><div class="box">وإنت، شو كمان بتحط بالشنطة؟ 👇</div></div></div>''','حوّل أداة مساعدة وليست جهة مالية'),
]
for i,(pg,body,note) in enumerate(S,1):
    f=f'{D}/s{i}.html'; open(f,'w').write(HEAD.replace('PAGE',pg)+body+FOOT.replace('NOTE',note))
    out=f'{D}/../../posts/2026-12-17-storm-bag-post-{i}.png'
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={out}','--window-size=1080,1350','file://'+f],stderr=subprocess.DEVNULL)
