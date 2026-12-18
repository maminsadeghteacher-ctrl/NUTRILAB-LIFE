#!/usr/bin/env python3
"""Build Persian-labelled, non-branded USDA offline data shards."""
import json,re,zipfile,shutil,urllib.request
from pathlib import Path
from datetime import datetime,timezone

SOURCES={
 "foundation":("https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_foundation_food_json_2026-10-29.zip","FoundationFoods","Foundation"),
 "sr_legacy":("https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_json_2018-04.zip","SRLegacyFoods","SR Legacy"),
 "fndds":("https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_survey_food_json_2024-10-31.zip","SurveyFoods","Survey (FNDDS)")
}
T={
"apple":"سیب","banana":"موز","orange":"پرتقال","lemon":"لیمو","lime":"لیموترش","grape":"انگور","date":"خرما","pomegranate":"انار","watermelon":"هندوانه","strawberry":"توت فرنگی","blueberry":"بلوبری","raspberry":"تمشک","cherry":"گیلاس","peach":"هلو","plum":"آلو","pear":"گلابی","kiwi":"کیوی","mango":"انبه","pineapple":"آناناس","fig":"انجیر","coconut":"نارگیل","avocado":"آووکادو",
"tomato":"گوجه فرنگی","cucumber":"خیار","potato":"سیب زمینی","onion":"پیاز","garlic":"سیر","carrot":"هویج","spinach":"اسفناج","lettuce":"کاهو","eggplant":"بادمجان","broccoli":"بروکلی","cauliflower":"گل کلم","cabbage":"کلم","kale":"کِیل","pepper":"فلفل","corn":"ذرت","pea":"نخودفرنگی","bean":"لوبیا","lentil":"عدس","chickpea":"نخود","soy":"سویا","tofu":"توفو",
"rice":"برنج","wheat":"گندم","flour":"آرد","oat":"جو دوسر","barley":"جو","rye":"چاودار","quinoa":"کینوا","millet":"ارزن","pasta":"پاستا","noodle":"نودل","bread":"نان","cereal":"غلات صبحانه","bran":"سبوس","germ":"جوانه",
"beef":"گوشت گاو","veal":"گوشت گوساله","lamb":"گوشت بره","mutton":"گوشت گوسفند","goat":"گوشت بز","pork":"گوشت خوک","ham":"ژامبون","bacon":"بیکن","sausage":"سوسیس","turkey":"بوقلمون","chicken":"مرغ","duck":"اردک","goose":"غاز","quail":"بلدرچین","egg":"تخم مرغ","fish":"ماهی","salmon":"سالمون","tuna":"تن ماهی","cod":"ماهی کاد","trout":"قزل آلا","sardine":"ساردین","anchovy":"آنچوی","herring":"شاه ماهی","mackerel":"ماهی خال مخالی","tilapia":"تیلاپیا","catfish":"گربه ماهی","shrimp":"میگو","prawn":"میگو","crab":"خرچنگ","lobster":"لابستر","oyster":"صدف خوراکی","clam":"صدف","mussel":"موسل","scallop":"اسکالوپ","squid":"ماهی مرکب","octopus":"اختاپوس",
"milk":"شیر","yogurt":"ماست","yoghurt":"ماست","cheese":"پنیر","butter":"کره","cream":"خامه","whey":"آب پنیر","casein":"کازئین","kefir":"کفیر","ricotta":"ریکوتا",
"almond":"بادام","walnut":"گردو","pistachio":"پسته","hazelnut":"فندق","cashew":"بادام هندی","peanut":"بادام زمینی","pecan":"پکان","macadamia":"ماکادمیا","sesame":"کنجد","sunflower":"آفتابگردان","pumpkin":"کدو حلوایی","seed":"دانه","chia":"چیا","flax":"بذر کتان","oil":"روغن","olive":"زیتون","canola":"کانولا",
"sugar":"شکر","honey":"عسل","molasses":"ملاس","salt":"نمک","water":"آب","juice":"آبمیوه","coffee":"قهوه","tea":"چای","cocoa":"کاکائو","chocolate":"شکلات","vanilla":"وانیل","cinnamon":"دارچین","cumin":"زیره","turmeric":"زردچوبه","ginger":"زنجبیل","paprika":"پاپریکا","basil":"ریحان","parsley":"جعفری","cilantro":"گشنیز","coriander":"گشنیز","mint":"نعناع","thyme":"آویشن","rosemary":"رزماری","oregano":"پونه کوهی","dill":"شوید","saffron":"زعفران","cardamom":"هل","clove":"میخک",
"raw":"خام","cooked":"پخته","boiled":"آب پز","baked":"فرپز","roasted":"برشته","fried":"سرخ شده","grilled":"گریل شده","broiled":"کبابی","steamed":"بخارپز","dried":"خشک","canned":"کنسروی","frozen":"منجمد","smoked":"دودی","salted":"نمک سود","pickled":"ترشی","mashed":"پوره","chopped":"خردشده","sliced":"ورقه شده","shredded":"رشته شده","ground":"چرخ کرده","minced":"ریز خردشده","skinless":"بدون پوست","boneless":"بدون استخوان","lean":"کم چرب","whole":"کامل","skim":"بدون چربی","lowfat":"کم چرب","fat":"چربی","fortified":"غنی شده","enriched":"غنی شده","fresh":"تازه","unsweetened":"بدون شکر افزوده","sweetened":"شیرین شده",
"with":"با","without":"بدون","and":"و","or":"یا","of":"","in":"","on":"","as":"","the":"","a":"","an":"","from":"از","to":"","style":"به سبک","type":"","form":"","including":"شامل","not":"","further":"","defined":"","pieces":"تکه","piece":"تکه","slice":"برش","slices":"برش","meat":"گوشت","flesh":"گوشت","edible":"خوراکی","portion":"سهم","average":"میانگین","large":"درشت","medium":"متوسط","small":"کوچک","ripe":"رسیده","unripe":"نارس","mature":"رسیده"
}
T.update({
"beverages":"نوشیدنی","drink":"نوشیدنی","drinks":"نوشیدنی","brewed":"دم‌کرده","prepared":"تهیه‌شده","tap":"شیر آب","concentrate":"کنسانتره","pulp":"پالپ","fluid":"مایع",
"human":"انسان","nfs":"نامشخص","ns":"نامشخص","separable":"قابل جداسازی","trimmed":"پاک‌شده","only":"فقط","eaten":"خورده‌شده","skin":"پوست","bone":"استخوان","drained":"آبکش‌شده","solids":"جامدات","sauce":"سس","sodium":"سدیم","plain":"ساده","unsalted":"بدون نمک","added":"افزوده","free":"بدون","flavored":"طعم‌دار","flavor":"طعم","including":"شامل","includes":"شامل","other":"سایر","restaurant":"رستورانی","commercially":"تجاری","commercial":"تجاری","homemade":"خانگی","recipe":"دستور تهیه","mix":"مخلوط","ready":"آماده","instant":"فوری","powder":"پودر","powdered":"پودری","toddler":"کودک نوپا","infant":"نوزاد","formula":"شیر خشک","choice":"انتخابی","select":"منتخب","grades":"درجه‌ها","loin":"راسته","sirloin":"راسته","round":"ران","rib":"دنده","shoulder":"شانه","chuck":"سردست","brisket":"سینه گوشت گاو","clod":"ماهیچه شانه","blade":"کتف","leg":"ران","thigh":"ران","drumstick":"ساق مرغ","wing":"بال مرغ","breast":"سینه","ground":"چرخ‌کرده","steak":"استیک","roast":"کباب","chop":"تکه گوشت","veal":"گوساله","deer":"گوزن","horse":"اسب","game":"شکار","cereal":"غلات صبحانه","cereals":"غلات","oat":"جو دوسر","oats":"جو دوسر","bran":"سبوس","pasta":"پاستا","noodle":"رشته","noodles":"نودل","wheat":"گندم","corn":"ذرت","barley":"جو","rye":"چاودار","beans":"لوبیا","kidney":"قرمز","black":"سیاه","turtle":"لاک‌پشتی","mature":"رسیده","seeds":"دانه‌ها","peas":"نخودفرنگی","lentils":"عدس","chickpeas":"نخود","soy":"سویا","fruit":"میوه","salad":"سالاد","vegetables":"سبزیجات","vegetable":"سبزی","mixed":"مخلوط","leafy":"برگی","babyfood":"غذای کودک","snacks":"تنقلات","snack":"میان‌وعده","candies":"آبنبات","candy":"آبنبات","cake":"کیک","pie":"پای","pudding":"پودینگ","cracker":"بیسکویت شور","crackers":"کراکر","rolls":"رول","bread":"نان","cookie":"کلوچه","cookies":"بیسکویت شیرین","waffle":"وافل","pancakes":"پنکیک","soup":"سوپ","sandwich":"ساندویچ","pizza":"پیتزا","tortilla":"تورتیلا","chip":"چیپس","chips":"چیپس","biscuit":"بیسکویت","dressing":"سس سالاد","syrup":"شربت","carbonated":"گازدار","caffeine":"کافئین","cocoa":"کاکائو","herbal":"گیاهی","cola":"کولا","cod":"ماهی کاد","trout":"قزل‌آلا","mackerel":"ماهی خال‌مخالی","herring":"شاه‌ماهی","sardine":"ساردین","shrimp":"میگو","crab":"خرچنگ","oyster":"صدف خوراکی","mollusks":"نرم‌تنان","shellfish":"صدف دریایی","pork":"گوشت خوک","beef":"گوشت گاو","lamb":"گوشت بره","turkey":"بوقلمون","chicken":"مرغ","duck":"اردک","goose":"غاز","egg":"تخم‌مرغ","cheese":"پنیر","cream":"خامه","yogurt":"ماست","butter":"کره","oils":"روغن‌ها","olive":"زیتون","soybean":"سویا","canola":"کانولا","sunflower":"آفتابگردان","sesame":"کنجد","spices":"ادویه‌ها","onion":"پیاز","garlic":"سیر","fortified":"غنی‌شده","enriched":"غنی‌شده","unbleached":"سفیدنشده","bleached":"سفیدشده","grain":"غله","grilled":"گریل‌شده","braised":"آرام‌پز","stewed":"خورشتی","steamed":"بخارپز","microwaved":"مایکروویو‌شده","baked":"فرپز","broiled":"کبابی","poached":"پخته در آب","boiled":"آب‌پز","scrambled":"هم‌زده","omelet":"املت","omelette":"املت","roasted":"بریانی","flesh":"گوشت","sliced":"ورقه‌ای","diced":"نگینی","shredded":"رشته‌شده","chopped":"خردشده","minced":"ریزخردشده","mashed":"پوره‌شده","stuffed":"شکم‌پر","breaded":"سوخاری","battered":"خمیری","crispy":"ترد","crunchy":"کرانچی","sweet":"شیرین","sour":"ترش","spicy":"تند","hot":"تند","mild":"ملایم","smoked":"دودی","pickled":"ترشی","fermented":"تخمیری","cured":"عمل‌آوری‌شده","dried":"خشک","fresh":"تازه","frozen":"منجمد","canned":"کنسروی","refrigerated":"یخچالی","unsweetened":"بدون شکر افزوده","sweetened":"شیرین‌شده","low":"کم","reduced":"کاهش‌یافته","regular":"معمولی","nonfat":"بدون چربی","skim":"بدون چربی","whole":"کامل","white":"سفید","brown":"قهوه‌ای","dark":"تیره","green":"سبز","yellow":"زرد","red":"قرمز","purple":"بنفش","orange":"نارنجی","pink":"صورتی","blue":"آبی","raw":"خام","cooked":"پخته","unprepared":"آماده‌نشده","purchased":"خریداری‌شده","made":"تهیه‌شده","without":"بدون","with":"با","and":"و","or":"یا","from":"از","to":"تا","in":"در","on":"روی","of":"","the":"","a":"","an":"","not":"نشده","no":"بدون","all":"همه","type":"نوع","style":"سبک","form":"شکل","part":"قسمت","parts":"قسمت‌ها","cut":"برش","cuts":"برش‌ها","center":"مرکزی","inside":"داخلی","outside":"خارجی","top":"بالایی","bottom":"پایینی","upper":"بالایی","lower":"پایینی","short":"کوتاه","long":"بلند","thin":"نازک","thick":"ضخیم","small":"کوچک","medium":"متوسط","large":"بزرگ","extra":"اضافی","heavy":"غلیظ","light":"سبک","calorie":"کالری","calories":"کالری","energy":"انرژی","protein":"پروتئین","sugar":"قند","salt":"نمک","fat":"چربی","fats":"چربی‌ها","fiber":"فیبر","vitamin":"ویتامین","mineral":"ماده معدنی","lowfat":"کم‌چرب","skimmed":"بدون چربی","simmered":"آرام‌پز","boiling":"جوشانده"
});
BRAND_MARKERS = [
 "similac",
 "enfamil",
 "gerber",
 "store brand",
 "burger king",
 "mcdonald",
 "wendy",
 "taco bell",
 "subway",
 "kfc",
 "kentucky fried chicken",
 "domino's",
 "domino's pizza",
 "dominos",
 "pizza hut",
 "starbucks",
 "dunkin",
 "chick-fil-a",
 "panera",
 "arby's",
 "sonic drive",
 "dairy queen",
 "ihop",
 "denny's",
 "applebee",
 "chili's",
 "olive garden",
 "outback steakhouse",
 "red lobster",
 "general mills",
 "kellogg",
 "kellogg's",
 "quaker",
 "fritos",
 "frito's",
 "frito-lay",
 "fritolay",
 "cheetos",
 "doritos",
 "lays",
 "lay's",
 "pringles",
 "kraft",
 "kraft foods",
 "kraft heinz",
 "nabisco",
 "oreo",
 "hershey",
 "hershey's",
 "reese",
 "nestle",
 "nestlé",
 "campbell",
 "campbell's",
 "heinz",
 "del monte",
 "dole",
 "ocean spray",
 "gatorade",
 "powerade",
 "coca-cola",
 "pepsi",
 "tropicana",
 "v8",
 "minute maid",
 "slimfast",
 "unilever",
 "wheatena",
 "amp",
 "amber",
 "wend'ys",
 "bimbo",
 "vitasoy",
 "nature valley",
 "nutri-grain",
 "special k",
 "kind bars",
 "similac",
 "abbott nutrition",
 "enfamil",
 "mead johnson",
 "pillsbury",
 "weight watcher",
 "weight watchers",
 "interstate brands",
 "wonder hamburger",
 "wonder bread",
 "subway",
 "oscar mayer",
 "jimmy dean",
 "stouffer",
 "lean cuisine",
 "totino",
 "digiorno",
 "red baron",
 "star-kist",
 "starkist",
 "bumble bee",
 "chicken of the sea",
 "land o lakes",
 "kerrygold",
 "tillamook",
 "sargento",
 "jif",
 "skippy",
 "planters",
 "blue bonnet",
 "country crock",
 "tostitos",
 "ritz",
 "triscuit",
 "keebler",
 "hostess",
 "little debbie",
 "entennmann",
 "entemann",
 "kashi",
 "fiber one",
 "cheerios",
 "frosted flakes",
 "lucky charms",
 "cocoa puffs",
 "poptarts",
 "pop tarts",
 "mccormick",
 "old el paso",
 "mission foods",
 "goya",
 "bush's",
 "bushs",
 "progresso",
 "swanson",
 "stouffer",
 "lean cuisine",
 "totino",
 "red baron",
 "digiorno",
 "tombstone",
 "california pizza kitchen",
 "white castle",
 "whataburger",
 "jack in the box",
 "chipotle",
 "tgi friday",
 "boost plus",
 "nestle boost",
 "breakstone",
 "velveeta",
 "cheez whiz",
 "sunchips",
 "nature's valley",
 "mothers cereal",
 "malt-o-meal",
 "mom's best",
 "mezzetta",
 "texas pete",
 "tuong ot",
 "dannon",
 "oikos",
 "chosen roaster",
 "blue diamond",
 "almond breeze",
 "chobani",
 "yoplait",
 "fage",
 "activia",
 "smucker",
 "welch",
 "hershey syrup",
 "butterfinger",
 "goobers",
 "chunky bar",
 "raisinets",
 "payday bar",
 "cheez whiz",
 "shake n bake",
 "sauce n bake",
 "sara lee",
 "pepperidge farm",
 "thomas english",
 "george weston",
 "farm rich",
 "johnsonville",
 "tyson",
 "perdue",
 "hillshire",
 "bob evans",
 "french's",
 "franks redhot",
 "red hot",
 "old el paso",
 "sugar twin",
 "equal sweetener",
 "splenda",
 "truvia",
 "nutrasweet",
 "ralston",
 "hot pockets",
 "lean pockets",
 "budweiser",
 "snickers",
 "cream of wheat",
 "capri sun",
 "sunny d",
 "wheat thins",
 "sun chips",
 "chex mix",
 "carnation",
 "boost",
 "ensure",
 "glucerna",
 "muscle milk",
 "slim fast",
 "herbalife",
 "isopure",
 "full throttle",
 "no fear",
 "red bull",
 "mountain dew amp",
 "nos",
 "kind fruit",
 "balance",
 "clif bar",
 "powerbar",
 "tiger's milk",
 "zone perfect",
 "teddy grahams",
 "cheez-it",
 "goldfish",
 "twizzlers",
 "breyers",
 "popeyes",
 "cracker barrel",
 "smart soup",
 "little caesars",
 "mori-nu",
 "carrabba's italian grill",
 "on the border",
 "hormel",
 "papa john's",
 "lifeway",
 "zevia",
 "ovaltine",
 "sunkist",
 "snapple",
 "house foods",
 "tony's",
 "wendy's",
 "naya",
 "concord",
 "pam",
 "enova",
 "evian",
 "benecol",
 "weetabix",
 "alpen",
 "familia",
 "tabasco",
 "tinkyada",
 "fudgsicle",
 "popsicle",
 "cytosport",
 "nestea",
 "motts",
 "zespri",
 "odwalla",
 "buitoni",
 "classico",
 "hungry man",
 "banquet",
 "rice-a-roni",
 "monster",
 "fuze",
 "sprite",
 "perrier",
 "toblerone",
 "caramello",
 "york",
 "symphony",
 "krackel",
 "mounds",
 "rolo",
 "whatchamacallit",
 "calistoga",
 "arizona",
 "equal",
 "pedialyte",
 "post",
 "spam",
 "rockstar",
 "abbott",
 "eas",
 "sugar twin",
 "mott's",
 "mott's",
 "spamt",
 "capri sun",
 "sunnyd",
 "sunny delight",
 "wheaties",
 "honey bunches of oats",
 "life cereal",
 "cocoa pebbles",
 "fruity pebbles",
 "trix",
 "froot loops",
 "raisin bran",
 "cinnamon toast crunch",
 "rice krispies",
 "chex",
 "lucky charms",
 "frosted mini-wheats",
 "fiber one",
 "nature's own",
 "arnold",
 "pepperidge farm",
 "dole",
 "welch's",
 "ocean spray",
 "minute maid",
 "snapple",
 "gatorade",
 "powerade",
 "red bull",
 "rockstar",
 "monster",
 "nos",
 "amp energy",
 "vault",
 "zevia",
 "perrier",
 "evian",
 "naya",
 "calistoga",
 "pellegrino",
 "san pellegrino",
 "saratoga",
 "tyson",
 "perdue",
 "oscar mayer",
 "jimmy dean",
 "hillshire farm",
 "johnsonville",
 "bob evans",
 "hormel",
 "spam lite",
 "kraft",
 "velveeta",
 "sargento",
 "tillamook",
 "kerrygold",
 "dannon",
 "oikos",
 "chobani",
 "yoplait",
 "fage",
 "activia",
 "blue diamond",
 "almond breeze",
 "jif",
 "skippy",
 "planters",
 "blue bonnet",
 "country crock",
 "smucker's",
 "welch's",
 "hershey",
 "reese's",
 "twizzlers",
 "toblerone",
 "rolo",
 "mounds",
 "york peppermint",
 "caramello",
 "krackel",
 "whatchamacallit",
 "fudgsicle",
 "creamsicle",
 "popsicle",
 "rice-a-roni",
 "near east",
 "old el paso",
 "mission",
 "goya",
 "bush's",
 "progresso",
 "swanson",
 "stouffer",
 "lean cuisine",
 "totino",
 "digiorno",
 "red baron",
 "tombstone",
 "white castle",
 "whataburger",
 "jack in the box",
 "chipotle",
 "tgi friday",
 "california pizza kitchen",
 "panera",
 "dunkin",
 "starbucks",
 "arby's",
 "dairy queen",
 "ihop",
 "denny's",
 "vitasoy",
 "silk",
 "frito-lay",
 "fritolay",
 "lays",
 "cheetos",
 "doritos",
 "oreos",
 "kind bar",
 "eas whey",
 "ralston corn flakes",
 "cream of wheat",
 "t.g.i. friday"
]
def has_branded_marker(description):
 d=str(description or "")
 low=d.lower()
 if re.search(r"\b(single brand|store brand|new england brand)\b",low): return True
 # Brand tokens are excluded only when the original source capitalizes them as a proper name.
 for marker in BRAND_MARKERS:
  pattern=r'(?<![a-z0-9])'+re.escape(marker)+r'(?![a-z0-9])'
  for match in re.finditer(pattern,low):
   original=d[match.start():match.end()]
   if any(ch.isupper() for ch in original): return True
 # Older records may encode the manufacturer as a separate uppercase segment.
 for segment in d.split(",")[1:]:
  tokens=re.findall(r"[A-Za-z&']+",segment)
  upper=[t for t in tokens if len(t)>1 and t.isupper()]
  if len(tokens)>=2 and len(upper)>=2: return True
 return False
