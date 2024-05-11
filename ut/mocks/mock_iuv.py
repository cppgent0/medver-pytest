# -------------------
## Mock the IUV object
class MockIuv:
    # -------------------
    ## initialize
    def __init__(self):
        ## holds list of abort messages gathered during UT
        self.abort_msg = []

    # -------------------
    ## handle IUV print; do not print to stdout
    #
    # @param msg (ignored)
    # @return None
    def print(self, msg):  # print okay
        # uncomment to debug
        # from tools.xplat_utils.utils_logger import UtilsLogger as logger
        # logger.dbg(f'MockIUV: print: {msg}')
        pass

    # -------------------
    ## handle IUV abort.
    # save abort message for UT
    #
    # @param msg  the abort message
    # @return None
    def abort(self, msg):
        self.abort_msg.append(msg)

    # -------------------
    ## UT only; clear abort message(s)
    #
    # @return None
    def ut_clear(self):
        self.abort_msg = []
