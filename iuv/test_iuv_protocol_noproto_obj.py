import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolNoProtoObj(unittest.TestCase):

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
        pth.iuv.iuv_verify('ERR  abort called: add_objective(): missing pth.proto.protocol(), exiting',
                           pth.iuv.logger_lines[i], reqids='IUV-014')
        i += 1
        pth.iuv.iuv_verify(i, len(pth.iuv.logger_lines), reqids='IUV-014')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_proto_noproto_objective(self):
        pth.iuv.clear_logger()

        # no protocol so check that protocol object is empty
        act_proto = pth.proto.iuv_get_protocol()
        pth.iuv.iuv_verify(None, act_proto, reqids='IUV-001')

        # missing pth.proto.protocol call
        pth.proto.add_objective('obj1')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
