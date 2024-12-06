import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyNotIn(unittest.TestCase):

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
    def test_1_verify_not_in_fail(self):
        pth.proto.protocol('tp-0330', 'test verify_not_in fail')
        pth.proto.step('verify_not_in - fail')

        pth.ver.verify_not_in(1, [1, 2, 3], reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-050', 'IUV-036'])
        pth.iuv.iuv_verify('not in [1, 2, 3]', result['expected_formatted'], 'IUV-025')
        pth.iuv.iuv_verify('list', result['expected_type'], 'IUV-025')
        pth.iuv.iuv_verify(str(1), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_not_in', result['location'][0:22], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (list)    : not in [1, 2, 3]', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 1', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_not_in_pass(self):
        pth.proto.protocol('tp-0331', 'test verify_not_in pass')
        pth.proto.step('verify_not_in - pass')

        pth.ver.verify_not_in(5, [1, 2, 3], reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-050', 'IUV-021'])
        pth.iuv.iuv_verify('not in [1, 2, 3]', result['expected_formatted'], 'IUV-025')
        pth.iuv.iuv_verify('list', result['expected_type'], 'IUV-025')
        pth.iuv.iuv_verify(str(5), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_not_in', result['location'][0:22], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
