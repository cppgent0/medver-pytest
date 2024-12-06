import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyFalse(unittest.TestCase):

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
    def test_1_verify_false_fail(self):
        pth.proto.protocol('tp-0240', 'test verify_false()')
        pth.proto.step('verify_false - fail')

        pth.ver.verify_false(True, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-042', 'IUV-036'])
        pth.iuv.iuv_verify('False', result['expected_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['expected_type'], 'IUV-038')
        pth.iuv.iuv_verify('True', result['actual_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['actual_type'], 'IUV-038')
        pth.iuv.iuv_verify('test_iuv_verify_false', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bool)    : False', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bool)    : True', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_verify_false_pass(self):
        pth.proto.protocol('tp-0241', 'test verify_false()')
        pth.proto.step('verify_false - fail')

        pth.ver.verify_false(False, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], ['IUV-042', 'IUV-021'])
        pth.iuv.iuv_verify('False', result['expected_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['expected_type'], 'IUV-038')
        pth.iuv.iuv_verify('False', result['actual_formatted'], 'IUV-038')
        pth.iuv.iuv_verify('bool', result['actual_type'], 'IUV-038')
        pth.iuv.iuv_verify('test_iuv_verify_false', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
