"""Expand the pinned, reviewed astronomy snapshots without network access."""
from collections import Counter
from datetime import date
import csv
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import quote

VERSION = '2026-12-08.2'
MINIMUM = 300
SOURCES = {
    'jpl-satellite-discovery': {'publisher':'NASA/JPL · Solar System Dynamics','url':'https://ssd.jpl.nasa.gov/sats/discovery.html'},
    'jpl-sbdb': {'publisher':'NASA/JPL · Small-Body Database','url':'https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html'},
    'iau-csn-2022': {'publisher':'IAU · Working Group on Star Names','url':'https://www.pas.rochester.edu/~emamajek/WGSN/IAU-CSN.txt'},
    'nasa-planets': {'publisher':'NASA Science','url':'https://science.nasa.gov/solar-system/planets/'},
    'nasa-bh': {'publisher':'NASA Science','url':'https://science.nasa.gov/universe/black-holes/'},
    'nasa-m87': {'publisher':'NASA / Hubble','url':'https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-87/'},
    'nasa-xrb': {'publisher':'NASA Scientific Visualization Studio','url':'https://science.nasa.gov/svs/an-orrery-of-black-holes-and-their-companions/'},
    'esa-gaia-bh': {'publisher':'ESA / Gaia','url':'https://www.esa.int/media/gaia-black-holes'},
    'nasa-3i': {'publisher':'NASA Science','url':'https://science.nasa.gov/solar-system/comets/3i-atlas/'},
    'nasa-yr4': {'publisher':'NASA Science','url':'https://science.nasa.gov/solar-system/asteroids/2024-yr4-facts/'},
    'nasa-eclipse': {'publisher':'NASA Science','url':'https://science.nasa.gov/moon/eclipses/'},
    'nasa-lunar-phases': {'publisher':'NASA Science','url':'https://science.nasa.gov/moon/moon-phases/'},
}
LOCAL_NAMES = {'sol-sun':'Sun','earth':'Earth','moon-luna':'Moon','jupiter':'Jupiter','saturn':'Saturn'}
PLANETS = [
    ('mercury','Sao Thủy','Mercury','planet','Sao Thủy là hành tinh gần Mặt Trời nhất.'),
    ('venus','Sao Kim','Venus','planet','Sao Kim có bề mặt nóng nhất trong tám hành tinh.'),
    ('mars','Sao Hỏa','Mars','planet','Sao Hỏa có hai mặt trăng nhỏ là Phobos và Deimos.'),
    ('uranus','Sao Thiên Vương','Uranus','planet','Trục quay của Sao Thiên Vương nghiêng rất mạnh.'),
    ('neptune','Sao Hải Vương','Neptune','planet','Sao Hải Vương là hành tinh xa Mặt Trời nhất trong tám hành tinh.'),
    ('ceres','Ceres','Ceres','dwarf-planet','Ceres là hành tinh lùn trong vành đai tiểu hành tinh chính.'),
    ('pluto','Sao Diêm Vương','Pluto','dwarf-planet','Sao Diêm Vương có vệ tinh lớn mang tên Charon.'),
    ('eris','Eris','Eris','dwarf-planet','Eris là hành tinh lùn ở vùng ngoài Sao Hải Vương.'),
    ('haumea','Haumea','Haumea','dwarf-planet','Haumea là hành tinh lùn ở vùng ngoài Sao Hải Vương.'),
    ('makemake','Makemake','Makemake','dwarf-planet','Makemake là hành tinh lùn ở vùng ngoài Sao Hải Vương.'),
]
CURATED = [
    ('sagittarius-a-star','Sagittarius A*','black-hole','outside-solar-system','nasa-bh','Hố đen siêu khối lượng ở trung tâm Dải Ngân Hà.',None),
    ('m87-star','M87*','black-hole','outside-solar-system','nasa-m87','Hố đen siêu khối lượng tại trung tâm thiên hà Messier 87.',None),
    ('cygnus-x1-black-hole','Hố đen trong hệ Cygnus X-1','black-hole','outside-solar-system','nasa-xrb','Chuyển động và tia X của hệ sao đôi giúp xác định hố đen trong hệ Cygnus X-1.',None),
    ('gaia-bh1','Gaia BH1','black-hole','outside-solar-system','esa-gaia-bh','Gaia phát hiện hệ có hố đen nhờ theo dõi chuyển động của sao đồng hành.',None),
    ('gaia-bh2','Gaia BH2','black-hole','outside-solar-system','esa-gaia-bh','Gaia BH2 ở hướng chòm sao Bán Nhân Mã (Centaurus).',None),
    ('gaia-bh3','Gaia BH3','black-hole','outside-solar-system','esa-gaia-bh','Hố đen khối lượng sao này nặng khoảng 33 lần Mặt Trời, theo công bố của ESA.',None),
    ('comet-3i-atlas','Sao chổi 3I/ATLAS','comet','solar-system','nasa-3i','Quỹ đạo cho thấy 3I/ATLAS đến từ bên ngoài Hệ Mặt Trời.',{'discovered':'2025-07-01'}),
    ('asteroid-2024-yr4','Tiểu hành tinh 2024 YR4','asteroid','solar-system','nasa-yr4','Các quan sát bổ sung giúp loại trừ khả năng va chạm Mặt Trăng vào năm 2032.',{'discovered':'2024-12-27'}),
    ('solar-eclipse','Nhật thực','phenomenon','solar-system','nasa-eclipse','Nhật thực xảy ra khi Mặt Trăng đi giữa Trái Đất và Mặt Trời, che khuất một phần hoặc toàn bộ Mặt Trời ở một số nơi.',None),
    ('lunar-eclipse','Nguyệt thực','phenomenon','solar-system','nasa-eclipse','Nguyệt thực xảy ra khi Mặt Trăng đi qua bóng của Trái Đất.',None),
    ('moon-phases','Các pha Mặt Trăng','phenomenon','solar-system','nasa-lunar-phases','Khi Mặt Trăng chuyển động quanh Trái Đất, ta thấy những phần khác nhau của nửa được Mặt Trời chiếu sáng.',None),
]

