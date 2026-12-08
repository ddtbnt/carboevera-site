"""Regression tests for the generated Voyage catalog upgrade."""
import shutil
import subprocess
import unittest
from pathlib import Path

from tools.publish_voyage_encounters import GAME, transform

ROOT = Path(__file__).resolve().parents[1]
DATA = {"records": {
    "jupiter-io": {"name": {"en": "Io", "vi": "Io"}},
    "jupiter-europa": {"name": {"en": "Europa", "vi": "Europa"}},
    "saturn-titan": {"name": {"en": "Titan", "vi": "Titan"}},
    "comet-3i-atlas": {"name": {"en": "3I/ATLAS", "vi": "3I/ATLAS"}},
}}
NODE = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs'), vm = require('node:vm');
const ctx = vm.createContext({window: {}});
vm.runInContext(fs.readFileSync(0, 'utf8'), ctx);
const {position, advance, forecast, suggestedAim} = ctx.voyageTest;
for (const [from, to] of [['earth','saturn'], ['saturn','titan'], ['jupiter','europa']]) {
  const aim = suggestedAim(from, to, 0);
  assert.ok(aim, from + ' → ' + to);
  assert.ok(['direct','assisted'].includes(forecast(from,to,0,aim.angle,aim.power)));
}
const elapsed = 0.8;
assert.notEqual(position('io', 0).x-position('jupiter', 0).x,
                position('io', elapsed).x-position('jupiter', elapsed).x);
const probe = {...position('io', 0), vx:0, vy:0, near:999, approaching:false};
assert.equal(advance(probe,'earth','saturn',0,null,0),'crashed');
assert.equal(probe.obstacle,'io');
const origin = position('earth', 0);
const aim = suggestedAim('earth','saturn',0);
const event = {kind:'comet',object:{id:'comet-3i-atlas'}, x:origin.x,y:origin.y,dx:1,dy:1,start:0,end:3};
const hit = {};
assert.equal(forecast('earth','saturn',0,aim.angle,aim.power,[],event,0,hit),'comet');
assert.equal(hit.id,'comet-3i-atlas');
assert.ok(Number.isFinite(hit.x) && Number.isFinite(hit.y));
assert.equal(forecast('earth','saturn',0,aim.angle,aim.power,[],event,4,{}),'direct');
"""


class VoyageEncountersTests(unittest.TestCase):
    def setUp(self):
        self.source = (ROOT / "site" / GAME).read_text(encoding="utf-8")

    def test_generated_asset_is_idempotent_and_named(self):
        upgraded = transform(self.source, DATA)
        self.assertEqual(transform(upgraded, DATA), upgraded)
        self.assertIn('"comet-3i-atlas"', upgraded)
        self.assertNotIn("function planStorm", upgraded)
        self.assertIn("obstacle===to||obstacle===from", upgraded)

    @unittest.skipUnless(shutil.which("node"), "Node is needed for game physics smoke tests")
    def test_moons_comet_and_route_safety(self):
        upgraded = transform(self.source, DATA)
        hook = "globalThis.voyageTest={position,advance,forecast,suggestedAim};"
        at = upgraded.rfind("})();")
        self.assertGreater(at, 0)
        subprocess.run(["node", "-e", NODE], input=upgraded[:at] + hook + upgraded[at:],
                       text=True, check=True)


if __name__ == "__main__":
    unittest.main()
