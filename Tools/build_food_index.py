#!/usr/bin/env python3
"""Build a compact Persian offline search index from USDA non-branded shards."""
from __future__ import annotations
import argparse, gzip, hashlib, json, pathlib
from collections import Counter
from food_search_normalizer import normalize_search_term, normalize_terms

CATEGORY_MAP = {
 'fruits and fruit juices':'میوه‌ها و آبمیوه‌ها','fruits and fruit products':'میوه‌ها و فرآورده‌های میوه',
 'vegetables and vegetable products':'سبزیجات و فرآورده‌های سبزی','legumes and legume products':'حبوبات',
 'cereal grains and pasta':'غلات و پاستا','baked products':'نان و فرآورده‌های پختنی','dairy and egg products':'لبنیات و تخم‌مرغ',
 'poultry products':'مرغ و ماکیان','finfish and shellfish products':'ماهی و آبزیان','beef products':'گوشت گاو',
 'lamb, veal, and game products':'گوشت بره، گوساله و شکار','pork products':'گوشت خوک',
 'fats and oils':'روغن‌ها و چربی‌ها','spices and herbs':'ادویه‌ها و گیاهان معطر','sweets':'شیرینی و قنادی',
 'snacks':'تنقلات','nuts and seeds':'مغزها و دانه‌ها','beverages':'نوشیدنی‌ها','fast foods':'غذاهای آماده',
 'restaurant foods':'غذاهای رستورانی','soups, sauces, and gravies':'سوپ، سس و عصاره','baby foods':'غذای کودک',
 'meals, entrees, and side dishes':'وعده‌های ترکیبی و مخلفات','sausages and luncheon meats':'سوسیس و فرآورده‌های گوشتی',
 'breakfast cereals':'غلات صبحانه','american indian/alaska native foods':'غذاهای بومی آمریکا',
 'legumes and legume products':'حبوبات','finfish and shellfish products':'ماهی و آبزیان'
}
TYPE_CATEGORY = {'Survey (FNDDS)':'غذاها و وعده‌های مصرفی (FNDDS)','SR Legacy':'مواد غذایی پایه (SR Legacy)','Foundation':'مواد غذایی پایه (Foundation)'}

def fa_category(name, data_type):
    n=(name or '').strip()
    if n: return CATEGORY_MAP.get(n.lower(), 'سایر · '+n)
    return TYPE_CATEGORY.get(data_type, 'سایر مواد غذایی')

def nval(row, nums):
    for number in nums:
        for entry in row.get('foodNutrients') or []:
            nutrient=entry.get('nutrient') or {}
            if str(nutrient.get('number','')).strip()!=str(number) or entry.get('amount') is None: continue
            try: value=float(entry['amount'])
            except (TypeError,ValueError): return None
            unit=str(nutrient.get('unitName') or '').strip().lower()
            if str(number) in ('208','958','957') and unit=='kcal': return value
            if str(number)=='268' and unit=='kj': return value/4.184
            if str(number) in ('203','204','205','205.2','291') and unit=='g': return value
    return None

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--data-dir', default='build/DataPacks/Foods')
    args=ap.parse_args()
    folder=pathlib.Path(args.data_dir)
    rows=[]; quality=Counter(); types=Counter(); seen=set()
    for file in sorted(folder.glob('USDA_*.json')):
        payload=json.loads(file.read_text(encoding='utf-8')); root=next(iter(payload))
        for row in payload[root]:
            fdc_id=str(row.get('fdcId') or '')
            if not fdc_id or fdc_id in seen: continue
            seen.add(fdc_id)
            data_type=str(row.get('dataType') or 'USDA')
            name_fa=str(row.get('nutrilabNameFa') or row.get('description') or '').strip()
            aliases=[]
            for value in (row.get('nutrilabAliases') or row.get('nutrilabLocalNames') or []):
                if isinstance(value,str) and value.strip() and not value.strip().isdigit(): aliases.append(value.strip())
            synonyms=[]
            for key in ('synonyms','alternateNames','alternateDescriptions'):
                for value in row.get(key) or []:
                    if isinstance(value,str) and value.strip() and not value.strip().isdigit() and value.strip()!=row.get('description'): synonyms.append(value.strip())
            quality_name=row.get('nutrilabNameFaQuality') or 'source-original'
            item={
                'id':'fdc-'+fdc_id,'fdcId':fdc_id,'nameFa':name_fa,
                'nameFaQuality':quality_name,'nameEn':row.get('description') or '',
                'category':fa_category((row.get('foodCategory') or {}).get('description'),data_type),
                'dataType':data_type,'root':root,'shard':file.name,
                'aliases':list(dict.fromkeys([name_fa,*aliases]))[:30],
                'synonyms':list(dict.fromkeys(synonyms))[:12],
                'nameFaNormalized':normalize_search_term(name_fa),
                'nameEnNormalized':normalize_search_term(row.get('description') or ''),
                'aliasesNormalized':normalize_terms([name_fa,*aliases]),
                'synonymsNormalized':normalize_terms(synonyms),
                'searchTermsNormalized':normalize_terms([name_fa,row.get('description') or '',*aliases,*synonyms]),
                'nutrition':{'calories':nval(row,['208','958','957','268']),'protein':nval(row,['203']),
                             'carbs':nval(row,['205','205.2']),'fat':nval(row,['204']),'fiber':nval(row,['291'])},
                'source':'USDA FoodData Central','license':'CC0 1.0'
            }
            rows.append(item);quality[quality_name]+=1;types[data_type]+=1
    payload={
        'format':'NUTRILAB-USDA-FOOD-INDEX','formatVersion':3,'language':'fa-IR',
        'recordCount':len(rows),'uniqueFdcIds':len(seen),'shards':len(set(x['shard'] for x in rows)),
        'fieldsPerRecord':'summary, provenance and normalized Persian/English search terms; full nutrient rows remain in named source shard',
        'source':'USDA FoodData Central; included source data types are enumerated per record and in dataTypes, unbranded rows only',
        'searchNormalization':'NFKC; Arabic/Persian letter variants, diacritics, tatweel, half-space and digits normalized; no transliteration',
        'license':'CC0 1.0','brandPolicy':'No branded dataType, brandedFoodCategory, or selected named-brand/restaurant records included by builder.',
        'nameQuality':dict(quality),'dataTypes':dict(types),'foods':rows
    }
    compact=json.dumps(payload,ensure_ascii=False,separators=(',',':')).encode('utf-8')
    raw=folder/'food-index.json'; raw.write_bytes(compact)
    compressed=folder/'food-index.json.gz'
    with compressed.open('wb') as handle:
        with gzip.GzipFile(fileobj=handle,mode='wb',mtime=0,compresslevel=9) as gz: gz.write(compact)
    digest=hashlib.sha256(compressed.read_bytes()).hexdigest()
    result={'recordCount':len(rows),'uniqueFdcIds':len(seen),'shards':payload['shards'],'dataTypes':dict(types),
            'nameQuality':dict(quality),'jsonBytes':raw.stat().st_size,'gzipBytes':compressed.stat().st_size,'gzipSha256':digest}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if not rows or len(rows)!=len(seen): raise SystemExit('Index validation failed')
    if len(rows)<10000: raise SystemExit(f'Expected at least 10000 food records, got {len(rows)}')

if __name__=='__main__': main()