PLANET_EN = {
    'mercury': 'Mercury is the closest planet to the Sun.',
    'venus': 'Venus has the hottest surface of any planet in the solar system.',
    'mars': 'Mars has two small moons, Phobos and Deimos.',
    'uranus': 'Uranus spins tipped far onto its side.',
    'neptune': 'Neptune is the farthest of the eight planets from the Sun.',
    'ceres': 'Ceres is a dwarf planet in the main asteroid belt.',
    'pluto': 'Pluto is a dwarf planet with a large moon called Charon.',
    'eris': 'Eris is a dwarf planet in the region beyond Neptune.',
    'haumea': 'Haumea is a dwarf planet in the region beyond Neptune.',
    'makemake': 'Makemake is a dwarf planet in the region beyond Neptune.',
}
CURATED_EN = {
    'sagittarius-a-star': ('Sagittarius A*', 'A supermassive black hole lies at the center of our galaxy, the Milky Way.'),
    'm87-star': ('M87*', 'This supermassive black hole sits at the center of the giant galaxy Messier 87.'),
    'cygnus-x1-black-hole': ('Black hole in Cygnus X-1', 'The black hole and its companion star orbit each other. Gas from the star can form a hot disk that gives off X-rays.'),
    'gaia-bh1': ('Gaia BH1', 'Gaia found this black hole by measuring the motion of its companion star.'),
    'gaia-bh2': ('Gaia BH2', 'Gaia BH2 is a black hole in the direction of the constellation Centaurus.'),
    'gaia-bh3': ('Gaia BH3', 'ESA reported this stellar-mass black hole at about 33 times the mass of the Sun.'),
    'comet-3i-atlas': ('Comet 3I/ATLAS', 'The orbit of 3I/ATLAS shows that the comet came from outside the solar system.'),
    'asteroid-2024-yr4': ('Asteroid 2024 YR4', 'Follow-up observations ruled out an impact with the Moon in 2032.'),
    'solar-eclipse': ('Solar eclipse', 'A solar eclipse happens when the Moon passes between Earth and the Sun, blocking some or all of the Sun from view in certain places.'),
    'lunar-eclipse': ('Lunar eclipse', 'A lunar eclipse occurs when the Moon passes through Earth’s shadow.'),
    'moon-phases': ('Phases of the Moon', 'As the Moon orbits Earth, we see different amounts of the half that sunlight illuminates.'),
}
CONSTELLATIONS = {
    'And':'Andromeda','Aql':'Aquila','Ari':'Aries','Aur':'Auriga','Boo':'Boötes',
    'CMa':'Canis Major','CMi':'Canis Minor','Car':'Carina','Cen':'Centaurus',
    'Cet':'Cetus','Cru':'Crux','Cyg':'Cygnus','Eri':'Eridanus','Gem':'Gemini',
    'Gru':'Grus','Hya':'Hydra','Leo':'Leo','Lyr':'Lyra','Oph':'Ophiuchus',
    'Ori':'Orion','Pav':'Pavo','Per':'Perseus','PsA':'Piscis Austrinus',
    'Sco':'Scorpius','Sgr':'Sagittarius','Tau':'Taurus','TrA':'Triangulum Australe',
    'UMa':'Ursa Major','UMi':'Ursa Minor','Vel':'Vela','Vir':'Virgo',
}

def slug(value):
    ascii_value = unicodedata.normalize('NFKD',value).encode('ascii','ignore').decode()
    return re.sub(r'[^a-z0-9]+','-',ascii_value.lower()).strip('-')

def csv_rows(directory, name):
    with (directory/name).open(encoding='utf-8',newline='') as f:
        yield from csv.DictReader(f)

