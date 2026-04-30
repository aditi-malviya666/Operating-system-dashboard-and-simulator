import random

class PagingSystem:
    def __init__(self, num_frames=5):
        self.frames = []
        self.num_frames = num_frames

    def access_page(self, page):
        if page in self.frames:
            return "HIT"

        if len(self.frames) < self.num_frames:
            self.frames.append(page)
        else:
            # FIFO replacement
            self.frames.pop(0)
            self.frames.append(page)

        return "MISS"

    def simulate(self):
        page = random.randint(1, 10)
        result = self.access_page(page)
        return page, result, self.frames.copy()