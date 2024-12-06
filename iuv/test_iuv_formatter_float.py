import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterFloat(unittest.TestCase):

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
    def test_1_no_formatting_float_fail(self):
        pth.proto.protocol('tp-0140', 'test the formatter with no formatting')
        pth.proto.step('normal - str - fail')

        pth.ver.verify_equal(1.3, 1.31, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has float format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify(str(1.3), result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.31), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (float)   : 1.3', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (float)   : 1.31', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_float_pass(self):
        pth.proto.protocol('tp-0141', 'test the formatter with no formatting')
        pth.proto.step('normal - str - pass')

        pth.ver.verify_equal(1.3, 1.3, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has float format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify(str(1.3), result['expected_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-024')
        pth.iuv.iuv_verify(str(1.3), result['actual_formatted'], 'IUV-024')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-024')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_3_format_specified_float_fail(self):
        pth.proto.protocol('tp-0142', 'test the formatter with hex format passed in')
        pth.proto.step('formatter with hex string - fail')

        fmt = pth.ver.get_formatter()
        fmt.format = '%8.2f'

        pth.ver.verify_equal(1.234, 1.235, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has given format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('    1.23', result['expected_formatted'], 'IUV-034')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-034')
        pth.iuv.iuv_verify('    1.24', result['actual_formatted'], 'IUV-034')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-034')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(False, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify('%8.2f', formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (float)   :     1.23', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (float)   :     1.24', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_3_format_specified_float_pass(self):
        pth.proto.protocol('tp-0143', 'test the formatter with hex format passed in')
        pth.proto.step('formatter with hex string - pass')

        fmt = pth.ver.get_formatter()
        fmt.format = '%8.2f'

        pth.ver.verify_equal(1.234, 1.234, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has given format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('    1.23', result['expected_formatted'], 'IUV-034')
        pth.iuv.iuv_verify('float', result['expected_type'], 'IUV-034')
        pth.iuv.iuv_verify('    1.23', result['actual_formatted'], 'IUV-034')
        pth.iuv.iuv_verify('float', result['actual_type'], 'IUV-034')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(False, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify('%8.2f', formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
