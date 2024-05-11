import unittest

from medver_pytest import pth


# -------------------
class TestProtocolNoProtoDutSerialNo(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pth.init()

    # -------------------
    def setUp(self):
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
        pth.iuv.iuv_verify('ERR  abort called: set_dut_serialno(): missing pth.proto.protocol(), exiting',
                           pth.iuv.logger_lines[i], reqids='IUV-014')
        i += 1
        pth.iuv.iuv_verify(i, len(pth.iuv.logger_lines), reqids='IUV-014')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_proto_noproto_dut_serialno(self):
        pth.iuv.clear_logger()

        # missing pth.proto.protocol call
        pth.proto.set_dut_serialno('SN9998')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