CHAR={"a":"ا","b":"ب","c":"ک","d":"د","e":"ی","f":"ف","g":"گ","h":"ه","i":"ی","j":"ج","k":"ک","l":"ل","m":"م","n":"ن","o":"و","p":"پ","q":"ک","r":"ر","s":"س","t":"ت","u":"و","v":"و","w":"و","x":"کس","y":"ی","z":"ز"}
def translit(s):
 return "".join(CHAR.get(c,c if c in " -/" else "") for c in s.lower())
def load_aliases(path):
 out=[]
 if path.exists():
  for x in json.loads(path.read_text(encoding="utf-8-sig")).get("aliases",[]):
   try: out.append((re.compile(x["pattern"],re.I),x["nameFa"],x.get("aliases",[])))
   except Exception: pass
 return out
def localize(name,aliases):
 for p,fa,alts in aliases:
  if p.search(name): return fa,list(dict.fromkeys([fa,*alts])),"curated-regex"
 parts=re.split(r"([,/()\\-])|\\s+",str(name).strip())
 out=[];unknown=[]
 for w in parts:
  if not w: continue
  k=w.lower().strip()
  if k in T:
   if T[k]: out.append(T[k])
  elif re.fullmatch(r"\\d+(?:\\.\\d+)?",k): out.append(k.translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")))
  elif re.fullmatch(r"[a-z]+",k): unknown.append(w)
  else: out.append(w)
 fa=" ".join(out).replace(" ,",",").replace(" /","/").strip()
 if not fa: fa="ماده غذایی"
 if unknown: fa=(fa+" ("+" ".join(dict.fromkeys(unknown))+")").strip()
 return fa,[fa] if fa else [],"token-translated" if not unknown else "partial-token-translation"

def download(url,dest):
 req=urllib.request.Request(url,headers={"User-Agent":"NUTRILAB-LIFE data-pack builder/1.0"})
 with urllib.request.urlopen(req,timeout=240) as r,dest.open("wb") as w: shutil.copyfileobj(r,w)
 if dest.stat().st_size<1000: raise RuntimeError("Archive download failed: "+str(url))
def process(key,zip_path,out,aliases):
 import ijson
 url,root,dtype=SOURCES[key]
 target=out/"Foods";target.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(zip_path) as z:
  js=[n for n in z.namelist() if n.lower().endswith(".json") and not n.endswith("/")]
  if not js: raise RuntimeError("No JSON found in "+zip_path.name)
  member=max(js,key=lambda n:z.getinfo(n).file_size)
  n=0;shard=0;rows=[];ids=set();qualities={}
  def flush():
   nonlocal shard,rows
   if rows:
    shard+=1
    (target/f"USDA_{key.upper()}_{shard:03d}.json").write_text(json.dumps({root:rows},ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    rows=[]
  with z.open(member) as f:
   for row in ijson.items(f,root+".item",use_float=True):
    if not isinstance(row,dict) or not row.get("fdcId"):continue
    data_type=str(row.get("dataType") or dtype)
    if "brand" in data_type.lower() or row.get("brandedFoodCategory") or has_branded_marker(row.get("description","")): continue
    fdcid=str(row["fdcId"])
    if fdcid in ids:continue
    ids.add(fdcid);row["dataType"]=data_type
    fa,alts,quality=localize(row.get("description",""),aliases)
    row["nutrilabNameFa"]=fa;row["nutrilabNameFaQuality"]=quality
    row["nutrilabLocalNames"]=alts;row["nutrilabAliases"]=alts;row["nutrilabAliasMethod"]=quality
    rows.append(row);n+=1;qualities[quality]=qualities.get(quality,0)+1
    if len(rows)>=100:flush()
  flush()
 if not n:raise RuntimeError("No food records were parsed from "+key)
 return {"dataset":key,"root":root,"sourceArchive":zip_path.name,"records":n,"uniqueFdcIds":len(ids),"shards":shard,"persianNameQuality":qualities,"license":"CC0 1.0","sourceUrl":url}
def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--out",type=Path,default=Path("build/DataPacks"));p.add_argument("--include-foundation",action="store_true");a=p.parse_args()
 import ijson
 out=a.out;out.mkdir(parents=True,exist_ok=True);dl=Path("build/downloads");dl.mkdir(parents=True,exist_ok=True)
 aliases=load_aliases(Path("Tools/food-fa-aliases.json"))
 keys=["sr_legacy","fndds"]+(["foundation"] if a.include_foundation else [])
 report={"format":"NUTRILAB-OFFLINE-DATA-PACKS","formatVersion":2,"builtAt":datetime.now(timezone.utc).isoformat(),"brandedProductsIncluded":False,"foods":[]}
 for k in keys:
  archive=dl/(k+".zip");download(SOURCES[k][0],archive);report["foods"].append(process(k,archive,out,aliases))
 ex=out/"Exercises";ex.mkdir(parents=True,exist_ok=True)
 src=Path("DataPacks/Exercises/free-exercise-db.fa.json")
 if not src.exists():raise RuntimeError("Missing Persian exercise dataset")
 shutil.copy2(src,ex/"exercises.json")
 for n in ["README_FA.md","LICENSE.FreeExerciseDB.txt"]:
  shutil.copy2(Path("DataPacks/Exercises")/n,ex/n)
 foods=out/"Foods";foods.mkdir(parents=True,exist_ok=True)
 (foods/"LICENSE-USDA.txt").write_text("USDA FoodData Central datasets: public domain / CC0. Source: https://fdc.nal.usda.gov/ \n",encoding="utf-8")
 report["totalFoodRecords"]=sum(x["records"] for x in report["foods"]);report["totalFoodShards"]=sum(x["shards"] for x in report["foods"])
 report["exercises"]={"records":887,"file":"Exercises/exercises.json","source":"Free Exercise DB","license":"Unlicense","imagesIncluded":False}
 report["policy"]={"excludeBrandedProducts":True,"noInventedNutrients":True,"sourceIdsPreserved":True,"unknownNutrientsRemainUnknown":True,"exerciseImagesIncluded":False}
 (out/"manifest.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 (out/"README_FA.md").write_text("بانک آفلاین NUTRILAB LIFE شامل قطعات غیرتجاری USDA و کتابخانه فارسی ۸۸۷ حرکت است. همه قطعات Foods/USDA_*.json را از طریق واردسازی بانک غذا وارد کنید. محصولات برنددار و تصاویر ورزشی حذف شده‌اند. مقادیر ناموجود تغذیه‌ای حدس زده نمی‌شوند. نام‌های فارسی بر اساس واژه‌نامه یا آوانویسی‌اند و کیفیت هر رکورد در manifest ثبت شده است.\\n",encoding="utf-8")
 print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
