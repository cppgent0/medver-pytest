import unittest

from src.medver_pytest import services
from src.medver_pytest.harness import PytestHarness
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtHarness(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    def test_harness_abort(self):
        th = PytestHarness()

        # these have to be done after th.__init__
        services.cfg.iuvmode = True
        services.logger = MockLogger()
        services.logger.ut_clear()
        th.abort()

        self.assertEqual(2, len(services.logger.lines))
        self.assertEqual('err:abort called', services.logger.lines[0])
        self.assertEqual('err:ut: None', services.logger.lines[1])
