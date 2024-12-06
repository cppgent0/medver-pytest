import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolNoStepVerify(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        services.cfg.cli_set('iuvmode', True)
        pth.init()
        pth.iuv.init_each_test()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pth.term()

        # testcase was aborted; shows as a "SKIPPED" in the pytest output
        pth.iuv.iuv_verify(True, pth.iuv.abort_called, reqids='IUV-014')

        pth.iuv.iuv_verify(1, len(pth.iuv.logger_lines), reqids='IUV-014')
        i = 0
        pth.iuv.iuv_verify('ERR  abort called: add_result(): missing pth.proto.step(), exiting',
                           pth.iuv.logger_lines[i], reqids='IUV-014')
        i += 1
        pth.iuv.iuv_verify(i, len(pth.iuv.logger_lines), reqids='IUV-014')

    # --------------------
    def test_proto_nostep_verify(self):
        pth.iuv.clear_logger()

        pth.proto.protocol('TP-0005', 'check verify() without a step')

        # missing pth.proto.step call
        pth.ver.verify(1, 1)

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
