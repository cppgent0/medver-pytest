import datetime
import os
import unittest

from medver_pytest.lib import services
from medver_pytest.lib.cfg import Cfg
from medver_pytest.lib.utils import Utils
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtUtils(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')
        self.previous = None
        services.logger = MockLogger()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    def test_utils_get_dts(self):
        services.logger.ut_clear()
        services.cfg = Cfg()
        services.cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.init(report_mode=True)

        dts_utc = datetime.datetime(2022, 12, 25, 3, 4, 5, 79060, tzinfo=datetime.timezone.utc)
        utc_formatted1 = dts_utc.strftime(services.cfg.dts_format)
        utc_formatted2 = dts_utc.strftime('%Y-%m-%d %H:%M:%S')

        # uncomment to debug
        # logger.dbg(f'fmt ={services.cfg.dts_format}')
        # logger.dbg(f'utc ={dts_utc.strftime("%Z")}')
        # logger.dbg(f'utc1="{utc_formatted1}"')
        # logger.dbg(f'utc2="{utc_formatted2}"')
        # logger.dbg('')

        dts_loc = dts_utc.astimezone()
        loc_formatted1 = dts_loc.strftime(services.cfg.dts_format)
        loc_formatted2 = dts_loc.strftime('%Y-%m-%d %H:%M:%S')

        # uncomment to debug
        # logger.dbg(f'loc ={dts_loc.strftime("%Z")}')
        # logger.dbg(f'loc1="{loc_formatted1}"')
        # logger.dbg(f'loc2="{loc_formatted2}"')
        # logger.dbg('')

        # use the same time for all of these, UTC tz
        services.cfg.use_utc = False
        # uncomment to debug
        # logger.dbg(f'cfg.use_utc: {services.cfg.use_utc}')
        # logger.dbg(f'utl1="{Utils.get_dts(use_cfg_fmt=True, use_time=dts_utc)}"')
        # logger.dbg(f'utl2="{Utils.get_dts(use_cfg_fmt=False, use_time=dts_utc)}"')
        # logger.dbg('')
        self.assertEqual(loc_formatted1, Utils.get_dts(use_cfg_fmt=True, use_time=dts_utc))
        self.assertEqual(loc_formatted2, Utils.get_dts(use_cfg_fmt=False, use_time=dts_utc))

        services.cfg.use_utc = True
        # uncomment to debug
        # logger.dbg(f'cfg.use_utc: {services.cfg.use_utc}')
        # logger.dbg(f'utl1="{Utils.get_dts(use_cfg_fmt=True, use_time=dts_utc)}"')
        # logger.dbg(f'utl2="{Utils.get_dts(use_cfg_fmt=False, use_time=dts_utc)}"')
        self.assertEqual(utc_formatted1, Utils.get_dts(use_cfg_fmt=True, use_time=dts_utc))
        self.assertEqual(utc_formatted2, Utils.get_dts(use_cfg_fmt=False, use_time=dts_utc))
