import logging

logger = logging.getLogger(__name__)


def step_0(job):
    job.count += 0
    return job


def step_1(job):
    job.count += 1
    return job


def step_2(job):
    job.count += 2
    return job


def step_3(job):
    job.count += 3
    return job


def step_4(job):
    job.count += 4
    return job


def step_5(job):
    job.count += 5
    job.notify()
    job.log(5)
    return job


def step_6(job):
    job.count += 6
    return job


def step_7(job):
    job.count += 7
    return job


