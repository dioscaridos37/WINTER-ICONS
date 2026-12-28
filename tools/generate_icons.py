#!/usr/bin/env python3
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]/'app/src/main/res'; O=R/'drawable-nodpi'; O.mkdir(parents=True,exist_ok=True); (R/'xml').mkdir(exist_ok=True)
D=[('assistant','AI','#fff','#5945d4'),('browser','∞','#168fe8','#fff'),('calculator','±','#fff','#343a4b'),('calendar','31','#d93645','#fff'),('camera','●','#18243a','#dfe9f8'),('chrome_shortcuts','CH','#fff','#e7f2ff'),('clock','◷','#171b24','#fff'),('compass','N','#e43c42','#f8fbff'),('contacts','●','#fff','#16c879'),('dual_apps','◉','#fff','#f7fbff'),('eagle_app','E','#fff','#f27a25'),('files','▰','#fff','#e63946'),('four_dots','••','#fff','#fff'),('gallery','▧','#fff','#35a9ed'),('game_folder','G','#fff','#303d73'),('gmail','M','#e94235','#fff'),('go','GO','#171717','#ffcf25'),('google','G','#4285f4','#fff'),('google_apps','G','#fff','#fff'),('google_maps','●','#34a853','#fff'),('google_photos','✿','#fbbc04','#fff'),('health_app','+','#20b8cc','#fff'),('magnit','M','#fff','#df2038'),('magnit_market','M','#ffe100','#e62920'),('messages','•••','#fff','#12c78a'),('music','♪','#fff','#e93852'),('notes','N','#df9c1b','#fff5d8'),('ozon','O','#fff','#1765e8'),('phone','☎','#21b94b','#fff'),('pinterest','P','#fff','#d71935'),('play_store','▶','#fff','#fff'),('products','P','#171717','#ffcc24'),('pyaterochka','5','#fff','#e52d38'),('recorder','▥','#ff3c67','#252936'),('steam','S','#fff','#17253a'),('tbank','T','#222','#ffcf23'),('telegram','➤','#fff','#16a9d8'),('tools_folder','⚙','#fff','#283b5d'),('utility_folder','⌘','#fff','#34435e'),('weather','☁','#fff','#269be8'),('wildberries','W','#fff','#e600a8'),('wildberries_alt','WB','#fff','#7929d9')]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tree(d,x,y,s):
 d.polygon([(x,y-34*s),(x-22*s,y-2*s),(x-11*s,y-2*s),(x-29*s,y+22*s),(x-12*s,y+20*s),(x-32*s,y+43*s),(x+32*s,y+43*s),(x+12*s,y+20*s),(x+29*s,y+22*s),(x+11*s,y-2*s),(x+22*s,y-2*s)],fill='#16434c')
 d.line([(x-15*s,y-3*s),(x,y-24*s),(x+13*s,y-3*s)],fill='#fff',width=max(2,int(4*s)))
for n,g,fg,bg in D:
 im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im)
 d.rounded_rectangle((20,23,492,493),130,fill='#536f98',outline='#e5f4ff',width=9);d.rounded_rectangle((34,37,478,479),115,fill='#dcecff',outline='#9bb7d9',width=5);d.rounded_rectangle((47,51,465,466),103,fill=bg,outline='#fff',width=8)
 d.ellipse((35,16,477,133),fill='#f9fcff');d.rounded_rectangle((37,52,475,112),36,fill='#f9fcff')
 for x,y,r in [(70,93,26),(140,100,24),(210,91,29),(280,98,27),(355,90,30),(430,98,25)]:d.ellipse((x-r,y-r,x+r,y+r),fill='#f9fcff')
 d.rounded_rectangle((104,145,408,405),75,fill=bg,outline='#fff',width=7)
 try:f=ImageFont.truetype(F,160 if len(g)<=2 else 115)
 except:f=ImageFont.load_default()
 b=d.textbbox((0,0),g,font=f);d.text(((512-(b[2]-b[0]))/2,275-(b[1]+b[3])/2),g,font=f,fill=fg)
 d.ellipse((20,410,492,530),fill='#f7fbff');d.ellipse((42,430,470,500),fill='#e8f4ff');tree(d,78,408,.7);tree(d,434,408,.7)
 for x,y in [(51,344),(459,333),(105,455),(409,454),(256,449)]:d.ellipse((x-4,y-4,x+4,y+4),fill='#fff')
 im.save(O/f'{n}.png',optimize=True)
MAP=[('com.android.chrome','com.google.android.apps.chrome.Main','browser'),('com.android.calculator2','com.android.calculator2.Calculator','calculator'),('com.google.android.calendar','com.android.calendar.AllInOneCalendarActivity','calendar'),('com.android.camera','com.android.camera.Camera','camera'),('com.google.android.deskclock','com.android.deskclock.DeskClock','clock'),('com.vivo.compass','com.vivo.compass.CompassActivity','compass'),('com.google.android.contacts','com.android.contacts.activities.PeopleActivity','contacts'),('com.google.android.documentsui','com.android.documentsui.files.FilesActivity','files'),('com.google.android.gm','com.google.android.gm.ConversationListActivityGmail','gmail'),('com.google.android.googlequicksearchbox','com.google.android.googlequicksearchbox.SearchActivity','google'),('com.google.android.apps.maps','com.google.android.maps.MapsActivity','google_maps'),('com.google.android.apps.photos','com.google.android.apps.photos.home.HomeActivity','google_photos'),('org.telegram.messenger','org.telegram.ui.LaunchActivity','telegram'),('com.pinterest','com.pinterest.activity.PinterestActivity','pinterest'),('com.android.vending','com.google.android.finsky.activities.MainActivity','play_store'),('com.valvesoftware.android.steam.community','com.valvesoftware.android.steam.community.MainActivity','steam'),('ru.ozon.app.android','ru.ozon.app.android.MainActivity','ozon'),('com.wildberries.ru','com.wildberries.ru.MainActivity','wildberries'),('com.tinkoff.android','com.tinkoff.android.ui.activities.MainActivity','tbank'),('com.google.android.apps.messaging','com.google.android.apps.messaging.ui.ConversationListActivity','messages'),('com.android.dialer','com.android.dialer.main.impl.MainActivity','phone')]
root=ET.Element('resources')
for p,a,n in MAP:ET.SubElement(root,'item',component=f'ComponentInfo{{{p}/{a}}}',drawable=n)
ET.indent(root,space='    ');ET.ElementTree(root).write(R/'xml/appfilter.xml',encoding='utf-8',xml_declaration=True)
print(f'Generated {len(D)} winter icons and {len(MAP)} app mappings')
