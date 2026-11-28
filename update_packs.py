from pathlib import Path
import re
import shutil

p = Path("index.html")
s = p.read_text(encoding="utf-8")

# الاحتفاظ بنسخة احتياطية
backup = Path("index_backup_before_packs.html")
if backup.exists():
    backup = Path("index_backup_before_packs_2.html")
shutil.copy2(p, backup)

# التأكد من وجود إعلان Adsun قبل التعديل
ads_marker = 'let AdController = null;'
if ads_marker not in s or 'blockId: "50370"' not in s:
    raise SystemExit("لم يتم العثور على سكربت Adsun المتوقع. أوقفنا التعديل.")

ads_before = s[s.index(ads_marker):]

packs = '''const packs = [
 {id:1,name:"قطط لطيفة",emoji:"🐱",desc:"قطط كيوت ومشاكسات",cat:"animals",items:["🐱","😺","😸","😹","😻","😼","😽","🙀","😿","😾","🐈","🐈‍⬛"]},
 {id:2,name:"بطات مرحة",emoji:"🐤",desc:"بطات مضحكة ومواقف لطيفة",cat:"fun",items:["🐤","🐥","🐣","🦆","🪿","🐧","😆","😂","🤣","🥰","🤪","😜"]},
 {id:3,name:"باندا كيوت",emoji:"🐼",desc:"عالم الباندا والحيوانات",cat:"animals",items:["🐼","🐻","🐻‍❄️","🐨","🐵","🙈","🙉","🙊","🦊","🐰","🐹","🐸"]},
 {id:4,name:"قلوب ومشاعر",emoji:"💖",desc:"حب ومشاعر وتعبيرات",cat:"love",items:["❤️","🧡","💛","💚","💙","💜","🖤","🤍","💖","💗","💓","💕"]},
 {id:5,name:"أبطال الألعاب",emoji:"🎮",desc:"ألعاب وحماس وتحديات",cat:"games",items:["🎮","🕹️","👾","🎯","🏆","🥇","⚔️","🛡️","💣","🚀","🔥","💎"]},
 {id:6,name:"عالم الرياضة",emoji:"⚽",desc:"رياضة ولياقة وانتصارات",cat:"sport",items:["⚽","🏀","🏈","⚾","🎾","🏐","🏉","🥊","🥋","🏓","🏆","🏅"]},
 {id:7,name:"طعام لذيذ",emoji:"🍕",desc:"أكلات وحلويات شهية",cat:"food",items:["🍕","🍔","🍟","🌭","🍿","🍩","🍪","🎂","🍰","🍫","🍓","🍉"]},
 {id:8,name:"حيوانات الغابة",emoji:"🦁",desc:"حيوانات برية رائعة",cat:"animals",items:["🦁","🐯","🐵","🦒","🐘","🦓","🦍","🐆","🐊","🐍","🦛","🦏"]},
 {id:9,name:"ضحك ومقالب",emoji:"😂",desc:"ضحك ومزاح وردود مضحكة",cat:"fun",items:["😂","🤣","😹","😜","🤪","😝","😛","🤡","👻","💩","🙃","🤭"]},
 {id:10,name:"ورود وطبيعة",emoji:"🌸",desc:"زهور وألوان وجمال",cat:"nature",items:["🌸","🌺","🌹","🌷","🌻","🌼","🪷","💐","🍀","🌿","🌴","🌈"]},
 {id:11,name:"سيارات وسرعة",emoji:"🏎️",desc:"سيارات وسباقات وسرعة",cat:"fun",items:["🚗","🚕","🚙","🏎️","🚓","🚑","🚒","🚚","🚜","🏍️","🚀","✈️"]},
 {id:12,name:"رموز ونجوم",emoji:"🌟",desc:"نجوم وسحر ولمعان",cat:"fun",items:["⭐","🌟","✨","💫","⚡","☀️","🌙","☁️","❄️","🔥","💥","🎉"]}
];'''

card = '''function card(p){
 const isFav=favorites.includes(p.id);
 const preview=p.items.slice(0,5).join(" ");
 return `<article class="pack">
 <div class="pack-art">${p.emoji}</div>
 <div class="pack-info"><h4>${p.name}</h4><p>${p.desc}</p>
 <div style="font-size:22px;letter-spacing:3px;margin:8px 0">${preview}</div>
 <small>🎁 ${p.items.length} إيموجي</small>
 <div class="pack-actions">
 <button class="download" onclick="openPack(${p.id})">عرض الحزمة ↗</button>
 <button class="favorite ${isFav?'on':''}" onclick="toggleFav(${p.id})">${isFav?'♥':'♡'}</button>
 </div></div></article>`;
}'''

