import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyNotEqual(unittest.TestCase):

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
    def test_1_verify_not_equal_fail(self):
        pth.proto.protocol('tp-0320', 'test verify_not_equal fail')
        pth.proto.step('verify_not_equal - fail')

        pth.ver.verify_not_equal(0x40, 0x40, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-041', 'IUV-036'])
        pth.iuv.iuv_verify(f'not {str(0x40)}', result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(0x40), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_not_equal', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : not 64', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 64', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_not_equal_pass(self):
        pth.proto.protocol('tp-0321', 'test verify_not_equal pass')
        pth.proto.step('verify_not_equal - pass')

        pth.ver.verify_not_equal(0x40, 0x41, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-041', 'IUV-021'])
        pth.iuv.iuv_verify(f'not {str(0x40)}', result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(0x41), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_not_equal', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
