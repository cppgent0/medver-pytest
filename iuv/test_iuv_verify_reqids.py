import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyReqids(unittest.TestCase):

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

        pth.iuv.iuv_verify(0, len(pth.iuv.logger_lines), 'IUV-015')
        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')

    # --------------------
    def test_1_verify_single_reqid(self):
        pth.proto.protocol('tp-0370', 'test verify() reqids')
        pth.proto.step('verify - reqids - single')

        pth.ver.verify(True, reqids='mock-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify({'MOCK-001': 1}, result['reqids'], ['IUV-058'])

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_2_verify_multiple_reqid(self):
        pth.proto.protocol('tp-0371', 'test verify() reqids')
        pth.proto.step('verify - reqids - multiple')

        pth.ver.verify(True, reqids=['mock-001', 'MoCk-002'])

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify({'MOCK-001': 1, 'MOCK-002': 1}, result['reqids'], ['IUV-059'])

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_3_verify_no_reqid(self):
        pth.proto.protocol('tp-0372', 'test verify() reqids')
        pth.proto.step('verify - reqids - no reqids')

        pth.ver.verify(True)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify(None, result['reqids'], ['IUV-059'])

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_4_verify_invalid(self):
        pth.proto.protocol('tp-0373', 'test verify() reqids')
        pth.proto.step('verify - reqids - invalid id')

        pth.ver.verify(True, reqids='MOCK-999')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify({'MOCK-999': 1}, result['reqids'], ['IUV-058'])

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
