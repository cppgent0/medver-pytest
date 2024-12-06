import unittest

from src.medver_pytest import pth, services


# -------------------
class TestFormatterBytes(unittest.TestCase):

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
    def test_1_no_formatting_bytes_fail(self):
        pth.proto.protocol('tp-0120', 'test the formatter with no formatting')
        pth.proto.step('normal - bytearray - fail')

        pth.ver.verify_equal(b'\x01\x02', b'\x01\x03', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has bytes format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify(str(b'\x01\x02'), result['expected_formatted'], 'IUV-027')
        pth.iuv.iuv_verify('bytes', result['expected_type'], 'IUV-027')
        pth.iuv.iuv_verify(str(b'\x01\x03'), result['actual_formatted'], 'IUV-027')
        pth.iuv.iuv_verify('bytes', result['actual_type'], 'IUV-027')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bytes)   : b\'\\x01\\x02\'', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bytes)   : b\'\\x01\\x03\'', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_1_no_formatting_bytes_pass(self):
        pth.proto.protocol('tp-0121', 'test the formatter with no formatting')
        pth.proto.step('normal - bytearray - pass')

        pth.ver.verify_equal(b'\x01\x02', b'\x01\x02', reqids='MOCK-001')

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has bytes format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify(str(b'\x01\x02'), result['expected_formatted'], 'IUV-027')
        pth.iuv.iuv_verify('bytes', result['expected_type'], 'IUV-027')
        pth.iuv.iuv_verify(str(b'\x01\x02'), result['actual_formatted'], 'IUV-027')
        pth.iuv.iuv_verify('bytes', result['actual_type'], 'IUV-027')

        # check formatter is None
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter, 'IUV-022')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')

    # --------------------
    def test_2_as_hex_bytes_fail(self):
        pth.proto.protocol('tp-0122', 'test the formatter with default hex')
        pth.proto.step('as_hex - bytes - fail')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True  # uses 08X format

        bstr1 = b'\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B'
        bstr2 = b'\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0C'
        pth.ver.verify_equal(bstr1, bstr2, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format
        pth.iuv.iuv_verify('FAIL', result['result'], 'IUV-036')
        pth.iuv.iuv_verify('01 02 03 04 05 06 07 08\n09 0A 0B', result['expected_formatted'], 'IUV-031')
        pth.iuv.iuv_verify('bytes', result['expected_type'], 'IUV-031')
        pth.iuv.iuv_verify('01 02 03 04 05 06 07 08\n09 0A 0C', result['actual_formatted'], 'IUV-031')
        pth.iuv.iuv_verify('bytes', result['actual_type'], 'IUV-031')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(2, len(pth.iuv.stdout_lines), 'IUV-061')
        pth.iuv.iuv_verify('Expected (bytes)   : 01 02 03 04 05 06 07 08\n09 0A 0B', pth.iuv.stdout_lines[0], 'IUV-061')
        pth.iuv.iuv_verify('Actual   (bytes)   : 01 02 03 04 05 06 07 08\n09 0A 0C', pth.iuv.stdout_lines[1], 'IUV-061')

    # --------------------
    def test_2_as_hex_bytes_pass(self):
        pth.proto.protocol('tp-0123', 'test the formatter with default hex')
        pth.proto.step('as_hex - bytes - pass')

        fmt = pth.ver.get_formatter()
        fmt.as_hex = True  # uses 08X format

        bstr = b'\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B'
        pth.ver.verify_equal(bstr, bstr, reqids='MOCK-001', formatter=fmt)

        act_proto = pth.proto.iuv_get_protocol()
        step = act_proto['steps'][0]
        result = step['results'][0]

        # check result has hex format
        pth.iuv.iuv_verify('PASS', result['result'], 'IUV-021')
        pth.iuv.iuv_verify('01 02 03 04 05 06 07 08\n09 0A 0B', result['expected_formatted'], 'IUV-031')
        pth.iuv.iuv_verify('bytes', result['expected_type'], 'IUV-031')
        pth.iuv.iuv_verify('01 02 03 04 05 06 07 08\n09 0A 0B', result['actual_formatted'], 'IUV-031')
        pth.iuv.iuv_verify('bytes', result['actual_type'], 'IUV-031')

        # check formatter info
        formatter = result['formatter']
        pth.iuv.iuv_verify(None, formatter['actual_tag'], 'IUV-030')
        pth.iuv.iuv_verify(True, formatter['as_hex'], 'IUV-030')
        pth.iuv.iuv_verify(None, formatter['format'], 'IUV-030')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
