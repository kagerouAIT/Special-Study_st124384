"""Helper that runs auto_arima in a separate process and stops it after a timeout.

Used by Special_course_v2.1_EN.ipynb for the order selection.

signal.alarm is not available on Windows, so auto_arima runs in a separate process
(multiprocessing, spawn) and is stopped when it takes too long. The spawn method pickles
the target function by its module reference, so this function must be in a separate .py
module, not in the Jupyter notebook.
"""
import multiprocessing as mp
import queue as queue_module

import pmdarima as pm


def _worker(queue, y, X, kwargs):
    try:
        model = pm.auto_arima(y, X=X, **kwargs)
        queue.put(('ok', model))
    except Exception as e:  # noqa: BLE001
        queue.put(('error', repr(e)))


def auto_arima_with_timeout(y, X=None, timeout=600, **kwargs):
    """Run auto_arima, and stop it after `timeout` seconds.

    Returns: (model_or_None, status). status is 'ok', 'timeout' or 'error: ...'.

    Note: call queue.get() before join(). A fitted model is large when pickled, and the
    child process cannot exit until the feeder thread of the pipe has flushed it. If join()
    is called first, the parent waits for the child to exit while the child waits for the
    queue to be read, and both hang (this happened on the original machine).
    """
    ctx = mp.get_context('spawn')
    queue = ctx.Queue()
    proc = ctx.Process(target=_worker, args=(queue, y, X, kwargs))
    proc.start()
    try:
        status, result = queue.get(timeout=timeout)
    except queue_module.Empty:
        if proc.is_alive():
            proc.terminate()
        proc.join()
        return None, 'timeout'

    proc.join(5)
    if proc.is_alive():
        proc.terminate()
        proc.join()

    if status == 'ok':
        return result, 'ok'
    return None, f'error: {result}'
