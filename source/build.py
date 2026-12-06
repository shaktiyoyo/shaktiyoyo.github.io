import os, re, shutil, html
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = '/tmp/site/dist'
LINE = 'https://lin.ee/wi5VT50'
IG = 'https://www.instagram.com/shaktiyoyo6969/'
FB = 'https://www.facebook.com/everydayearthwomen'
YT = 'https://www.youtube.com/@%E8%92%94%E6%97%A5%E5%A4%A7%E5%9C%B0%E5%A5%B3%E4%BA%BA'
SITE = 'https://shaktiyoyo6969.com/'

PAGES = [  # id, file, nav label, <title>
    ('home', 'index.html', '關於蒔日', '蒔日大地女人'),
    ('breath7', 'breath7.html', '七天覺知呼吸', '七天覺知呼吸｜蒔日大地女人'),
    ('services', 'services.html', '服務與課程', '服務與課程｜蒔日大地女人'),
    ('yoga40', 'yoga40.html', '40+ 身心瑜珈旅程', '40+ 身心瑜珈旅程｜蒔日大地女人'),
    ('circle', 'circle.html', '神聖女人圈', 'WombMoon 神聖女人圈｜蒔日大地女人'),
    ('birth', 'birth.html', '覺知孕育分娩', '覺知孕育分娩｜蒔日大地女人'),
    ('postpartum', 'postpartum.html', '產後溫柔修復', '產後溫柔修復｜蒔日大地女人'),
    ('voices', 'voices.html', '大地之聲', '大地之聲・書寫｜蒔日大地女人'),
    ('join', 'join.html', '蒔日圈圈', '蒔日圈圈｜蒔日大地女人'),
]

def ext(url, text, cls='btn'):
    return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{text}</a>'

def w5(rows):
    return '<dl class="w5">' + ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in rows) + '</dl>'

def moon(items):
    return '<ul class="moon">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

def items(rows):
    return '<div class="items">' + ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in rows) + '</div>'

def quotes(rows):
    return '<div class="quotes">' + ''.join(f'<figure class="fade"><h3>{a}</h3><blockquote>{b}</blockquote></figure>' for a, b in rows) + '</div>'

def faq(rows):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in rows)

def banner(img, en, zh, lines, btn):
    li = ''.join(f'<li>{l}</li>' for l in lines)
    cls = ' class="contain"' if img == 'womb.jpg' else ''
    return f'''<section class="banner"><img{cls} src="img/{img}" alt=""><div class="banner-t"><h1>{en}</h1><p class="zh">{zh}</p><ul>{li}</ul>{ext(LINE, btn, 'btn light')}</div></section>'''

def cta(en, zh, lines, btn):
    li = ''.join(f'<li>{l}</li>' for l in lines)
    return f'''<section class="band ctab"><div class="col"><h2><span class="en">{en}</span>{zh}</h2><ul>{li}</ul>{ext(LINE, btn, 'btn light')}</div></section>'''

def cta_url(url, en, zh, lines, btn):
    li = ''.join(f'<li>{l}</li>' for l in lines)
    return f'''<section class="band ctab"><div class="col"><h2><span class="en">{en}</span>{zh}</h2><ul>{li}</ul>{ext(url, btn, 'btn light')}</div></section>'''

def sec(inner, cls='', w='col'):
    return f'<section class="band {cls}"><div class="{w} fade">{inner}</div></section>'

# ---------------- HOME ----------------
CARDS = '''<div class="grid">
<a class="card" href="{{yoga40}}"><img src="img/yoga.jpg" alt=""><div class="ct"><span>40+ body &amp; mind</span><b>40+ 身心瑜珈旅程</b><p>筋膜、骨盆核心、肌力與神經系統調節，陪妳聽懂正在改變的身體。</p></div></a>
<a class="card" href="{{circle}}"><img src="img/circle.jpg" alt=""><div class="ct"><span>womb moon</span><b>神聖女人圈與生命儀式</b><p>在女人的圓裡，被傾聽、被接住，溫柔地記得自己。</p></div></a>
<a class="card" href="{{birth}}"><img src="img/birth.jpg" alt=""><div class="ct"><span>conscious birth</span><b>覺知孕育與分娩</b><p>從身體、呼吸與覺知，陪伴女人走向生命的誕生。</p></div></a>
<a class="card" href="{{postpartum}}"><img class="contain" src="img/womb.jpg" alt="花朵環繞的子宮插畫"><div class="ct"><span>postpartum care</span><b>產後溫柔修復</b><p>子宮骨盆溫養與溫柔束腹，讓女人被好好照顧。</p></div></a>
</div>'''

