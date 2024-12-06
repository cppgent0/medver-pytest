import unittest

from src.medver_pytest import pth, services


# -------------------
class TestVerifyFails(unittest.TestCase):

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
    def test_1_verify_fail(self):
        pth.proto.protocol('tp-0380', 'test verify() fails')
        pth.proto.step('verify - reqids - 1fail')

        # must have unique reqid
        pth.ver.verify(False, reqids='MOCK-003')
        pth.ver.verify(False, reqids='MOCK-003')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], ['IUV-040', 'IUV-036'])
        pth.iuv.iuv_verify(str(True), result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('bool', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(False), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('bool', result['actual_type'], 'IUV-020')
        pth.iuv.iuv_verify('test_iuv_verify_fails', result['location'][0:21], 'IUV-062')

        pth.iuv.iuv_verify(4, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bool)    : True', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bool)    : False', pth.iuv.stdout_lines[1], 'IUV-061')
        pth.iuv.iuv_verify('Expected (bool)    : True', pth.iuv.stdout_lines[2], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bool)    : False', pth.iuv.stdout_lines[3], 'IUV-061')
