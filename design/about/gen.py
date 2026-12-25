import subprocess
head='''<html dir="rtl" lang="ar"><head><link rel="stylesheet" href="base2.css"><style>
html,body{width:1080px;height:1920px}
.glow.a{width:900px;height:900px;background:#7c3aed;opacity:.38;left:-320px;top:760px}
.glow.b{width:700px;height:700px;background:#a855f7;opacity:.22;right:-360px;top:200px}
.top{position:absolute;top:270px;right:90px;left:90px;display:flex;justify-content:space-between;align-items:center}
.brand{font-weight:900;font-size:40px;letter-spacing:8px;direction:ltr}.brand i{font-style:normal;color:#a855f7}
.pg{direction:ltr;display:flex;gap:10px}.pg b{width:46px;height:8px;border-radius:4px;background:rgba(192,132,252,.25)}.pg b.on{background:#a855f7}
.pill{position:absolute;top:400px;right:90px;font-size:34px}
h1{position:absolute;top:470px;right:90px;font-size:112px;font-weight:900;line-height:1.25}
h1 em{font-style:normal;background:linear-gradient(90deg,#e9d5ff,#a855f7);-webkit-background-clip:text;color:transparent;display:inline-block;padding-bottom:16px}
.lead{position:absolute;right:90px;width:900px;font-size:44px;font-weight:600;line-height:1.6;color:#d6cbec}
.card{border-radius:30px;background:linear-gradient(160deg,rgba(124,58,237,.2),rgba(255,255,255,.03));border:1px solid rgba(192,132,252,.25);padding:30px 36px;display:flex;align-items:center;gap:28px}
.ic{width:96px;height:96px;flex:none;border-radius:28px;background:linear-gradient(135deg,#7c3aed,#a855f7);display:flex;align-items:center;justify-content:center;font-size:48px;box-shadow:0 10px 30px rgba(124,58,237,.45)}
.card b{display:block;font-size:46px;font-weight:900}.card span{display:block;font-size:31px;font-weight:600;color:#bfb2db;margin-top:4px;line-height:1.45}
.cards{position:absolute;right:90px;left:90px;display:flex;flex-direction:column;gap:26px}
.h{font-family:Cairo;font-weight:800;color:#c084fc;direction:ltr;unicode-bidi:isolate}
</style></head><body><div class="glow a"></div><div class="glow b"></div>'''
def top(n): return '<div class="top"><div class="brand">NE<i>X</i>A</div><div class="pg">'+''.join(f'<b class="{"on" if i==n else ""}"></b>' for i in range(3,-1,-1))+'</div></div>'
pages={}
pages['s1']=head+'''<div class="logo" style="top:120px;opacity:.95;-webkit-mask-image:radial-gradient(ellipse 50% 45% at 50% 46%,#000 60%,transparent)"></div>
<div class="pill" style="top:560px">من نحن</div>
<h1 style="top:630px">بوابتك<br><em>للعالم الرقمي</em></h1>
<p class="lead" style="top:1000px">NEXA متجر خدمات رقمية من غزة. نوفّر لك الاشتراكات والأدوات والتطبيقات التي تحتاجها، بسهولة وبضمان.</p>
<div style="position:absolute;top:1300px;right:90px;font-size:36px;font-weight:800;color:#c084fc">← اسحب لتعرف أكثر</div>
</body></html>'''
pages['s2']=head+top(1)+'''<div class="pill">ماذا نقدّم؟</div>
<h1 style="font-size:100px">ثلاث خدمات<br><em>في مكان واحد</em></h1>
<div class="cards" style="top:820px">
<div class="card"><div class="ic">💎</div><div><b>اشتراكات رسمية</b><span>Canva · Adobe · Gemini · ChatGPT · Claude<br>على إيميلك وبضمان كامل</span></div></div>
<div class="card"><div class="ic">💳</div><div><b>ندفع عنك</b><span>أي تطبيق أو كورس أو منتج رقمي<br>حتى لو ما عندك فيزا</span></div></div>
<div class="card"><div class="ic">📱</div><div><b>برمجة تطبيقات</b><span>من فكرة ببالك لتطبيق حقيقي<br>أندرويد وآيفون</span></div></div>
</div></body></html>'''
pages['s3']=head+top(2)+'''<div class="pill">من شغلنا</div>
<h1 style="font-size:100px">تطبيقات حقيقية<br><em>بين إيديك</em></h1>
<div class="cards" style="top:820px">
<div class="card"><div class="ic">🔁</div><div><b>حوّل</b><span>كل تحويلاتك في غزة بضغطة واحدة</span></div></div>
<div class="card"><div class="ic">🕌</div><div><b>صلاتي</b><span>مواقيت الصلاة وتذكير بكل أذان</span></div></div>
<div class="card"><div class="ic">📄</div><div><b>NEXA Scan</b><span>صوّر أي ورقة وحوّلها لملف نظيف</span></div></div>
</div>
<div style="position:absolute;top:1470px;right:90px;font-size:38px;font-weight:700;color:#d6cbec">كلها على <span class="h">nexa-ps.com</span></div>
</body></html>'''
pages['s4']=head+top(3)+'''<div class="pill">ليش NEXA؟</div>
<h1 style="font-size:104px">نخدمك<br><em>مثل ما تستاهل</em></h1>
<div class="cards" style="top:820px;gap:20px">
<div class="card" style="padding:24px 34px"><div class="ic" style="width:80px;height:80px;font-size:40px">✅</div><div><b style="font-size:42px">رسمي ومضمون</b></div></div>
<div class="card" style="padding:24px 34px"><div class="ic" style="width:80px;height:80px;font-size:40px">⚡</div><div><b style="font-size:42px">تفعيل سريع</b></div></div>
<div class="card" style="padding:24px 34px"><div class="ic" style="width:80px;height:80px;font-size:40px">💬</div><div><b style="font-size:42px">رد مباشر ومتابعة</b></div></div>
</div>
<div style="position:absolute;top:1330px;right:90px;left:90px;text-align:center;background:linear-gradient(90deg,#7c3aed,#a855f7);border-radius:60px;padding:24px;font-size:44px;font-weight:900">راسلنا بالخاص 📩</div>
<div style="position:absolute;top:1470px;left:0;right:0;text-align:center;font-size:40px" class="h">@nexa.ryx</div>
</body></html>'''
pages['cover']='''<html><head><style>html,body{margin:0;width:1080px;height:1920px;background:#06040c;overflow:hidden}
.c{position:absolute;left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle at 50% 45%,#2a1450,#0b0716 70%);box-shadow:0 0 120px rgba(124,58,237,.55),inset 0 0 0 6px rgba(192,132,252,.5);overflow:hidden}
.x{position:absolute;left:50%;top:50%;width:470px;transform:translate(-50%,-50%)}
</style></head><body><div class="c"><img class="x" src="xmark.png"></div></body></html>'''
for k,v in pages.items():
    open(f'{k}.html','w').write(v)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot=/home/claude/about/{k}.png','--window-size=1080,1920',f'file:///home/claude/about/{k}.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
from PIL import Image
ims=[Image.open(f'{k}.png').resize((300,533)) for k in ['s1','s2','s3','s4','cover']]
c=Image.new('RGB',(1500,533));[c.paste(im,(i*300,0)) for i,im in enumerate(ims)];c.save('sheet.png')