home = f'''
<section class="hero"><img src="img/hero-l.jpg" alt="牆上的綠葉與光影"><img class="c" src="img/hero-c.jpg" alt="Stephanie 在天空下伸展雙手"><img src="img/hero-leaf2.jpg" alt="牆上的綠葉與光影">
<div class="hero-t"><h1>everyday earth woman.</h1><p>在日常的土壤裡，蒔下覺知的種子，孕育妳內在的光</p></div></section>
{sec('''<h2><span class="en">oh hey, woman</span>蒔日的願景</h2>
<p class="lead">女性的生命，如同大地的四季流轉，是一場永恆的孕育過程。</p>
<p>女人們都是一塊豐饒的土地。透過「蒔」作，扶育與調頻，找回與身心的連結。</p>
<p>在這裡，我們不只是修習，而是練習與大地同步呼吸。</p>''', 'white')}
<hr class="rule">
<section class="band white"><div class="split fade"><img src="img/about.jpg" alt="宥妤在樹林裡伸展" style="aspect-ratio:2/3;object-position:50% 20%">
<div><h2><span class="en">i'm stephanie.</span>我是宥妤</h2>
<p>三個孩子的母親，也是女性生命週期的身體覺察陪伴者。</p>
<p>女性的一生不只有「產後」需要修復。四十歲以後，身體開始用另一種方式說話。</p>
<p>這裡陪妳重新安住，也陪妳走過孕育與產後的每一段路。從孕育、生產、產後，到走進 40+ 的生命階段，我相信女人的身體本來就擁有智慧；而真正的療癒，不是成為更厲害的人，而是願意溫柔地陪伴自己。</p>
<p><a class="btn" href="{{{{join}}}}">來蒔日圈圈坐坐</a></p></div></div></section>
<section class="band"><div class="wide fade"><h2 class="center"><span class="en">ways to come home</span>蒔日課程與服務</h2>
{CARDS}</div></section>
<section class="band white"><div class="split rev fade"><img src="img/rose.jpg" alt="雙手捧著一朵白玫瑰">
<div class="notes"><h2><span class="en">voices of the women</span>女人們這樣說</h2>
<div class="n caps">「那是一種很難形容的安心，孕育陪伴過程中，我被接住了。」<small>新手媽媽</small></div>
<div class="n soft">「在這裡，我第一次感覺自己不需要用力也可以被接納。」<small>39 歲，二胎母親</small></div>
<div class="n caps">「我不知道原來，被理解可以讓人感到安心。」<small>43 歲，轉職職業婦女</small></div>
<div class="n soft">「那是一種久違的感覺，我終於可以安放下來，成為自己的感覺真的很自在。」<small>49 歲，熟齡更年期少女</small></div>
<p class="big">you are not alone.<br>you are held here.</p></div></div></section>
'''

# ---------------- YOGA 40+ ----------------
yoga = f'''
{banner('yoga.jpg', 'body &amp; mind, 40+.', '40+ 身心瑜珈旅程', ['重新連結女性自然節律', '穩定情緒與神經系統', '喚醒女性內在覺知'], '找到適合我的練習')}
{sec('''<h2><span class="en">walking through change</span>陪伴女人走過身體轉變</h2>
<p>我是宥妤，三個孩子的母親，也是女性生命週期的身體覺察陪伴者。從孕育、生產、產後，到走進自己 40+ 的生命階段，我越來越深刻地感受到：女人的身體，從來不是一成不變的。曾經適合我們的生活方式與練習，到了另一個生命階段，可能需要重新調整。</p>
<p>因此，我持續走進女性瑜伽、筋膜、修復瑜伽、與神經系統相關的學習。我想帶給 40+ 女人的，不是一套要求身體做到更多的瑜伽，而是陪妳重新學習：聽懂自己的身體。知道什麼時候需要力量、什麼時候需要流動，也知道什麼時候，可以安心地停下來休息。</p>
<p class="lead">40 歲以後，我們不是失去原來的自己。而是開始進入另一段，更認識自己的生命旅程。</p>''', 'white')}
{sec('<h2><span class="en">why · who · what · when · where</span>為什麼 40+ 需要不一樣的瑜伽？</h2>' + w5([
 ('why', '為什麼', '40 歲之後，女性可能逐漸經歷睡眠、肌肉與骨骼、情緒、月經週期與身體恢復能力等變化。這個階段需要的，不一定是更多高強度練習，而是更懂得在力量、活動度、放鬆與恢復之間取得平衡。瑜伽不只是運動，也可以成為重新理解身體的一種方式。'),
 ('who', '為誰設計', '為進入 40+、更年期前期或正處於生命轉換階段，希望重新照顧身體與自己的女人而設計。不需要有瑜伽基礎，也不需要柔軟。妳只需要願意開始聽自己的身體。'),
 ('what', '練習什麼', '這不是單一流派的瑜伽課。課程會整合：筋膜 × 骨盆 × 核心 × 肌力 × 呼吸 × 神經系統調節 × 修復瑜伽 × 女性身體覺察，依照女性不同的身體狀態調整練習。'),
 ('when', '何時開始', '不是等到身體出現明顯不舒服才開始。當妳開始感覺自己的睡眠、恢復力、月經週期、情緒或身體狀態與過去不同，就是重新認識身體的好時機。'),
 ('where', '回到哪裡', '回到自己的身體。不再只依照外在標準要求自己，而是慢慢建立辨識身體訊號、調整節奏與照顧自己的能力。')]))}
<section class="band white"><div class="wide fade"><h2 class="center"><span class="en">what we practice</span>課程內容</h2>
<ul class="tags" style="margin-bottom:44px"><li>40+，依然要有力量</li><li>身體需要保持流動</li><li>不必回到 20 歲，回到自己就好</li><li>休息也是練習的一部分</li></ul>
{items([('筋膜流動與關節活動', '透過溫和的伸展、擺動與筋膜練習，探索身體不同部位的活動與連結。不是追求「拉得更開」，而是讓身體重新找到空間與流動。'),
 ('骨盆、核心與女性力量', '重新認識骨盆、核心與呼吸之間的合作，透過適度的穩定與肌力練習，建立身體的支撐感。40+ 的練習不只有放鬆，也需要力量。'),
 ('神經系統調節與呼吸', '透過呼吸、節奏、身體感知與慢速練習，練習辨識自己的緊繃與放鬆狀態。讓「休息」不再只是停下來，而是身體真正有機會從高度警覺轉向安定。'),
 ('修復瑜伽與深度休息', '運用支撐式體位、慢呼吸、靜心與深度休息，給身體一段不需要表現、不需要完成任何事情的時間。'),
 ('40+ 女性身體覺察', '一起理解 40+ 女性可能面對的生命與身體轉變。練習觀察：睡眠、疲勞、情緒、週期、身體緊繃與能量狀態。讓瑜伽從「做動作」，慢慢變成一種理解自己的能力。')])}
</div></section>
<section class="band"><div class="split fade"><div><h2><span class="en">is this for you?</span>適合這樣的妳</h2>
{moon(['進入 40+，開始感覺身體和以前不太一樣的妳', '容易肩頸、背部或骨盆緊繃，想增加身體活動與舒適感的妳', '想維持肌力與身體穩定，但不想再用高壓方式要求自己的妳', '正處於更年期前期或女性生命轉換期，想更理解身體變化的妳', '長期照顧家庭與工作，想真正留一段時間給自己的妳', '想從「一直撐住」慢慢轉向更有覺察、更可持續生活方式的妳'])}</div>
<div><h2><span class="en">what you'll take home</span>妳將在課程中獲得</h2>
{moon(['<b>更懂自己的身體：</b>開始辨識疲勞、緊繃、需要活動與需要休息之間的差異。', '<b>找回力量與穩定：</b>不是只追求柔軟，而是重新建立骨盆、核心與全身的支撐感。', '<b>學習真正的放鬆：</b>透過呼吸、修復瑜伽與神經系統調節練習，建立屬於自己的休息方式。', '<b>面對變化多一份理解：</b>不急著批判身體，而是學習觀察變化，找到此刻更適合自己的練習方式。', '<b>可以陪伴自己長久的練習：</b>希望到了 50 歲、60 歲以後，依然擁有力量、活動能力，也依然願意好好住在自己的身體裡。'])}</div></div></section>
<section class="band white"><div class="split rev fade"><img src="img/home1.jpg" alt="">
<div class="notes"><h2><span class="en">things i want you to know</span>我想陪伴妳知道</h2>
<div class="n caps">身體正在改變，不代表妳正在失去自己<small>與其急著回到從前，更重要的是重新認識現在的自己</small></div>
<div class="n soft">力量，不只是撐住。也包含知道什麼時候前進、什麼時候放慢，以及什麼時候允許自己休息。</div>
<div class="n caps">妳的身體一直都在說話<small>疲憊、緊繃、睡不好、情緒起伏，都值得被理解</small></div>
<div class="n soft">溫柔並不等於只有放鬆。肌力、骨骼、核心、活動度與平衡，都是陪伴我們走向下一個生命階段的重要基礎。</div>
<div class="n caps">妳不需要回到年輕時的自己</div>
<p class="big">40+ is not downhill.</p></div></div></section>
{sec('<h2><span class="en">questions</span>妳可能還想知道</h2>' + faq([
 ('我已經很久沒有運動，身體也很僵硬，可以參加嗎？', '可以。這堂課不以柔軟度或高難度體位為目標，而會依照身體狀態提供不同程度的練習。妳不需要先把自己練好，才有資格開始。'),
 ('我還沒有停經，也適合參加嗎？', '適合。40+ 女性身心瑜伽並不是只有停經後女性才能參加。更年期轉換可能在停經前數年就開始，而即使沒有明顯症狀，40+ 也很適合開始關注肌力、骨骼、睡眠、壓力與身體恢復。'),
 ('這和一般瑜伽課有什麼不同？', '最大的不同是出發點。我們不是先決定一套體位，再要求每個人的身體完成，而是從 40+ 女性的身體狀態出發，整合肌力、筋膜、骨盆核心、呼吸、修復與身體覺察。'),
 ('這堂課是不是都在伸展和放鬆？會有肌力嗎？', '會。40+ 女性除了放鬆與活動度，也需要重視肌力與骨骼健康。因此課程會在適合的範圍內安排負重、核心與穩定練習，並與修復練習取得平衡。'),
 ('瑜伽可以改善更年期症狀嗎？', '瑜伽可以作為支持身心健康的生活方式之一，例如活動、肌力、放鬆、睡眠與壓力管理；但它不是更年期相關疾病或症狀的醫療替代方案。如果出現持續失眠、異常出血、明顯疼痛、嚴重情緒困擾或其他影響生活的症狀，仍應尋求婦產科或相關醫療專業評估。')]))}
{cta('after forty', '40 歲以後，重新學會住進自己的身體', ['想重新找回身體的力量與穩定', '想讓自己真正慢下來、好好休息', '想理解 40+ 正在改變的自己', '想帶著健康與自由，走進下一個十年'], '開始我的 40+ 身心瑜伽旅程')}
'''

