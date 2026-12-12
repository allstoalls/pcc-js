# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885 = False
def fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, local_t2p_l3528_9cb06596b3_0, local_t2p_l3529_5a998bea3f_1, local_t2p_l3530_97c4372161_2, local_t2p_l3531_6901c8c4f6_3):
    "Generated function: fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885"
    global _linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885 = True
    with state._heap.frame(state, (local_t2p_l3528_9cb06596b3_0, local_t2p_l3529_5a998bea3f_1, local_t2p_l3530_97c4372161_2, local_t2p_l3531_6901c8c4f6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l3532_2f2c2e7d45_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l3532_2f2c2e7d45_5)
                    value_8 = value_7
                local_t2p_l3533_c798d17733_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3530_97c4372161_2.get()
                value_11 = not (value_10)
                if value_11:
                    with _roots.heap.statement_context:
                        try:
                            value_12 = local_t2p_l3529_5a998bea3f_1.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_16 - 1.0
                            local_t2p_l3534_16c797a44f_17 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_19 = local_t2p_l3534_16c797a44f_17
                                    value_20 = value_19 >= 0.0
                                    value_21 = value_20
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_21:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_22 = local_t2p_l3529_5a998bea3f_1.get()
                                            if value_22 is None:
                                                raise PortableFault(1, None)
                                            value_23 = value_22.get()
                                            value_24 = local_t2p_l3534_16c797a44f_17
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
                                            value_27 = value_23.cells[value_26].get()
                                            local_t2p_l3535_8cdb4e2d8a_27 = _roots.bind(_Cell(value_27))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            local_t2p_l3536_e96ab14ec1_28 = False
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            def value_30():
                                                nonlocal local_t2p_l3534_16c797a44f_17, local_t2p_l3536_e96ab14ec1_28
                                                try:
                                                    value_31 = local_t2p_l3534_16c797a44f_17
                                                    value_32 = value_31 + 1.0
                                                    local_t2p_l3537_4de6216c0f_32 = value_32
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_34 = local_t2p_l3537_4de6216c0f_32
                                                            value_35 = local_t2p_l3529_5a998bea3f_1.get()
                                                            if value_35 is None:
                                                                raise PortableFault(1, None)
                                                            value_36 = value_35.get()
                                                            value_37 = len(value_36.cells)
                                                            value_38 = int(value_37) & ((1 << 64) - 1)
                                                            value_39 = float(value_38)
                                                            value_40 = value_34 < value_39
                                                            value_41 = value_40
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_41:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_42 = local_t2p_l3529_5a998bea3f_1.get()
                                                                _stmt_stack[-1].append(value_42)
                                                                if value_42 is None:
                                                                    raise PortableFault(1, None)
                                                                value_43 = value_42.get()
                                                                _stmt_stack[-1].append(value_43)
                                                                value_44 = local_t2p_l3537_4de6216c0f_32
                                                                value_45 = value_44
                                                                if math.isnan(value_45):
                                                                    value_45 = 0
                                                                elif math.isinf(value_45):
                                                                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                                else:
                                                                    value_45 = int(value_45)
                                                                value_46 = int(value_45) & ((1 << 64) - 1)
                                                                if value_46 < 0 or value_46 >= len(value_43.cells):
                                                                    raise PortableFault(1, None)
                                                                value_47 = value_43.cells[value_46].get()
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = local_t2p_l3535_8cdb4e2d8a_27.get()
                                                                _stmt_stack[-1].append(value_48)
                                                                value_49 = _reference_identity(value_47) == _reference_identity(value_48)
                                                                if value_49:
                                                                    try:
                                                                        local_t2p_l3536_e96ab14ec1_28 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_50 = local_t2p_l3537_4de6216c0f_32
                                                                value_51 = value_50 + 1.0
                                                                local_t2p_l3537_4de6216c0f_32 = value_51
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_30()
                                        with _roots.heap.statement_context:
                                            value_52 = local_t2p_l3536_e96ab14ec1_28
                                            value_53 = not (value_52)
                                            value_54 = value_53
                                            if value_53:
                                                value_55 = local_t2p_l3534_16c797a44f_17
                                                value_56 = local_t2p_l3528_9cb06596b3_0.get()
                                                _stmt_stack[-1].append(value_56)
                                                if value_56 is None:
                                                    raise PortableFault(1, None)
                                                value_57 = value_56.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = len(value_57.cells)
                                                value_59 = int(value_58) & ((1 << 64) - 1)
                                                value_60 = float(value_59)
                                                value_61 = value_55 < value_60
                                                value_54 = value_61
                                            if value_54:
                                                def value_62():
                                                    nonlocal local_t2p_l3534_16c797a44f_17, local_t2p_l3536_e96ab14ec1_28
                                                    with _roots.heap.statement_context:
                                                        value_63 = local_t2p_l3533_c798d17733_8.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        if value_63 is None:
                                                            raise PortableFault(1, None)
                                                        value_64 = value_63.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_65 = local_t2p_l3534_16c797a44f_17
                                                                        local_t2p_l3538_4638d073dd_65 = value_65
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_67 = local_t2p_l3538_4638d073dd_65
                                                                    value_68 = value_67 == 0.0
                                                                    if value_68:
                                                                        value_69 = "0"
                                                                    else:
                                                                        value_70 = local_t2p_l3538_4638d073dd_65
                                                                        value_71 = _roots.keep(_t2p_float_text(value_70, 64, "Decimal"))
                                                                        value_69 = value_71
                                                                    value_72 = _roots.keep(value_69)
                                                                value_73 = "" + value_72
                                                                value_74 = local_t2p_l3535_8cdb4e2d8a_27.get()
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                def value_76(capture0):
                                                                    def invoke():
                                                                        return fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620(state, capture0)
                                                                    def clone():
                                                                        value_77 = capture0.get()
                                                                        value_78 = _Cell(value_77)
                                                                        return value_76(value_78)
                                                                    return _Function(fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620, invoke, clone, state._function_code(fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620), (state, capture0,))
                                                                value_79 = _roots.keep(value_76(value_75))
                                                                value_80 = local_t2p_l3535_8cdb4e2d8a_27.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = _Cell(value_80)
                                                                _stmt_stack[-1].append(value_81)
                                                                def value_82(capture0):
                                                                    def invoke(argument1):
                                                                        return fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c(state, capture0, _Cell(argument1))
                                                                    def clone():
                                                                        value_83 = capture0.get()
                                                                        value_84 = _Cell(value_83)
                                                                        return value_82(value_84)
                                                                    return _Function(fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c, invoke, clone, state._function_code(fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c), (state, capture0,))
                                                                value_85 = _roots.keep(value_82(value_81))
                                                                value_86 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1(value_73, value_79, value_85, True))
                                                                local_t2p_l3539_4b049d8197_86 = _roots.bind(_Cell(value_86))
                                                            value_88 = _roots.keep(local_t2p_l3539_4b049d8197_86)
                                                            value_89 = value_88
                                                        value_90 = value_64.capacity
                                                        try:
                                                            value_64.cells.append(_Cell(value_89))
                                                            value_91 = len(value_64.cells)
                                                            value_64.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                                            if value_64.capacity != value_90:
                                                                value_64.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_62()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_92 = local_t2p_l3534_16c797a44f_17
                                        value_93 = value_92 - 1.0
                                        local_t2p_l3534_16c797a44f_17 = value_93
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l3528_9cb06596b3_0.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l3533_c798d17733_8.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l3530_97c4372161_2.get()
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l3531_6901c8c4f6_3.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArgumentsObject_182649__6c37f9b3dd(state, value_95, value_97, value_99, value_102)
                _stmt_stack[-1].append(value_103)
                _roots.operands[0].append(value_103)
                return value_103
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620 = False
def fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620(state, local_t2p_l3540_d838e5a9ca_0):
    "Generated function: fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620"
    global _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620, unit_a28d0c353178
    if not _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_899____a9151ab620 = True
    with state._heap.frame(state, (local_t2p_l3540_d838e5a9ca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3540_d838e5a9ca_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c = False
def fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c(state, local_t2p_l3541_d0822df176_0, local_t2p_l3542_fcfa1af462_1) -> None:
    "Generated function: fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c"
    global _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c, unit_a28d0c353178
    if not _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_arguments_ts_t2p_static_fn_952____6779830b0c = True
    with state._heap.frame(state, (local_t2p_l3541_d0822df176_0, local_t2p_l3542_fcfa1af462_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3541_d0822df176_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3542_fcfa1af462_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
