from copy import deepcopy
from pathlib import Path
import json
import math
import shutil
import tempfile
import unittest

from astronomy_seed import expand, MINIMUM
from publish_astronomy import publish, validate, BASE

class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.pub = BASE/'publishing'
        self.legacy = json.loads((self.pub/'astronomy-catalog.v1.json').read_text())
        self.data = validate(expand(deepcopy(self.legacy),self.pub))

    def test_counts_and_compatibility(self):
        rows=self.data['records']
        self.assertGreaterEqual(len(rows),MINIMUM)
        self.assertEqual(sum(self.data['recordCounts'].values()),len(rows))
        self.assertTrue(set(self.legacy['records']) <= set(rows))
        self.assertEqual(self.data['gameProfiles'],self.legacy['gameProfiles'])
        self.assertEqual(self.data['schemaVersion'],1)
        self.assertEqual(self.data['defaultLocale'],'en')
        self.assertTrue(all(row['name']['en'] and row['fact']['en'] for row in rows.values()))
        self.assertEqual(rows['jupiter-europa']['parentId'],'jupiter')
        self.assertEqual([c['state'] for c in rows['jupiter-europa']['claims']],['observed','inferred'])
        self.assertIn('Jupiter',rows['jupiter']['aliases'])
        self.assertNotIn('jpl-20000001',rows)  # Ceres is indexed as dwarf planet only.
        self.assertEqual(rows['ceres']['type'],'dwarf-planet')
        self.assertIn('jpl-20000004',rows)
        self.assertTrue({'moon','asteroid','comet','star','planet','dwarf-planet','black-hole','phenomenon'} <= set(self.data['recordCounts']))
        self.assertTrue(all(math.isfinite(r.get('metadata',{}).get('visualMagnitudeV',0)) for r in rows.values()))

    def test_invalid_sources_and_relations(self):
        data=deepcopy(self.data)
        data['records']['jpl-20000004']['sourceUrl']='https://invalid.example/uncited'
        with self.assertRaisesRegex(ValueError,'Unattributed detail link'):
            validate(data)
        self.data['relations'].append({'from':'moon-phases','kind':'related-phenomenon','to':'not-a-record'})
        with self.assertRaisesRegex(ValueError,'Bad relation'):
            validate(self.data)

    def test_unique_provider_identity(self):
        rows=self.data['records'].values()
        for key in ('jplSpkId','iauDesignation'):
            ids=[r['metadata'][key] for r in rows if key in r.get('metadata',{})]
            self.assertEqual(len(ids),len(set(ids)),key)

    def test_repeatable_site_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            shutil.copytree(self.pub,root/'publishing')
            for path in ('adventure/games-data.js','adventure/games/stardust-flap.js','adventure/index.html','vi/adventure/index.html','vi/adventure/games/stardust-flap/index.html'):
                dest=root/'site'/path
                dest.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(BASE/'site'/path,dest)
            def build():
                self.assertGreaterEqual(publish(root),MINIMUM)
                return {p.relative_to(root/'site'):p.read_bytes() for p in (root/'site').rglob('*') if p.is_file()}
            first=build()
            self.assertEqual(first,build())
            public=json.loads(first[Path('adventure/astronomy-catalog.v1.json')])
            self.assertEqual(public,self.data)
            self.assertIn(b'ce-stardust-observatory',first[Path('vi/adventure/games/stardust-flap/index.html')])
            self.assertIn(b'stardust-flap-flight.v2.js',first[Path('vi/adventure/games/stardust-flap/index.html')])
            for relative in ('en/adventure/astronomy-library/','vi/adventure/kho-thien-van/'):
                page=first[Path(relative)/'index.html']
                self.assertIn(b'id="jupiter-europa"',page)
                self.assertIn(b'hreflang=',page)
            self.assertIn(b'/en/adventure/astronomy-library/',first[Path('adventure/index.html')])
            self.assertIn(b'/vi/adventure/kho-thien-van/',first[Path('vi/adventure/index.html')])

if __name__=='__main__':
    unittest.main()