# ---------------- CIRCLE ----------------
circle = f'''
{banner('circle.jpg', 'womb moon circle.', 'WombMoon 神聖女人圈', ['安全與信任', '真實與聆聽', '覺察與轉化'], '我想被溫柔接住')}
{sec('''<h2><span class="en">remember yourself, gently</span>在女人的圓裡，溫柔地記得自己</h2>
<p>我是宥妤，神聖女人圈引導師，三個孩子的母親，也是一位陪伴女人走過孕育、修復與生命轉化的女性陪伴者。</p>
<p>過去的自己在經歷生產育兒後，努力成為一個好媽媽、好伴侶、好照顧者，卻在這些年看見身體的疲憊、失眠與情緒裡失衡，慢慢發現：原來女人真正需要的，不是更努力，而是一段重新回到自己的旅程。</p>
<p>這些年，我走進孕育、生產、女人圈、瑜珈與身體覺察的學習裡，也慢慢學會放下過度強撐，開始傾聽自己的身體與內在。我相信，女人的身體本來就擁有智慧。而真正的療癒，不是成為更厲害的人，而是願意溫柔地陪伴自己。</p>''', 'white')}
{sec('<h2><span class="en">why · who · what · when · where</span>什麼是神聖女人圈？</h2>' + w5([
 ('why', '為什麼', '因為女人長期習慣照顧他人、壓抑情緒與獨自承受。女人圈提供一個安全空間，讓女人重新被理解、被傾聽，也重新回到自己。'),
 ('who', '適合誰', '適合想更深認識自己、渴望真實連結、正在經歷生命轉變，或需要被支持與陪伴的女人。'),
 ('what', '是什麼', '女人圍坐成一個圓，透過分享、聆聽、身體覺察、呼吸、靜心與儀式，重新連結女性內在智慧與力量。'),
 ('when', '何時走進圈裡', '當妳感到疲憊、迷失、需要支持，或只是想更靠近自己時，都是最適合的時候。'),
 ('where', '圈在哪裡', '當女人願意真實地回到自己與彼此面前時，圈就開始了。')]))}
<section class="band white"><div class="wide fade"><h2 class="center"><span class="en">inside the circle</span>女人圈內容</h2>
{items([('女人分享與深度聆聽', '在安全與無評價的空間裡，練習真實表達與被溫柔接住。'), ('身體覺察與呼吸練習', '透過呼吸、靜心與身體感知，慢慢放鬆長期緊繃的神經系統。'), ('女性能量與月相流動', '學習順應女性循環與月亮節律，重新連結內在直覺與感受。'), ('儀式與內在看見', '透過儀式、看見與覺察，陪伴女人整理情緒與生命狀態。')])}</div></section>
<section class="band"><div class="split fade"><div><h2><span class="en">is this for you?</span>適合這樣的妳</h2>
{moon(['總是習慣照顧別人，卻忘了照顧自己的妳', '明明很疲憊，卻一直無法真正放鬆的妳', '心裡有很多感受，卻不知道可以對誰說的妳', '想重新找回自己、與女性力量連結的妳'])}</div>
<div><h2><span class="en">what you'll receive</span>妳將在圈裡獲得</h2>
{moon(['被理解與被陪伴的感受', '更深連結自己的身體與情緒', '放鬆與安定神經系統的能力', '重新找回女性溫柔而穩定的力量'])}
<p class="big" style="margin-top:34px">you don't have to be strong all the time.</p></div></div></section>
{sec('<h2 class="center"><span class="en">voices of the women</span>女人們怎麼說</h2>' + quotes([
 ('看見自己', '我看見自己的脆弱，也允許這份脆弱浮現，當我覺得我有不下去的時候，我知道我不是孤單一個人，我是女人也有女人們的陪伴。'),
 ('信任生命', '每次都能被接住，感受舒適的放鬆～感謝自己報名這課程，並每週認真的參與。'),
 ('感到被喜悅充滿', '從來沒有想過 8 週的脈輪女人圈竟然讓我有如此深層的感化，是我完全不知道的生命面向，實在是太讓我驚艷了，而且整個旅程中，都感到非常的舒適、安心，隨身都在的滿滿安全感，真的很喜歡這種感覺。')]), 'blush', 'wide')}
{sec('<h2><span class="en">questions</span>妳可能還想知道</h2>' + faq([
 ('我不太會分享自己，也適合參加嗎？', '女人圈裡妳可以依著心裡的感覺分享，與自己的節奏參與，簡單一句話整理自己，都是很好的開始。'),
 ('女人圈會做些什麼？', '女人圈裡會透過彼此連結，覺察內心，分享、深度聆聽、身體覺察、呼吸、靜心與儀式，陪伴女人重新連結自己。'),
 ('我現在正處於低潮或疲憊狀態，也適合嗎？', '非常適合。女人圈是一個讓女人可以慢慢放鬆、被理解與被溫柔接住的陰性能量空間。'),
 ('第一次參加女人圈，會不會很尷尬？', '不會喔。很多女人一開始會有些陌生緊張，但當真正走進圈裡，會發現這是一個很自然、溫柔且沒有評價的空間。'),
 ('女人圈一定要很有靈性或很會表達嗎？', '不用喔。女人圈不需要成為特別的人，也不需要懂很多。只要願意帶著現在的自己來到這裡，就已經足夠了。')]), 'white')}
{cta('step into the circle', '願意為自己走進這個圓嗎？', ['力量來自於柔軟', '妳會擁有安全被承接的感受', '妳不再是一個人了', '被理解本身就是很深的療癒'], '我願意被支持')}
'''

