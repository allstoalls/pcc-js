# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a = False
def fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a(state, local_t2p_l60_9f8a8b22eb_0, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
    global _linked_fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a, unit_10a897eda7c4, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a = True
    try:
        value_2 = local_t2p_l60_9f8a8b22eb_0
        value_3 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15(state, value_2, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2 = False
def fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2"
    if not _by_value:
        local_t2p_l102_cfdbf1cea5_0 = local_t2p_l102_cfdbf1cea5_0._value if not local_t2p_l102_cfdbf1cea5_0._state else local_t2p_l102_cfdbf1cea5_0.get()
        local_t2p_l103_c6600a5705_1 = local_t2p_l103_c6600a5705_1._value if not local_t2p_l103_c6600a5705_1._state else local_t2p_l103_c6600a5705_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2, unit_13172fe69da3, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2 = True
    try:
        value_3 = local_t2p_l102_cfdbf1cea5_0
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l103_c6600a5705_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_5, value_8], 2)
        local_t2p_l104_7e36effbcb_9 = _Cell(value_9)
        value_11 = local_t2p_l104_7e36effbcb_9
        value_12 = value_11
        value_13 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_3, "then", value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseResolveIntrin_7f08260c14 = False
def fn_t2p_rt_promise_ts_jsPromiseResolveIntrin_7f08260c14(state, local_t2p_l225_a8efe57cb0_0, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseResolveIntrin_7f08260c14"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseResolveIntrin_7f08260c14, unit_10a897eda7c4, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseResolveIntrin_7f08260c14:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_jsPromiseResolveIntrin_7f08260c14 = True
    try:
        value_2 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
        value_3 = local_t2p_l225_a8efe57cb0_0
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l226_6c9e9c148d_5 = _Cell(value_5)
        value_7 = local_t2p_l226_6c9e9c148d_5
        value_8 = value_7
        value_9 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_2, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
