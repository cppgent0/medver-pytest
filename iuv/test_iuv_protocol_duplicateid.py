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
        pth.iuv.iuv_verify(True, pth.iuv.abort_called, reqids='IUV-014')

        pth.iuv.iuv_verify(4, len(pth.iuv.logger_lines), reqids='IUV-014')
        i = 0
        pth.iuv.iuv_verify('ERR  TP-0008 protocol id is already in use:',
                           pth.iuv.logger_lines[i],
                           reqids='IUV-014')
        i += 1
        pth.iuv.iuv_verify('ERR     location: test_iuv_protocol_duplicateid.py',
                           pth.iuv.logger_lines[i][:50],
                           reqids='IUV-014')
        i += 1
        pth.iuv.iuv_verify('ERR     previous: test_iuv_protocol_duplicateid.py',
                           pth.iuv.logger_lines[i][:50],
                           reqids='IUV-014')
        i += 1
        pth.iuv.iuv_verify('ERR  abort called', pth.iuv.logger_lines[i], reqids='IUV-014')

        i += 1
        pth.iuv.iuv_verify(i, len(pth.iuv.logger_lines), reqids='IUV-014')

    # --------------------
    def test_proto_duplicateid(self):
        pth.iuv.clear_logger()

        # the other duplicate for TP-0009 is in test_uiv_protocol_duplicateid2.py
        # this must come first so that it is set and saved ok
        # it has to have a step
        pth.proto.protocol('TP-0009', 'check duplicate protocol-id2')
        pth.proto.step('step1')
        pth.ver.verify(True, 'MOCK-001')

        pth.proto.protocol('TP-0008', 'check initial protocol-id')

        pth.proto.protocol('TP-0008', 'check duplicate protocol-id')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