# ---------------- BIRTH ----------------
birth = f'''
{banner('birth.jpg', 'conscious birth.', '覺知孕育分娩', ['從身體、呼吸與覺知，陪伴女人走向生命的誕生', '相信女人的身體本自具足', '一段從孕育、誕生到成為母親的覺知旅程'], '我想了解')}
{sec('''<h2><span class="en">wisdom of the earth</span>覺知孕育分娩，大地的智慧</h2>
<p class="lead">我是宥妤，生命過渡的守護者。</p>
<p>每一次孕育，都是一次生命的啟蒙。女人在懷孕與分娩裡，學習臣服、信任、打開與重生。神聖孕育與分娩，陪伴妳在身體與生命的流動裡，慢慢回到內在真正的力量。</p>''', 'white')}
{sec('<h2><span class="en">why · who · what · when · where</span>為何「覺知孕育與分娩」如此重要？</h2>' + w5([
 ('why', '為什麼', '因為孕育與分娩，不只是孩子的誕生，更是女人生命轉化與內在啟蒙的重要歷程。'),
 ('who', '適合誰', '適合正在孕育生命、準備迎接分娩，或想更深連結自己與寶寶的女人。'),
 ('what', '做什麼', '透過呼吸、身體覺察、骨盆練習與分娩智慧，陪伴女人建立信任、穩定與內在力量。'),
 ('when', '何時開始', '從懷孕開始，女人的身體與心便已悄悄展開轉變。'),
 ('where', '力量在哪', '不在外面，而在每一位女人原本就擁有的身體智慧裡。')]))}
<section class="band white"><div class="wide fade"><h2 class="center"><span class="en">the journey</span>課程四個階段</h2>
{items([('覺知孕育', '孕期身體變化理解・身體覺察與放鬆練習・呼吸與安全感建立・與寶寶的內在連結・孕期情緒與能量照顧'),
 ('神聖分娩', '分娩歷程理解・生產呼吸法・疼痛中的放鬆與流動・骨盆與生產體位練習・聲音與身體釋放'),
 ('陪產支持', '伴侶如何支持媽媽・生產中的陪伴方式・觸碰與安撫技巧・建立分娩中的安全感・生產溝通與空間支持'),
 ('產後啟蒙', '產後身心轉換理解・子宮與身體修復・情緒支持與照顧・母職角色轉化・回到自己的練習')])}</div></section>
<section class="band"><div class="split fade"><div><h2><span class="en">is this for you?</span>適合這樣的妳</h2>
{moon(['想更安心與放鬆迎接分娩的妳', '希望學習呼吸與身體準備的妳', '想更深連結自己與寶寶的妳', '希望覺知與溫柔走過孕育旅程的妳'])}</div>
<div><h2><span class="en">what you'll receive</span>課程收穫</h2>
{moon(['更信任自己的身體', '學習放鬆與呼吸', '建立穩定與安全感', '更深連結寶寶與伴侶', '以覺知與溫柔迎接分娩'])}</div></div></section>
{sec('<h2 class="center"><span class="en">voices of the women</span>女人們怎麼說</h2>' + quotes([
 ('幸福很簡單', '來自日本的媽咪，自孕初期開始陪孕到陪產，一家人幸福愉悅。'),
 ('信任身體，信任生命', '信任每一個宮縮都是來自寶寶愛的聲音。'),
 ('攜手一起', '伴侶的支持是最大的靠山。')]), 'blush', 'wide')}
{sec('<h2><span class="en">questions</span>妳可能還想知道</h2>' + faq([
 ('我打算在醫院生產，這套課程還能幫到我嗎？會不會與醫療流程衝突？', '「神聖孕育分娩」並非要妳對抗醫療，而是學會在專業的醫療體系中，如何透過呼吸、調頻與意識，建立一個內在的「安全防護罩」。我會陪妳一起制定分娩計畫，讓妳在任何環境中，依然能保有主導權，溫柔地帶領寶寶降臨。'),
 ('我可以如何面對生產的疼痛？', '宮浪不等於是危險，分娩來自於子宮的收縮與擴張，而對抗會放大疼痛感。宮浪有著自己的起伏，是節律不是一直線的運行，消退的時候休息，高峰時讓氣流帶走緊繃感，透過學習可以幫助我們面對未知的不安。'),
 ('我是一個對生產感到非常恐懼的高齡產婦，我真的能找回「力量」嗎？', '親愛的，恐懼是因為妳正獨自面對巨大且未知的轉化。當妳學會不再與恐懼對抗，而是透過覺知去理解身體的運作時，妳會驚訝地發現，那股屬於大地的原始力量一直都在妳體內。')]), 'white')}
{cta('be born again', '允許自己重新誕生', ['將恐懼轉化為信任', '建立與寶寶的能量調頻', '安全承接，溫柔守護的轉化之旅'], '預約一份溫柔的邀約')}
'''

