import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterUnicode(unittest.TestCase):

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
    def test_1_no_formatting_unicode_fail(self):
        pth.proto.protocol('tp-0180', 'test formatter unicode')
        pth.proto.step('normal - unicode - fail')

        pth.ver.verify_equal('abc', 'cde', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has str format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('abc', result['expected_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-023')
        pth.iuv.iuv_verify('cde', result['actual_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-023')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (str)     : abc', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (str)     : cde', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_unicode_pass(self):
        pth.proto.protocol('tp-0181', 'test formatter unicode')
        pth.proto.step('normal - unicode - pass')

        pth.ver.verify_equal('abc', 'abc', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has str format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('abc', result['expected_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['expected_type'], 'IUV-023')
        pth.iuv.iuv_verify('abc', result['actual_formatted'], 'IUV-023')
        pth.iuv.iuv_verify('str', result['actual_type'], 'IUV-023')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
