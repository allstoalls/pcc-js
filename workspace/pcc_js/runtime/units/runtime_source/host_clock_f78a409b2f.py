# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba"
    try:
        value_1 = state._native.clock("elapsed")
        if value_1 is None:
            raise PortableFault(1, "t2p: native artifact clock is unavailable")
        value_2 = float(value_1)
        if 1000000.0 == 0.0:
            value_3 = float('nan') if value_2 == 0.0 or math.isnan(value_2) else math.copysign(float('inf'), value_2 * math.copysign(1.0, 1000000.0))
        else:
            value_3 = value_2 / 1000000.0
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b(state) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b"
    try:
        value_1 = state._native.clock("origin")
        if value_1 is None:
            raise PortableFault(1, "t2p: native artifact clock is unavailable")
        value_2 = float(value_1)
        if 1000.0 == 0.0:
            value_3 = float('nan') if value_2 == 0.0 or math.isnan(value_2) else math.copysign(float('inf'), value_2 * math.copysign(1.0, 1000.0))
        else:
            value_3 = value_2 / 1000.0
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b(state) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b"
    try:
        value_1 = state._native.clock("wall")
        if value_1 is None:
            raise PortableFault(1, "t2p: native wall clock is unavailable")
        value_2 = float(value_1)
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_clock_ts_hostLocalUtcOffsetS_d3ee42c4ad(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostLocalUtcOffsetS_d3ee42c4ad"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2
        if math.isnan(value_3):
            value_3 = 0
        elif math.isinf(value_3):
            value_3 = ((1 << 63) - 1) if value_3 > 0 else -(1 << 63)
        else:
            value_3 = int(value_3)
        value_4 = int(value_3) & ((1 << 64) - 1)
        if value_4 >= (1 << 63):
            value_4 -= (1 << 64)
        value_5 = state._native.utc_offset(value_4)
        if value_5 is None:
            raise PortableFault(1, "t2p: native local timezone is unavailable")
        value_6 = float(value_5)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_clock_ts_t2p_inert_static_bo_44f3b22503(state) -> None:
    "Generated function: fn_t2p_rt_host_clock_ts_t2p_inert_static_bo_44f3b22503"
    try:
        return None
    except _Return as returned:
        return returned.value
