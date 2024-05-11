# --------------------
# used to test location of calls when using nested calls to pth.ver.verify*()
class Nested1Helper:
    # --------------------
    def test_pass(self, pth):
        pth.ver.verify_true(True, reqids='MOCK-001')

    # --------------------
    def test_fail(self, pth):
        pth.ver.verify_true(False, reqids='MOCK-001')
