"""Windows locking for the byte at offset zero of BlenderLore's dedicated lock files."""

import errno
import msvcrt
import os
import time

LOCK_SH, LOCK_EX, LOCK_NB, LOCK_UN = 1, 2, 4, 8


def flock(fd, operation):
    fd = fd if isinstance(fd, int) else fd.fileno()
    os.lseek(fd, 0, os.SEEK_SET)
    if operation & LOCK_UN:
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
        return
    while True:
        try:
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            return
        except OSError as exc:
            if exc.errno not in {errno.EACCES, errno.EDEADLK}:
                raise
            if operation & LOCK_NB:
                raise BlockingIOError(errno.EAGAIN, "Lock held") from exc
            time.sleep(0.1)
