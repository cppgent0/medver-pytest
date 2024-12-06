import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterInt(unittest.TestCase):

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
    def test_1_no_formatting_int_fail(self):
        pth.proto.protocol('tp-0150', 'test the formatter with no formatting')
        pth.proto.step('normal - int - fail')

        pth.ver.verify_equal(0x20, 0x21, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify(str(32), result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(33), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : 32', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 33', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_int_pass(self):
        pth.proto.protocol('tp-0151', 'test the formatter with no formatting')
        pth.proto.step('normal - int - pass')

        pth.ver.verify_equal(0x20, 0x20, reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has int format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify(str(32), result['expected_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-020')
        pth.iuv.iuv_verify(str(32), result['actual_formatted'], 'IUV-020')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-020')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_2_as_hex_int_fail(self):
        pth.proto.protocol('tp-0152', 'test the formatter with default hex')
        pth.proto.step('as_hex - int - fail')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True  # uses 08X format

        pth.ver.verify_equal(0x21, 0xABCDE, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has default hex format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('0x00000021', result['expected_formatted'], 'IUV-029')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-029')
        pth.iuv.iuv_verify('0x000ABCDE', result['actual_formatted'], 'IUV-029')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-029')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : 0x00000021', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 0x000ABCDE', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_2_as_hex_int_pass(self):
        pth.proto.protocol('tp-0153', 'test the formatter with default hex')
        pth.proto.step('as_hex - int - pass')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True  # uses 08X format

        pth.ver.verify_equal(0x21, 0x21, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format; actual is "same"
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('0x00000021', result['expected_formatted'], 'IUV-029')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-029')
        pth.iuv.iuv_verify('0x00000021', result['actual_formatted'], 'IUV-029')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-029')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_3_format_specified_int_fail(self):
        pth.proto.protocol('tp-0154', 'test the formatter with hex format passed in')
        pth.proto.step('formatter with hex string - fail')

        fmt = pth.ver.get_formatter()
        fmt.format = '0x%02X'

        pth.ver.verify_equal(0x22, 0x0, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has given format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('0x22', result['expected_formatted'], 'IUV-033')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-033')
        pth.iuv.iuv_verify('0x00', result['actual_formatted'], 'IUV-033')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-033')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(False, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify('0x%02X', formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (int)     : 0x22', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (int)     : 0x00', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_3_format_specified_int_pass(self):
        pth.proto.protocol('tp-0155', 'test the formatter with hex format passed in')
        pth.proto.step('formatter with hex string - pass')

        fmt = pth.ver.get_formatter()
        fmt.format = '0x%02X'

        pth.ver.verify_equal(0x22, 0x22, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format; actual is "same"
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('0x22', result['expected_formatted'], 'IUV-033')
        pth.iuv.iuv_verify('int', result['expected_type'], 'IUV-033')
        pth.iuv.iuv_verify('0x22', result['actual_formatted'], 'IUV-033')
        pth.iuv.iuv_verify('int', result['actual_type'], 'IUV-033')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(False, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify('0x%02X', formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
