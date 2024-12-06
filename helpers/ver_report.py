import os
import sys

sys.path.insert(1, os.path.join('.'))

from src.medver_pytest import pth  # noqa

# generate the report
pth.cfg.cli_parse()
# force iuvmode
pth.cfg.cli_set('iuvmode', False)

pth.init(report_mode=True)
pth.report()
pth.term()
