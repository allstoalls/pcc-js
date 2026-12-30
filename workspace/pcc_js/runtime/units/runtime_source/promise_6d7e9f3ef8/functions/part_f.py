# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c = False
def fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_0 = local_t2p_l158_d72a5b5a82_0._value if not local_t2p_l158_d72a5b5a82_0._state else local_t2p_l158_d72a5b5a82_0.get()
        local_t2p_l159_6525af1b89_1 = local_t2p_l159_6525af1b89_1._value if not local_t2p_l159_6525af1b89_1._state else local_t2p_l159_6525af1b89_1.get()
    global _linked_fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l160_dba3228c45_3 = value_3
        value_5 = local_t2p_l160_dba3228c45_3
        value_6 = local_t2p_l159_6525af1b89_1
        if value_6:
            value_7 = "rejected"
        else:
            value_7 = "fulfilled"
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, "status", value_9, True)
        value_11 = local_t2p_l160_dba3228c45_3
        value_12 = local_t2p_l159_6525af1b89_1
        if value_12:
            value_13 = "reason"
        else:
            value_13 = "value"
        value_14 = local_t2p_l158_d72a5b5a82_0
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, value_13, value_14, True)
        value_16 = local_t2p_l160_dba3228c45_3
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d = False
def fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d"
    if not _by_value:
        local_t2p_l277_0aa4415d08_0 = local_t2p_l277_0aa4415d08_0._value if not local_t2p_l277_0aa4415d08_0._state else local_t2p_l277_0aa4415d08_0.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d = True
    try:
        value_4 = local_t2p_l277_0aa4415d08_0
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