def expand(data, publishing):
    snapshots = publishing/'astronomy-seed'
    data['dataVersion'] = VERSION
    data['sources'].update(SOURCES)
    records = data['records']
    initial = frozenset(records)
    editorial = {r[0] for r in PLANETS} | {r[0] for r in CURATED}
    def add(key,name,kind,source,fact,*,en_name,en_fact,**kw):
        if key in records:
            raise ValueError(f'Duplicate astronomy ID: {key}')
        records[key] = {'type':kind,'system':'solar-system','status':'established','name':{'en':en_name,'vi':name},
                        'fact':{'en':en_fact,'vi':fact},'sourceIds':[source],**kw}
        return records[key]
    for key, en in LOCAL_NAMES.items():
        records[key]['aliases'] = [en]
    for key in ('earth','jupiter','saturn'):
        records[key].setdefault('parentId','sol-sun')
    for key,vi,en,kind,fact in PLANETS:
        add(key,vi,kind,'nasa-planets',fact,en_name=en,en_fact=PLANET_EN[key],parentId='sol-sun',aliases=[en])
    for key,vi,kind,system,source,fact,dates in CURATED:
        en_name,en_fact=CURATED_EN[key]
        entry=add(key,vi,kind,source,fact,en_name=en_name,en_fact=en_fact,system=system)
        if dates: entry['dates']=dates
    for row in csv_rows(snapshots,'moons.csv'):
        p,n = row['parent'],row['name']
        key=f'{p}-{slug(n)}'
        if key not in records:
            add(key,n,'moon','jpl-satellite-discovery',f'{n} là một vệ tinh tự nhiên của {records[p]["name"]["vi"]}.',en_name=n,
                en_fact=f'{n} is a moon of {records[p]["name"]["en"]}.',parentId=p)
        dest=records[key]
        dest.setdefault('metadata',{}).update({'iauSatelliteNumber':row['iauNumber'],'discoveryYear':int(row['discoveryYear'])})
        dest['sourceIds']=list(dict.fromkeys(dest['sourceIds']+['jpl-satellite-discovery']))
        if row['designation']: dest['aliases']=[row['designation']]
    for filename,kind,label in [('asteroids.csv','asteroid','tiểu hành tinh'),('comets.csv','comet','sao chổi')]:
        for row in csv_rows(snapshots,filename):
            code,designation,proper=row['spkid'],row['designation'],row['name']
            name=f'{designation}/{proper}' if kind=='comet' else f'{designation} {proper}'
            add(f'jpl-{code}',name,kind,'jpl-sbdb',f'{name} là {label} được định danh trong danh mục của JPL.',
                en_name=name,en_fact=f'NASA’s Jet Propulsion Laboratory lists {name} as {"an asteroid" if kind=="asteroid" else "a comet"} in its Small-Body Database.',
                aliases=[designation,proper],sourceUrl='https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr='+quote(designation,safe=''),
                metadata={'jplSpkId':int(code),'designation':designation,'jplOrbitClass':row['orbitClass']})
    for row in csv_rows(snapshots,'stars.csv'):
        name, code, abbr = row['name'],row['designation'],row['constellation']
        date.fromisoformat(row['nameAdopted'])
        add('iau-star-'+slug(row['iauKey']),name,'star','iau-csn-2022',f'{name} là tên riêng được IAU ghi nhận cho một ngôi sao ở hướng chòm sao {abbr}.',
            en_name=name,en_fact=f'{name} is an official star name recognized by the IAU. The star appears in the constellation {CONSTELLATIONS.get(abbr,abbr)}.',
            system='outside-solar-system',aliases=[row['iauKey'],code],
            metadata={'iauDesignation':code,'constellationIAU':abbr,'visualMagnitudeV':float(row['magnitude']),
                      'iauNameAdopted':row['nameAdopted']})
    if len(records)<MINIMUM: raise ValueError(f'Only {len(records)} astronomy records, need at least {MINIMUM}')
    for key, row in records.items():
        row.setdefault('contentTier','curated' if key in initial or key in editorial else 'source-index')
    # Keep the Galileo-moon ID and concise legacy fact available to existing lessons.
    europa = records['jupiter-europa']
    europa['claims'] = [
        {'state':'observed','text':{'en':'Europa has an icy surface.','vi':'Europa có bề mặt băng.'},'sourceIds':['nasa-jupiter']},
        {'state':'inferred','text':{'en':'Measurements suggest a layer of liquid water beneath the ice.','vi':'Dữ liệu quan sát là bằng chứng cho khả năng có đại dương bên dưới băng.'},'sourceIds':['nasa-jupiter']},
    ]
    data['relations'] = [
        {'from':'moon-phases','kind':'often-confused-with','to':'lunar-eclipse'},
        {'from':'solar-eclipse','kind':'related-phenomenon','to':'lunar-eclipse'},
    ]
    data['recordCounts'] = dict(sorted(Counter(x['type'] for x in records.values()).items()))
    return data
