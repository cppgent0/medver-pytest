import unittest

from src.medver_pytest import pth, services


# -------------------
class TestProtocolStepWithComments(unittest.TestCase):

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

        # everything should be saved at this point
        pth.iuv.iuv_verify(False, pth.proto.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.trace.iuv_get_dirty(), 'IUV-013')
        pth.iuv.iuv_verify(False, pth.iuv.svc.summary.iuv_get_dirty(), 'IUV-013')

        pth.iuv.iuv_verify(0, len(pth.iuv.logger_lines), 'IUV-015')
        pth.iuv.iuv_verify(False, pth.iuv.abort_called, 'IUV-014')

        # protocol.json: has 1 entry for tp-0001
        proto = pth.iuv.data.load_protocol()
        protoid = 'TP-0006'

        pth.iuv.iuv_verify(1, len(proto[protoid]['steps']), 'IUV-013')

        stepno = 0
        step = proto[protoid]['steps'][stepno]
        pth.iuv.iuv_verify('step1', step['desc'], 'IUV-013')
        pth.iuv.iuv_verify(True, 'dts' in step, 'IUV-013')
        pth.iuv.iuv_verify(['comment1'], step['comments'], 'IUV-013')
        pth.iuv.iuv_verify([], step['results'], 'IUV-013')

        stepno += 1
        pth.iuv.iuv_verify(stepno, len(proto[protoid]['steps']), 'IUV-013')

        # ensure trace is empty
        j = pth.iuv.data.load_trace()
        pth.iuv.iuv_verify({}, j, 'IUV-013')

        # ensure summary is empty (no verify() calls)
        j = pth.iuv.data.load_summary()
        pth.iuv.iuv_verify({'reqids': {}, 'protoids': {}}, j, 'IUV-013')

    # --------------------
    def test_proto_step_with_comments(self):
        pth.proto.protocol('tp-0006', 'iuv: test comment')
        act_proto = pth.proto.iuv_get_protocol()

        # add a step
        pth.proto.step('step1')

        # add a comment
        pth.proto.comment('comment1')

        # check comment has been added
        pth.iuv.iuv_verify(1, len(act_proto['steps']), 'IUV-012')

        step = act_proto['steps'][0]

        # check step1 comment is correct
        pth.iuv.iuv_verify(1, len(step['comments']), 'IUV-011')

        pth.iuv.iuv_verify(0, len(pth.iuv.stdout_lines), 'IUV-061')