# ---------------- POSTPARTUM ----------------
post = f'''
{banner('womb.jpg', 'gentle postpartum care.', '產後溫柔修復', ['子宮骨盆修復，陪伴身體慢慢回到穩定', '重新找回身體支撐感', '在溫暖包覆與深層放鬆裡，讓女人被好好照顧'], '開始愛自己吧')}
{sec('''<h2><span class="en">you deserve care, too</span>生產之後，妳也需要被照顧</h2>
<p>我是宥妤，三個孩子的母親，也是一位陪伴女人走過孕育、生產與產後修復的女性陪伴者。</p>
<p>我知道，生產之後的女人，不只是身體疲憊。更多時候，是在照顧孩子與家庭的過程裡，慢慢忘了自己也需要被照顧。因此，我希望透過產後溫柔束腹與修復陪伴，讓女人在溫暖包覆、身體照護與安靜陪伴裡，重新感受到安全、穩定與被支持。</p>
<p class="lead">真正的產後修復，不是急著恢復原本的樣子。而是讓女人能夠慢慢回到自己的身體，重新長回屬於自己的力量。</p>''', 'white')}
{sec('<h2><span class="en">why · who · what · when · where</span>為什麼產後修復重要？</h2>' + w5([
 ('why', '為什麼', '生產後，女人的子宮、骨盆與身體正經歷巨大的變化。透過溫柔修復與束腹陪伴，幫助身體慢慢回到穩定與支持。'),
 ('who', '適合誰', '適合自然產、剖腹產後的媽媽，或產後長期感到疲憊、腹部無力、身體鬆散與需要被照顧的女人。'),
 ('what', '是什麼', '結合溫養、束腹、骨盆照護、身體覺察與放鬆陪伴，讓女人在安全與溫暖裡慢慢修復自己。'),
 ('when', '何時開始', '依每位媽媽身體狀態不同，通常產後休息與評估後即可開始，並依身體恢復狀況溫柔調整。'),
 ('where', '從哪裡開始', '不只是腹部的恢復，而是當女人重新願意照顧自己、回到自己的身體時，修復就開始了。')]))}
<section class="band white"><div class="wide fade"><h2 class="center"><span class="en">what's included</span>產後溫柔修復內容</h2>
{items([('產後骨盆與身體評估', '了解骨盆、腹部與整體身體狀態，依每位媽媽不同狀況溫柔調整修復方式。'), ('溫柔束腹與腹部包覆', '透過溫暖包覆與束腹陪伴，幫助腹部回收、身體穩定與內在安全感建立。'), ('子宮與骨盆溫養修復', '陪伴女人重新照顧子宮、骨盆與女性內在能量，慢慢回到安定與支持感。'), ('呼吸放鬆與身體覺察', '透過呼吸、放鬆與溫柔陪伴，幫助產後長期緊繃與疲憊的身心慢慢鬆開。')])}</div></section>
<section class="band"><div class="split fade"><div><h2><span class="en">is this for you?</span>適合這樣的妳</h2>
{moon(['產後感到身體鬆散、腹部無力的妳', '明明休息了，卻依然疲憊的妳', '長期照顧孩子，卻忘了照顧自己的妳', '想重新找回身體穩定與支撐感的妳'])}</div>
<div><h2><span class="en">what you'll receive</span>妳將在修復中獲得</h2>
{moon(['更深連結自己的身體', '身體穩定與腹部支撐感', '放鬆與被照顧的感受', '重新回到內在平衡與力量'])}
<p class="big" style="margin-top:34px">love yourself first.</p></div></div></section>
{sec('<h2 class="center"><span class="en">voices of the women</span>女人們怎麼說</h2>' + quotes([
 ('相信自己是可以的', '產後體重已恢復，但肚子一直沒有瘦下來，帶小孩也沒有時間運動，偶然看到朋友的照片有機會試看看，目前療程差不多告一段落，很開心肚子有明顯變小，也希望在之後不用束腹也能持續維持，並且持續培養自己運動的習慣。'),
 ('謝謝我自己，我愛我自己', '生完孩子後即便體重回來但整個體態大走鐘，肚子也回不去變得好鬆好凸……好險在一次月中的課程上遇到宥妤，除了身材越來越回歸到原本，更重要的是宥妤的溫暖，完全就是修復了產後媽媽的身心靈，謝謝宥妤提醒了我要先愛自己！'),
 ('開心美麗的自己', '第一次做完身體就出現明顯變化，我的腰不酸痛了，身體內的器官也感覺回到正常的位子，整個人不會有氣無力的……看到的那刻真的很感動，原來是回得去的，真的很鼓勵產後媽媽，給自己一次機會。')]), 'blush', 'wide')}
{sec('<h2><span class="en">questions</span>妳可能還想知道</h2>' + faq([
 ('剖腹產也適合做產後束腹修復嗎？', '可以。會依照每位媽媽產後恢復狀況與身體狀態，溫柔調整修復與包覆方式。'),
 ('產後多久可以開始做束腹修復？', '會依照自然產、剖腹產與身體恢復情況評估安排，讓身體在安全與舒適的狀態下慢慢修復，歡迎預約產後評估與體驗。'),
 ('產後束腹只是為了瘦身嗎？', '不是。真正的產後修復，更重要的是協助骨盆與腹部穩定、減少身體疲憊感，重新找回身體支撐與安定感。')]), 'white')}
{cta('come back to yourself', '現在就可以開始，慢慢回到自己', ['溫柔修復產後疲憊與長期緊繃的身體', '協助腹部回收與骨盆穩定，找回支撐感', '在被照顧與陪伴裡，慢慢放鬆與安定'], '預約產後溫柔修復')}
'''

