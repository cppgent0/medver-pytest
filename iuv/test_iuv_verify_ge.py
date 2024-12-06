import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyGe(unittest.TestCase):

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
    def test_1_verify_ge_fail(self):
        pth.proto.protocol('tp-0250', 'test verify_ge fail')
        pth.proto.step('verify_ge - fail')

        pth.ver.verify_ge(2, 5, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-045', 'IUV-036'])
        pth.iuv.iuv_verify('greater or equal to 5', result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(2), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_ge', result['location'][0:18], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : greater or equal to 5', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 2', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_ge_pass(self):
        pth.proto.protocol('tp-0251', 'test verify_ge pass')
        pth.proto.step('verify_ge - pass')

        pth.ver.verify_ge(5, 5, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-045', 'IUV-021'])
        pth.iuv.iuv_verify('greater or equal to 5', result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(5), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_ge', result['location'][0:18], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
