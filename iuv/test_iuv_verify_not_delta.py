import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyNotDelta(unittest.TestCase):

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
    def test_1_verify_not_delta_fail(self):
        pth.proto.protocol('tp-0310', 'test verify_not_delta fail')
        pth.proto.step('verify_not_delta - fail')

        # outside of 1.0 +/-0.2
        pth.ver.verify_not_delta(1.0, 1.2, 0.2, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-056', 'IUV-036'])
        pth.iuv.iuv_verify('outside 1.0 +/-0.2', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.2), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_not_delta', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (float)   : outside 1.0 +/-0.2', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (float)   : 1.2', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_not_delta_pass(self):
        pth.proto.protocol('tp-0311', 'test verify_not_delta pass')
        pth.proto.step('verify_not_delta - pass')

        # outside of 1.0 +/-0.2
        pth.ver.verify_not_delta(1.0, 1.3, 0.2, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-056', 'IUV-021'])
        pth.iuv.iuv_verify('outside 1.0 +/-0.2', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.3), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_not_delta', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_2_verify_not_delta_pct_fail(self):
        pth.proto.protocol('tp-0312', 'test verify_not_delta_pct fail')
        pth.proto.step('verify_not_delta_pct - fail')

        # 1.09 is not outside 1.0 +/-10%
        pth.ver.verify_not_delta_pct(1.0, 1.09, 10, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-057', 'IUV-036'])
        pth.iuv.iuv_verify('outside 1.0 +/-10%', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.09), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_not_delta', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (float)   : outside 1.0 +/-10%', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (float)   : 1.09', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_2_verify_not_delta_pct_pass(self):
        pth.proto.protocol('tp-0313', 'test verify_not_delta_pct pass')
        pth.proto.step('verify_not_delta_pct - pass')

        # 1.3 is not outside 1.0 +/-20%
        pth.ver.verify_not_delta_pct(1.0, 1.3, 20, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-057', 'IUV-021'])
        pth.iuv.iuv_verify('outside 1.0 +/-20%', result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.3), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')
        pth.iuv.iuv_verify('test_iuv_verify_not_delta', result['location'][0:25], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