# ---------------- VOICES / BLOG ----------------
import glob
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    return s
def md(text):
    out = []
    for blk in re.split(r'\n\s*\n', text.strip()):
        lines = blk.split('\n')
        if blk.startswith('## '):
            out.append(f'<h2>{inline(blk[3:].strip())}</h2>')
        elif all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{inline(l[2:])}</li>' for l in lines) + '</ul>')
        elif all(l.startswith('> ') for l in lines):
            out.append('<blockquote>' + '<br>'.join(inline(l[2:]) for l in lines) + '</blockquote>')
        elif all(l.startswith('|') for l in lines):
            rows = [[c.strip() for c in l.strip('|').split('|')] for l in lines]
            th = ''.join(f'<th>{inline(c)}</th>' for c in rows[0])
            tb = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<div class="scroll"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
        else:
            out.append('<p>' + '<br>'.join(inline(l) for l in lines) + '</p>')
    return '\n'.join(out)
POSTS = []
for f in sorted(glob.glob(os.path.join(SRC, 'posts', '*.md')), reverse=True):
    raw = open(f, encoding='utf-8').read()
    _, fm, body = raw.split('---\n', 2)
    meta = dict(l.split(': ', 1) for l in fm.strip().split('\n'))
    slug = os.path.basename(f)[:-3]
    meta.update(id='post-' + slug, file='post-' + slug + '.html', body=md(body))
    POSTS.append(meta)
def ddate(d):
    y, m, dd = d.split('-'); return f'{y}.{m}.{dd}'
def postcard(pp):
    return f'<a class="pcard" href="{{{{{pp["id"]}}}}}"><img src="img/posts/{pp["cover"]}" alt="" loading="lazy"><div><span>{html.escape(pp["category"])} · {ddate(pp["date"])}</span><b>{html.escape(pp["title"])}</b><p>{html.escape(pp.get("excerpt",""))}</p></div></a>'
cats = sorted({pp['category'] for pp in POSTS})
voices = f'''
{banner('voices.jpg', 'voice of the earth.', '大地之聲・書寫', ['地球女力 Podcast', '更年期智慧', '女性成長'], '收聽與訂閱')}
{sec('''<h2><span class="en">stories from the soil</span>女人的生命故事</h2>
<p>這裡收著《地球女力》Podcast 的訪談，以及宥妤關於更年期、身體覺察與女性成長的書寫。每一個故事，都是一塊被溫柔翻土的地，讓我們看見女人在泥濘裡依然綻放的力量。</p>''', 'white')}
<section class="band"><div class="wide fade"><div class="chips" role="group" aria-label="文章分類"><button class="chip on" data-c="">全部</button>{''.join(f'<button class="chip" data-c="{html.escape(c)}">{html.escape(c)}</button>' for c in cats)}</div>
<div class="pgrid">{''.join(postcard(pp).replace('<a class="pcard"', f'<a class="pcard" data-c="{html.escape(pp["category"])}"') for pp in POSTS)}</div>
<p class="center" style="margin-top:48px">{ext(YT, '到 YouTube 收聽')}</p></div></section>
'''

