# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1 = False
def fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, local_t2p_l14266_a654159764_0, local_t2p_l14267_1f6b4a1a76_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1"
    global _linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_efc399a19347, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1 = True
    with state._heap.frame(state, (local_t2p_l14266_a654159764_0, local_t2p_l14267_1f6b4a1a76_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14266_a654159764_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_4)
                local_t2p_l14268_3cd0464c8c_5 = value_5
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
                value_7 = local_t2p_l14268_3cd0464c8c_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l14266_a654159764_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("Unterminated character class")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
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
                        return False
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
                value_13 = local_t2p_l14268_3cd0464c8c_5
                value_14 = value_13 == 92.0
                if value_14:
                    with _roots.heap.scope_context:
                        try:
                            value_15 = None
                            try:
                                value_17 = local_t2p_l14266_a654159764_0.get()
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_16 = value_18
                            except PortableFault as value_19:
                                value_15 = value_19
                                value_16 = None
                            value_20 = local_t2p_l14266_a654159764_0.get()
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                            value_23 = value_22 + 1.0
                            if value_15 is not None:
                                raise value_15
                            value_16._cell(1).value = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l14266_a654159764_0.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615(state, value_25)
                            if value_26:
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l14267_1f6b4a1a76_1.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l14266_a654159764_0.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_efc399a19347.fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_28, value_33)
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
                                    return False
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
                            value_35 = local_t2p_l14266_a654159764_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l14269_216ae954e9_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l14269_216ae954e9_37)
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
                            value_39 = local_t2p_l14269_216ae954e9_37
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_43 > 0.0
                            if value_44:
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l14267_1f6b4a1a76_1.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l14269_216ae954e9_37
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_46, value_48)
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
                                    return False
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
                            value_50 = local_t2p_l14266_a654159764_0.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(True)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6(state, value_51, value_52)
                            local_t2p_l14270_a34152a846_53 = value_53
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
                            value_55 = local_t2p_l14267_1f6b4a1a76_1.get()
                            _stmt_stack[-1].append(value_55)
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l14270_a34152a846_53
                            value_58 = value_56.capacity
                            try:
                                value_56.cells.append(_Cell(value_57))
                                value_59 = len(value_56.cells)
                                value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                                if value_56.capacity != value_58:
                                    value_56.owner = object()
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
                            value_60 = local_t2p_l14267_1f6b4a1a76_1.get()
                            _stmt_stack[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l14270_a34152a846_53
                            value_63 = value_61.capacity
                            try:
                                value_61.cells.append(_Cell(value_62))
                                value_64 = len(value_61.cells)
                                value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                if value_61.capacity != value_63:
                                    value_61.owner = object()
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
                            return True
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
                value_65 = local_t2p_l14266_a654159764_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_66)
                local_t2p_l14271_f0def0ef5b_67 = value_67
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
                value_69 = local_t2p_l14267_1f6b4a1a76_1.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l14271_f0def0ef5b_67
                value_72 = value_70.capacity
                try:
                    value_70.cells.append(_Cell(value_71))
                    value_73 = len(value_70.cells)
                    value_70.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                    if value_70.capacity != value_72:
                        value_70.owner = object()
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
                value_74 = local_t2p_l14267_1f6b4a1a76_1.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l14271_f0def0ef5b_67
                value_77 = value_75.capacity
                try:
                    value_75.cells.append(_Cell(value_76))
                    value_78 = len(value_75.cells)
                    value_75.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                    if value_75.capacity != value_77:
                        value_75.owner = object()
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
                return True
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

_linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc = False
def fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc(state, local_t2p_l14273_49c211c436_0, local_t2p_l14274_2d2fed6e44_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc"
    global _linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc, unit_4f482208d373, unit_9770eb13ba5c, unit_978244ecfe9e, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc = True
    with state._heap.frame(state, (local_t2p_l14273_49c211c436_0, local_t2p_l14274_2d2fed6e44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14273_49c211c436_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_4)
                local_t2p_l14275_6758c8d31b_5 = value_5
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
                value_7 = local_t2p_l14275_6758c8d31b_5
                value_8 = value_7 == 40.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l14275_6758c8d31b_5
                    value_11 = value_10 == 41.0
                    value_9 = value_11
                value_12 = value_9
                if not value_9:
                    value_13 = local_t2p_l14275_6758c8d31b_5
                    value_14 = value_13 == 45.0
                    value_12 = value_14
                value_15 = value_12
                if not value_12:
                    value_16 = local_t2p_l14275_6758c8d31b_5
                    value_17 = value_16 == 47.0
                    value_15 = value_17
                value_18 = value_15
                if not value_15:
                    value_19 = local_t2p_l14275_6758c8d31b_5
                    value_20 = value_19 == 91.0
                    value_18 = value_20
                value_21 = value_18
                if not value_18:
                    value_22 = local_t2p_l14275_6758c8d31b_5
                    value_23 = value_22 == 93.0
                    value_21 = value_23
                value_24 = value_21
                if not value_21:
                    value_25 = local_t2p_l14275_6758c8d31b_5
                    value_26 = value_25 == 123.0
                    value_24 = value_26
                value_27 = value_24
                if not value_24:
                    value_28 = local_t2p_l14275_6758c8d31b_5
                    value_29 = value_28 == 124.0
                    value_27 = value_29
                value_30 = value_27
                if not value_27:
                    value_31 = local_t2p_l14275_6758c8d31b_5
                    value_32 = value_31 == 125.0
                    value_30 = value_32
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l14273_49c211c436_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("Invalid character in character class")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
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
                        return False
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
                value_37 = local_t2p_l14275_6758c8d31b_5
                value_38 = local_t2p_l14273_49c211c436_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(1.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_39, value_40)
                value_42 = value_37 == value_41
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l14275_6758c8d31b_5
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_4f482208d373.fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a(state, value_45)
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l14275_6758c8d31b_5
                        value_49 = value_48 == 36.0
                        value_47 = value_49
                    value_50 = value_47
                    if not value_47:
                        value_51 = local_t2p_l14275_6758c8d31b_5
                        value_52 = value_51 == 42.0
                        value_50 = value_52
                    value_53 = value_50
                    if not value_50:
                        value_54 = local_t2p_l14275_6758c8d31b_5
                        value_55 = value_54 == 43.0
                        value_53 = value_55
                    value_56 = value_53
                    if not value_53:
                        value_57 = local_t2p_l14275_6758c8d31b_5
                        value_58 = value_57 == 46.0
                        value_56 = value_58
                    value_59 = value_56
                    if not value_56:
                        value_60 = local_t2p_l14275_6758c8d31b_5
                        value_61 = value_60 == 63.0
                        value_59 = value_61
                    value_62 = value_59
                    if not value_59:
                        value_63 = local_t2p_l14275_6758c8d31b_5
                        value_64 = value_63 == 94.0
                        value_62 = value_64
                    value_43 = value_62
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l14273_49c211c436_0.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("Invalid set operation in character class")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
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
                        return False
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
                value_69 = local_t2p_l14275_6758c8d31b_5
                value_70 = value_69 == 92.0
                value_71 = value_70
                if value_70:
                    value_72 = local_t2p_l14273_49c211c436_0.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell(1.0)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_73, value_74)
                    value_76 = value_75 == 113.0
                    value_71 = value_76
                value_77 = value_71
                if value_71:
                    value_78 = local_t2p_l14273_49c211c436_0.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = _Cell(2.0)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_79, value_80)
                    value_82 = value_81 == 123.0
                    value_77 = value_82
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_83 = _Cell("t2p: Unicode set string disjunction requires variable-length alternatives")
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_83)
                        _stmt_stack[-1].append(value_84)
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
                        return False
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
                value_85 = local_t2p_l14273_49c211c436_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l14274_2d2fed6e44_1.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, value_86, value_88)
                return value_89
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

def fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, local_t2p_l14372_ad2d00c065_0, local_t2p_l14373_f79aef1ec4_1, local_t2p_l14374_ed4bb515a8_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a"
    with state._heap.frame(state, (local_t2p_l14372_ad2d00c065_0, local_t2p_l14373_f79aef1ec4_1, local_t2p_l14374_ed4bb515a8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l14372_ad2d00c065_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l14373_f79aef1ec4_1.get()
                value_7 = value_6
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_5.cells):
                    raise PortableFault(1, None)
                value_9 = value_5.cells[value_8].get()
                local_t2p_l14375_725c354375_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14374_ed4bb515a8_2.get()
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l14375_725c354375_9
                    value_14 = value_13 >= 55296.0
                    value_12 = value_14
                value_15 = value_12
                if value_12:
                    value_16 = local_t2p_l14375_725c354375_9
                    value_17 = value_16 <= 56319.0
                    value_15 = value_17
                value_18 = value_15
                if value_15:
                    value_19 = local_t2p_l14373_f79aef1ec4_1.get()
                    value_20 = value_19 + 1.0
                    value_21 = local_t2p_l14372_ad2d00c065_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = len(value_22.cells)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = value_20 < value_25
                    value_18 = value_26
                if value_18:
                    try:
                        value_27 = local_t2p_l14372_ad2d00c065_0.get()
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = local_t2p_l14373_f79aef1ec4_1.get()
                        value_30 = value_29 + 1.0
                        value_31 = value_30
                        if math.isnan(value_31):
                            value_31 = 0
                        elif math.isinf(value_31):
                            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                        else:
                            value_31 = int(value_31)
                        value_32 = int(value_31) & ((1 << 64) - 1)
                        if value_32 < 0 or value_32 >= len(value_28.cells):
                            raise PortableFault(1, None)
                        value_33 = value_28.cells[value_32].get()
                        local_t2p_l14376_49deb4746d_33 = value_33
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l14376_49deb4746d_33
                        value_36 = value_35 >= 56320.0
                        value_37 = value_36
                        if value_36:
                            value_38 = local_t2p_l14376_49deb4746d_33
                            value_39 = value_38 <= 57343.0
                            value_37 = value_39
                        if value_37:
                            try:
                                value_40 = local_t2p_l14375_725c354375_9
                                value_41 = value_40 - 55296.0
                                value_42 = value_41 * 1024.0
                                value_43 = local_t2p_l14376_49deb4746d_33
                                value_44 = value_43 - 56320.0
                                value_45 = value_42 + value_44
                                value_46 = value_45 + 65536.0
                                return value_46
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
                value_47 = local_t2p_l14375_725c354375_9
                return value_47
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

_linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364 = False
def fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, local_t2p_l14450_7be9ff8536_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364"
    global _linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364 = True
    with state._heap.frame(state, (local_t2p_l14450_7be9ff8536_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14450_7be9ff8536_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l14450_7be9ff8536_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_7)
                        return value_8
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
                value_9 = local_t2p_l14450_7be9ff8536_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                value_14 = value_13 == 3
                if value_14:
                    try:
                        return "[object Array]"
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
            with _roots.heap.statement_context:
                value_15 = local_t2p_l14450_7be9ff8536_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_bd2038ed2e069f(value_18, _roots.operands[-1])
                value_20 = value_19 == 0
                if value_20:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l14451_5b9914af26_20 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_22 = local_t2p_l14451_5b9914af26_20
                                        value_23 = local_t2p_l14450_7be9ff8536_0.get()
                                        if value_23.tag != 7:
                                            raise PortableFault(1, None)
                                        value_24 = value_23._read(0)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = len(value_27.cells)
                                        value_29 = int(value_28) & ((1 << 64) - 1)
                                        value_30 = float(value_29)
                                        value_31 = value_22 < value_30
                                        value_32 = value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_32:
                                        break
                                    try:
                                        def value_33():
                                            nonlocal local_t2p_l14451_5b9914af26_20
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l14450_7be9ff8536_0.get()
                                                _stmt_stack[-1].append(value_34)
                                                if value_34.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34._read(0)
                                                _stmt_stack[-1].append(value_35)
                                                if value_35 is None:
                                                    raise PortableFault(1, None)
                                                value_36 = value_35.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                                                _stmt_stack[-1].append(value_37)
                                                if value_37 is None:
                                                    raise PortableFault(1, None)
                                                value_38 = value_37.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = local_t2p_l14451_5b9914af26_20
                                                value_40 = value_39
                                                if math.isnan(value_40):
                                                    value_40 = 0
                                                elif math.isinf(value_40):
                                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                                else:
                                                    value_40 = int(value_40)
                                                value_41 = int(value_40) & ((1 << 64) - 1)
                                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                                    raise PortableFault(1, None)
                                                value_42 = value_38.cells[value_41].get()
                                                _stmt_stack[-1].append(value_42)
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _storage._copy_722c8d56560652(value_44, False)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = _Cell("toString")
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_46, value_47)
                                                if value_48:
                                                    with _roots.heap.statement_context:
                                                        return ("[object Object]",)
                                                else:
                                                    pass
                                        _forwarded = value_33()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_49():
                                            nonlocal local_t2p_l14451_5b9914af26_20
                                            try:
                                                value_50 = local_t2p_l14451_5b9914af26_20
                                                value_51 = value_50 + 1.0
                                                local_t2p_l14451_5b9914af26_20 = value_51
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_49()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l14450_7be9ff8536_0.get()
                            _stmt_stack[-1].append(value_52)
                            if value_52.tag != 7:
                                raise PortableFault(1, None)
                            value_53 = value_52._read(0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_54)
                            _stmt_stack[-1].append(value_55)
                            local_t2p_l14452_511de4a1a2_55 = value_55
                            _roots.scopes[-1].append(local_t2p_l14452_511de4a1a2_55)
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
                            value_57 = local_t2p_l14452_511de4a1a2_55
                            value_58 = _storage._read_tag_722c8d56560652(value_57, _roots.operands[-1])
                            value_59 = value_58 == 1
                            if value_59:
                                try:
                                    return "[object Object]"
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
                            value_60 = local_t2p_l14452_511de4a1a2_55
                            value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                            value_62 = value_61 == 7
                            value_63 = value_62
                            if value_62:
                                value_64 = local_t2p_l14452_511de4a1a2_55
                                if value_64.tag != 7:
                                    raise PortableFault(1, None)
                                value_65 = value_64._read(0)
                                _stmt_stack[-1].append(value_65)
                                value_66 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _reference_identity(value_65) == _reference_identity(value_66)
                                value_63 = value_67
                            if value_63:
                                try:
                                    return "#<Object>"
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_68 = _Cell("t2p: regular expression receiver inspection for this object kind is not translated yet")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_68)
                _stmt_stack[-1].append(value_69)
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
                return ""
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

_linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45 = False
def fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45(state, local_t2p_l14548_a9b59b0ed5_0, local_t2p_l14549_b3cf66ab8f_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45"
    global _linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45 = True
    with state._heap.frame(state, (local_t2p_l14548_a9b59b0ed5_0, local_t2p_l14549_b3cf66ab8f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = "/"
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
                _stmt_stack[-1].append(value_4)
                state._heap.poll()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l14548_a9b59b0ed5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("source")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_5, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l14550_d0cdfbd1e1_14 = value_14
                _roots.scopes[-1].append(local_t2p_l14550_d0cdfbd1e1_14)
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
                value_16 = local_t2p_l14550_d0cdfbd1e1_14
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = "/"
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                _stmt_stack[-1].append(value_20)
                state._heap.poll()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l14548_a9b59b0ed5_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("flags")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb = False
def fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb(state, local_t2p_l14574_d32449cd27_0, local_t2p_l14575_82556e6eec_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb"
    global _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb = True
    with state._heap.frame(state, (local_t2p_l14574_d32449cd27_0, local_t2p_l14575_82556e6eec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14574_d32449cd27_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l14574_d32449cd27_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                            value_10 = _storage._copy_bd2038ed2e069f(value_9, False)
                            local_t2p_l14576_154f789a21_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l14576_154f789a21_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l14576_154f789a21_10
                            value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                            value_14 = value_13 == 24
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l14576_154f789a21_10
                                    if value_15.tag != 24:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = local_t2p_l14574_d32449cd27_0.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = local_t2p_l14575_82556e6eec_1.get()
                                    _stmt_stack[-1].append(value_19)
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_16.invoke(value_18, value_19)
                                    _stmt_stack[-1].append(value_20)
                                    _roots.operands[0].append(value_20)
                                    return value_20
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
                value_21 = local_t2p_l14574_d32449cd27_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_23)
                value_25 = value_24 + ""
                value_26 = "Method %RegExpStringIteratorPrototype%.next called on incompatible receiver " + value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e(state, local_t2p_l14577_6c6cbad01b_0, local_t2p_l14578_86a59fdad3_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e, unit_51fda80c043a, unit_5229676a188f, unit_5a6dc32cde16, unit_73e301235121, unit_74a9ef478e7d, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ba81cffc06f1, unit_d79bc5f7d0bd, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e = True
    with state._heap.frame(state, (local_t2p_l14577_6c6cbad01b_0, local_t2p_l14578_86a59fdad3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14578_86a59fdad3_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 0.0
                if value_8:
                    value_10 = local_t2p_l14578_86a59fdad3_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = 0.0
                    if math.isnan(value_12):
                        value_12 = 0
                    elif math.isinf(value_12):
                        value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                    else:
                        value_12 = int(value_12)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    if value_13 < 0 or value_13 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_14 = value_11.cells[value_13].get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17)
                local_t2p_l14579_77ce7b1485_18 = value_18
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
                value_20 = local_t2p_l14577_6c6cbad01b_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22(state, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l14580_d33993da6f_23 = value_23
                _roots.scopes[-1].append(local_t2p_l14580_d33993da6f_23)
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
                value_25 = local_t2p_l14577_6c6cbad01b_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("flags")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_30)
                local_t2p_l14581_5f06688280_31 = value_31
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
                value_33 = local_t2p_l14580_d33993da6f_23
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                with _roots.heap.scope_context:
                    try:
                        value_36 = local_t2p_l14577_6c6cbad01b_0.get()
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        value_38 = _Cell(value_37)
                        value_39 = local_t2p_l14581_5f06688280_31
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        value_42 = _Cell(value_41)
                        value_43 = _Vector([value_38, value_42], 2)
                        local_t2p_l14582_0c4f93bd66_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l14582_0c4f93bd66_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_35, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l14583_19e46d8858_48 = value_48
                _roots.scopes[-1].append(local_t2p_l14583_19e46d8858_48)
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
                value_50 = local_t2p_l14583_19e46d8858_48
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l14577_6c6cbad01b_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_52, value_53, value_63)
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
                        value_65 = local_t2p_l14583_19e46d8858_48
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l14579_77ce7b1485_18
                        value_68 = local_t2p_l14581_5f06688280_31
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(103.0)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_69, value_70)
                        value_72 = local_t2p_l14581_5f06688280_31
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(117.0)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_73, value_74)
                        value_76 = value_75
                        if not value_75:
                            value_77 = local_t2p_l14581_5f06688280_31
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(118.0)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_78, value_79)
                            value_76 = value_80
                        value_81 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134(value_66, value_67, value_71, value_76, False, False))
                        local_t2p_l14584_bc3c7abe21_81 = _roots.bind(_Cell(value_81))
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
                    value_83 = _roots.keep(local_t2p_l14584_bc3c7abe21_81)
                    value_84 = value_83
                local_t2p_l14585_0033646719_84 = value_84
                _roots.scopes[-1].append(local_t2p_l14585_0033646719_84)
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
                value_86 = local_t2p_l14585_0033646719_84
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                def value_88(capture0):
                    def invoke(argument1, argument2):
                        return unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_89 = capture0.get()
                        value_90 = _Cell(value_89)
                        return value_88(value_90)
                    return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7), (state, capture0,))
                value_91 = _roots.keep(value_88(value_87))
                local_t2p_l14586_8a83887d1f_91 = value_91
                _roots.scopes[-1].append(local_t2p_l14586_8a83887d1f_91)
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
                value_93 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae.get()
                _stmt_stack[-1].append(value_93)
                value_94 = value_93
                _stmt_stack[-1].append(value_94)
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_94,))
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l14586_8a83887d1f_91
                value_98 = value_97
                _stmt_stack[-1].append(value_98)
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, (value_98,))
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_96, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = value_101
                _stmt_stack[-1].append(value_102)
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_102,))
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3 = False
def fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3 = True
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
                value_3 = _Cell("multiline")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get multiline")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("m")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_2, value_3, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56 = False
def fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56, unit_232313f05355, unit_5a6dc32cde16, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("next")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("next")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb, invoke, clone, state._function_code(fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_10, value_11, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3 = False
def fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3, unit_51fda80c043a, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("RegExpStringIterator.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_2, value_3)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd = False
def fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6d6c102927 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6d6c102927(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6d6c102927"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6d6c102927, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6d6c102927:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6d6c102927 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d7e58da678 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d7e58da678(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d7e58da678"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d7e58da678, unit_74a9ef478e7d
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d7e58da678:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_d7e58da678 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_258f73ae16 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_258f73ae16(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_258f73ae16"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_258f73ae16, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_258f73ae16:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_258f73ae16 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_611d268e4a = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_611d268e4a(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_611d268e4a"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_611d268e4a, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_611d268e4a:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_611d268e4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e(state)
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