open_pack = '''function openPack(id) {
 const p=packs.find(x=>x.id===id);
 if(!p) return;
 let modal=document.getElementById("packModal");
 if(!modal){
  modal=document.createElement("div");
  modal.id="packModal";
  modal.style.cssText="position:fixed;inset:0;z-index:9999;background:#0009;display:flex;align-items:center;justify-content:center;padding:18px";
  document.body.appendChild(modal);
 }
 modal.innerHTML=`<div style="background:var(--card,#fff);color:var(--text,#222);width:100%;max-width:440px;max-height:85vh;overflow:auto;border-radius:22px;padding:20px;text-align:center">
 <button onclick="closePackModal()" style="float:left;border:0;background:transparent;font-size:25px">✕</button>
 <div style="font-size:55px;margin:12px">${p.emoji}</div>
 <h2>${p.name}</h2><p>${p.desc}</p>
 <p>🎁 ${p.items.length} إيموجي في هذه الحزمة</p>
 <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:20px 0">
 ${p.items.map(e=>`<div style="background:#8881;border-radius:14px;padding:12px;font-size:32px">${e}</div>`).join("")}
 </div>
 <button onclick="toggleFav(${p.id});openPack(${p.id})" style="padding:12px 18px;border:0;border-radius:12px;background:#e94b91;color:white;font-weight:bold">♥ أضف إلى المفضلة</button>
 <p style="margin-top:14px;font-size:13px">📌 هذه معاينة الإيموجيات. سيتم تفعيل رابط تيليجرام بعد نشر ملفات الملصقات.</p>
 </div>`;
 modal.style.display="flex";
}
function closePackModal(){
 const m=document.getElementById("packModal");
 if(m)m.style.display="none";
}'''

# تحديث الأقسام بدقة
replacements = [
    (r'const packs\s*=\s*\[.*?\n\];', packs, "قائمة الحزم"),
    (r'function card\(p\)\s*\{.*?(?=\nfunction render\()', card, "بطاقة الحزمة"),
    (r'function openPack\(id\)\s*\{.*?(?=\nfunction showPage\()', open_pack, "نافذة عرض الحزمة"),
    (r'const packTelegramLinks\s*=\s*\{.*?\};',
     'const packTelegramLinks = Object.fromEntries(packs.map(p => [p.id, ""]));',
     "روابط تيليجرام")
]

for pattern, replacement, label in replacements:
    s, count = re.subn(pattern, lambda m: replacement, s, count=1, flags=re.S)
    if count != 1:
        raise SystemExit("تعذر تحديث: " + label + ". لم نحفظ التغييرات.")

old_menu = 'document.getElementById("menuBtn").addEventListener("click",()=>toast("أهلاً بك في Sticker Drop"));'

new_menu = '''function openMenu(){
 let menu=document.getElementById("sdMenu");
 if(!menu){
  menu=document.createElement("div");
  menu.id="sdMenu";
  menu.style.cssText="position:fixed;inset:0;z-index:9998;background:#0008;display:flex;justify-content:flex-end";
  menu.innerHTML=`<div style="background:var(--card,#fff);color:var(--text,#222);width:min(82%,320px);height:100%;padding:25px;box-shadow:0 0 25px #0003">
  <button onclick="closeMenu()" style="float:left;border:0;background:transparent;font-size:25px">✕</button>
  <h2 style="margin-top:45px">🎁 Sticker Drop</h2>
  <p>اكتشف أجمل الإيموجيات والحزم</p><hr>
  <button class="menu-link" onclick="closeMenu();showPage('home')">🏠 الرئيسية</button>
  <button class="menu-link" onclick="closeMenu();showPage('packs')">🎁 جميع الحزم</button>
  <button class="menu-link" onclick="closeMenu();showPage('favorites')">❤️ المفضلة</button>
  <button class="menu-link" onclick="closeMenu();showPage('profile')">👤 حسابي</button>
  <hr><p>✨ استمتع بتجربة Sticker Drop</p></div>`;
  document.body.appendChild(menu);
 }
 menu.style.display="flex";
}
function closeMenu(){
 const m=document.getElementById("sdMenu");
 if(m)m.style.display="none";
}
const menuStyle=document.createElement("style");
menuStyle.textContent=".menu-link{display:block;width:100%;text-align:right;padding:15px;margin:8px 0;border:0;border-radius:12px;background:#8881;color:inherit;font-size:16px;font-weight:bold}";
document.head.appendChild(menuStyle);
document.getElementById("menuBtn").addEventListener("click",openMenu);'''

if old_menu not in s:
    raise SystemExit("لم نعثر على سطر زر القائمة المتوقع. لم نحفظ التغييرات.")

s = s.replace(old_menu, new_menu, 1)

# تأكيد عدم تغيير سكربت Adsun
if s[s.index(ads_marker):] != ads_before:
    raise SystemExit("تغير جزء Adsun بشكل غير متوقع. لم نحفظ التغييرات.")

p.write_text(s, encoding="utf-8")
print("تم تحديث الملف بنجاح.")
print("عدد الحزم:", len(re.findall(r'\{id:\d+,name:', packs)))
print("عدد روابط SDK:", s.count("https://api.adsun.io/sdk.js"))
print("عدد تهيئات Adsun:", s.count("window.Adsun.init"))
print("النسخة الاحتياطية:", backup)
