class Queue:
    """Jobs in arrival order."""

    def __init__(self, limit):
        self.limit = limit
        self.jobs = []

    def push(self, job):
        if len(self.jobs) >= self.limit:
            return False
        self.jobs.append(job)
        return True

    def pop(self):
        if not self.jobs:
            return None
        return self.jobs.pop(0)

    def clear(self):
        dropped = len(self.jobs)
        self.jobs = []
        return dropped
