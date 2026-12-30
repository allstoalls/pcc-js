# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, local_t2p_l19_4c1a73dcb3_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isDigit_3990____a093261246"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l19_4c1a73dcb3_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l19_4c1a73dcb3_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l19_4c1a73dcb3_0, _leaf_result))

def fn_t2p_rt_regexp_ts_write_36200____968107bb5a(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_write_36200____968107bb5a"
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l326_c078a6d1d4_1.get()
                value_9 = value_7.capacity
                try:
                    value_7.cells.append(_Cell(value_8))
                    value_10 = len(value_7.cells)
                    value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                    if value_7.capacity != value_9:
                        value_7.owner = object()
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
                value_11 = local_t2p_l326_c078a6d1d4_1.get()
                value_12 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_11 < value_18
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l325_70cef00322_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l325_70cef00322_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l326_c078a6d1d4_1.get()
                        value_29 = value_28
                        if math.isnan(value_29):
                            value_29 = 0
                        elif math.isinf(value_29):
                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                        else:
                            value_29 = int(value_29)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        if value_30 < 0 or value_30 >= len(value_27.cells):
                            raise PortableFault(1, None)
                        value_31 = value_27.cells[value_30].get()
                        value_32 = value_23.capacity
                        try:
                            value_23.cells.append(_Cell(value_31))
                            value_33 = len(value_23.cells)
                            value_23.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                            if value_23.capacity != value_32:
                                value_23.owner = object()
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
                        value_34 = None
                        try:
                            value_36 = local_t2p_l325_70cef00322_0.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_35 = value_39
                        except PortableFault as value_40:
                            value_34 = value_40
                            value_35 = None
                        value_41 = local_t2p_l326_c078a6d1d4_1.get()
                        value_42 = value_41
                        if math.isnan(value_42):
                            value_42 = 0
                        elif math.isinf(value_42):
                            value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                        else:
                            value_42 = int(value_42)
                        value_43 = int(value_42) & ((1 << 64) - 1)
                        value_44 = local_t2p_l327_e6eb69a503_2.get()
                        if value_34 is not None:
                            raise value_34
                        if value_43 < 0 or value_43 >= len(value_35.cells):
                            raise PortableFault(1, None)
                        value_35.cells[value_43].value = value_44
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l325_70cef00322_0.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l325_70cef00322_0.get()
                        _stmt_stack[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                        _stmt_stack[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l326_c078a6d1d4_1.get()
                        value_54 = local_t2p_l325_70cef00322_0.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = len(value_57.cells)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        value_60 = float(value_59)
                        value_61 = value_53 - value_60
                        value_62 = value_61
                        if math.isnan(value_62):
                            value_62 = 0
                        elif math.isinf(value_62):
                            value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                        else:
                            value_62 = int(value_62)
                        value_63 = int(value_62) & ((1 << 64) - 1)
                        if value_63 < 0 or value_63 >= len(value_52.cells):
                            raise PortableFault(1, None)
                        value_64 = value_52.cells[value_63].get()
                        value_65 = value_48.capacity
                        try:
                            value_48.cells.append(_Cell(value_64))
                            value_66 = len(value_48.cells)
                            value_48.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_48.capacity != value_65:
                                value_48.owner = object()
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
                        value_67 = None
                        try:
                            value_69 = local_t2p_l325_70cef00322_0.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_68 = value_72
                        except PortableFault as value_73:
                            value_67 = value_73
                            value_68 = None
                        value_74 = local_t2p_l326_c078a6d1d4_1.get()
                        value_75 = local_t2p_l325_70cef00322_0.get()
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = len(value_78.cells)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        value_81 = float(value_80)
                        value_82 = value_74 - value_81
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        value_85 = local_t2p_l327_e6eb69a503_2.get()
                        if value_67 is not None:
                            raise value_67
                        if value_84 < 0 or value_84 >= len(value_68.cells):
                            raise PortableFault(1, None)
                        value_68.cells[value_84].value = value_85
                    finally:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpMatchAt_43217____4683f670dd = False
def fn_t2p_rt_regexp_ts_regExpMatchAt_43217____4683f670dd(state, local_t2p_l376_fb16f85676_0, local_t2p_l377_3c3776ac74_1, local_t2p_l378_4cbf8bf8ea_2):
    "Generated function: fn_t2p_rt_regexp_ts_regExpMatchAt_43217____4683f670dd"
    global _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_43217____4683f670dd, unit_ba81cffc06f1, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_43217____4683f670dd:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_43217____4683f670dd = True
    with state._heap.frame(state, (local_t2p_l376_fb16f85676_0, local_t2p_l377_3c3776ac74_1, local_t2p_l378_4cbf8bf8ea_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l379_bc5cb47596_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l379_bc5cb47596_4)
                            value_7 = value_6
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l380_2a14d53fa9_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = _roots.keep(local_t2p_l380_2a14d53fa9_8)
                            value_11 = value_10
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l381_1f63369ed3_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l381_1f63369ed3_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l382_eec980ca0d_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l382_eec980ca0d_16)
                            value_19 = value_18
                        value_20 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_36113____7d4ec2a97b(value_7, value_11, value_15, value_19))
                        local_t2p_l383_c3ad26a57c_20 = _roots.bind(_Cell(value_20))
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
                    value_22 = _roots.keep(local_t2p_l383_c3ad26a57c_20)
                    value_23 = value_22
                local_t2p_l384_0b8bfe78f7_23 = value_23
                _roots.scopes[-1].append(local_t2p_l384_0b8bfe78f7_23)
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
                try:
                    local_t2p_l385_56d5c46ce1_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l385_56d5c46ce1_24
                            value_27 = local_t2p_l376_fb16f85676_0.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                            value_30 = value_26 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l384_0b8bfe78f7_23
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = -(1.0)
                                value_37 = value_35.capacity
                                try:
                                    value_35.cells.append(_Cell(value_36))
                                    value_38 = len(value_35.cells)
                                    value_35.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                                    if value_35.capacity != value_37:
                                        value_35.owner = object()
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
                                value_39 = local_t2p_l385_56d5c46ce1_24
                                value_40 = value_39 + 1.0
                                local_t2p_l385_56d5c46ce1_24 = value_40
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
                try:
                    local_t2p_l386_24bcf44e94_40 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l386_24bcf44e94_40
                            value_43 = local_t2p_l376_fb16f85676_0.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                            value_46 = value_42 < value_45
                            value_47 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_47:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l384_0b8bfe78f7_23
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = -(1.0)
                                value_53 = value_51.capacity
                                try:
                                    value_51.cells.append(_Cell(value_52))
                                    value_54 = len(value_51.cells)
                                    value_51.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                                    if value_51.capacity != value_53:
                                        value_51.owner = object()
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
                                value_55 = local_t2p_l386_24bcf44e94_40
                                value_56 = value_55 + 1.0
                                local_t2p_l386_24bcf44e94_40 = value_56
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
                value_57 = local_t2p_l376_fb16f85676_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l377_3c3776ac74_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(0.0)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l378_4cbf8bf8ea_2.get()
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l384_0b8bfe78f7_23
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = -(1.0)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(1.0)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d(state, value_58, value_60, value_61, value_63, value_65, value_67, value_68)
                value_70 = value_69 < 0.0
                if value_70:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = _Vector([], 0)
                                local_t2p_l387_4172b1a838_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l387_4172b1a838_71)
                            value_74 = value_73
                        _roots.operands[0].append(value_74)
                        return value_74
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
                value_75 = local_t2p_l384_0b8bfe78f7_23
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                _roots.operands[0].append(value_77)
                return value_77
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

_linked_fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d = False
def fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d(state, local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d, unit_4f482208d373, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d = True
    with state._heap.frame(state, (local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l414_2e85eb511f_0.get()
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l415_301f0c8f2d_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_4f482208d373.fn_t2p_rt_regexp_ts_newPattern_46226____868b7e0653(state, value_6, value_8)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66523____ca303ff489 = False
def fn_t2p_rt_regexp_ts_t2p_top_66523____ca303ff489(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66523____ca303ff489"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66523____ca303ff489, unit_5a6dc32cde16, unit_8bbb157562b1, unit_978244ecfe9e, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66523____ca303ff489:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66523____ca303ff489 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toString")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_fa6d08b650da.fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_fa6d08b650da.fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67, invoke, clone, state._function_code(unit_fa6d08b650da.fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67524____dbbaf8b31c = False
def fn_t2p_rt_regexp_ts_t2p_top_67524____dbbaf8b31c(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67524____dbbaf8b31c"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67524____dbbaf8b31c, unit_5a6dc32cde16, unit_8464c6923070, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67524____dbbaf8b31c:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67524____dbbaf8b31c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("sticky")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get sticky")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("y")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8464c6923070.fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_2, value_3, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67925____ca6f65e34f = False
def fn_t2p_rt_regexp_ts_t2p_top_67925____ca6f65e34f(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67925____ca6f65e34f"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67925____ca6f65e34f, unit_5a6dc32cde16, unit_74a9ef478e7d, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67925____ca6f65e34f:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67925____ca6f65e34f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_483d97931b.get()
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
                        return unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5, invoke, clone, state._function_code(unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_regExpIteratorNext_5357_000b0f61b5), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68314____53420d9668 = False
def fn_t2p_rt_regexp_ts_t2p_top_68314____53420d9668(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68314____53420d9668"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68314____53420d9668, unit_51fda80c043a, unit_5a6dc32cde16, unit_8bbb157562b1, unit_c5fed1039dd5, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68314____53420d9668:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68314____53420d9668 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("matchAll")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.matchAll]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_53_5c128c6577), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_2, value_5, value_12, value_13, value_14, value_15)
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

_linked_fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df = False
def fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df(state, local_t2p_l632_8be0073996_0, local_t2p_l633_e0a42c7c9f_1, local_t2p_l634_a026369f9e_2):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df"
    global _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df, unit_232313f05355, unit_4d89f1d7a209, unit_4fb770ef35bb, unit_74a9ef478e7d, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_54591____ae26a281df = True
    with state._heap.frame(state, (local_t2p_l632_8be0073996_0, local_t2p_l633_e0a42c7c9f_1, local_t2p_l634_a026369f9e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l632_8be0073996_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Generator is already running")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        raise _Return(value_8)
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
                value_9 = local_t2p_l632_8be0073996_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        raise _Return(value_15)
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
                value_16 = None
                try:
                    value_18 = local_t2p_l632_8be0073996_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                if value_16 is not None:
                    raise value_16
                value_17._cell(5).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_21 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_23 = None
                                try:
                                    value_25 = local_t2p_l632_8be0073996_0.get()
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_24 = value_26
                                except PortableFault as value_27:
                                    value_23 = value_27
                                    value_24 = None
                                if value_23 is not None:
                                    raise value_23
                                value_24._cell(4).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l632_8be0073996_0.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l632_8be0073996_0.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, value_31, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l635_82f0ee5a18_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l635_82f0ee5a18_36)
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
                                value_38 = local_t2p_l635_82f0ee5a18_36
                                value_39 = value_38.tag
                                value_40 = value_39 == 1
                                if value_40:
                                    _stmt_stack.append([])
                                    try:
                                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(True)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab(state, value_42, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        raise _Return(value_44)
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
                            with _roots.heap.statement_context:
                                value_45 = local_t2p_l632_8be0073996_0.get()
                                _stmt_stack[-1].append(value_45)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
                                if value_47:
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l635_82f0ee5a18_36
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3(state, value_49)
                                        value_51 = value_50 == ""
                                        if value_51:
                                            def value_52():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_53 = local_t2p_l632_8be0073996_0.get()
                                                                if value_53 is None:
                                                                    raise PortableFault(1, None)
                                                                value_54 = value_53.get()
                                                                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                                                                value_56 = value_55.encode('utf-16-le')
                                                                def value_57(raw):
                                                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                value_58 = value_57(value_56)
                                                                local_t2p_l636_6650c94c34_58 = _roots.bind(_Cell(value_58))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_60 = _roots.keep(local_t2p_l636_6650c94c34_58)
                                                            value_61 = value_60
                                                        local_t2p_l637_47b830c661_61 = value_61
                                                        _roots.scopes[-1].append(local_t2p_l637_47b830c661_61)
                                                    with _roots.heap.statement_context:
                                                        value_63 = local_t2p_l632_8be0073996_0.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        if value_63 is None:
                                                            raise PortableFault(1, None)
                                                        value_64 = value_63.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell("lastIndex")
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = local_t2p_l637_47b830c661_61
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = local_t2p_l632_8be0073996_0.get()
                                                        _stmt_stack[-1].append(value_70)
                                                        if value_70 is None:
                                                            raise PortableFault(1, None)
                                                        value_71 = value_70.get()
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell("lastIndex")
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = unit_efc399a19347.fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_76)
                                                        value_78 = _Cell(value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = local_t2p_l632_8be0073996_0.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        if value_79 is None:
                                                            raise PortableFault(1, None)
                                                        value_80 = value_79.get()
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = (value_80._fields[3].get() if value_80._addressed & (1 << 3) else value_80._fields[3])
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3(state, value_69, value_78, value_82)
                                                        value_84 = value_83
                                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_66, value_67, value_86)
                                            value_52()
                                        else:
                                            pass
                                    try:
                                        value_88 = None
                                        try:
                                            value_90 = local_t2p_l632_8be0073996_0.get()
                                            if value_90 is None:
                                                raise PortableFault(1, None)
                                            value_91 = value_90.get()
                                            value_89 = value_91
                                        except PortableFault as value_92:
                                            value_88 = value_92
                                            value_89 = None
                                        if value_88 is not None:
                                            raise value_88
                                        value_89._cell(4).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_93 = local_t2p_l635_82f0ee5a18_36
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(False)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab(state, value_94, value_95)
                                _stmt_stack[-1].append(value_96)
                                raise _Return(value_96)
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
                    except _Thrown as value_22:
                        raise
                except BaseException as value_22:
                    value_21 = value_22
                if not isinstance(value_21, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_21):
                            try:
                                value_97 = None
                                try:
                                    value_99 = local_t2p_l632_8be0073996_0.get()
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_98 = value_100
                                except PortableFault as value_101:
                                    value_97 = value_101
                                    value_98 = None
                                if value_97 is not None:
                                    raise value_97
                                value_98._cell(5).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_22:
                        value_21 = value_22
                if value_21 is not None:
                    raise value_21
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66755_done___in_29899f1f4e = False
def fn_t2p_rt_regexp_ts_t2p_top_66755_done___in_29899f1f4e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66755_done___in_29899f1f4e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66755_done___in_29899f1f4e, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66755_done___in_29899f1f4e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66755_done___in_29899f1f4e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_66755____8ced84e596(state)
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

def fn_t2p_rt_regexp_ts_t2p_top_68314_done___in_f5ecb3815d(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68314_done___in_f5ecb3815d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_regexp_ts_t2p_top_68314____53420d9668(state)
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
