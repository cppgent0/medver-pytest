import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyLe(unittest.TestCase):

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
    def test_1_verify_le_fail(self):
        pth.proto.protocol('tp-0290', 'test verify_le fail')
        pth.proto.step('verify_le - fail')

        pth.ver.verify_le(4, 3, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-047', 'IUV-036'])
        pth.iuv.iuv_verify('less than or equal to 3', result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(4), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_le', result['location'][0:18], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : less than or equal to 3', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 4', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_le_pass(self):
        pth.proto.protocol('tp-0291', 'test verify_le pass')
        pth.proto.step('verify_le - pass')

        pth.ver.verify_le(3, 3, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-047', 'IUV-021'])
        pth.iuv.iuv_verify('less than or equal to 3', result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(3), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_le', result['location'][0:18], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