def postpage(i, pp):
    more = [q for q in POSTS if q is not pp][:3]
    listen = f'<p class="center" style="margin:40px 0 0">{ext(pp["spotify"], "在 Spotify 收聽這一集")}</p>' if pp.get('spotify') else ''
    return f'''
<article><header class="phead"><div class="col"><a class="back" href="{{{{voices}}}}">← 大地之聲</a><span class="pmeta">{html.escape(pp["category"])} · {ddate(pp["date"])}</span><h1>{html.escape(pp["title"])}</h1></div></header>
<div class="pcover"><img src="img/posts/{pp["cover"]}" alt=""></div>
<section class="band white"><div class="col prose">{pp["body"]}{listen}</div></section></article>
<section class="band"><div class="wide"><h2 class="center"><span class="en">keep reading</span>更多故事</h2><div class="pgrid">{''.join(postcard(q) for q in more)}</div></div></section>
{cta('come home', '想被溫柔陪伴嗎？', ['課程、女人圈與日常陪伴，都在官方 LINE'], '加入官方 LINE')}
'''
# ---------------- JOIN ----------------
join = f'''
{banner('rose.jpg', 'join the circle.', '歡迎加入「蒔日大地女人」', ['陪伴女人走過孕育、修復、覺醒與生命的流動', '慢慢放鬆，重新連結身體與自己'], '加入官方 LINE')}
<section class="band white"><div class="col fade"><div><h2><span class="en">on line</span>加入官方 LINE</h2>
<p>如果妳也正在尋找一個可以慢慢放鬆、重新連結身體與自己的地方，歡迎加入 LINE 官方帳號。在這裡，妳會收到：</p>
{moon(['課程資訊與神聖女人圈', '身體覺察與月相練習', 'Podcast 與日常陪伴', '給女人的溫柔提醒與支持'])}
<p style="margin-top:26px">加入後輸入「<b>工具</b>」，領取給妳的小禮物。</p>
<p>{ext(LINE, '加入官方 LINE')}</p></div>
</div></section>
<section class="band"><div class="col fade center"><p class="big" style="text-align:center">may we come home, slowly.</p><p style="margin-top:18px">願我們一起，慢慢回到自己。</p></div></section>
'''

services = f'''
<section class="band white"><div class="wide fade"><h2 class="center"><span class="en">services &amp; classes</span>服務與課程</h2>
<p class="center lead" style="max-width:640px;margin:0 auto 44px">從孕育、分娩、產後，到走進 40+ 的生命階段，陪妳在每一段路上，慢慢回到身體、回到自己。</p>
{CARDS}</div></section>
{cta('not sure where to begin?', '不知道從哪裡開始？', ['告訴我妳現在的生命階段與身體狀態', '我會陪妳找到最適合的那一條路'], '用 LINE 問問宥妤')}
'''


B7 = 'https://shaktiyoyo.github.io/breath7/'
breath7 = f'''
<section class="band white"><div class="split fade"><img src="img/breath7.jpg" alt="米色亞麻布上寫著 breathe.">
<div><h2><span class="en">seven days of breath</span>七天覺知呼吸</h2>
<p class="lead">七天呼吸覺察｜給今年所有的姊妹們</p>
<p>這一年，是否有機會停下來問自己：「我今天有好好呼吸嗎？」</p>
<p>我設計了一個七天的呼吸覺察練習。每天只要一個小練習，幾分鐘就好，在家就能做。</p>
<p>每做完一次，就在打勾表上點一格。不用做得很好，只是陪自己呼吸一次。</p>
<p style="display:flex;flex-wrap:wrap;gap:12px;margin-top:28px">{ext(B7, '領取打勾表')}{ext(B7 + 'cards.html', '七天練習圖卡與覺察')}</p></div></div></section>
<section class="band"><div class="wide fade"><h2 class="center"><span class="en">day by day</span>七天的練習</h2>
<div class="days">{''.join(f'<div><span>day {i}</span><b>{d}</b></div>' for i, d in enumerate(['認識呼吸', '腹部', '胸口與肋骨', '念頭來去', '聲音與環境', '緊繃與放鬆', '回望'], 1))}</div></div></section>
{cta_url(B7, 'after forty', '四十歲以後，身體開始用不同的方式說話', ['更年期前後更是明顯', '這是蒔日大地女人想陪妳一起走的地方'], '點進去領取')}
'''

BODY = {'breath7': breath7, **{pp['id']: postpage(n, pp) for n, pp in enumerate(POSTS)}, 'services': services, 'home': home, 'yoga40': yoga, 'circle': circle, 'birth': birth, 'postpartum': post, 'voices': voices, 'join': join}

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Jost:ital,wght@0,300;0,400;1,300&family=Noto+Sans+TC:wght@300;400;500&family=Noto+Serif+TC:wght@400&display=swap" rel="stylesheet">'

def header(link, cur):
    SERV = ('yoga40', 'circle', 'birth', 'postpartum')
    a = lambda i, lab: f'<li><a href="{link(i)}"{" aria-current=page" if i == cur else ""}>{lab}</a></li>'
    labs = {i: lab for i, f, lab, t in PAGES}
    sub = ''.join(a(i, labs[i]) for i in SERV)
    nav = a('home', labs['home']) + f'<li class="dd"><a class="ddb" href="{link("services")}"{" aria-current=page" if cur == "services" else ""}>服務與課程</a><ul class="sub">{sub}</ul></li>' + a('voices', labs['voices']) + a('join', labs['join'])
    bar = f'<a class="ann" href="{link("breath7")}">七天覺知呼吸<span class="mid"> ・ 給今年所有的姊妹們</span> ・ <u>立即領取</u></a>'
    return bar + f'''<header class="hdr"><div class="hdr-in"><a class="badge" href="{link('home')}" aria-label="蒔日大地女人 首頁">蒔日</a>
<button class="burger" aria-label="開啟選單" aria-expanded="false" aria-controls="nav">☰</button>
<ul class="nav" id="nav">{nav}<li class="cta"><a href="{LINE}" target="_blank" rel="noopener">預約・LINE</a></li></ul></div></header>'''

