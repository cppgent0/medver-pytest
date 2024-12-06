import os
import unittest

from src.medver_pytest import services
from src.medver_pytest.cfg import Cfg
from src.medver_pytest.storage.storage import Storage
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtStorage(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')
        services.logger = MockLogger()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    def test_storage_dev(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        cfg.init(report_mode=True)
        services.storage = Storage.factory()

        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_storage_invalid(self):
        services.logger.ut_clear()
        cfg = Cfg()
        cfg.cli_set('cfg_path', os.path.join('ut', 'cfg0.json'))
        services.cfg.cli_set('iuvmode', True)
        cfg.init(report_mode=True)
        services.cfg.storage_type = 'bad_type'
        services.storage = Storage.factory()

        self.assertEqual(1, len(services.logger.lines))
        self.assertEqual('err:abort called: unknown storage type: bad_type', services.logger.lines[0])
