import unittest

from medver_pytest import pth
from medver_pytest.lib import services


# -------------------
class TestLogger(unittest.TestCase):
    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        services.cfg.cli_set('iuvmode', True)
        pth.init_iuv()
        pth.iuv.init_each_test()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # --------------------
    def test_1_logger(self):
        pth.logger.start('stdout start1')
        pth.logger.line('stdout line1')
        pth.logger.ok('stdout ok1')
        pth.logger.warn('stdout warn1')
        pth.logger.err('stdout err1')
        pth.logger.raw('stdout raw1')

        pth.init()
        pth.proto.protocol('tp-0400', 'test the logger')
        pth.proto.step('normal - logger')

        pth.logger.start('start1')
        pth.logger.line('line1')
        pth.logger.ok('ok1')
        pth.logger.warn('warn1')
        pth.logger.err('err1')
        pth.logger.raw('raw1')

        pth.iuv.iuv_verify(6, len(pth.iuv.logger_lines), 'IUV-015')

        pth.term()
        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
