# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        local_t2p_l2_2f5406a576_2 = ""
        local_t2p_l3_4724bf89c3_3 = 0
        while True:
            value_5 = local_t2p_l3_4724bf89c3_3
            value_6 = value_5 < 16
            value_7 = value_6
            if not value_7:
                break
            try:
                value_8 = local_t2p_l0_f2d30b3280_0
                value_9 = local_t2p_l1_135d58562b_1
                value_10 = local_t2p_l3_4724bf89c3_3
                value_11 = value_9 + value_10
                value_12 = int(value_11) & ((1 << 64) - 1)
                if value_12 < 0 or value_12 >= len(value_8.cells):
                    raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                value_13 = value_8.cells[value_12]
                value_13 = value_13._value if not value_13._state else value_13.get()
                value_14 = value_13
                value_15 = int(value_14) & ((1 << 64) - 1)
                local_t2p_l4_683efe3e44_15 = value_15
                value_17 = local_t2p_l3_4724bf89c3_3
                value_18 = value_17 == 6
                if value_18:
                    value_19 = local_t2p_l4_683efe3e44_15
                    value_20 = value_19 & 15
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = value_21 | 64
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    local_t2p_l4_683efe3e44_15 = value_23
                else:
                    pass
                value_24 = local_t2p_l3_4724bf89c3_3
                value_25 = value_24 == 8
                if value_25:
                    value_26 = local_t2p_l4_683efe3e44_15
                    value_27 = value_26 & 63
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = value_28 | 128
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    local_t2p_l4_683efe3e44_15 = value_30
                else:
                    pass
                value_31 = local_t2p_l2_2f5406a576_2
                value_32 = local_t2p_l4_683efe3e44_15
                if 16 == 0:
                    raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                value_33 = abs(value_32) // abs(16)
                if (value_32 < 0) != (16 < 0):
                    value_33 = -value_33
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len("0123456789abcdef"):
                    raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                value_35 = "0123456789abcdef"[value_34]
                value_36 = value_31 + value_35
                value_37 = local_t2p_l4_683efe3e44_15
                if 16 == 0:
                    raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                value_38 = abs(value_37) // abs(16)
                if (value_37 < 0) != (16 < 0):
                    value_38 = -value_38
                value_39 = value_37 - value_38 * 16
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len("0123456789abcdef"):
                    raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                value_41 = "0123456789abcdef"[value_40]
                value_42 = value_36 + value_41
                local_t2p_l2_2f5406a576_2 = value_42
                value_43 = local_t2p_l3_4724bf89c3_3
                value_44 = value_43 == 3
                if value_44:
                    value_45 = local_t2p_l2_2f5406a576_2
                    value_46 = value_45 + "-"
                    local_t2p_l2_2f5406a576_2 = value_46
                else:
                    pass
                value_47 = local_t2p_l3_4724bf89c3_3
                value_48 = value_47 == 5
                if value_48:
                    value_49 = local_t2p_l2_2f5406a576_2
                    value_50 = value_49 + "-"
                    local_t2p_l2_2f5406a576_2 = value_50
                else:
                    pass
                value_51 = local_t2p_l3_4724bf89c3_3
                value_52 = value_51 == 7
                if value_52:
                    value_53 = local_t2p_l2_2f5406a576_2
                    value_54 = value_53 + "-"
                    local_t2p_l2_2f5406a576_2 = value_54
                else:
                    pass
                value_55 = local_t2p_l3_4724bf89c3_3
                value_56 = value_55 == 9
                if value_56:
                    value_57 = local_t2p_l2_2f5406a576_2
                    value_58 = value_57 + "-"
                    local_t2p_l2_2f5406a576_2 = value_58
                else:
                    pass
                value_59 = local_t2p_l3_4724bf89c3_3
                value_60 = value_59 + 1
                value_61 = int(value_60) & ((1 << 64) - 1)
                local_t2p_l3_4724bf89c3_3 = value_61
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_62 = local_t2p_l2_2f5406a576_2
        return value_62
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_portable_uuid_v4___t2_uuid_v4____a9f50362cb(state, local_t2p_l5_b0cb50bf84_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_portable_uuid_v4___t2_uuid_v4____a9f50362cb"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    try:
        value_2 = local_t2p_l5_b0cb50bf84_0
        if value_2:
            if 16 < 0 or 16 > 16:
                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
            try:
                value_3 = os.urandom(16) if 16 else b''
            except (OSError, MemoryError, OverflowError):
                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
            if len(value_3) != 16:
                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
            value_4 = _Vector([_Cell(item) for item in value_3], len(value_3))
            value_5 = fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de(state, value_4, 0, True)
            return value_5
        else:
            pass
        value_6 = state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = value_6 == 0
        if value_7:
            if 2048 < 0 or 2048 > 2048:
                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
            try:
                value_8 = os.urandom(2048) if 2048 else b''
            except (OSError, MemoryError, OverflowError):
                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
            if len(value_8) != 2048:
                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
            value_9 = _Vector([_Cell(item) for item in value_8], len(value_8))
            local_t2p_l6_67104717c4_9 = value_9
            value_11 = local_t2p_l6_67104717c4_9
            state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6.value = value_11
        else:
            pass
        value_12 = state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = value_12 + 1
        value_14 = int(value_13) & ((1 << 64) - 1)
        if 128 == 0:
            raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
        value_15 = abs(value_14) // abs(128)
        if (value_14 < 0) != (128 < 0):
            value_15 = -value_15
        value_16 = value_14 - value_15 * 128
        value_17 = int(value_16) & ((1 << 64) - 1)
        state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.value = value_17
        value_18 = state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = value_19 * 16
        value_21 = int(value_20) & ((1 << 64) - 1)
        value_22 = fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de(state, value_18, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_portable_uuid_v4___uuid_pool___in_c26b8c47b4(state):
    "Generated function: fn_t2p_rt_portable_uuid_v4___uuid_pool___in_c26b8c47b4"
    try:
        value_1 = bytes.fromhex("")
        value_2 = _Vector([_Cell(item) for item in value_1], len(value_1))
        return value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_portable_uuid_v4___uuid_batch___i_9c06317cca(state) -> int:
    "Generated function: fn_t2p_rt_portable_uuid_v4___uuid_batch___i_9c06317cca"
    _leaf_result = None
    _leaf_result = 0
    return _leaf_result
