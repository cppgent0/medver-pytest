import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterDict(unittest.TestCase):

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
        pth.term()

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pth.term()

        pth.iuv.iuv_verify(0, len(pth.iuv.logger_lines), 'IUV-015')
        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')

    # --------------------
    def test_1_no_formatting_dict_fail(self):
        pth.proto.protocol('tp-0130', 'test the formatter with no formatting')
        pth.proto.step('normal - dict - fail')

        pth.ver.verify_equal({'test': 1}, {'test': 3}, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has dict format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify(str({'test': 1}), result['expected_formatted'], 'IUV-026')
        pth.iuv.iuv_verify('dict', result['expected_type'], 'IUV-026')
        pth.iuv.iuv_verify(str({'test': 3}), result['actual_formatted'], 'IUV-026')
        pth.iuv.iuv_verify('dict', result['actual_type'], 'IUV-026')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (dict)    : {\'test\': 1}', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (dict)    : {\'test\': 3}', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_dict_pass(self):
        pth.proto.protocol('tp-0131', 'test the formatter with no formatting')
        pth.proto.step('normal - dict - pass')

        pth.ver.verify_equal({'test': 1}, {'test': 1}, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has dict format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify(str({'test': 1}), result['expected_formatted'], 'IUV-026')
        pth.iuv.iuv_verify('dict', result['expected_type'], 'IUV-026')
        pth.iuv.iuv_verify(str({'test': 1}), result['actual_formatted'], 'IUV-026')
        pth.iuv.iuv_verify('dict', result['actual_type'], 'IUV-026')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
