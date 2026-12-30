# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885 = False
def fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, _by_value=False):
    "Generated function: fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
        local_t2p_l3_4724bf89c3_3 = local_t2p_l3_4724bf89c3_3._value if not local_t2p_l3_4724bf89c3_3._state else local_t2p_l3_4724bf89c3_3.get()
    global _linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885 = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l4_683efe3e44_5 = _Cell(value_5)
        value_7 = local_t2p_l4_683efe3e44_5
        value_8 = value_7
        local_t2p_l5_b0cb50bf84_8 = value_8
        value_10 = local_t2p_l2_2f5406a576_2
        value_11 = not (value_10)
        if value_11:
            value_12 = local_t2p_l1_135d58562b_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_16 - 1.0
            local_t2p_l6_67104717c4_17 = value_17
            while True:
                value_19 = local_t2p_l6_67104717c4_17
                value_20 = value_19 >= 0.0
                value_21 = value_20
                if not value_21:
                    break
                try:
                    value_22 = local_t2p_l1_135d58562b_1
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l6_67104717c4_17
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_23.cells):
                        raise PortableFault(1, None)
                    value_27 = value_23.cells[value_26]
                    value_27 = value_27._value if not value_27._state else value_27.get()
                    local_t2p_l7_cf2c831fd4_27 = value_27
                    local_t2p_l8_73d7c64049_28 = False
                    value_30 = local_t2p_l6_67104717c4_17
                    value_31 = value_30 + 1.0
                    local_t2p_l9_48b1474cb7_31 = value_31
                    while True:
                        value_33 = local_t2p_l9_48b1474cb7_31
                        value_34 = local_t2p_l1_135d58562b_1
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_36 = len(value_35.cells)
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        value_38 = float(value_37)
                        value_39 = value_33 < value_38
                        value_40 = value_39
                        if not value_40:
                            break
                        try:
                            value_41 = local_t2p_l1_135d58562b_1
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41._value if not value_41._state else value_41.get()
                            value_43 = local_t2p_l9_48b1474cb7_31
                            value_44 = value_43
                            if math.isnan(value_44):
                                value_44 = 0
                            elif math.isinf(value_44):
                                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                            else:
                                value_44 = int(value_44)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            if value_45 < 0 or value_45 >= len(value_42.cells):
                                raise PortableFault(1, None)
                            value_46 = value_42.cells[value_45]
                            value_46 = value_46._value if not value_46._state else value_46.get()
                            value_47 = local_t2p_l7_cf2c831fd4_27
                            value_48 = _reference_identity(value_46) == _reference_identity(value_47)
                            if value_48:
                                def value_49():
                                    nonlocal local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, local_t2p_l6_67104717c4_17, local_t2p_l8_73d7c64049_28, local_t2p_l9_48b1474cb7_31
                                    local_t2p_l8_73d7c64049_28 = True
                                value_49()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_50 = local_t2p_l9_48b1474cb7_31
                            value_51 = value_50 + 1.0
                            local_t2p_l9_48b1474cb7_31 = value_51
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_52 = local_t2p_l8_73d7c64049_28
                    value_53 = not (value_52)
                    value_54 = value_53
                    if value_53:
                        value_55 = local_t2p_l6_67104717c4_17
                        value_56 = local_t2p_l0_f2d30b3280_0
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56._value if not value_56._state else value_56.get()
                        value_58 = len(value_57.cells)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        value_60 = float(value_59)
                        value_61 = value_55 < value_60
                        value_54 = value_61
                    if value_54:
                        value_62 = local_t2p_l5_b0cb50bf84_8
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = local_t2p_l6_67104717c4_17
                        local_t2p_l10_bfb1783f2d_64 = value_64
                        value_66 = local_t2p_l10_bfb1783f2d_64
                        value_67 = value_66 == 0.0
                        if value_67:
                            value_68 = "0"
                        else:
                            value_69 = local_t2p_l10_bfb1783f2d_64
                            value_70 = _t2p_float_text(value_69, 64, "Decimal")
                            value_68 = value_70
                        value_71 = value_68
                        value_72 = "" + value_71
                        value_73 = local_t2p_l7_cf2c831fd4_27
                        value_74 = _Cell(value_73)
                        def value_75(capture0):
                            def invoke():
                                return fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620(state, capture0)
                            def clone():
                                value_76 = capture0._value if not capture0._state else capture0.get()
                                value_77 = _Cell(value_76)
                                return value_75(value_77)
                            return _Function(fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620, invoke, clone, state._function_code(fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620), (state, capture0,))
                        value_78 = value_75(value_74)
                        value_79 = local_t2p_l7_cf2c831fd4_27
                        value_80 = _Cell(value_79)
                        def value_81(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c(state, capture0, _Cell(argument1))
                            def clone():
                                value_82 = capture0._value if not capture0._state else capture0.get()
                                value_83 = _Cell(value_82)
                                return value_81(value_83)
                            return _Function(fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c, invoke, clone, state._function_code(fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c), (state, capture0,))
                        value_84 = value_81(value_80)
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(value_72, value_78, value_84, True)
                        local_t2p_l11_3de17e38ad_85 = _Cell(value_85)
                        value_87 = local_t2p_l11_3de17e38ad_85
                        value_88 = value_87
                        value_89 = value_63.capacity
                        try:
                            value_63.cells.append(_Cell(value_88))
                            value_90 = len(value_63.cells)
                            value_63.capacity = value_89 if value_90 <= value_89 else max(value_90, max(1, value_89 * 2))
                            if value_63.capacity != value_89:
                                value_63.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_91 = local_t2p_l6_67104717c4_17
                    value_92 = value_91 - 1.0
                    local_t2p_l6_67104717c4_17 = value_92
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_93 = local_t2p_l0_f2d30b3280_0
        value_94 = local_t2p_l5_b0cb50bf84_8
        value_95 = local_t2p_l2_2f5406a576_2
        value_96 = local_t2p_l3_4724bf89c3_3
        value_97 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8(state, value_93, value_94, value_95, value_96, True)
        return value_97
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620 = False
def fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620(state, local_t2p_l12_ce5cecb714_0, _by_value=False):
    "Generated function: fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
    global _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620, unit_a28d0c353178
    if not _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620 = True
    try:
        value_2 = local_t2p_l12_ce5cecb714_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c = False
def fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    global _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c, unit_a28d0c353178
    if not _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c = True
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_0
        value_4 = local_t2p_l14_1e0578a88a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value
