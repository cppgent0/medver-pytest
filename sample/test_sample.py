import unittest

import pytest

from iuv.nested1.helper_nested3 import Nested3Helper
from medver_pytest import pth


# -------------------
## holds sample medver-pytest verification tests
class TestSample(unittest.TestCase):

    # --------------------
    ## run once per invocation of the test suite
    @classmethod
    def setUpClass(cls):
        pth.init()

    # -------------------
    ## run once at the start of each unit test
    def setUp(self):
        pass

    # -------------------
    ## run once at the end of each unit test
    def tearDown(self):
        pass

    # --------------------
    ## run once at the end of the test suite
    @classmethod
    def tearDownClass(cls):
        pth.term()

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_0(self):
        # declare a new protcol id and it's description
        pth.proto.protocol('tp-000', 'basic pass/fail tests')
        pth.proto.set_dut_serialno('sn-0123')

        pth.proto.step('try checks with no failures')
        pth.ver.verify_equal(1, 1, reqids='SRS-002')
        pth.ver.verify_equal(1, 1, reqids='SRS-003')
        pth.proto.comment('should be 0 failures and 2 passes')

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_1_fails(self):
        # declare a new protcol id and it's description
        pth.proto.protocol('tp-001x', 'test an empty protocol')

        # declare a new protcol id and it's description
        pth.proto.protocol('tp-001', 'test the init function')
        pth.proto.set_dut_serialno('sn-0123')
        # revision info set below

        pth.proto.add_objective('Verify safety requirements are met')
        pth.proto.add_objective('Verify other requirements are met')
        pth.proto.add_precondition('Device is assembled')
        pth.proto.add_precondition('Device has software version under test loaded')

        # declare some setup steps
        pth.proto.step('setup some stuff1')
        x = 1
        pth.proto.step('setup more stuff2')
        y = x
        self.assertEqual(x, y)

        pth.proto.step('verify1 everything is equal')
        # do a verification against a requirement
        pth.ver.verify_equal(x, y, reqids='SRS-001')
        pth.ver.verify_equal(x, 1, reqids='SRS-001')
        # since all verifys passed, this step's result is PASS

        pth.proto.step('verify2')
        pth.ver.verify_equal(x, 1.3, reqids='SRS-002')
        pth.ver.verify(True, reqids='SRS-002')
        pth.ver.verify(True, reqids='SRS-002')
        # since one verify failed, this step's result is FAIL

        pth.proto.step('verify3')
        pth.ver.verify_true(True, reqids='SRS-003')
        pth.ver.verify(True, reqids='SRS-003')
        pth.ver.verify_false(False, reqids='SRS-003')
        pth.ver.verify_false(True, reqids='SRS-003')
        # since one verify failed, this step's result is FAIL
        pth.proto.comment('should be 2 failures and 1 passes')

    # --------------------
    # @pytest.mark.skip(reason='skip')
    @pytest.mark.smoketest1
    def test_2(self):
        pth.proto.protocol('tp-002', 'test the init2')

        pth.proto.step('verify1 everything is equal')
        pth.ver.verify_equal(1, 1, reqids='SRS-001')
        # note: this is the second time this requirement is verified
        pth.proto.comment('should be 0 failures and 1 pass')

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_3(self):
        pth.proto.protocol('tp-003', 'test the init3')

        pth.proto.step('verify1 everything is equal')
        pth.ver.verify_equal(1, 1, reqids='SRS-004')
        pth.proto.comment('should be 0 failures and 1 pass')

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_4_fails(self):
        pth.proto.protocol('tp-004', 'test the init3')

        pth.proto.step('verify1 everything is equal')
        pth.ver.verify_is_none(self._callback, reqids='SRS-004')
        pth.ver.verify_not_none(self._callback, reqids='SRS-004')
        pth.proto.comment('should be 1 failure and 1 pass')

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_5_fails(self):
        pth.proto.protocol('tp-005', 'test nested')

        pth.proto.step('call to a nested test case')
        helper3 = Nested3Helper()
        helper3.test_fail(pth)
        pth.proto.comment('should be 1 failure and 0 pass')

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_6_fails(self):
        pth.proto.protocol('tp-006', 'test abort')

        pth.proto.step('call verify delta with negative tolerance')
        pth.ver.verify_delta_pct(22, 20, -10)
        pth.proto.comment('should be an abort')

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_7_manual(self):
        pth.proto.protocol('tp-007', 'test manual step')

        pth.proto.step('before manual steps')
        pth.ver.verify_true(True)

        # successful action step
        long_line = 'words ' * 10
        extra_lines = ''.join(f'\nline{i}' for i in range(10))
        pth.proto.step_manual_action(f'press Done to indicate it was done\n{long_line}\n{extra_lines}')

        # failed action step
        pth.proto.step_manual_action('enter "no can do" for the reason,\n'
                                     'press Can\'t Do to indicate it can not be completed')

        pth.proto.step('after manual steps')
        pth.ver.verify_true(True)

    # --------------------
    # @pytest.mark.skip(reason='skip')
    def test_8_manual(self):
        pth.proto.protocol('tp-008', 'test manual verification')

        pth.proto.step('before manual steps')
        pth.ver.verify_true(True)

        # manual verify PASS
        actual = pth.ver.manual_verify('enter "passed"; press Pass', '"passed" was entered')
        pth.ver.verify_equal(actual, 'passed')

        # manual verify FAIL
        actual = pth.ver.manual_verify('enter "failed"; press Fail', '"passed" was entered')
        pth.ver.verify_equal(actual, 'failed')

        pth.proto.step('after manual steps')
        pth.ver.verify_true(True)

    # --------------------
    ## empty callback with no return value
    #
    # @return None
    def _callback(self):
        pass
