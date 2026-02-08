class ProcessingStrategy:
    def process(self, data):
        raise NotImplementedError

class FastStrategy(ProcessingStrategy):
    def process(self, data):
        return data.upper()
