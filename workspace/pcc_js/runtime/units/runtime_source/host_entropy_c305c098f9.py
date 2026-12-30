# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = value_2 != value_3
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l0_f2d30b3280_0
            value_7 = value_6 < 0.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l0_f2d30b3280_0
            value_10 = value_9 > 4096.0
            value_8 = value_10
        value_11 = value_8
        if not value_8:
            value_12 = local_t2p_l0_f2d30b3280_0
            if 1.0 == 0.0:
                value_13 = float('nan')
            else:
                try:
                    value_13 = math.fmod(value_12, 1.0)
                except ValueError:
                    value_13 = float('nan')
            value_14 = value_13 != 0.0
            value_11 = value_14
        if value_11:
            raise PortableFault(1, "t2p: entropy length must be an integer in 0..4096")
        else:
            pass
        value_15 = local_t2p_l0_f2d30b3280_0
        value_16 = value_15
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 > 4096:
            raise PortableFault(1, "t2p: native entropy input is unavailable")
        try:
            value_18 = os.urandom(value_17) if value_17 else b''
        except (OSError, MemoryError, OverflowError):
            raise PortableFault(1, "t2p: native entropy input is unavailable")
        if len(value_18) != value_17:
            raise PortableFault(1, "t2p: native entropy input is unavailable")
        value_19 = _Vector([_Cell(item) for item in value_18], len(value_18))
        local_t2p_l1_135d58562b_19 = value_19
        value_21 = local_t2p_l1_135d58562b_19
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        if 0 < 0 or value_23 < 0 or value_23 > sys.maxsize // struct.calcsize('P'):
            raise PortableFault(1, "t2p: native entropy input is unavailable")
        try:
            value_24 = [_Cell(_storage._zero_cf47aa713f0633(), True) for _ in range(0)]
        except (MemoryError, OverflowError):
            raise PortableFault(1, "t2p: native entropy input is unavailable")
        value_25 = _Vector(value_24, value_23)
        local_t2p_l2_2f5406a576_25 = _Cell(value_25)
        local_t2p_l3_4724bf89c3_26 = 0
        while True:
            value_28 = local_t2p_l3_4724bf89c3_26
            value_29 = local_t2p_l1_135d58562b_19
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = value_28 < value_31
            value_33 = value_32
            if not value_33:
                break
            try:
                value_34 = local_t2p_l2_2f5406a576_25._value if not local_t2p_l2_2f5406a576_25._state else local_t2p_l2_2f5406a576_25.get()
                value_35 = local_t2p_l1_135d58562b_19
                value_36 = local_t2p_l3_4724bf89c3_26
                if value_36 < 0 or value_36 >= len(value_35.cells):
                    raise PortableFault(1, "t2p: native entropy input is unavailable")
                value_37 = value_35.cells[value_36]
                value_37 = value_37._value if not value_37._state else value_37.get()
                value_38 = float(value_37)
                value_39 = value_34.capacity
                try:
                    value_34.cells.append(_Cell(value_38))
                    value_40 = len(value_34.cells)
                    value_34.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                    if value_34.capacity != value_39:
                        value_34.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, "t2p: native entropy input is unavailable")
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_41 = local_t2p_l3_4724bf89c3_26
                value_42 = value_41 + 1
                value_43 = int(value_42) & ((1 << 64) - 1)
                local_t2p_l3_4724bf89c3_26 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = local_t2p_l2_2f5406a576_25
        value_45 = value_44
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34(state) -> float:
    "Generated function: fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34"
    try:
        value_1 = fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6(state, 7.0, True)
        local_t2p_l4_683efe3e44_1 = value_1
        local_t2p_l5_b0cb50bf84_2 = 0.0
        local_t2p_l6_67104717c4_3 = 0.0
        while True:
            value_5 = local_t2p_l6_67104717c4_3
            value_6 = value_5 < 6.0
            value_7 = value_6
            if not value_7:
                break
            try:
                value_8 = local_t2p_l5_b0cb50bf84_2
                value_9 = value_8 * 256.0
                value_10 = local_t2p_l4_683efe3e44_1
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = local_t2p_l6_67104717c4_3
                value_13 = value_12
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                if value_14 < 0 or value_14 >= len(value_11.cells):
                    raise PortableFault(1, None)
                value_15 = value_11.cells[value_14]
                value_15 = value_15._value if not value_15._state else value_15.get()
                value_16 = value_9 + value_15
                local_t2p_l5_b0cb50bf84_2 = value_16
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_17 = local_t2p_l6_67104717c4_3
                value_18 = value_17 + 1.0
                local_t2p_l6_67104717c4_3 = value_18
            except _Continue:
                continue
            except _Break:
                break
        value_19 = local_t2p_l5_b0cb50bf84_2
        value_20 = value_19 * 32.0
        value_21 = local_t2p_l4_683efe3e44_1
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = 6.0
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        if value_24 < 0 or value_24 >= len(value_22.cells):
            raise PortableFault(1, None)
        value_25 = value_22.cells[value_24]
        value_25 = value_25._value if not value_25._state else value_25.get()
        if 32.0 == 0.0:
            value_26 = float('nan')
        else:
            try:
                value_26 = math.fmod(value_25, 32.0)
            except ValueError:
                value_26 = float('nan')
        value_27 = value_20 + value_26
        if 9007199254740992.0 == 0.0:
            value_28 = float('nan') if value_27 == 0.0 or math.isnan(value_27) else math.copysign(float('inf'), value_27 * math.copysign(1.0, 9007199254740992.0))
        else:
            value_28 = value_27 / 9007199254740992.0
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_entropy_ts_t2p_inert_static__3b579631e2(state) -> None:
    "Generated function: fn_t2p_rt_host_entropy_ts_t2p_inert_static__3b579631e2"
    try:
        return None
    except _Return as returned:
        return returned.value
