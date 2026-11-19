"""Batch 20-11-2026 (50 demo's). Teksten uit cfg20_final.json (gegenereerd uit de eigen sites, handmatig nagekeken)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo_common import *  # noqa
_D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cfg20_final.json')))
CONFIGS = [(zorg(**c) if s == 'zorg' else mk(s, **c)) for s, c, k in _D]
