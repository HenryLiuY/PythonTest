class IterSelfDef:
    def __iter__(self):
        self.index = 1
        return self

    def __next__(self):
        if self.index <= 6:
            x = self.index
            self.index += 1
            return x
        else:
            raise StopIteration