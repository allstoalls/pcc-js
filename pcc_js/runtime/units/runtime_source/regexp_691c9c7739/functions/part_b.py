# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, local_t2p_l14063_1bae62774d_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204"
    with state._heap.frame(state, (local_t2p_l14063_1bae62774d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14063_1bae62774d_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = local_t2p_l14063_1bae62774d_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_4 < value_11
                if value_12:
                    value_14 = local_t2p_l14063_1bae62774d_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l14063_1bae62774d_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = value_20
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_22 < 0 or value_22 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_23 = value_17.cells[value_22].get()
                    value_13 = value_23
                else:
                    value_24 = -(1.0)
                    value_13 = value_24
                return value_13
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

def fn_t2p_rt_regexp_ts_isSyntaxChar_4357____1e1ea969b6(state, local_t2p_l14071_ce71b7f8c1_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isSyntaxChar_4357____1e1ea969b6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14071_ce71b7f8c1_0.get()
            value_3 = value_2 == 94.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_6 = value_5 == 36.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_9 = value_8 == 92.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_12 = value_11 == 46.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_15 = value_14 == 42.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_18 = value_17 == 43.0
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_21 = value_20 == 63.0
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_24 = value_23 == 40.0
                value_22 = value_24
            value_25 = value_22
            if not value_22:
                value_26 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_27 = value_26 == 41.0
                value_25 = value_27
            value_28 = value_25
            if not value_25:
                value_29 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_30 = value_29 == 91.0
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_33 = value_32 == 93.0
                value_31 = value_33
            value_34 = value_31
            if not value_31:
                value_35 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_36 = value_35 == 123.0
                value_34 = value_36
            value_37 = value_34
            if not value_34:
                value_38 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_39 = value_38 == 125.0
                value_37 = value_39
            value_40 = value_37
            if not value_37:
                value_41 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_42 = value_41 == 124.0
                value_40 = value_42
            value_43 = value_40
            if not value_40:
                value_44 = local_t2p_l14071_ce71b7f8c1_0.get()
                value_45 = value_44 == 47.0
                value_43 = value_45
            _leaf_result = value_43
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14071_ce71b7f8c1_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677 = False
def fn_t2p_rt_regexp_ts_counted_13850____5612539677(state, local_t2p_l14157_7ee7d08af7_0, local_t2p_l14158_132d9e831c_1, local_t2p_l14159_d05ad78c98_2, local_t2p_l14160_fba4540297_3, local_t2p_l14161_afed57dc11_4, local_t2p_l14162_710216e50e_5):
    "Generated function: fn_t2p_rt_regexp_ts_counted_13850____5612539677"
    global _linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677, unit_ea7d341df42a, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677 = True
    with state._heap.frame(state, (local_t2p_l14157_7ee7d08af7_0, local_t2p_l14158_132d9e831c_1, local_t2p_l14159_d05ad78c98_2, local_t2p_l14160_fba4540297_3, local_t2p_l14161_afed57dc11_4, local_t2p_l14162_710216e50e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_7 = local_t2p_l14157_7ee7d08af7_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[9].get() if value_8._addressed & (1 << 9) else value_8._fields[9])
                local_t2p_l14163_1523f6e217_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l14157_7ee7d08af7_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[9].get() if value_12._addressed & (1 << 9) else value_12._fields[9])
                value_14 = value_13 + 1.0
                local_t2p_l14164_8a1271de37_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l14157_7ee7d08af7_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l14157_7ee7d08af7_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[9].get() if value_22._addressed & (1 << 9) else value_22._fields[9])
                value_24 = value_23 + 2.0
                if value_16 is not None:
                    raise value_16
                value_17._cell(9).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l14159_d05ad78c98_2.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = local_t2p_l14158_132d9e831c_1.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = len(value_31.cells)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = float(value_33)
                value_35 = value_29 + value_34
                local_t2p_l14165_1bad952889_35 = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_37 = _Cell(19.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l14163_1523f6e217_9
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(20.0)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l14163_1523f6e217_9
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l14160_fba4540297_3.get()
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l14161_afed57dc11_4.get()
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l14162_710216e50e_5.get()
                        if value_47:
                            value_48 = 1.0
                        else:
                            value_48 = 0.0
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = 6.0 + 2.0
                        value_51 = local_t2p_l14165_1bad952889_35
                        value_52 = value_50 + value_51
                        value_53 = value_52 + 5.0
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(13.0)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l14164_8a1271de37_14
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _roots.keep(_Vector([value_37, value_39, value_40, value_42, value_44, value_46, value_49, value_54, value_55, value_57], 10))
                        local_t2p_l14166_3eb0924be4_58 = _roots.bind(_Cell(value_58))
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
                    value_60 = _roots.keep(local_t2p_l14166_3eb0924be4_58)
                    value_61 = value_60
                local_t2p_l14167_e125142ae3_61 = value_61
                _roots.scopes[-1].append(local_t2p_l14167_e125142ae3_61)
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
                value_63 = local_t2p_l14167_e125142ae3_61
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l14159_d05ad78c98_2.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_64, value_66)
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
                value_68 = local_t2p_l14167_e125142ae3_61
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l14158_132d9e831c_1.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_69, value_71)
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
                value_73 = local_t2p_l14167_e125142ae3_61
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = value_74.capacity
                try:
                    value_74.cells.append(_Cell(21.0))
                    value_76 = len(value_74.cells)
                    value_74.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                    if value_74.capacity != value_75:
                        value_74.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_77 = local_t2p_l14167_e125142ae3_61
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l14163_1523f6e217_9
                value_80 = value_78.capacity
                try:
                    value_78.cells.append(_Cell(value_79))
                    value_81 = len(value_78.cells)
                    value_78.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                    if value_78.capacity != value_80:
                        value_78.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_82 = local_t2p_l14167_e125142ae3_61
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l14160_fba4540297_3.get()
                value_85 = value_83.capacity
                try:
                    value_83.cells.append(_Cell(value_84))
                    value_86 = len(value_83.cells)
                    value_83.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                    if value_83.capacity != value_85:
                        value_83.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_87 = local_t2p_l14167_e125142ae3_61
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l14164_8a1271de37_14
                value_90 = value_88.capacity
                try:
                    value_88.cells.append(_Cell(value_89))
                    value_91 = len(value_88.cells)
                    value_88.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                    if value_88.capacity != value_90:
                        value_88.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_92 = local_t2p_l14167_e125142ae3_61
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = 6.0 + 2.0
                value_95 = local_t2p_l14165_1bad952889_35
                value_96 = value_94 + value_95
                value_97 = -(value_96)
                value_98 = value_93.capacity
                try:
                    value_93.cells.append(_Cell(value_97))
                    value_99 = len(value_93.cells)
                    value_93.capacity = value_98 if value_99 <= value_98 else max(value_99, max(1, value_98 * 2))
                    if value_93.capacity != value_98:
                        value_93.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_100 = local_t2p_l14157_7ee7d08af7_0.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l14167_e125142ae3_61
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_101, value_103)
                _stmt_stack[-1].append(value_104)
                _roots.operands[0].append(value_104)
                return value_104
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

_linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169 = False
def fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169(state, local_t2p_l14171_ab6ef25601_0):
    "Generated function: fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169"
    global _linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169 = True
    with state._heap.frame(state, (local_t2p_l14171_ab6ef25601_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l14171_ab6ef25601_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                local_t2p_l14172_6e36e1cdac_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = local_t2p_l14171_ab6ef25601_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                local_t2p_l14173_bde726c18f_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l14171_ab6ef25601_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                local_t2p_l14174_061acae868_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14175_b87644f682_13 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14176_8516813fe4_14 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14177_fa3d7a9437_15 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14178_c2ae15c976_16 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_18 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l14175_b87644f682_13
                                value_20 = value_19
                                if value_19:
                                    value_21 = local_t2p_l14171_ab6ef25601_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(45.0)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_22, value_23)
                                    value_20 = value_24
                                if value_20:
                                    try:
                                        local_t2p_l14175_b87644f682_13 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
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
                                else:
                                    pass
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
                                value_25 = local_t2p_l14171_ab6ef25601_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_26)
                                local_t2p_l14179_21f4c2e4ce_27 = value_27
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
                                value_29 = local_t2p_l14179_21f4c2e4ce_27
                                value_30 = value_29 != 105.0
                                value_31 = value_30
                                if value_30:
                                    value_32 = local_t2p_l14179_21f4c2e4ce_27
                                    value_33 = value_32 != 109.0
                                    value_31 = value_33
                                value_34 = value_31
                                if value_31:
                                    value_35 = local_t2p_l14179_21f4c2e4ce_27
                                    value_36 = value_35 != 115.0
                                    value_34 = value_36
                                if value_34:
                                    _stmt_stack.append([])
                                    try:
                                        raise _Break()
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
                                else:
                                    pass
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
                                value_37 = local_t2p_l14179_21f4c2e4ce_27
                                value_38 = value_37 == 105.0
                                value_39 = value_38
                                if value_38:
                                    value_40 = local_t2p_l14176_8516813fe4_14
                                    value_39 = value_40
                                value_41 = value_39
                                if not value_39:
                                    value_42 = local_t2p_l14179_21f4c2e4ce_27
                                    value_43 = value_42 == 109.0
                                    value_44 = value_43
                                    if value_43:
                                        value_45 = local_t2p_l14177_fa3d7a9437_15
                                        value_44 = value_45
                                    value_41 = value_44
                                value_46 = value_41
                                if not value_41:
                                    value_47 = local_t2p_l14179_21f4c2e4ce_27
                                    value_48 = value_47 == 115.0
                                    value_49 = value_48
                                    if value_48:
                                        value_50 = local_t2p_l14178_c2ae15c976_16
                                        value_49 = value_50
                                    value_46 = value_49
                                if value_46:
                                    _stmt_stack.append([])
                                    try:
                                        value_51 = local_t2p_l14171_ab6ef25601_0.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell("Repeated flag in flag group")
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_52, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        _roots.operands[0].append(value_54)
                                        return value_54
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
                                else:
                                    pass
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
                            try:
                                value_55 = None
                                try:
                                    value_57 = local_t2p_l14171_ab6ef25601_0.get()
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    value_56 = value_58
                                except PortableFault as value_59:
                                    value_55 = value_59
                                    value_56 = None
                                value_60 = local_t2p_l14171_ab6ef25601_0.get()
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                value_63 = value_62 + 1.0
                                if value_55 is not None:
                                    raise value_55
                                value_56._cell(1).value = value_63
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_64 = local_t2p_l14179_21f4c2e4ce_27
                                value_65 = value_64 == 105.0
                                if value_65:
                                    try:
                                        local_t2p_l14176_8516813fe4_14 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_66 = None
                                        try:
                                            value_68 = local_t2p_l14171_ab6ef25601_0.get()
                                            if value_68 is None:
                                                raise PortableFault(1, None)
                                            value_69 = value_68.get()
                                            value_67 = value_69
                                        except PortableFault as value_70:
                                            value_66 = value_70
                                            value_67 = None
                                        value_71 = local_t2p_l14175_b87644f682_13
                                        if value_66 is not None:
                                            raise value_66
                                        value_67._cell(4).value = value_71
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l14179_21f4c2e4ce_27
                                        value_73 = value_72 == 109.0
                                        if value_73:
                                            def value_74():
                                                nonlocal local_t2p_l14172_6e36e1cdac_4, local_t2p_l14173_bde726c18f_8, local_t2p_l14174_061acae868_12, local_t2p_l14175_b87644f682_13, local_t2p_l14176_8516813fe4_14, local_t2p_l14177_fa3d7a9437_15, local_t2p_l14178_c2ae15c976_16, local_t2p_l14179_21f4c2e4ce_27
                                                try:
                                                    local_t2p_l14177_fa3d7a9437_15 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_75 = None
                                                    try:
                                                        value_77 = local_t2p_l14171_ab6ef25601_0.get()
                                                        if value_77 is None:
                                                            raise PortableFault(1, None)
                                                        value_78 = value_77.get()
                                                        value_76 = value_78
                                                    except PortableFault as value_79:
                                                        value_75 = value_79
                                                        value_76 = None
                                                    value_80 = local_t2p_l14175_b87644f682_13
                                                    if value_75 is not None:
                                                        raise value_75
                                                    value_76._cell(6).value = value_80
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_74()
                                        else:
                                            def value_81():
                                                nonlocal local_t2p_l14172_6e36e1cdac_4, local_t2p_l14173_bde726c18f_8, local_t2p_l14174_061acae868_12, local_t2p_l14175_b87644f682_13, local_t2p_l14176_8516813fe4_14, local_t2p_l14177_fa3d7a9437_15, local_t2p_l14178_c2ae15c976_16, local_t2p_l14179_21f4c2e4ce_27
                                                try:
                                                    local_t2p_l14178_c2ae15c976_16 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_82 = None
                                                    try:
                                                        value_84 = local_t2p_l14171_ab6ef25601_0.get()
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        value_83 = value_85
                                                    except PortableFault as value_86:
                                                        value_82 = value_86
                                                        value_83 = None
                                                    value_87 = local_t2p_l14175_b87644f682_13
                                                    if value_82 is not None:
                                                        raise value_82
                                                    value_83._cell(5).value = value_87
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_81()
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
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l14176_8516813fe4_14
                value_89 = not (value_88)
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l14177_fa3d7a9437_15
                    value_92 = not (value_91)
                    value_90 = value_92
                value_93 = value_90
                if value_90:
                    value_94 = local_t2p_l14178_c2ae15c976_16
                    value_95 = not (value_94)
                    value_93 = value_95
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l14171_ab6ef25601_0.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("Invalid flag group")
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_97, value_98)
                        _stmt_stack[-1].append(value_99)
                        _roots.operands[0].append(value_99)
                        return value_99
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
                else:
                    pass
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
                value_100 = local_t2p_l14171_ab6ef25601_0.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(58.0)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_101, value_102)
                value_104 = not (value_103)
                if value_104:
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l14171_ab6ef25601_0.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("Invalid group")
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_106, value_107)
                        _stmt_stack[-1].append(value_108)
                        _roots.operands[0].append(value_108)
                        return value_108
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
                else:
                    pass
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
                value_109 = local_t2p_l14171_ab6ef25601_0.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_110)
                _stmt_stack[-1].append(value_111)
                local_t2p_l14180_99fbb1d439_111 = value_111
                _roots.scopes[-1].append(local_t2p_l14180_99fbb1d439_111)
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
                value_113 = local_t2p_l14171_ab6ef25601_0.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(41.0)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_114, value_115)
                value_117 = not (value_116)
                if value_117:
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l14171_ab6ef25601_0.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("Unterminated group")
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_119, value_120)
                        _stmt_stack[-1].append(value_121)
                        _roots.operands[0].append(value_121)
                        return value_121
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
                else:
                    pass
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
            try:
                value_122 = None
                try:
                    value_124 = local_t2p_l14171_ab6ef25601_0.get()
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124.get()
                    value_123 = value_125
                except PortableFault as value_126:
                    value_122 = value_126
                    value_123 = None
                value_127 = local_t2p_l14172_6e36e1cdac_4
                if value_122 is not None:
                    raise value_122
                value_123._cell(4).value = value_127
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_128 = None
                try:
                    value_130 = local_t2p_l14171_ab6ef25601_0.get()
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130.get()
                    value_129 = value_131
                except PortableFault as value_132:
                    value_128 = value_132
                    value_129 = None
                value_133 = local_t2p_l14173_bde726c18f_8
                if value_128 is not None:
                    raise value_128
                value_129._cell(5).value = value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_134 = None
                try:
                    value_136 = local_t2p_l14171_ab6ef25601_0.get()
                    if value_136 is None:
                        raise PortableFault(1, None)
                    value_137 = value_136.get()
                    value_135 = value_137
                except PortableFault as value_138:
                    value_134 = value_138
                    value_135 = None
                value_139 = local_t2p_l14174_061acae868_12
                if value_134 is not None:
                    raise value_134
                value_135._cell(6).value = value_139
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_140 = local_t2p_l14180_99fbb1d439_111
                _roots.operands[0].append(value_140)
                return value_140
            finally:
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

def fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, local_t2p_l14313_a6d0e4e4f0_0):
    "Generated function: fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45"
    with state._heap.frame(state, (local_t2p_l14313_a6d0e4e4f0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l14314_5f75f44fd7_1 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14315_8f71ebbb67_2 = 2.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l14315_8f71ebbb67_2
                            value_5 = local_t2p_l14313_a6d0e4e4f0_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                            if value_10:
                                value_12 = local_t2p_l14314_5f75f44fd7_1
                                value_11 = value_12
                            value_13 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            try:
                                value_14 = local_t2p_l14313_a6d0e4e4f0_0.get()
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                value_16 = local_t2p_l14315_8f71ebbb67_2
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                value_20 = local_t2p_l14313_a6d0e4e4f0_0.get()
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                value_22 = local_t2p_l14315_8f71ebbb67_2
                                value_23 = value_22 - 1.0
                                value_24 = value_23
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_21.cells[value_25].get()
                                value_27 = value_26 + 1.0
                                value_28 = value_19 > value_27
                                local_t2p_l14314_5f75f44fd7_1 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_29 = local_t2p_l14315_8f71ebbb67_2
                                value_30 = value_29 + 2.0
                                local_t2p_l14315_8f71ebbb67_2 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                value_31 = local_t2p_l14314_5f75f44fd7_1
                if value_31:
                    try:
                        value_32 = local_t2p_l14313_a6d0e4e4f0_0.get()
                        _roots.operands[0].append(value_32)
                        return value_32
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
            try:
                value_33 = local_t2p_l14313_a6d0e4e4f0_0.get()
                local_t2p_l14316_d131eaabf5_33 = _roots.bind(_Cell(value_33))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_35 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_36 = _Cell(0.0)
                                            value_37 = _Vector([value_36], 1)
                                            local_t2p_l14317_6ac1969489_37 = _roots.bind(_Cell(value_37))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_39 = _roots.keep(local_t2p_l14317_6ac1969489_37)
                                        value_40 = value_39
                                    local_t2p_l14318_93a56944d0_40 = _roots.bind(_Cell(value_40))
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
                                    try:
                                        local_t2p_l14319_c59d331336_41 = 2.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_43 = local_t2p_l14319_c59d331336_41
                                                value_44 = local_t2p_l14316_d131eaabf5_33.get()
                                                if value_44 is None:
                                                    raise PortableFault(1, None)
                                                value_45 = value_44.get()
                                                value_46 = len(value_45.cells)
                                                value_47 = int(value_46) & ((1 << 64) - 1)
                                                value_48 = float(value_47)
                                                value_49 = value_43 < value_48
                                                value_50 = value_49
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_50:
                                                break
                                            try:
                                                def value_51():
                                                    nonlocal local_t2p_l14314_5f75f44fd7_1, local_t2p_l14319_c59d331336_41
                                                    with _roots.heap.statement_context:
                                                        value_52 = local_t2p_l14316_d131eaabf5_33.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        if value_52 is None:
                                                            raise PortableFault(1, None)
                                                        value_53 = value_52.get()
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = local_t2p_l14319_c59d331336_41
                                                        value_55 = value_54
                                                        if math.isnan(value_55):
                                                            value_55 = 0
                                                        elif math.isinf(value_55):
                                                            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                                        else:
                                                            value_55 = int(value_55)
                                                        value_56 = int(value_55) & ((1 << 64) - 1)
                                                        if value_56 < 0 or value_56 >= len(value_53.cells):
                                                            raise PortableFault(1, None)
                                                        value_57 = value_53.cells[value_56].get()
                                                        value_58 = local_t2p_l14316_d131eaabf5_33.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l14319_c59d331336_41
                                                        value_61 = value_60 - 2.0
                                                        value_62 = value_61
                                                        if math.isnan(value_62):
                                                            value_62 = 0
                                                        elif math.isinf(value_62):
                                                            value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                                        else:
                                                            value_62 = int(value_62)
                                                        value_63 = int(value_62) & ((1 << 64) - 1)
                                                        if value_63 < 0 or value_63 >= len(value_59.cells):
                                                            raise PortableFault(1, None)
                                                        value_64 = value_59.cells[value_63].get()
                                                        value_65 = value_57 < value_64
                                                        if value_65:
                                                            with _roots.heap.statement_context:
                                                                value_66 = local_t2p_l14318_93a56944d0_40.get()
                                                                _stmt_stack[-1].append(value_66)
                                                                if value_66 is None:
                                                                    raise PortableFault(1, None)
                                                                value_67 = value_66.get()
                                                                _stmt_stack[-1].append(value_67)
                                                                value_68 = local_t2p_l14319_c59d331336_41
                                                                value_69 = value_67.capacity
                                                                try:
                                                                    value_67.cells.append(_Cell(value_68))
                                                                    value_70 = len(value_67.cells)
                                                                    value_67.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                                                    if value_67.capacity != value_69:
                                                                        value_67.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_51()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_71():
                                                    nonlocal local_t2p_l14314_5f75f44fd7_1, local_t2p_l14319_c59d331336_41
                                                    try:
                                                        value_72 = local_t2p_l14319_c59d331336_41
                                                        value_73 = value_72 + 2.0
                                                        local_t2p_l14319_c59d331336_41 = value_73
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_71()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l14318_93a56944d0_40.get()
                                    _stmt_stack[-1].append(value_74)
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = len(value_75.cells)
                                    value_77 = int(value_76) & ((1 << 64) - 1)
                                    value_78 = float(value_77)
                                    value_79 = value_78 == 1.0
                                    if value_79:
                                        def value_80():
                                            nonlocal local_t2p_l14314_5f75f44fd7_1
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_80()
                                    else:
                                        pass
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
                                    value_81 = local_t2p_l14318_93a56944d0_40.get()
                                    _stmt_stack[-1].append(value_81)
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l14316_d131eaabf5_33.get()
                                    _stmt_stack[-1].append(value_83)
                                    if value_83 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_83.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = len(value_84.cells)
                                    value_86 = int(value_85) & ((1 << 64) - 1)
                                    value_87 = float(value_86)
                                    value_88 = value_82.capacity
                                    try:
                                        value_82.cells.append(_Cell(value_87))
                                        value_89 = len(value_82.cells)
                                        value_82.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                                        if value_82.capacity != value_88:
                                            value_82.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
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
                                    with _roots.heap.scope_context:
                                        try:
                                            value_90 = _Vector([], 0)
                                            local_t2p_l14320_7214851d5f_90 = _roots.bind(_Cell(value_90))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_92 = _roots.keep(local_t2p_l14320_7214851d5f_90)
                                        value_93 = value_92
                                    local_t2p_l14321_2824b3f3ef_93 = _roots.bind(_Cell(value_93))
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
                                    try:
                                        local_t2p_l14322_e58b6cc23f_94 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_96 = local_t2p_l14322_e58b6cc23f_94
                                                value_97 = value_96 + 1.0
                                                value_98 = local_t2p_l14318_93a56944d0_40.get()
                                                if value_98 is None:
                                                    raise PortableFault(1, None)
                                                value_99 = value_98.get()
                                                value_100 = len(value_99.cells)
                                                value_101 = int(value_100) & ((1 << 64) - 1)
                                                value_102 = float(value_101)
                                                value_103 = value_97 < value_102
                                                value_104 = value_103
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_104:
                                                break
                                            try:
                                                def value_105():
                                                    nonlocal local_t2p_l14314_5f75f44fd7_1, local_t2p_l14322_e58b6cc23f_94
                                                    try:
                                                        value_106 = local_t2p_l14318_93a56944d0_40.get()
                                                        if value_106 is None:
                                                            raise PortableFault(1, None)
                                                        value_107 = value_106.get()
                                                        value_108 = local_t2p_l14322_e58b6cc23f_94
                                                        value_109 = value_108 + 1.0
                                                        value_110 = value_109
                                                        if math.isnan(value_110):
                                                            value_110 = 0
                                                        elif math.isinf(value_110):
                                                            value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                                        else:
                                                            value_110 = int(value_110)
                                                        value_111 = int(value_110) & ((1 << 64) - 1)
                                                        if value_111 < 0 or value_111 >= len(value_107.cells):
                                                            raise PortableFault(1, None)
                                                        value_112 = value_107.cells[value_111].get()
                                                        local_t2p_l14323_86bf643529_112 = value_112
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l14322_e58b6cc23f_94
                                                        value_115 = value_114 + 2.0
                                                        value_116 = local_t2p_l14318_93a56944d0_40.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        if value_116 is None:
                                                            raise PortableFault(1, None)
                                                        value_117 = value_116.get()
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = len(value_117.cells)
                                                        value_119 = int(value_118) & ((1 << 64) - 1)
                                                        value_120 = float(value_119)
                                                        value_121 = value_115 < value_120
                                                        if value_121:
                                                            value_123 = local_t2p_l14318_93a56944d0_40.get()
                                                            _stmt_stack[-1].append(value_123)
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = local_t2p_l14322_e58b6cc23f_94
                                                            value_126 = value_125 + 2.0
                                                            value_127 = value_126
                                                            if math.isnan(value_127):
                                                                value_127 = 0
                                                            elif math.isinf(value_127):
                                                                value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                                            else:
                                                                value_127 = int(value_127)
                                                            value_128 = int(value_127) & ((1 << 64) - 1)
                                                            if value_128 < 0 or value_128 >= len(value_124.cells):
                                                                raise PortableFault(1, None)
                                                            value_129 = value_124.cells[value_128].get()
                                                            value_122 = value_129
                                                        else:
                                                            value_130 = local_t2p_l14323_86bf643529_112
                                                            value_122 = value_130
                                                        local_t2p_l14324_724569df9f_130 = value_122
                                                    try:
                                                        value_132 = local_t2p_l14318_93a56944d0_40.get()
                                                        if value_132 is None:
                                                            raise PortableFault(1, None)
                                                        value_133 = value_132.get()
                                                        value_134 = local_t2p_l14322_e58b6cc23f_94
                                                        value_135 = value_134
                                                        if math.isnan(value_135):
                                                            value_135 = 0
                                                        elif math.isinf(value_135):
                                                            value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                                                        else:
                                                            value_135 = int(value_135)
                                                        value_136 = int(value_135) & ((1 << 64) - 1)
                                                        if value_136 < 0 or value_136 >= len(value_133.cells):
                                                            raise PortableFault(1, None)
                                                        value_137 = value_133.cells[value_136].get()
                                                        local_t2p_l14325_1b1cd61695_137 = value_137
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_139 = local_t2p_l14323_86bf643529_112
                                                        local_t2p_l14326_c41e798d4c_139 = value_139
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_141 = local_t2p_l14325_1b1cd61695_137
                                                                value_142 = local_t2p_l14323_86bf643529_112
                                                                value_143 = value_141 < value_142
                                                                value_144 = value_143
                                                                if not value_143:
                                                                    value_145 = local_t2p_l14326_c41e798d4c_139
                                                                    value_146 = local_t2p_l14324_724569df9f_130
                                                                    value_147 = value_145 < value_146
                                                                    value_144 = value_147
                                                                value_148 = value_144
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_148:
                                                                break
                                                            try:
                                                                try:
                                                                    value_149 = local_t2p_l14326_c41e798d4c_139
                                                                    value_150 = local_t2p_l14324_724569df9f_130
                                                                    value_151 = value_149 >= value_150
                                                                    value_152 = value_151
                                                                    if not value_151:
                                                                        value_153 = local_t2p_l14325_1b1cd61695_137
                                                                        value_154 = local_t2p_l14323_86bf643529_112
                                                                        value_155 = value_153 < value_154
                                                                        value_156 = value_155
                                                                        if value_155:
                                                                            value_157 = local_t2p_l14316_d131eaabf5_33.get()
                                                                            if value_157 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_158 = value_157.get()
                                                                            value_159 = local_t2p_l14325_1b1cd61695_137
                                                                            value_160 = value_159
                                                                            if math.isnan(value_160):
                                                                                value_160 = 0
                                                                            elif math.isinf(value_160):
                                                                                value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                                                                            else:
                                                                                value_160 = int(value_160)
                                                                            value_161 = int(value_160) & ((1 << 64) - 1)
                                                                            if value_161 < 0 or value_161 >= len(value_158.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_162 = value_158.cells[value_161].get()
                                                                            value_163 = local_t2p_l14316_d131eaabf5_33.get()
                                                                            if value_163 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_164 = value_163.get()
                                                                            value_165 = local_t2p_l14326_c41e798d4c_139
                                                                            value_166 = value_165
                                                                            if math.isnan(value_166):
                                                                                value_166 = 0
                                                                            elif math.isinf(value_166):
                                                                                value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                                                            else:
                                                                                value_166 = int(value_166)
                                                                            value_167 = int(value_166) & ((1 << 64) - 1)
                                                                            if value_167 < 0 or value_167 >= len(value_164.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_168 = value_164.cells[value_167].get()
                                                                            value_169 = value_162 <= value_168
                                                                            value_156 = value_169
                                                                        value_152 = value_156
                                                                    local_t2p_l14327_04dea8bc83_169 = value_152
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_171 = local_t2p_l14327_04dea8bc83_169
                                                                    if value_171:
                                                                        value_173 = local_t2p_l14325_1b1cd61695_137
                                                                        value_172 = value_173
                                                                    else:
                                                                        value_174 = local_t2p_l14326_c41e798d4c_139
                                                                        value_172 = value_174
                                                                    local_t2p_l14328_d74bde0662_174 = value_172
                                                                with _roots.heap.statement_context:
                                                                    value_176 = local_t2p_l14321_2824b3f3ef_93.get()
                                                                    _stmt_stack[-1].append(value_176)
                                                                    if value_176 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_177 = value_176.get()
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = local_t2p_l14316_d131eaabf5_33.get()
                                                                    _stmt_stack[-1].append(value_178)
                                                                    if value_178 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_179 = value_178.get()
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = local_t2p_l14328_d74bde0662_174
                                                                    value_181 = value_180
                                                                    if math.isnan(value_181):
                                                                        value_181 = 0
                                                                    elif math.isinf(value_181):
                                                                        value_181 = ((1 << 64) - 1) if value_181 > 0 else 0
                                                                    else:
                                                                        value_181 = int(value_181)
                                                                    value_182 = int(value_181) & ((1 << 64) - 1)
                                                                    if value_182 < 0 or value_182 >= len(value_179.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_183 = value_179.cells[value_182].get()
                                                                    value_184 = value_177.capacity
                                                                    try:
                                                                        value_177.cells.append(_Cell(value_183))
                                                                        value_185 = len(value_177.cells)
                                                                        value_177.capacity = value_184 if value_185 <= value_184 else max(value_185, max(1, value_184 * 2))
                                                                        if value_177.capacity != value_184:
                                                                            value_177.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_186 = local_t2p_l14321_2824b3f3ef_93.get()
                                                                    _stmt_stack[-1].append(value_186)
                                                                    if value_186 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_187 = value_186.get()
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = local_t2p_l14316_d131eaabf5_33.get()
                                                                    _stmt_stack[-1].append(value_188)
                                                                    if value_188 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_189 = value_188.get()
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = local_t2p_l14328_d74bde0662_174
                                                                    value_191 = value_190 + 1.0
                                                                    value_192 = value_191
                                                                    if math.isnan(value_192):
                                                                        value_192 = 0
                                                                    elif math.isinf(value_192):
                                                                        value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                                                    else:
                                                                        value_192 = int(value_192)
                                                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                                                    if value_193 < 0 or value_193 >= len(value_189.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_194 = value_189.cells[value_193].get()
                                                                    value_195 = value_187.capacity
                                                                    try:
                                                                        value_187.cells.append(_Cell(value_194))
                                                                        value_196 = len(value_187.cells)
                                                                        value_187.capacity = value_195 if value_196 <= value_195 else max(value_196, max(1, value_195 * 2))
                                                                        if value_187.capacity != value_195:
                                                                            value_187.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_197 = local_t2p_l14327_04dea8bc83_169
                                                                    if value_197:
                                                                        try:
                                                                            value_198 = local_t2p_l14325_1b1cd61695_137
                                                                            value_199 = value_198 + 2.0
                                                                            local_t2p_l14325_1b1cd61695_137 = value_199
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        try:
                                                                            value_200 = local_t2p_l14326_c41e798d4c_139
                                                                            value_201 = value_200 + 2.0
                                                                            local_t2p_l14326_c41e798d4c_139 = value_201
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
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
                                                value_105()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_202():
                                                    nonlocal local_t2p_l14314_5f75f44fd7_1, local_t2p_l14322_e58b6cc23f_94
                                                    try:
                                                        value_203 = local_t2p_l14322_e58b6cc23f_94
                                                        value_204 = value_203 + 2.0
                                                        local_t2p_l14322_e58b6cc23f_94 = value_204
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_202()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_205 = local_t2p_l14321_2824b3f3ef_93.get()
                                    local_t2p_l14316_d131eaabf5_33.value = value_205
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_206 = _Vector([], 0)
                        local_t2p_l14329_17acf4cc67_206 = _roots.bind(_Cell(value_206))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_208 = _roots.keep(local_t2p_l14329_17acf4cc67_206)
                    value_209 = value_208
                local_t2p_l14330_d3cb3aecd2_209 = _roots.bind(_Cell(value_209))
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
                try:
                    local_t2p_l14331_46a27b663f_210 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_212 = local_t2p_l14331_46a27b663f_210
                            value_213 = local_t2p_l14316_d131eaabf5_33.get()
                            if value_213 is None:
                                raise PortableFault(1, None)
                            value_214 = value_213.get()
                            value_215 = len(value_214.cells)
                            value_216 = int(value_215) & ((1 << 64) - 1)
                            value_217 = float(value_216)
                            value_218 = value_212 < value_217
                            value_219 = value_218
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_219:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_220 = local_t2p_l14330_d3cb3aecd2_209.get()
                                _stmt_stack[-1].append(value_220)
                                if value_220 is None:
                                    raise PortableFault(1, None)
                                value_221 = value_220.get()
                                _stmt_stack[-1].append(value_221)
                                value_222 = len(value_221.cells)
                                value_223 = int(value_222) & ((1 << 64) - 1)
                                value_224 = float(value_223)
                                value_225 = value_224 > 0.0
                                value_226 = value_225
                                if value_225:
                                    value_227 = local_t2p_l14316_d131eaabf5_33.get()
                                    _stmt_stack[-1].append(value_227)
                                    if value_227 is None:
                                        raise PortableFault(1, None)
                                    value_228 = value_227.get()
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = local_t2p_l14331_46a27b663f_210
                                    value_230 = value_229
                                    if math.isnan(value_230):
                                        value_230 = 0
                                    elif math.isinf(value_230):
                                        value_230 = ((1 << 64) - 1) if value_230 > 0 else 0
                                    else:
                                        value_230 = int(value_230)
                                    value_231 = int(value_230) & ((1 << 64) - 1)
                                    if value_231 < 0 or value_231 >= len(value_228.cells):
                                        raise PortableFault(1, None)
                                    value_232 = value_228.cells[value_231].get()
                                    value_233 = local_t2p_l14330_d3cb3aecd2_209.get()
                                    _stmt_stack[-1].append(value_233)
                                    if value_233 is None:
                                        raise PortableFault(1, None)
                                    value_234 = value_233.get()
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = local_t2p_l14330_d3cb3aecd2_209.get()
                                    _stmt_stack[-1].append(value_235)
                                    if value_235 is None:
                                        raise PortableFault(1, None)
                                    value_236 = value_235.get()
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = len(value_236.cells)
                                    value_238 = int(value_237) & ((1 << 64) - 1)
                                    value_239 = float(value_238)
                                    value_240 = value_239 - 1.0
                                    value_241 = value_240
                                    if math.isnan(value_241):
                                        value_241 = 0
                                    elif math.isinf(value_241):
                                        value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                                    else:
                                        value_241 = int(value_241)
                                    value_242 = int(value_241) & ((1 << 64) - 1)
                                    if value_242 < 0 or value_242 >= len(value_234.cells):
                                        raise PortableFault(1, None)
                                    value_243 = value_234.cells[value_242].get()
                                    value_244 = value_243 + 1.0
                                    value_245 = value_232 <= value_244
                                    value_226 = value_245
                                if value_226:
                                    with _roots.heap.statement_context:
                                        value_246 = local_t2p_l14316_d131eaabf5_33.get()
                                        _stmt_stack[-1].append(value_246)
                                        if value_246 is None:
                                            raise PortableFault(1, None)
                                        value_247 = value_246.get()
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = local_t2p_l14331_46a27b663f_210
                                        value_249 = value_248 + 1.0
                                        value_250 = value_249
                                        if math.isnan(value_250):
                                            value_250 = 0
                                        elif math.isinf(value_250):
                                            value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
                                        else:
                                            value_250 = int(value_250)
                                        value_251 = int(value_250) & ((1 << 64) - 1)
                                        if value_251 < 0 or value_251 >= len(value_247.cells):
                                            raise PortableFault(1, None)
                                        value_252 = value_247.cells[value_251].get()
                                        value_253 = local_t2p_l14330_d3cb3aecd2_209.get()
                                        _stmt_stack[-1].append(value_253)
                                        if value_253 is None:
                                            raise PortableFault(1, None)
                                        value_254 = value_253.get()
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = local_t2p_l14330_d3cb3aecd2_209.get()
                                        _stmt_stack[-1].append(value_255)
                                        if value_255 is None:
                                            raise PortableFault(1, None)
                                        value_256 = value_255.get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = len(value_256.cells)
                                        value_258 = int(value_257) & ((1 << 64) - 1)
                                        value_259 = float(value_258)
                                        value_260 = value_259 - 1.0
                                        value_261 = value_260
                                        if math.isnan(value_261):
                                            value_261 = 0
                                        elif math.isinf(value_261):
                                            value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                        else:
                                            value_261 = int(value_261)
                                        value_262 = int(value_261) & ((1 << 64) - 1)
                                        if value_262 < 0 or value_262 >= len(value_254.cells):
                                            raise PortableFault(1, None)
                                        value_263 = value_254.cells[value_262].get()
                                        value_264 = value_252 > value_263
                                        if value_264:
                                            def value_265():
                                                nonlocal local_t2p_l14314_5f75f44fd7_1, local_t2p_l14331_46a27b663f_210
                                                try:
                                                    value_266 = None
                                                    try:
                                                        value_268 = local_t2p_l14330_d3cb3aecd2_209.get()
                                                        if value_268 is None:
                                                            raise PortableFault(1, None)
                                                        value_269 = value_268.get()
                                                        value_267 = value_269
                                                    except PortableFault as value_270:
                                                        value_266 = value_270
                                                        value_267 = None
                                                    value_271 = local_t2p_l14330_d3cb3aecd2_209.get()
                                                    if value_271 is None:
                                                        raise PortableFault(1, None)
                                                    value_272 = value_271.get()
                                                    value_273 = len(value_272.cells)
                                                    value_274 = int(value_273) & ((1 << 64) - 1)
                                                    value_275 = float(value_274)
                                                    value_276 = value_275 - 1.0
                                                    value_277 = value_276
                                                    if math.isnan(value_277):
                                                        value_277 = 0
                                                    elif math.isinf(value_277):
                                                        value_277 = ((1 << 64) - 1) if value_277 > 0 else 0
                                                    else:
                                                        value_277 = int(value_277)
                                                    value_278 = int(value_277) & ((1 << 64) - 1)
                                                    value_279 = local_t2p_l14316_d131eaabf5_33.get()
                                                    if value_279 is None:
                                                        raise PortableFault(1, None)
                                                    value_280 = value_279.get()
                                                    value_281 = local_t2p_l14331_46a27b663f_210
                                                    value_282 = value_281 + 1.0
                                                    value_283 = value_282
                                                    if math.isnan(value_283):
                                                        value_283 = 0
                                                    elif math.isinf(value_283):
                                                        value_283 = ((1 << 64) - 1) if value_283 > 0 else 0
                                                    else:
                                                        value_283 = int(value_283)
                                                    value_284 = int(value_283) & ((1 << 64) - 1)
                                                    if value_284 < 0 or value_284 >= len(value_280.cells):
                                                        raise PortableFault(1, None)
                                                    value_285 = value_280.cells[value_284].get()
                                                    if value_266 is not None:
                                                        raise value_266
                                                    if value_278 < 0 or value_278 >= len(value_267.cells):
                                                        raise PortableFault(1, None)
                                                    value_267.cells[value_278].value = value_285
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_265()
                                        else:
                                            pass
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_286 = local_t2p_l14330_d3cb3aecd2_209.get()
                                        _stmt_stack[-1].append(value_286)
                                        if value_286 is None:
                                            raise PortableFault(1, None)
                                        value_287 = value_286.get()
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = local_t2p_l14316_d131eaabf5_33.get()
                                        _stmt_stack[-1].append(value_288)
                                        if value_288 is None:
                                            raise PortableFault(1, None)
                                        value_289 = value_288.get()
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = local_t2p_l14331_46a27b663f_210
                                        value_291 = value_290
                                        if math.isnan(value_291):
                                            value_291 = 0
                                        elif math.isinf(value_291):
                                            value_291 = ((1 << 64) - 1) if value_291 > 0 else 0
                                        else:
                                            value_291 = int(value_291)
                                        value_292 = int(value_291) & ((1 << 64) - 1)
                                        if value_292 < 0 or value_292 >= len(value_289.cells):
                                            raise PortableFault(1, None)
                                        value_293 = value_289.cells[value_292].get()
                                        value_294 = value_287.capacity
                                        try:
                                            value_287.cells.append(_Cell(value_293))
                                            value_295 = len(value_287.cells)
                                            value_287.capacity = value_294 if value_295 <= value_294 else max(value_295, max(1, value_294 * 2))
                                            if value_287.capacity != value_294:
                                                value_287.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                        value_296 = local_t2p_l14330_d3cb3aecd2_209.get()
                                        _stmt_stack[-1].append(value_296)
                                        if value_296 is None:
                                            raise PortableFault(1, None)
                                        value_297 = value_296.get()
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = local_t2p_l14316_d131eaabf5_33.get()
                                        _stmt_stack[-1].append(value_298)
                                        if value_298 is None:
                                            raise PortableFault(1, None)
                                        value_299 = value_298.get()
                                        _stmt_stack[-1].append(value_299)
                                        value_300 = local_t2p_l14331_46a27b663f_210
                                        value_301 = value_300 + 1.0
                                        value_302 = value_301
                                        if math.isnan(value_302):
                                            value_302 = 0
                                        elif math.isinf(value_302):
                                            value_302 = ((1 << 64) - 1) if value_302 > 0 else 0
                                        else:
                                            value_302 = int(value_302)
                                        value_303 = int(value_302) & ((1 << 64) - 1)
                                        if value_303 < 0 or value_303 >= len(value_299.cells):
                                            raise PortableFault(1, None)
                                        value_304 = value_299.cells[value_303].get()
                                        value_305 = value_297.capacity
                                        try:
                                            value_297.cells.append(_Cell(value_304))
                                            value_306 = len(value_297.cells)
                                            value_297.capacity = value_305 if value_306 <= value_305 else max(value_306, max(1, value_305 * 2))
                                            if value_297.capacity != value_305:
                                                value_297.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_307 = local_t2p_l14331_46a27b663f_210
                                value_308 = value_307 + 2.0
                                local_t2p_l14331_46a27b663f_210 = value_308
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_309 = local_t2p_l14330_d3cb3aecd2_209.get()
                _roots.operands[0].append(value_309)
                return value_309
            finally:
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

_linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a = False
def fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a(state, local_t2p_l14334_debbbe14d5_0, local_t2p_l14335_8a0ab00691_1):
    "Generated function: fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a"
    global _linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a, unit_5a6dc32cde16, unit_73e301235121, unit_8bbb157562b1, unit_9770eb13ba5c, unit_ac2a4879f67a, unit_ba81cffc06f1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a = True
    with state._heap.frame(state, (local_t2p_l14334_debbbe14d5_0, local_t2p_l14335_8a0ab00691_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14336_9951587c13_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l14336_9951587c13_2
                            value_5 = state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l14336_9951587c13_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l14334_debbbe14d5_0.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _storage._copy_722c8d56560652(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_19, value_22)
                                value_24 = value_23
                                if value_23:
                                    value_25 = state.global_t2p_rt_regexp_ts_compiledFlags_2188____5508a645fa.get()
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l14336_9951587c13_2
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    value_31 = local_t2p_l14335_8a0ab00691_1.get()
                                    value_32 = value_30 == value_31
                                    value_24 = value_32
                                if value_24:
                                    try:
                                        value_33 = state.global_t2p_rt_regexp_ts_compiledPrograms_2143___ac8a41d80b.get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l14336_9951587c13_2
                                        value_36 = value_35
                                        if math.isnan(value_36):
                                            value_36 = 0
                                        elif math.isinf(value_36):
                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                        else:
                                            value_36 = int(value_36)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        if value_37 < 0 or value_37 >= len(value_34.cells):
                                            raise PortableFault(1, None)
                                        value_38 = value_34.cells[value_37].get()
                                        _roots.operands[0].append(value_38)
                                        return value_38
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l14336_9951587c13_2
                                value_40 = value_39 + 1.0
                                local_t2p_l14336_9951587c13_2 = value_40
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                with _roots.heap.scope_context:
                    try:
                        value_41 = local_t2p_l14335_8a0ab00691_1.get()
                        value_42 = value_41.encode('utf-16-le')
                        def value_43(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_44 = value_43(value_42)
                        local_t2p_l14337_b719ff2c23_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l14337_b719ff2c23_44)
                    value_47 = value_46
                local_t2p_l14338_1e827078ff_47 = value_47
                _roots.scopes[-1].append(local_t2p_l14338_1e827078ff_47)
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
            try:
                local_t2p_l14339_0a4af2be98_48 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14340_6bf3fcca9c_49 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14341_b9d4dab057_50 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14342_355dc149e7_51 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14343_ded54ed28e_52 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14344_5d1117586b_53 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14345_81ffc8e8ac_54 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14346_c07781ba63_55 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14347_d94bb0c1f4_56 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_58 = local_t2p_l14347_d94bb0c1f4_56
                            value_59 = local_t2p_l14338_1e827078ff_47
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            value_61 = len(value_60.cells)
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            value_63 = float(value_62)
                            value_64 = value_58 < value_63
                            value_65 = value_64
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_65:
                            break
                        try:
                            try:
                                value_66 = local_t2p_l14338_1e827078ff_47
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                value_68 = local_t2p_l14347_d94bb0c1f4_56
                                value_69 = value_68
                                if math.isnan(value_69):
                                    value_69 = 0
                                elif math.isinf(value_69):
                                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                else:
                                    value_69 = int(value_69)
                                value_70 = int(value_69) & ((1 << 64) - 1)
                                if value_70 < 0 or value_70 >= len(value_67.cells):
                                    raise PortableFault(1, None)
                                value_71 = value_67.cells[value_70].get()
                                local_t2p_l14348_282d9cb769_71 = value_71
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l14349_8d3005a09f_72 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_74 = local_t2p_l14348_282d9cb769_71
                                value_75 = value_74 == 103.0
                                if value_75:
                                    try:
                                        value_76 = local_t2p_l14340_6bf3fcca9c_49
                                        local_t2p_l14349_8d3005a09f_72 = value_76
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l14340_6bf3fcca9c_49 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_77 = local_t2p_l14348_282d9cb769_71
                                        value_78 = value_77 == 105.0
                                        if value_78:
                                            def value_79():
                                                nonlocal local_t2p_l14339_0a4af2be98_48, local_t2p_l14340_6bf3fcca9c_49, local_t2p_l14341_b9d4dab057_50, local_t2p_l14342_355dc149e7_51, local_t2p_l14343_ded54ed28e_52, local_t2p_l14344_5d1117586b_53, local_t2p_l14345_81ffc8e8ac_54, local_t2p_l14346_c07781ba63_55, local_t2p_l14347_d94bb0c1f4_56, local_t2p_l14348_282d9cb769_71, local_t2p_l14349_8d3005a09f_72
                                                try:
                                                    value_80 = local_t2p_l14341_b9d4dab057_50
                                                    local_t2p_l14349_8d3005a09f_72 = value_80
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l14341_b9d4dab057_50 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_79()
                                        else:
                                            def value_81():
                                                nonlocal local_t2p_l14339_0a4af2be98_48, local_t2p_l14340_6bf3fcca9c_49, local_t2p_l14341_b9d4dab057_50, local_t2p_l14342_355dc149e7_51, local_t2p_l14343_ded54ed28e_52, local_t2p_l14344_5d1117586b_53, local_t2p_l14345_81ffc8e8ac_54, local_t2p_l14346_c07781ba63_55, local_t2p_l14347_d94bb0c1f4_56, local_t2p_l14348_282d9cb769_71, local_t2p_l14349_8d3005a09f_72
                                                with _roots.heap.statement_context:
                                                    value_82 = local_t2p_l14348_282d9cb769_71
                                                    value_83 = value_82 == 109.0
                                                    if value_83:
                                                        try:
                                                            value_84 = local_t2p_l14342_355dc149e7_51
                                                            local_t2p_l14349_8d3005a09f_72 = value_84
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            local_t2p_l14342_355dc149e7_51 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_85 = local_t2p_l14348_282d9cb769_71
                                                            value_86 = value_85 == 115.0
                                                            if value_86:
                                                                try:
                                                                    value_87 = local_t2p_l14343_ded54ed28e_52
                                                                    local_t2p_l14349_8d3005a09f_72 = value_87
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    local_t2p_l14343_ded54ed28e_52 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_88 = local_t2p_l14348_282d9cb769_71
                                                                    value_89 = value_88 == 117.0
                                                                    if value_89:
                                                                        try:
                                                                            value_90 = local_t2p_l14344_5d1117586b_53
                                                                            value_91 = value_90
                                                                            if not value_90:
                                                                                value_92 = local_t2p_l14345_81ffc8e8ac_54
                                                                                value_91 = value_92
                                                                            local_t2p_l14349_8d3005a09f_72 = value_91
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            local_t2p_l14344_5d1117586b_53 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_93 = local_t2p_l14348_282d9cb769_71
                                                                            value_94 = value_93 == 118.0
                                                                            if value_94:
                                                                                try:
                                                                                    value_95 = local_t2p_l14345_81ffc8e8ac_54
                                                                                    value_96 = value_95
                                                                                    if not value_95:
                                                                                        value_97 = local_t2p_l14344_5d1117586b_53
                                                                                        value_96 = value_97
                                                                                    local_t2p_l14349_8d3005a09f_72 = value_96
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                try:
                                                                                    local_t2p_l14345_81ffc8e8ac_54 = True
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_98 = local_t2p_l14348_282d9cb769_71
                                                                                    value_99 = value_98 == 121.0
                                                                                    if value_99:
                                                                                        def value_100():
                                                                                            nonlocal local_t2p_l14339_0a4af2be98_48, local_t2p_l14340_6bf3fcca9c_49, local_t2p_l14341_b9d4dab057_50, local_t2p_l14342_355dc149e7_51, local_t2p_l14343_ded54ed28e_52, local_t2p_l14344_5d1117586b_53, local_t2p_l14345_81ffc8e8ac_54, local_t2p_l14346_c07781ba63_55, local_t2p_l14347_d94bb0c1f4_56, local_t2p_l14348_282d9cb769_71, local_t2p_l14349_8d3005a09f_72
                                                                                            try:
                                                                                                value_101 = local_t2p_l14346_c07781ba63_55
                                                                                                local_t2p_l14349_8d3005a09f_72 = value_101
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            try:
                                                                                                local_t2p_l14346_c07781ba63_55 = True
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_100()
                                                                                    else:
                                                                                        def value_102():
                                                                                            nonlocal local_t2p_l14339_0a4af2be98_48, local_t2p_l14340_6bf3fcca9c_49, local_t2p_l14341_b9d4dab057_50, local_t2p_l14342_355dc149e7_51, local_t2p_l14343_ded54ed28e_52, local_t2p_l14344_5d1117586b_53, local_t2p_l14345_81ffc8e8ac_54, local_t2p_l14346_c07781ba63_55, local_t2p_l14347_d94bb0c1f4_56, local_t2p_l14348_282d9cb769_71, local_t2p_l14349_8d3005a09f_72
                                                                                            with _roots.heap.statement_context:
                                                                                                value_103 = local_t2p_l14348_282d9cb769_71
                                                                                                value_104 = value_103 == 100.0
                                                                                                if value_104:
                                                                                                    try:
                                                                                                        value_105 = local_t2p_l14339_0a4af2be98_48
                                                                                                        local_t2p_l14349_8d3005a09f_72 = value_105
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    try:
                                                                                                        local_t2p_l14339_0a4af2be98_48 = True
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                else:
                                                                                                    try:
                                                                                                        local_t2p_l14349_8d3005a09f_72 = True
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                        value_102()
                                            value_81()
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l14349_8d3005a09f_72
                                if value_106:
                                    _stmt_stack.append([])
                                    try:
                                        value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l14335_8a0ab00691_1.get()
                                        value_110 = value_109 + "'"
                                        value_111 = "Invalid flags supplied to RegExp constructor '" + value_110
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_108, value_112)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_114)
                                        _stmt_stack[-1].append(value_115)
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
                                else:
                                    pass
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_116 = local_t2p_l14347_d94bb0c1f4_56
                                value_117 = value_116 + 1.0
                                local_t2p_l14347_d94bb0c1f4_56 = value_117
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l14334_debbbe14d5_0.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _storage._copy_722c8d56560652(value_118, False)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_120)
                _stmt_stack[-1].append(value_121)
                local_t2p_l14350_3c8469e9fa_121 = value_121
                _roots.scopes[-1].append(local_t2p_l14350_3c8469e9fa_121)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l14350_3c8469e9fa_121
                        value_124 = local_t2p_l14344_5d1117586b_53
                        value_125 = value_124
                        if not value_124:
                            value_126 = local_t2p_l14345_81ffc8e8ac_54
                            value_125 = value_126
                        value_127 = local_t2p_l14345_81ffc8e8ac_54
                        value_128 = local_t2p_l14341_b9d4dab057_50
                        value_129 = local_t2p_l14343_ded54ed28e_52
                        value_130 = local_t2p_l14342_355dc149e7_51
                        with _roots.heap.scope_context:
                            try:
                                value_131 = _Vector([], 0)
                                local_t2p_l14351_6040464bf4_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l14351_6040464bf4_131)
                            value_134 = value_133
                        value_135 = local_t2p_l14334_debbbe14d5_0.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _storage._copy_722c8d56560652(value_135, False)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l14335_8a0ab00691_1.get()
                        value_138 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0(value_123, 0.0, value_125, value_127, value_128, value_129, value_130, 0.0, value_134, 0.0, value_136, value_137, 0.0, 0.0, False))
                        local_t2p_l14352_6c7474a629_138 = _roots.bind(_Cell(value_138))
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
                    value_140 = _roots.keep(local_t2p_l14352_6c7474a629_138)
                    value_141 = value_140
                local_t2p_l14353_5b23fce4d7_141 = _roots.bind(_Cell(value_141))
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
                value_143 = None
                try:
                    value_145 = local_t2p_l14353_5b23fce4d7_141.get()
                    _stmt_stack[-1].append(value_145)
                    if value_145 is None:
                        raise PortableFault(1, None)
                    value_146 = value_145.get()
                    _stmt_stack[-1].append(value_146)
                    value_144 = value_146
                except PortableFault as value_147:
                    value_143 = value_147
                    value_144 = None
                value_148 = local_t2p_l14353_5b23fce4d7_141.get()
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df(state, value_149)
                _stmt_stack[-1].append(value_150)
                if value_143 is not None:
                    raise value_143
                value_144._cell(8).value = value_150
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
                try:
                    local_t2p_l14354_7399d43443_150 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_152 = local_t2p_l14354_7399d43443_150
                            value_153 = local_t2p_l14353_5b23fce4d7_141.get()
                            if value_153 is None:
                                raise PortableFault(1, None)
                            value_154 = value_153.get()
                            value_155 = (value_154._fields[8].get() if value_154._addressed & (1 << 8) else value_154._fields[8])
                            if value_155 is None:
                                raise PortableFault(1, None)
                            value_156 = value_155.get()
                            value_157 = len(value_156.cells)
                            value_158 = int(value_157) & ((1 << 64) - 1)
                            value_159 = float(value_158)
                            value_160 = value_152 < value_159
                            value_161 = value_160
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_161:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l14355_d4a2e07921_161 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_163 = local_t2p_l14355_d4a2e07921_161
                                            value_164 = local_t2p_l14354_7399d43443_150
                                            value_165 = value_163 < value_164
                                            value_166 = value_165
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_166:
                                            break
                                        try:
                                            def value_167():
                                                nonlocal local_t2p_l14339_0a4af2be98_48, local_t2p_l14340_6bf3fcca9c_49, local_t2p_l14341_b9d4dab057_50, local_t2p_l14342_355dc149e7_51, local_t2p_l14343_ded54ed28e_52, local_t2p_l14344_5d1117586b_53, local_t2p_l14345_81ffc8e8ac_54, local_t2p_l14346_c07781ba63_55, local_t2p_l14354_7399d43443_150, local_t2p_l14355_d4a2e07921_161
                                                with _roots.heap.statement_context:
                                                    value_168 = local_t2p_l14353_5b23fce4d7_141.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    if value_168 is None:
                                                        raise PortableFault(1, None)
                                                    value_169 = value_168.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = (value_169._fields[8].get() if value_169._addressed & (1 << 8) else value_169._fields[8])
                                                    _stmt_stack[-1].append(value_170)
                                                    if value_170 is None:
                                                        raise PortableFault(1, None)
                                                    value_171 = value_170.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = local_t2p_l14354_7399d43443_150
                                                    value_173 = value_172
                                                    if math.isnan(value_173):
                                                        value_173 = 0
                                                    elif math.isinf(value_173):
                                                        value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                                                    else:
                                                        value_173 = int(value_173)
                                                    value_174 = int(value_173) & ((1 << 64) - 1)
                                                    if value_174 < 0 or value_174 >= len(value_171.cells):
                                                        raise PortableFault(1, None)
                                                    value_175 = value_171.cells[value_174].get()
                                                    value_176 = value_175 != ""
                                                    value_177 = value_176
                                                    if value_176:
                                                        value_178 = local_t2p_l14353_5b23fce4d7_141.get()
                                                        _stmt_stack[-1].append(value_178)
                                                        if value_178 is None:
                                                            raise PortableFault(1, None)
                                                        value_179 = value_178.get()
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = (value_179._fields[8].get() if value_179._addressed & (1 << 8) else value_179._fields[8])
                                                        _stmt_stack[-1].append(value_180)
                                                        if value_180 is None:
                                                            raise PortableFault(1, None)
                                                        value_181 = value_180.get()
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = local_t2p_l14354_7399d43443_150
                                                        value_183 = value_182
                                                        if math.isnan(value_183):
                                                            value_183 = 0
                                                        elif math.isinf(value_183):
                                                            value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                                        else:
                                                            value_183 = int(value_183)
                                                        value_184 = int(value_183) & ((1 << 64) - 1)
                                                        if value_184 < 0 or value_184 >= len(value_181.cells):
                                                            raise PortableFault(1, None)
                                                        value_185 = value_181.cells[value_184].get()
                                                        value_186 = local_t2p_l14353_5b23fce4d7_141.get()
                                                        _stmt_stack[-1].append(value_186)
                                                        if value_186 is None:
                                                            raise PortableFault(1, None)
                                                        value_187 = value_186.get()
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = (value_187._fields[8].get() if value_187._addressed & (1 << 8) else value_187._fields[8])
                                                        _stmt_stack[-1].append(value_188)
                                                        if value_188 is None:
                                                            raise PortableFault(1, None)
                                                        value_189 = value_188.get()
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = local_t2p_l14355_d4a2e07921_161
                                                        value_191 = value_190
                                                        if math.isnan(value_191):
                                                            value_191 = 0
                                                        elif math.isinf(value_191):
                                                            value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                                        else:
                                                            value_191 = int(value_191)
                                                        value_192 = int(value_191) & ((1 << 64) - 1)
                                                        if value_192 < 0 or value_192 >= len(value_189.cells):
                                                            raise PortableFault(1, None)
                                                        value_193 = value_189.cells[value_192].get()
                                                        value_194 = value_185 == value_193
                                                        value_177 = value_194
                                                    if value_177:
                                                        with _roots.heap.statement_context:
                                                            value_195 = local_t2p_l14353_5b23fce4d7_141.get()
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = _Cell(value_195)
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = _Cell("Duplicate capture group name")
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_196, value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                    else:
                                                        pass
                                            value_167()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_199():
                                                nonlocal local_t2p_l14339_0a4af2be98_48, local_t2p_l14340_6bf3fcca9c_49, local_t2p_l14341_b9d4dab057_50, local_t2p_l14342_355dc149e7_51, local_t2p_l14343_ded54ed28e_52, local_t2p_l14344_5d1117586b_53, local_t2p_l14345_81ffc8e8ac_54, local_t2p_l14346_c07781ba63_55, local_t2p_l14354_7399d43443_150, local_t2p_l14355_d4a2e07921_161
                                                try:
                                                    value_200 = local_t2p_l14355_d4a2e07921_161
                                                    value_201 = value_200 + 1.0
                                                    local_t2p_l14355_d4a2e07921_161 = value_201
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_199()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_202 = local_t2p_l14354_7399d43443_150
                                value_203 = value_202 + 1.0
                                local_t2p_l14354_7399d43443_150 = value_203
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_204 = local_t2p_l14353_5b23fce4d7_141.get()
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_205)
                _stmt_stack[-1].append(value_206)
                local_t2p_l14356_a30577d10d_206 = value_206
                _roots.scopes[-1].append(local_t2p_l14356_a30577d10d_206)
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
                value_208 = local_t2p_l14353_5b23fce4d7_141.get()
                _stmt_stack[-1].append(value_208)
                if value_208 is None:
                    raise PortableFault(1, None)
                value_209 = value_208.get()
                _stmt_stack[-1].append(value_209)
                value_210 = (value_209._fields[1].get() if value_209._addressed & (1 << 1) else value_209._fields[1])
                value_211 = local_t2p_l14350_3c8469e9fa_121
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211.get()
                _stmt_stack[-1].append(value_212)
                value_213 = len(value_212.cells)
                value_214 = int(value_213) & ((1 << 64) - 1)
                value_215 = float(value_214)
                value_216 = value_210 < value_215
                if value_216:
                    _stmt_stack.append([])
                    try:
                        value_217 = local_t2p_l14353_5b23fce4d7_141.get()
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell("Unmatched ')'")
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_218, value_219)
                        _stmt_stack[-1].append(value_220)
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
                else:
                    pass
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
                with _roots.heap.scope_context:
                    try:
                        value_221 = _Cell(6.0)
                        value_222 = _Cell(0.0)
                        value_223 = _Vector([value_221, value_222], 2)
                        local_t2p_l14357_eea3259d1e_223 = _roots.bind(_Cell(value_223))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_225 = _roots.keep(local_t2p_l14357_eea3259d1e_223)
                    value_226 = value_225
                local_t2p_l14358_6ca44683e7_226 = value_226
                _roots.scopes[-1].append(local_t2p_l14358_6ca44683e7_226)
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
                value_228 = local_t2p_l14358_6ca44683e7_226
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l14356_a30577d10d_206
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_229, value_231)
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
                value_233 = local_t2p_l14358_6ca44683e7_226
                if value_233 is None:
                    raise PortableFault(1, None)
                value_234 = value_233.get()
                _stmt_stack[-1].append(value_234)
                value_235 = value_234.capacity
                try:
                    value_234.cells.append(_Cell(6.0))
                    value_236 = len(value_234.cells)
                    value_234.capacity = value_235 if value_236 <= value_235 else max(value_236, max(1, value_235 * 2))
                    if value_234.capacity != value_235:
                        value_234.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_237 = local_t2p_l14358_6ca44683e7_226
                if value_237 is None:
                    raise PortableFault(1, None)
                value_238 = value_237.get()
                _stmt_stack[-1].append(value_238)
                value_239 = value_238.capacity
                try:
                    value_238.cells.append(_Cell(1.0))
                    value_240 = len(value_238.cells)
                    value_238.capacity = value_239 if value_240 <= value_239 else max(value_240, max(1, value_239 * 2))
                    if value_238.capacity != value_239:
                        value_238.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_241 = local_t2p_l14358_6ca44683e7_226
                if value_241 is None:
                    raise PortableFault(1, None)
                value_242 = value_241.get()
                _stmt_stack[-1].append(value_242)
                value_243 = value_242.capacity
                try:
                    value_242.cells.append(_Cell(0.0))
                    value_244 = len(value_242.cells)
                    value_242.capacity = value_243 if value_244 <= value_243 else max(value_244, max(1, value_243 * 2))
                    if value_242.capacity != value_243:
                        value_242.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                with _roots.heap.scope_context:
                    try:
                        value_245 = local_t2p_l14358_6ca44683e7_226
                        value_246 = local_t2p_l14339_0a4af2be98_48
                        value_247 = local_t2p_l14353_5b23fce4d7_141.get()
                        if value_247 is None:
                            raise PortableFault(1, None)
                        value_248 = value_247.get()
                        value_249 = (value_248._fields[7].get() if value_248._addressed & (1 << 7) else value_248._fields[7])
                        value_250 = value_249 + 1.0
                        value_251 = value_250 * 2.0
                        value_252 = local_t2p_l14353_5b23fce4d7_141.get()
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_253 = value_252.get()
                        value_254 = (value_253._fields[9].get() if value_253._addressed & (1 << 9) else value_253._fields[9])
                        value_255 = local_t2p_l14344_5d1117586b_53
                        value_256 = value_255
                        if not value_255:
                            value_257 = local_t2p_l14345_81ffc8e8ac_54
                            value_256 = value_257
                        value_258 = local_t2p_l14341_b9d4dab057_50
                        value_259 = local_t2p_l14353_5b23fce4d7_141.get()
                        if value_259 is None:
                            raise PortableFault(1, None)
                        value_260 = value_259.get()
                        value_261 = (value_260._fields[8].get() if value_260._addressed & (1 << 8) else value_260._fields[8])
                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(value_245, value_246, value_251, value_254, value_256, value_258, value_261)
                        local_t2p_l14359_10b1227f8c_262 = _roots.bind(_Cell(value_262))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = _roots.keep(local_t2p_l14359_10b1227f8c_262)
                    value_265 = value_264
                local_t2p_l14360_10a48c6bdd_265 = value_265
                _roots.scopes[-1].append(local_t2p_l14360_10a48c6bdd_265)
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
                value_267 = state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691.get()
                _stmt_stack[-1].append(value_267)
                if value_267 is None:
                    raise PortableFault(1, None)
                value_268 = value_267.get()
                _stmt_stack[-1].append(value_268)
                value_269 = local_t2p_l14334_debbbe14d5_0.get()
                _stmt_stack[-1].append(value_269)
                value_270 = _storage._copy_722c8d56560652(value_269, False)
                _stmt_stack[-1].append(value_270)
                value_271 = value_268.capacity
                try:
                    value_268.cells.append(_Cell(value_270))
                    value_272 = len(value_268.cells)
                    value_268.capacity = value_271 if value_272 <= value_271 else max(value_272, max(1, value_271 * 2))
                    if value_268.capacity != value_271:
                        value_268.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_273 = state.global_t2p_rt_regexp_ts_compiledFlags_2188____5508a645fa.get()
                _stmt_stack[-1].append(value_273)
                if value_273 is None:
                    raise PortableFault(1, None)
                value_274 = value_273.get()
                _stmt_stack[-1].append(value_274)
                value_275 = local_t2p_l14335_8a0ab00691_1.get()
                value_276 = value_274.capacity
                try:
                    value_274.cells.append(_Cell(value_275))
                    value_277 = len(value_274.cells)
                    value_274.capacity = value_276 if value_277 <= value_276 else max(value_277, max(1, value_276 * 2))
                    if value_274.capacity != value_276:
                        value_274.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_278 = state.global_t2p_rt_regexp_ts_compiledPrograms_2143___ac8a41d80b.get()
                _stmt_stack[-1].append(value_278)
                if value_278 is None:
                    raise PortableFault(1, None)
                value_279 = value_278.get()
                _stmt_stack[-1].append(value_279)
                value_280 = local_t2p_l14360_10a48c6bdd_265
                value_281 = value_279.capacity
                try:
                    value_279.cells.append(_Cell(value_280))
                    value_282 = len(value_279.cells)
                    value_279.capacity = value_281 if value_282 <= value_281 else max(value_282, max(1, value_281 * 2))
                    if value_279.capacity != value_281:
                        value_279.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
            try:
                value_283 = local_t2p_l14360_10a48c6bdd_265
                _roots.operands[0].append(value_283)
                return value_283
            finally:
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

_linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681 = False
def fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681(state, local_t2p_l14476_84cc1611a3_0, local_t2p_l14477_03b8bba306_1):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681, unit_74a9ef478e7d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681 = True
    with state._heap.frame(state, (local_t2p_l14476_84cc1611a3_0, local_t2p_l14477_03b8bba306_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14476_84cc1611a3_0.get()
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14477_03b8bba306_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d = False
def fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d(state, local_t2p_l14674_ac7ab45f25_0, local_t2p_l14675_5a0727858e_1):
    "Generated function: fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d"
    global _linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d, unit_5229676a188f, unit_5a6dc32cde16, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d = True
    with state._heap.frame(state, (local_t2p_l14674_ac7ab45f25_0, local_t2p_l14675_5a0727858e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14674_ac7ab45f25_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l14674_ac7ab45f25_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    value_9 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _reference_identity(value_8) == _reference_identity(value_9)
                    value_6 = value_10
                if value_6:
                    try:
                        value_11 = "(?:)"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _roots.operands[0].append(value_12)
                        return value_12
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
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
                value_13 = local_t2p_l14674_ac7ab45f25_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_5229676a188f.fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f(state, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493 = False
def fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493, unit_5a6dc32cde16, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("exec")
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_6, value_7, value_8, value_9)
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

_linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd = False
def fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd"
    global _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b = False
def fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410(state)
                return value_1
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_3f7faf1d25 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_3f7faf1d25(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_3f7faf1d25"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_3f7faf1d25, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_3f7faf1d25:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_3f7faf1d25 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7(state)
                return value_1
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_36465cd13d = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_36465cd13d(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_36465cd13d"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_36465cd13d, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_36465cd13d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_36465cd13d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd(state)
                return value_1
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
