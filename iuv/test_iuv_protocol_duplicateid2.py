import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolDuplicateId(unittest.TestCase):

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
        pth.iuv.iuv_verify(False, pth.iuv.abort_called, reqids='IUV-014')

        # no log lines
        # it does not fail here; it fails when the summary report is generated
        pth.iuv.iuv_verify(0, len(pth.iuv.logger_lines), reqids='IUV-014')

    # --------------------
    def test_proto_duplicateid2(self):
        pth.iuv.clear_logger()

        # the other duplicate for TP-0009 is in test_uiv_protocol_duplicateid.py
        # it has to have a step
        pth.proto.protocol('TP-0009', 'check duplicate protocol-id2')
        pth.proto.step('step1')
        pth.ver.verify(True, 'MOCK-002')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
