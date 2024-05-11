import unittest

from medver_pytest.lib import services
from medver_pytest.lib.verifier import Verifier
from tools.xplat_utils.utils_logger import UtilsLogger as logger
from ut.mocks.mock_iuv import MockIuv
from ut.mocks.mock_protocol import MockProtocol


# -------------------
class TestUtVerifyDeltaPct(unittest.TestCase):

    # --------------------
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    def setUp(self):
        logger.line('')
        _ = MockProtocol()
        services.cfg.iuvmode = True
        services.harness.iuv = MockIuv()
        self.ver = Verifier()

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pass

    # --------------------
    def test_verify_delta_pct_pos(self):
        # +20%
        self._runit(100, 100, 20, 'PASS')
        self._runit(100, 120, 20, 'PASS')
        self._runit(100, 120.0001, 20, 'FAIL')

        # -20%
        self._runit(100, 80, 20, 'PASS')
        self._runit(100, 80, 20, 'PASS')
        self._runit(100, 79.9999, 20, 'FAIL')

    # --------------------
    def test_verify_not_delta_pct_pos(self):
        # +20%
        self._runit_not(100, 100, 20, 'FAIL')
        self._runit_not(100, 120, 20, 'FAIL')
        self._runit_not(100, 120.0001, 20, 'PASS')

        # -20%
        self._runit_not(100, 80, 20, 'FAIL')
        self._runit_not(100, 80, 20, 'FAIL')
        self._runit_not(100, 79.9999, 20, 'PASS')

    # --------------------
    def test_verify_delta_pct_neg(self):
        # +20%
        self._runit(-100, -80, 20, 'PASS')
        self._runit(-100, -80, 20, 'PASS')
        self._runit(-100, -79.9999, 20, 'FAIL')

        # -20%
        self._runit(-100, -100, 20, 'PASS')
        self._runit(-100, -120, 20, 'PASS')
        self._runit(-100, -120.0001, 20, 'FAIL')

    # --------------------
    def test_verify_not_delta_pct_neg(self):
        # +20%
        self._runit_not(-100, -80, 20, 'FAIL')
        self._runit_not(-100, -80, 20, 'FAIL')
        self._runit_not(-100, -79.9999, 20, 'PASS')

        # -20%
        self._runit_not(-100, -100, 20, 'FAIL')
        self._runit_not(-100, -120, 20, 'FAIL')
        self._runit_not(-100, -120.0001, 20, 'PASS')

    # --------------------
    def test_verify_delta_pct_zero(self):
        # 0% tolerance converts to assert_equal

        # +ve
        self._runit(100, 100, 0, 'PASS')
        self._runit(100, 99.0001, 0, 'FAIL')
        self._runit(100, 100.0001, 0, 'FAIL')

        # -ve
        self._runit(-100, -100, 0, 'PASS')
        self._runit(-100, -99.0001, 0, 'FAIL')
        self._runit(-100, -100.0001, 0, 'FAIL')

    # --------------------
    def test_verify_not_delta_pct_zero(self):
        # 0% tolerance converts to assert_not_equal

        # +ve
        self._runit_not(100, 100, 0, 'FAIL')
        self._runit_not(100, 99.0001, 0, 'PASS')
        self._runit_not(100, 100.0001, 0, 'PASS')

        # -ve
        self._runit_not(-100, -100, 0, 'FAIL')
        self._runit_not(-100, -99.0001, 0, 'PASS')
        self._runit_not(-100, -100.0001, 0, 'PASS')

    # -------------------
    def test_verify_delta_pct_invalid(self):
        services.proto.ut_clear()

        # invalid types are handled by python, examples:
        # self.ver.verify_delta_pct('abc', 22, 10)
        # self.ver.verify_delta_pct(22, 'abc', 10)
        # self.ver.verify_delta_pct(22, 20, 'abc')

        # rel_tolerance should not be negative
        services.proto.ut_clear()
        services.harness.iuv.ut_clear()
        self.ver.verify_delta_pct(22, 20, -10)
        self.assertEqual(0, len(services.proto.ut_results))
        msg = services.harness.iuv.abort_msg[0]
        self.assertTrue(msg.startswith('abort called: invalid rel_tolerance, must be >= 0;'))

        # rel_tolerance should not be negative
        services.proto.ut_clear()
        services.harness.iuv.ut_clear()
        self.ver.verify_not_delta_pct(22, 20, -10)
        self.assertEqual(0, len(services.proto.ut_results))
        msg = services.harness.iuv.abort_msg[0]
        self.assertTrue(msg.startswith('abort called: invalid rel_tolerance, must be >= 0;'))

    # -------------------
    def _runit(self, expected, actual, rel_tolerance, exp_result):
        self._runit_fn(self.ver.verify_delta_pct, expected, actual, rel_tolerance, exp_result)

    # -------------------
    def _runit_not(self, expected, actual, rel_tolerance, exp_result):
        self._runit_fn(self.ver.verify_not_delta_pct, expected, actual, rel_tolerance, exp_result)

    # -------------------
    def _runit_fn(self, fn, expected, actual, rel_tolerance, exp_result):
        services.proto.ut_clear()

        # uncomment to debug
        # val1 = abs(actual - expected)
        # val2 = abs((rel_tolerance / 100.0) * expected)
        # ok = val1 <= val2
        # logger.dbg(f'{str(fn.__name__): <23} {str(ok): <5} {exp_result: <4} {val1: >4} {val2: >4}')
        fn(expected, actual, rel_tolerance)

        self.assertEqual(1, len(services.proto.ut_results))
        rs = services.proto.ut_results[0]
        self.assertEqual(exp_result, rs.result)
