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
 parts=re.split(r"([,/()\-])|\s+",str(name).strip())
 out=[];unknown=[]
 for w in parts:
  if not w: continue
  k=w.lower().strip()
  if k in T:
   if T[k]: out.append(T[k])
  elif re.fullmatch(r"\d+(?:\.\d+)?",k): out.append(k.translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")))
  elif re.fullmatch(r"[a-z]+",k): out.append(translit(k));unknown.append(k)
  else: out.append(w)
 fa=" ".join(out).replace(" ,",",").replace(" /","/").strip()
 return fa or "ماده غذایی "+translit(name),[fa] if fa else [],"token-translated" if not unknown else "transliterated"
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
    if "brand" in data_type.lower() or row.get("brandedFoodCategory"): continue
    fdcid=str(row["fdcId"])
    if fdcid in ids:continue
    ids.add(fdcid);row["dataType"]=data_type
    fa,alts,quality=localize(row.get("description",""),aliases)
    row["nutrilabNameFa"]=fa;row["nutrilabNameFaQuality"]=quality
    row["nutrilabLocalNames"]=alts;row["nutrilabAliases"]=alts;row["nutrilabAliasMethod"]=quality
    rows.append(row);n+=1;qualities[quality]=qualities.get(quality,0)+1
    if len(rows)>=300:flush()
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
