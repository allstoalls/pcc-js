# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce = False
def fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l191_cb775d94fb_1 = local_t2p_l191_cb775d94fb_1._value if not local_t2p_l191_cb775d94fb_1._state else local_t2p_l191_cb775d94fb_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce = True
    try:
        value_3 = local_t2p_l190_f685e4f0ec_0
        value_4 = local_t2p_l191_cb775d94fb_1
        value_5 = unit_13172fe69da3.fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, value_3, value_4, 3.0, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
