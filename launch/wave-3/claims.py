"""Every line of a new Blueprint that says something a person could check or be hurt by, with its place.
   python3 claims.py <file.md> [...]"""
import re,sys
NUM=re.compile(r'\d')
SENS=re.compile(r"\b(must|never|always|law|legal|illegal|act|regulation|rule|tax|licen[cs]e|permit|visa|passport|insur|doctor|vet|nurse|pharmac|medic|dose|vaccin|allerg|toxic|poison|bleach|ammonia|gas|electric|mains|asbestos|lead|ladder|fire|flame|smoke|carbon monoxide|blade|saw|chemical|pesticide|weedkiller|knife|drown|water safety|tide|lightning|hypotherm|heat|emergency|crisis|suicid|self-harm|abuse|police|court|will\b|witness|probate|executor|power of attorney|guardian|benefit|pension|copyright|trademark|data protection|privacy|consent|GDPR|refund|contract|employ|minimum wage|discriminat|cure|guarantee|proven|research|study shows|studies|scientists|percent|%)\b",re.I)
SKIP=re.compile(r"^(id|name|version|schema|generated|tags|category|icon|color|slug|template|status|priority|repeat|recurrence|effort|energy|due|estimate|minutes|order)\b",re.I)
for f in sys.argv[1:]:
    n=0; out=[]
    for i,l in enumerate(open(f),1):
        t=l.strip()
        if not t or SKIP.match(t.lstrip('- ')) : continue
        if SENS.search(t) or re.search(r'\b\d+(\.\d+)?\s?(°|degrees|kg|g\b|ml|litres?|metres?|cm|km|miles?|hours?|weeks?|months?|years?|days?|per cent|percent|%|times|bpm|calories|kcal|volts?|watts?|lux|pH|ppm)',t):
            out.append(f'{i}: {t[:420]}'); n+=1
    print(f'=== {f}: {n} lines, {sum(map(len,out))//1024} KB'); 
    if len(sys.argv)==2: print('\n'.join(out))