ICONS = {
 'Instagram': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r=".9" class="f"/></svg>',
 'Facebook': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.2 21v-7.6h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H8.5v3h2.6V21"/></svg>',
 'YouTube': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10.2 9.2v5.6l4.8-2.8z" class="f"/></svg>',
 'LINE': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5c-5 0-9 3.2-9 7.2 0 3.6 3.2 6.6 7.5 7.1.5.1.6.4.5.9l-.2 1.5c0 .3.2.6.6.4 2.6-1.4 6.4-4.1 8.1-6.6.9-1.1 1.5-2.2 1.5-3.3 0-4-4-7.2-9-7.2z"/><path d="M7.6 9.2v3.4h1.8M11 9.2v3.4M13 12.6V9.2l2.3 3.4V9.2M18.4 9.2h-1.8v3.4h1.8M16.6 10.9h1.6" class="t"/></svg>',
}
def footer(link):
    icons = ''.join(f'<a class="ico" href="{u}" target="_blank" rel="noopener" aria-label="{n}">{ICONS[n]}</a>' for n, u in [('Instagram', IG), ('Facebook', FB), ('YouTube', YT), ('LINE', LINE)])
    return f'''<footer class="ftr"><div class="ftr-in">
<div class="mark"><b>everyday earth woman</b><span>蒔日大地女人</span><p>在日常的土壤裡，蒔下覺知的種子，孕育妳內在的光。</p></div>
<div class="icons">{icons}</div>
</div><p class="copy">© 2026 蒔日大地女人. All Rights Reserved.</p></footer>'''

JS_COMMON = '''{const b=document.querySelector('.burger'),n=document.getElementById('nav');b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
const dd=document.querySelector('.ddb');dd.setAttribute('aria-expanded','false');
dd.addEventListener('click',e=>{if(getComputedStyle(b).display==='none')return;e.preventDefault();const o=dd.parentNode.classList.toggle('open');dd.setAttribute('aria-expanded',o)});const markDD=()=>dd.classList.toggle('cur',!!dd.parentNode.querySelector('[aria-current]'));markDD();
document.querySelectorAll('.chips').forEach(g=>g.addEventListener('click',e=>{const c=e.target.closest('.chip');if(!c)return;g.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===c));g.parentNode.querySelectorAll('.pgrid .pcard').forEach(a=>a.hidden=!!c.dataset.c&&a.dataset.c!==c.dataset.c)}));
window.watchFade=()=>document.querySelectorAll('.fade:not(.in)').forEach(el=>io.observe(el));watchFade();'''

def head(title, desc='蒔日大地女人｜陪伴女人走過孕育、產後修復、40+ 身心瑜珈與神聖女人圈。'):
    return f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}">{FONTS}<link rel="stylesheet" href="style.css"></head><body>'

def fill(body, link):
    return re.sub(r'\{\{([\w-]+)\}\}', lambda m: link(m.group(1)), body)

ALL = PAGES + [(pp['id'], pp['file'], pp['title'], pp['title'] + '｜蒔日大地女人') for pp in POSTS]
NAVCUR = lambda i: 'voices' if i.startswith('post-') else i
# ---- static multi-page site ----
st = os.path.join(OUT, 'static'); shutil.rmtree(st, ignore_errors=True); os.makedirs(st)
fmap = {i: f for i, f, *_ in ALL}
slink = lambda i: fmap[i]
for i, f, lab, t in ALL:
    with open(os.path.join(st, f), 'w') as fh:
        fh.write(head(t) + header(slink, NAVCUR(i)) + '<main>' + fill(BODY[i], slink) + '</main>' + footer(slink) + '<script>' + JS_COMMON + '}</script></body></html>')

# ---- artifact: one page, hash routed ----
ar = os.path.join(OUT, 'artifact'); shutil.rmtree(ar, ignore_errors=True); os.makedirs(ar)
alink = lambda i: '#' + i
views = ''.join(f'<main class="view" id="{i}" data-title="{t}"{" hidden" if i != "home" else ""}>' + fill(BODY[i], alink) + '</main>' for i, f, lab, t in ALL)
route = '''const ids=[...document.querySelectorAll('.view')].map(v=>v.id);
function show(){const h=location.hash.slice(1),id=ids.includes(h)?h:'home';document.querySelectorAll('.view').forEach(v=>v.hidden=v.id!==id);
document.querySelectorAll('.nav a[href^="#"]').forEach(a=>a.toggleAttribute('aria-current',a.getAttribute('href')==='#'+(id.startsWith('post-')?'voices':id)));
document.title=document.getElementById(id).dataset.title;n.classList.remove('open');b.setAttribute('aria-expanded','false');window.scrollTo(0,0);markDD();watchFade()}
addEventListener('hashchange',show);show();'''
with open(os.path.join(ar, 'index.html'), 'w') as fh:
    fh.write(head('蒔日大地女人') + header(alink, 'home') + views + footer(alink) + '<script>' + JS_COMMON + route + '}</script></body></html>')

for d in (st, ar):
    shutil.copy(os.path.join(SRC, 'style.css'), d)
    shutil.copytree('/tmp/site/img', os.path.join(d, 'img'))
shutil.copy(os.path.join(SRC, '_redirects'), st)
open(os.path.join(st, '.nojekyll'), 'w').close()
from urllib.parse import unquote
for line in open(os.path.join(SRC, '_redirects')):
    old, new, _ = line.split()
    if not old.endswith('/'): continue
    d = os.path.join(st, unquote(old).strip('/'))
    os.makedirs(d, exist_ok=True)
    depth = '../' * (unquote(old).strip('/').count('/') + 1)
    target = depth + new.lstrip('/')
    open(os.path.join(d, 'index.html'), 'w').write(f'<!DOCTYPE html><meta charset="utf-8"><title>蒔日大地女人</title><link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}"><a href="{target}">前往新頁面</a>')
print('ok')
