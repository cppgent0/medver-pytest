import inspect


# -------------------
## Mocks the Logger object
class MockLogger:
    # -------------------
    ## initialize
    def __init__(self):
        ## holds list of log lines gathered during UT
        self.lines = []

    # -------------------
    ## mocks log.start()
    #
    # @param msg  the line to save
    # @return None
    def start(self, msg):
        self.lines.append(f'{inspect.stack()[0][3]}:{msg}')

    # -------------------
    ## mocks log.line()
    #
    # @param msg  the line to save
    # @return None
    def line(self, msg):
        self.lines.append(f'{inspect.stack()[0][3]}:{msg}')

    # -------------------
    ## mocks log.warn()
    #
    # @param msg  the line to save
    # @return None
    def warn(self, msg):
        self.lines.append(f'{inspect.stack()[0][3]}:{msg}')

    # -------------------
    ## mocks log.err()
    #
    # @param msg  the line to save
    # @return None
    def err(self, msg):
        self.lines.append(f'{inspect.stack()[0][3]}:{msg}')

    # -------------------
    ## UT only; clear log lines
    #
    # @return None
    def ut_clear(self):
        self.lines = []
