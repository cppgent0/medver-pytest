import unittest

from src.medver_pytest import services
from src.medver_pytest.result_formatter import ResultFormatter
from src.medver_pytest.result_summary import ResultSummary
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_logger import MockLogger


# -------------------
class TestUtResultSummary(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')
        services.logger = MockLogger()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    def test_result_summary_suffix(self):
        rs = ResultSummary()
        rs.format_expected(22, prefix=None, suffix=' is good')

        self.assertEqual('22 is good', rs.expected_formatted)
        self.assertEqual('int', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_default_formatter(self):
        fmt = ResultFormatter()

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected(22, prefix=None, suffix=' is good')

        self.assertEqual('22 is good', rs.expected_formatted)
        self.assertEqual('int', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_as_hex_on_int(self):
        fmt = ResultFormatter()
        fmt.as_hex = True

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected(22, prefix='this ', suffix=' is good')

        self.assertEqual('this 0x00000016 is good', rs.expected_formatted)
        self.assertEqual('int', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_as_hex_on_str(self):
        fmt = ResultFormatter()
        fmt.as_hex = True

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected('ab', prefix='this ', suffix=' is good')

        self.assertEqual('this 61 62 is good', rs.expected_formatted)
        self.assertEqual('str', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_as_hex_on_2bytes(self):
        fmt = ResultFormatter()
        fmt.as_hex = True

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected(b'\x01\x02', prefix='this ', suffix=' is good')

        self.assertEqual('this 01 02 is good', rs.expected_formatted)
        self.assertEqual('bytes', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_as_hex_on_8bytes(self):
        fmt = ResultFormatter()
        fmt.as_hex = True

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected(b'\x01\x02\x03\x04\x05\x06\x07\x08\x09', prefix='this ', suffix=' is good')

        self.assertEqual('this 01 02 03 04 05 06 07 08\n09 is good', rs.expected_formatted)
        self.assertEqual('bytes', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_as_hex_on_bytearray(self):
        fmt = ResultFormatter()
        fmt.as_hex = True

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected(bytearray([1, 2, 3, 4, 5, 6, 7, 8, 9]), prefix='this ', suffix=' is good')

        self.assertEqual('this 01 02 03 04 05 06 07 08\n09 is good', rs.expected_formatted)
        self.assertEqual('bytearray', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_as_hex_on_float(self):
        fmt = ResultFormatter()
        fmt.as_hex = True

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected(1.23, prefix='this ', suffix=' is good')

        # should convert float to string
        self.assertEqual('this 1.23 is good', rs.expected_formatted)
        self.assertEqual('float', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))

    # -------------------
    def test_result_summary_as_hex_on_unicode(self):
        fmt = ResultFormatter()
        fmt.as_hex = True

        rs = ResultSummary()
        rs.formatter = fmt
        rs.format_expected('á' + 'bc', prefix='this ', suffix=' is good')

        self.assertEqual('this C3 A1 62 63 is good', rs.expected_formatted)
        self.assertEqual('str', rs.expected_type)
        self.assertEqual(0, len(services.logger.lines))
