# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29 = False
def fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, local_t2p_l14069_ed98ea406d_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29"
    global _linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29 = True
    with state._heap.frame(state, (local_t2p_l14069_ed98ea406d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14069_ed98ea406d_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_3)
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l14069_ed98ea406d_0.get()
                    value_7 = value_6 >= 97.0
                    value_8 = value_7
                    if value_7:
                        value_9 = local_t2p_l14069_ed98ea406d_0.get()
                        value_10 = value_9 <= 102.0
                        value_8 = value_10
                    value_5 = value_8
                value_11 = value_5
                if not value_5:
                    value_12 = local_t2p_l14069_ed98ea406d_0.get()
                    value_13 = value_12 >= 65.0
                    value_14 = value_13
                    if value_13:
                        value_15 = local_t2p_l14069_ed98ea406d_0.get()
                        value_16 = value_15 <= 70.0
                        value_14 = value_16
                    value_11 = value_14
                return value_11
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

def fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, local_t2p_l14131_c061ff22f8_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e"
    with state._heap.frame(state, (local_t2p_l14131_c061ff22f8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l14131_c061ff22f8_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l14131_c061ff22f8_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                value_9 = value_8
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                if value_10 < 0 or value_10 >= len(value_5.cells):
                    raise PortableFault(1, None)
                value_11 = value_5.cells[value_10].get()
                local_t2p_l14132_403fb07f7f_11 = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l14131_c061ff22f8_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l14131_c061ff22f8_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                value_21 = value_20 + 1.0
                if value_13 is not None:
                    raise value_13
                value_14._cell(1).value = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l14131_c061ff22f8_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l14132_403fb07f7f_11
                    value_27 = value_26 >= 55296.0
                    value_25 = value_27
                value_28 = value_25
                if value_25:
                    value_29 = local_t2p_l14132_403fb07f7f_11
                    value_30 = value_29 <= 56319.0
                    value_28 = value_30
                value_31 = value_28
                if value_28:
                    value_32 = local_t2p_l14131_c061ff22f8_0.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                    value_35 = local_t2p_l14131_c061ff22f8_0.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = len(value_38.cells)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = float(value_40)
                    value_42 = value_34 < value_41
                    value_31 = value_42
                if value_31:
                    try:
                        value_43 = local_t2p_l14131_c061ff22f8_0.get()
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        value_47 = local_t2p_l14131_c061ff22f8_0.get()
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                        value_50 = value_49
                        if math.isnan(value_50):
                            value_50 = 0
                        elif math.isinf(value_50):
                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                        else:
                            value_50 = int(value_50)
                        value_51 = int(value_50) & ((1 << 64) - 1)
                        if value_51 < 0 or value_51 >= len(value_46.cells):
                            raise PortableFault(1, None)
                        value_52 = value_46.cells[value_51].get()
                        local_t2p_l14133_2280f59ad8_52 = value_52
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l14133_2280f59ad8_52
                        value_55 = value_54 >= 56320.0
                        value_56 = value_55
                        if value_55:
                            value_57 = local_t2p_l14133_2280f59ad8_52
                            value_58 = value_57 <= 57343.0
                            value_56 = value_58
                        if value_56:
                            try:
                                value_59 = None
                                try:
                                    value_61 = local_t2p_l14131_c061ff22f8_0.get()
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    value_60 = value_62
                                except PortableFault as value_63:
                                    value_59 = value_63
                                    value_60 = None
                                value_64 = local_t2p_l14131_c061ff22f8_0.get()
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                value_67 = value_66 + 1.0
                                if value_59 is not None:
                                    raise value_59
                                value_60._cell(1).value = value_67
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_68 = local_t2p_l14132_403fb07f7f_11
                                value_69 = value_68 - 55296.0
                                value_70 = value_69 * 1024.0
                                value_71 = local_t2p_l14133_2280f59ad8_52
                                value_72 = value_71 - 56320.0
                                value_73 = value_70 + value_72
                                value_74 = value_73 + 65536.0
                                return value_74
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
                value_75 = local_t2p_l14132_403fb07f7f_11
                return value_75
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

_linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c = False
def fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, local_t2p_l14168_48c718c48e_0, local_t2p_l14169_ccf6694267_1):
    "Generated function: fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c"
    global _linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c = True
    with state._heap.frame(state, (local_t2p_l14168_48c718c48e_0, local_t2p_l14169_ccf6694267_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14169_ccf6694267_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 1000000.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
                                value_11 = _Vector([], 0)
                                local_t2p_l14170_31c0abe2ee_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l14170_31c0abe2ee_11)
                            value_14 = value_13
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l14169_ccf6694267_1.get()
                _roots.operands[0].append(value_15)
                return value_15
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

def fn_t2p_rt_regexp_ts_hasNames_25824____7873aeebf6(state, local_t2p_l14264_c929255fc5_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_hasNames_25824____7873aeebf6"
    with state._heap.frame(state, (local_t2p_l14264_c929255fc5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14265_43cbbd8416_1 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l14265_43cbbd8416_1
                            value_4 = local_t2p_l14264_c929255fc5_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_3 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l14264_c929255fc5_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[8].get() if value_14._addressed & (1 << 8) else value_14._fields[8])
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l14265_43cbbd8416_1
                                value_18 = value_17
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                value_21 = value_20 != ""
                                if value_21:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l14265_43cbbd8416_1
                                value_23 = value_22 + 1.0
                                local_t2p_l14265_43cbbd8416_1 = value_23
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
            try:
                return False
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

_linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6 = False
def fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, local_t2p_l14381_3fcb33020a_0, local_t2p_l14382_0d5c550961_1, local_t2p_l14383_6b39aaca36_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6"
    global _linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6 = True
    with state._heap.frame(state, (local_t2p_l14381_3fcb33020a_0, local_t2p_l14382_0d5c550961_1, local_t2p_l14383_6b39aaca36_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14381_3fcb33020a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l14382_0d5c550961_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l14383_6b39aaca36_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_5, value_7, value_9)
                value_11 = value_10 > 65535.0
                if value_11:
                    value_12 = 2.0
                else:
                    value_12 = 1.0
                return value_12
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

def fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333(state, local_t2p_l14467_9073794cb0_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333"
    with state._heap.frame(state, (local_t2p_l14467_9073794cb0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14467_9073794cb0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l14467_9073794cb0_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l14468_a3f33dd5ed_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l14468_a3f33dd5ed_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l14468_a3f33dd5ed_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 22
                            if value_13:
                                try:
                                    value_14 = local_t2p_l14468_a3f33dd5ed_9
                                    if value_14.tag != 22:
                                        raise PortableFault(1, None)
                                    value_15 = value_14._read(1)
                                    return value_15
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

def fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, local_t2p_l14551_951aab4354_0, local_t2p_l14552_8a3942a80c_1, local_t2p_l14553_1f9f35686d_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_advance_53543____e09be18354"
    with state._heap.frame(state, (local_t2p_l14551_951aab4354_0, local_t2p_l14552_8a3942a80c_1, local_t2p_l14553_1f9f35686d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14552_8a3942a80c_1.get()
                value_5 = local_t2p_l14551_951aab4354_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_4 < value_9
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l14553_1f9f35686d_2.get()
                    value_11 = value_12
                if value_11:
                    value_14 = local_t2p_l14552_8a3942a80c_1.get()
                    value_15 = local_t2p_l14551_951aab4354_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l14552_8a3942a80c_1.get()
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(True)
                    _stmt_stack[-1].append(value_19)
                    value_20 = fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_16, value_18, value_19)
                    value_21 = value_14 + value_20
                    value_13 = value_21
                else:
                    value_22 = local_t2p_l14552_8a3942a80c_1.get()
                    value_23 = value_22 + 1.0
                    value_13 = value_23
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

_linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b = False
def fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b(state, local_t2p_l14571_69a15dfa1a_0, local_t2p_l14572_79c491a3df_1):
    "Generated function: fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b"
    global _linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b = True
    with state._heap.frame(state, (local_t2p_l14571_69a15dfa1a_0, local_t2p_l14572_79c491a3df_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l14573_7e6dd5f001_3 = value_3
                _roots.scopes[-1].append(local_t2p_l14573_7e6dd5f001_3)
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
                value_5 = local_t2p_l14573_7e6dd5f001_3
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("value")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14571_69a15dfa1a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, value_8, value_11)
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
                value_13 = local_t2p_l14573_7e6dd5f001_3
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("done")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l14572_79c491a3df_1.get()
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, value_16, value_20)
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
                value_22 = local_t2p_l14573_7e6dd5f001_3
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2 = False
def fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2(state, local_t2p_l14593_84cb795950_0, local_t2p_l14594_4cc8c807e1_1, local_t2p_l14595_e032393b30_2, local_t2p_l14596_60a8dc71dc_3, local_t2p_l14597_0dbe8df7f1_4, local_t2p_l14598_13f7f9c47d_5, local_t2p_l14599_c18769bc01_6) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2"
    global _linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2, unit_51fda80c043a, unit_a3f5c78ce292, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2 = True
    with state._heap.frame(state, (local_t2p_l14593_84cb795950_0, local_t2p_l14594_4cc8c807e1_1, local_t2p_l14595_e032393b30_2, local_t2p_l14596_60a8dc71dc_3, local_t2p_l14597_0dbe8df7f1_4, local_t2p_l14598_13f7f9c47d_5, local_t2p_l14599_c18769bc01_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l14595_e032393b30_2.get()
                value_9 = local_t2p_l14593_84cb795950_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_8 + value_13
                local_t2p_l14600_a6ebf734d2_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l14596_60a8dc71dc_3.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                local_t2p_l14601_e8fdd16721_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14602_07d10edb61_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l14602_07d10edb61_21
                            value_24 = local_t2p_l14598_13f7f9c47d_5.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            try:
                                value_31 = local_t2p_l14598_13f7f9c47d_5.get()
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                value_33 = local_t2p_l14602_07d10edb61_21
                                value_34 = value_33
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                local_t2p_l14603_5f85176e03_36 = value_36
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l14603_5f85176e03_36
                                value_39 = value_38 != 36.0
                                value_40 = value_39
                                if not value_39:
                                    value_41 = local_t2p_l14602_07d10edb61_21
                                    value_42 = value_41 + 1.0
                                    value_43 = local_t2p_l14598_13f7f9c47d_5.get()
                                    _stmt_stack[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = len(value_44.cells)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    value_47 = float(value_46)
                                    value_48 = value_42 >= value_47
                                    value_40 = value_48
                                if value_40:
                                    _stmt_stack.append([])
                                    try:
                                        value_49 = local_t2p_l14599_c18769bc01_6.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l14603_5f85176e03_36
                                        value_52 = value_50.capacity
                                        try:
                                            value_50.cells.append(_Cell(value_51))
                                            value_53 = len(value_50.cells)
                                            value_50.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                            if value_50.capacity != value_52:
                                                value_50.owner = object()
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
                            try:
                                value_54 = local_t2p_l14598_13f7f9c47d_5.get()
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                value_56 = local_t2p_l14602_07d10edb61_21
                                value_57 = value_56 + 1.0
                                value_58 = value_57
                                if math.isnan(value_58):
                                    value_58 = 0
                                elif math.isinf(value_58):
                                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                else:
                                    value_58 = int(value_58)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                if value_59 < 0 or value_59 >= len(value_55.cells):
                                    raise PortableFault(1, None)
                                value_60 = value_55.cells[value_59].get()
                                local_t2p_l14604_4df3b5bd95_60 = value_60
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_62 = local_t2p_l14604_4df3b5bd95_60
                                value_63 = value_62 == 36.0
                                if value_63:
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l14599_c18769bc01_6.get()
                                        _stmt_stack[-1].append(value_64)
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = value_65.capacity
                                        try:
                                            value_65.cells.append(_Cell(36.0))
                                            value_67 = len(value_65.cells)
                                            value_65.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                                            if value_65.capacity != value_66:
                                                value_65.owner = object()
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
                                        value_68 = local_t2p_l14602_07d10edb61_21
                                        value_69 = value_68 + 1.0
                                        local_t2p_l14602_07d10edb61_21 = value_69
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l14604_4df3b5bd95_60
                                        value_71 = value_70 == 38.0
                                        if value_71:
                                            def value_72():
                                                nonlocal local_t2p_l14600_a6ebf734d2_14, local_t2p_l14601_e8fdd16721_20, local_t2p_l14602_07d10edb61_21, local_t2p_l14603_5f85176e03_36, local_t2p_l14604_4df3b5bd95_60
                                                _stmt_stack.append([])
                                                try:
                                                    value_73 = local_t2p_l14599_c18769bc01_6.get()
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell(value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = local_t2p_l14593_84cb795950_0.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_74, value_76)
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
                                                    value_78 = local_t2p_l14602_07d10edb61_21
                                                    value_79 = value_78 + 1.0
                                                    local_t2p_l14602_07d10edb61_21 = value_79
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_72()
                                        else:
                                            def value_80():
                                                nonlocal local_t2p_l14600_a6ebf734d2_14, local_t2p_l14601_e8fdd16721_20, local_t2p_l14602_07d10edb61_21, local_t2p_l14603_5f85176e03_36, local_t2p_l14604_4df3b5bd95_60
                                                with _roots.heap.statement_context:
                                                    value_81 = local_t2p_l14604_4df3b5bd95_60
                                                    value_82 = value_81 == 96.0
                                                    if value_82:
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l14605_506d7a7327_82 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_84 = local_t2p_l14605_506d7a7327_82
                                                                        value_85 = local_t2p_l14595_e032393b30_2.get()
                                                                        value_86 = value_84 < value_85
                                                                        value_87 = value_86
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_87:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_88 = local_t2p_l14599_c18769bc01_6.get()
                                                                            _stmt_stack[-1].append(value_88)
                                                                            if value_88 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_89 = value_88.get()
                                                                            _stmt_stack[-1].append(value_89)
                                                                            value_90 = local_t2p_l14594_4cc8c807e1_1.get()
                                                                            _stmt_stack[-1].append(value_90)
                                                                            if value_90 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_91 = value_90.get()
                                                                            _stmt_stack[-1].append(value_91)
                                                                            value_92 = local_t2p_l14605_506d7a7327_82
                                                                            value_93 = value_92
                                                                            if math.isnan(value_93):
                                                                                value_93 = 0
                                                                            elif math.isinf(value_93):
                                                                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                                            else:
                                                                                value_93 = int(value_93)
                                                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                                                            if value_94 < 0 or value_94 >= len(value_91.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_95 = value_91.cells[value_94].get()
                                                                            value_96 = value_89.capacity
                                                                            try:
                                                                                value_89.cells.append(_Cell(value_95))
                                                                                value_97 = len(value_89.cells)
                                                                                value_89.capacity = value_96 if value_97 <= value_96 else max(value_97, max(1, value_96 * 2))
                                                                                if value_89.capacity != value_96:
                                                                                    value_89.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_98 = local_t2p_l14605_506d7a7327_82
                                                                            value_99 = value_98 + 1.0
                                                                            local_t2p_l14605_506d7a7327_82 = value_99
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
                                                            value_100 = local_t2p_l14602_07d10edb61_21
                                                            value_101 = value_100 + 1.0
                                                            local_t2p_l14602_07d10edb61_21 = value_101
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l14604_4df3b5bd95_60
                                                            value_103 = value_102 == 39.0
                                                            if value_103:
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        value_104 = local_t2p_l14600_a6ebf734d2_14
                                                                        local_t2p_l14606_ac058e0167_104 = value_104
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_106 = local_t2p_l14606_ac058e0167_104
                                                                                value_107 = local_t2p_l14594_4cc8c807e1_1.get()
                                                                                if value_107 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_108 = value_107.get()
                                                                                value_109 = len(value_108.cells)
                                                                                value_110 = int(value_109) & ((1 << 64) - 1)
                                                                                value_111 = float(value_110)
                                                                                value_112 = value_106 < value_111
                                                                                value_113 = value_112
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_113:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_114 = local_t2p_l14599_c18769bc01_6.get()
                                                                                    _stmt_stack[-1].append(value_114)
                                                                                    if value_114 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_115 = value_114.get()
                                                                                    _stmt_stack[-1].append(value_115)
                                                                                    value_116 = local_t2p_l14594_4cc8c807e1_1.get()
                                                                                    _stmt_stack[-1].append(value_116)
                                                                                    if value_116 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_117 = value_116.get()
                                                                                    _stmt_stack[-1].append(value_117)
                                                                                    value_118 = local_t2p_l14606_ac058e0167_104
                                                                                    value_119 = value_118
                                                                                    if math.isnan(value_119):
                                                                                        value_119 = 0
                                                                                    elif math.isinf(value_119):
                                                                                        value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                                                                    else:
                                                                                        value_119 = int(value_119)
                                                                                    value_120 = int(value_119) & ((1 << 64) - 1)
                                                                                    if value_120 < 0 or value_120 >= len(value_117.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_121 = value_117.cells[value_120].get()
                                                                                    value_122 = value_115.capacity
                                                                                    try:
                                                                                        value_115.cells.append(_Cell(value_121))
                                                                                        value_123 = len(value_115.cells)
                                                                                        value_115.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                                                                        if value_115.capacity != value_122:
                                                                                            value_115.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_124 = local_t2p_l14606_ac058e0167_104
                                                                                    value_125 = value_124 + 1.0
                                                                                    local_t2p_l14606_ac058e0167_104 = value_125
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
                                                                    value_126 = local_t2p_l14602_07d10edb61_21
                                                                    value_127 = value_126 + 1.0
                                                                    local_t2p_l14602_07d10edb61_21 = value_127
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_128 = local_t2p_l14604_4df3b5bd95_60
                                                                    value_129 = value_128 >= 48.0
                                                                    value_130 = value_129
                                                                    if value_129:
                                                                        value_131 = local_t2p_l14604_4df3b5bd95_60
                                                                        value_132 = value_131 <= 57.0
                                                                        value_130 = value_132
                                                                    if value_130:
                                                                        try:
                                                                            value_133 = local_t2p_l14604_4df3b5bd95_60
                                                                            value_134 = value_133 - 48.0
                                                                            local_t2p_l14607_5c802b546f_134 = value_134
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            local_t2p_l14608_270f0545ee_135 = 1.0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_137 = local_t2p_l14602_07d10edb61_21
                                                                            value_138 = value_137 + 2.0
                                                                            value_139 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                            _stmt_stack[-1].append(value_139)
                                                                            if value_139 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_140 = value_139.get()
                                                                            _stmt_stack[-1].append(value_140)
                                                                            value_141 = len(value_140.cells)
                                                                            value_142 = int(value_141) & ((1 << 64) - 1)
                                                                            value_143 = float(value_142)
                                                                            value_144 = value_138 < value_143
                                                                            value_145 = value_144
                                                                            if value_144:
                                                                                value_146 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                                _stmt_stack[-1].append(value_146)
                                                                                if value_146 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_147 = value_146.get()
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = local_t2p_l14602_07d10edb61_21
                                                                                value_149 = value_148 + 2.0
                                                                                value_150 = value_149
                                                                                if math.isnan(value_150):
                                                                                    value_150 = 0
                                                                                elif math.isinf(value_150):
                                                                                    value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                                                                else:
                                                                                    value_150 = int(value_150)
                                                                                value_151 = int(value_150) & ((1 << 64) - 1)
                                                                                if value_151 < 0 or value_151 >= len(value_147.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_152 = value_147.cells[value_151].get()
                                                                                value_153 = value_152 >= 48.0
                                                                                value_145 = value_153
                                                                            value_154 = value_145
                                                                            if value_145:
                                                                                value_155 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                                _stmt_stack[-1].append(value_155)
                                                                                if value_155 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_156 = value_155.get()
                                                                                _stmt_stack[-1].append(value_156)
                                                                                value_157 = local_t2p_l14602_07d10edb61_21
                                                                                value_158 = value_157 + 2.0
                                                                                value_159 = value_158
                                                                                if math.isnan(value_159):
                                                                                    value_159 = 0
                                                                                elif math.isinf(value_159):
                                                                                    value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                                                                else:
                                                                                    value_159 = int(value_159)
                                                                                value_160 = int(value_159) & ((1 << 64) - 1)
                                                                                if value_160 < 0 or value_160 >= len(value_156.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_161 = value_156.cells[value_160].get()
                                                                                value_162 = value_161 <= 57.0
                                                                                value_154 = value_162
                                                                            if value_154:
                                                                                try:
                                                                                    value_163 = local_t2p_l14607_5c802b546f_134
                                                                                    value_164 = value_163 * 10.0
                                                                                    value_165 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                                    if value_165 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_166 = value_165.get()
                                                                                    value_167 = local_t2p_l14602_07d10edb61_21
                                                                                    value_168 = value_167 + 2.0
                                                                                    value_169 = value_168
                                                                                    if math.isnan(value_169):
                                                                                        value_169 = 0
                                                                                    elif math.isinf(value_169):
                                                                                        value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                                                                    else:
                                                                                        value_169 = int(value_169)
                                                                                    value_170 = int(value_169) & ((1 << 64) - 1)
                                                                                    if value_170 < 0 or value_170 >= len(value_166.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_171 = value_166.cells[value_170].get()
                                                                                    value_172 = value_171 - 48.0
                                                                                    value_173 = value_164 + value_172
                                                                                    local_t2p_l14609_8453b2bc9f_173 = value_173
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_175 = local_t2p_l14609_8453b2bc9f_173
                                                                                    value_176 = value_175 >= 1.0
                                                                                    value_177 = value_176
                                                                                    if value_176:
                                                                                        value_178 = local_t2p_l14609_8453b2bc9f_173
                                                                                        value_179 = local_t2p_l14601_e8fdd16721_20
                                                                                        value_180 = value_178 <= value_179
                                                                                        value_177 = value_180
                                                                                    if value_177:
                                                                                        def value_181():
                                                                                            nonlocal local_t2p_l14600_a6ebf734d2_14, local_t2p_l14601_e8fdd16721_20, local_t2p_l14602_07d10edb61_21, local_t2p_l14603_5f85176e03_36, local_t2p_l14604_4df3b5bd95_60, local_t2p_l14607_5c802b546f_134, local_t2p_l14608_270f0545ee_135, local_t2p_l14609_8453b2bc9f_173
                                                                                            try:
                                                                                                value_182 = local_t2p_l14609_8453b2bc9f_173
                                                                                                local_t2p_l14607_5c802b546f_134 = value_182
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            try:
                                                                                                local_t2p_l14608_270f0545ee_135 = 2.0
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_181()
                                                                                    else:
                                                                                        pass
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_183 = local_t2p_l14607_5c802b546f_134
                                                                            value_184 = value_183 >= 1.0
                                                                            value_185 = value_184
                                                                            if value_184:
                                                                                value_186 = local_t2p_l14607_5c802b546f_134
                                                                                value_187 = local_t2p_l14601_e8fdd16721_20
                                                                                value_188 = value_186 <= value_187
                                                                                value_185 = value_188
                                                                            if value_185:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_189 = local_t2p_l14596_60a8dc71dc_3.get()
                                                                                        if value_189 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_190 = value_189.get()
                                                                                        value_191 = local_t2p_l14607_5c802b546f_134
                                                                                        value_192 = value_191 - 1.0
                                                                                        value_193 = value_192
                                                                                        if math.isnan(value_193):
                                                                                            value_193 = 0
                                                                                        elif math.isinf(value_193):
                                                                                            value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                                                                        else:
                                                                                            value_193 = int(value_193)
                                                                                        value_194 = int(value_193) & ((1 << 64) - 1)
                                                                                        if value_194 < 0 or value_194 >= len(value_190.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_195 = value_190.cells[value_194].get()
                                                                                        value_196 = _storage._copy_722c8d56560652(value_195, False)
                                                                                        local_t2p_l14610_9752173078_196 = _roots.bind(_Cell(value_196))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_198 = local_t2p_l14610_9752173078_196.get()
                                                                                        _stmt_stack[-1].append(value_198)
                                                                                        value_199 = _storage._read_tag_722c8d56560652(value_198, _roots.operands[-1])
                                                                                        value_200 = value_199 != 0
                                                                                        if value_200:
                                                                                            def value_201():
                                                                                                nonlocal local_t2p_l14600_a6ebf734d2_14, local_t2p_l14601_e8fdd16721_20, local_t2p_l14602_07d10edb61_21, local_t2p_l14603_5f85176e03_36, local_t2p_l14604_4df3b5bd95_60, local_t2p_l14607_5c802b546f_134, local_t2p_l14608_270f0545ee_135
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_202 = local_t2p_l14599_c18769bc01_6.get()
                                                                                                    _stmt_stack[-1].append(value_202)
                                                                                                    value_203 = _Cell(value_202)
                                                                                                    _stmt_stack[-1].append(value_203)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_204 = local_t2p_l14610_9752173078_196.get()
                                                                                                            _stmt_stack[-1].append(value_204)
                                                                                                            value_205 = _storage._copy_722c8d56560652(value_204, False)
                                                                                                            _stmt_stack[-1].append(value_205)
                                                                                                            value_206 = _Cell(value_205)
                                                                                                            _stmt_stack[-1].append(value_206)
                                                                                                            value_207 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_206)
                                                                                                            value_208 = value_207.encode('utf-16-le')
                                                                                                            def value_209(raw):
                                                                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                                                            value_210 = _roots.keep(value_209(value_208))
                                                                                                            local_t2p_l14611_a5b0d26a83_210 = _roots.bind(_Cell(value_210))
                                                                                                        value_212 = _roots.keep(local_t2p_l14611_a5b0d26a83_210)
                                                                                                        value_213 = value_212
                                                                                                    value_214 = _Cell(value_213)
                                                                                                    _stmt_stack[-1].append(value_214)
                                                                                                    value_215 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_203, value_214)
                                                                                            value_201()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_216 = local_t2p_l14602_07d10edb61_21
                                                                                        value_217 = local_t2p_l14608_270f0545ee_135
                                                                                        value_218 = value_216 + value_217
                                                                                        local_t2p_l14602_07d10edb61_21 = value_218
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_219 = local_t2p_l14599_c18769bc01_6.get()
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    if value_219 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_220 = value_219.get()
                                                                                    _stmt_stack[-1].append(value_220)
                                                                                    value_221 = local_t2p_l14603_5f85176e03_36
                                                                                    value_222 = value_220.capacity
                                                                                    try:
                                                                                        value_220.cells.append(_Cell(value_221))
                                                                                        value_223 = len(value_220.cells)
                                                                                        value_220.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                                                                                        if value_220.capacity != value_222:
                                                                                            value_220.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_224 = local_t2p_l14604_4df3b5bd95_60
                                                                            value_225 = value_224 == 60.0
                                                                            value_226 = value_225
                                                                            if value_225:
                                                                                value_227 = local_t2p_l14597_0dbe8df7f1_4.get()
                                                                                _stmt_stack[-1].append(value_227)
                                                                                value_228 = _storage._read_tag_722c8d56560652(value_227, _roots.operands[-1])
                                                                                value_229 = value_228 != 0
                                                                                value_226 = value_229
                                                                            if value_226:
                                                                                try:
                                                                                    value_230 = local_t2p_l14602_07d10edb61_21
                                                                                    value_231 = value_230 + 2.0
                                                                                    local_t2p_l14612_20de0910c8_231 = value_231
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        try:
                                                                                            value_233 = local_t2p_l14612_20de0910c8_231
                                                                                            value_234 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                                            if value_234 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_235 = value_234.get()
                                                                                            value_236 = len(value_235.cells)
                                                                                            value_237 = int(value_236) & ((1 << 64) - 1)
                                                                                            value_238 = float(value_237)
                                                                                            value_239 = value_233 < value_238
                                                                                            value_240 = value_239
                                                                                            if value_239:
                                                                                                value_241 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                                                if value_241 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_242 = value_241.get()
                                                                                                value_243 = local_t2p_l14612_20de0910c8_231
                                                                                                value_244 = value_243
                                                                                                if math.isnan(value_244):
                                                                                                    value_244 = 0
                                                                                                elif math.isinf(value_244):
                                                                                                    value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                                                                                                else:
                                                                                                    value_244 = int(value_244)
                                                                                                value_245 = int(value_244) & ((1 << 64) - 1)
                                                                                                if value_245 < 0 or value_245 >= len(value_242.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_246 = value_242.cells[value_245].get()
                                                                                                value_247 = value_246 != 62.0
                                                                                                value_240 = value_247
                                                                                            value_248 = value_240
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        if not value_248:
                                                                                            break
                                                                                        try:
                                                                                            def value_249():
                                                                                                nonlocal local_t2p_l14600_a6ebf734d2_14, local_t2p_l14601_e8fdd16721_20, local_t2p_l14602_07d10edb61_21, local_t2p_l14603_5f85176e03_36, local_t2p_l14604_4df3b5bd95_60, local_t2p_l14612_20de0910c8_231
                                                                                                try:
                                                                                                    value_250 = local_t2p_l14612_20de0910c8_231
                                                                                                    value_251 = value_250 + 1.0
                                                                                                    local_t2p_l14612_20de0910c8_231 = value_251
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_249()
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
                                                                                with _roots.heap.statement_context:
                                                                                    value_252 = local_t2p_l14612_20de0910c8_231
                                                                                    value_253 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                                    _stmt_stack[-1].append(value_253)
                                                                                    if value_253 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_254 = value_253.get()
                                                                                    _stmt_stack[-1].append(value_254)
                                                                                    value_255 = len(value_254.cells)
                                                                                    value_256 = int(value_255) & ((1 << 64) - 1)
                                                                                    value_257 = float(value_256)
                                                                                    value_258 = value_252 >= value_257
                                                                                    if value_258:
                                                                                        def value_259():
                                                                                            nonlocal local_t2p_l14600_a6ebf734d2_14, local_t2p_l14601_e8fdd16721_20, local_t2p_l14602_07d10edb61_21, local_t2p_l14603_5f85176e03_36, local_t2p_l14604_4df3b5bd95_60, local_t2p_l14612_20de0910c8_231
                                                                                            with _roots.heap.statement_context:
                                                                                                value_260 = local_t2p_l14599_c18769bc01_6.get()
                                                                                                _stmt_stack[-1].append(value_260)
                                                                                                if value_260 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_261 = value_260.get()
                                                                                                _stmt_stack[-1].append(value_261)
                                                                                                value_262 = local_t2p_l14603_5f85176e03_36
                                                                                                value_263 = value_261.capacity
                                                                                                try:
                                                                                                    value_261.cells.append(_Cell(value_262))
                                                                                                    value_264 = len(value_261.cells)
                                                                                                    value_261.capacity = value_263 if value_264 <= value_263 else max(value_264, max(1, value_263 * 2))
                                                                                                    if value_261.capacity != value_263:
                                                                                                        value_261.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                        value_259()
                                                                                    else:
                                                                                        def value_265():
                                                                                            nonlocal local_t2p_l14600_a6ebf734d2_14, local_t2p_l14601_e8fdd16721_20, local_t2p_l14602_07d10edb61_21, local_t2p_l14603_5f85176e03_36, local_t2p_l14604_4df3b5bd95_60, local_t2p_l14612_20de0910c8_231
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_266 = local_t2p_l14597_0dbe8df7f1_4.get()
                                                                                                    _stmt_stack[-1].append(value_266)
                                                                                                    value_267 = _storage._copy_722c8d56560652(value_266, False)
                                                                                                    _stmt_stack[-1].append(value_267)
                                                                                                    value_268 = _Cell(value_267)
                                                                                                    _stmt_stack[-1].append(value_268)
                                                                                                    value_269 = local_t2p_l14598_13f7f9c47d_5.get()
                                                                                                    _stmt_stack[-1].append(value_269)
                                                                                                    if value_269 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_270 = value_269.get()
                                                                                                    _stmt_stack[-1].append(value_270)
                                                                                                    value_271 = local_t2p_l14602_07d10edb61_21
                                                                                                    value_272 = value_271 + 2.0
                                                                                                    value_273 = value_272
                                                                                                    if math.isnan(value_273):
                                                                                                        value_273 = 0
                                                                                                    elif math.isinf(value_273):
                                                                                                        value_273 = ((1 << 64) - 1) if value_273 > 0 else 0
                                                                                                    else:
                                                                                                        value_273 = int(value_273)
                                                                                                    value_274 = int(value_273) & ((1 << 64) - 1)
                                                                                                    value_275 = local_t2p_l14612_20de0910c8_231
                                                                                                    value_276 = value_275
                                                                                                    if math.isnan(value_276):
                                                                                                        value_276 = 0
                                                                                                    elif math.isinf(value_276):
                                                                                                        value_276 = ((1 << 64) - 1) if value_276 > 0 else 0
                                                                                                    else:
                                                                                                        value_276 = int(value_276)
                                                                                                    value_277 = int(value_276) & ((1 << 64) - 1)
                                                                                                    if value_274 < 0 or value_277 < value_274 or value_277 > len(value_270.cells):
                                                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                    value_278 = _roots.keep(bytearray())
                                                                                                    for value_279 in range(value_274, value_277):
                                                                                                        value_280 = _roots.keep(value_270.cells[value_279].get())
                                                                                                        if not (0 <= value_280 <= 65535) or int(value_280) != value_280:
                                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                        value_281 = int(value_280)
                                                                                                        value_278.append(value_281 & 255)
                                                                                                        value_278.append(value_281 >> 8)
                                                                                                    try:
                                                                                                        value_282 = value_278.decode('utf-16-le')
                                                                                                    except UnicodeDecodeError:
                                                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                    value_283 = _Cell(value_282)
                                                                                                    _stmt_stack[-1].append(value_283)
                                                                                                    value_284 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_268, value_283)
                                                                                                    _stmt_stack[-1].append(value_284)
                                                                                                    local_t2p_l14613_3c766da2eb_284 = value_284
                                                                                                    _roots.scopes[-1].append(local_t2p_l14613_3c766da2eb_284)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_286 = local_t2p_l14613_3c766da2eb_284
                                                                                                    value_287 = _storage._read_tag_722c8d56560652(value_286, _roots.operands[-1])
                                                                                                    value_288 = value_287 != 0
                                                                                                    if value_288:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_289 = local_t2p_l14599_c18769bc01_6.get()
                                                                                                            _stmt_stack[-1].append(value_289)
                                                                                                            value_290 = _Cell(value_289)
                                                                                                            _stmt_stack[-1].append(value_290)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_291 = local_t2p_l14613_3c766da2eb_284
                                                                                                                    value_292 = _storage._copy_722c8d56560652(value_291, False)
                                                                                                                    _stmt_stack[-1].append(value_292)
                                                                                                                    value_293 = _Cell(value_292)
                                                                                                                    _stmt_stack[-1].append(value_293)
                                                                                                                    value_294 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_293)
                                                                                                                    value_295 = value_294.encode('utf-16-le')
                                                                                                                    def value_296(raw):
                                                                                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                                                                    value_297 = _roots.keep(value_296(value_295))
                                                                                                                    local_t2p_l14614_a406c952d1_297 = _roots.bind(_Cell(value_297))
                                                                                                                value_299 = _roots.keep(local_t2p_l14614_a406c952d1_297)
                                                                                                                value_300 = value_299
                                                                                                            value_301 = _Cell(value_300)
                                                                                                            _stmt_stack[-1].append(value_301)
                                                                                                            value_302 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_290, value_301)
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    value_303 = local_t2p_l14612_20de0910c8_231
                                                                                                    local_t2p_l14602_07d10edb61_21 = value_303
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                        value_265()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_304 = local_t2p_l14599_c18769bc01_6.get()
                                                                                    _stmt_stack[-1].append(value_304)
                                                                                    if value_304 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_305 = value_304.get()
                                                                                    _stmt_stack[-1].append(value_305)
                                                                                    value_306 = local_t2p_l14603_5f85176e03_36
                                                                                    value_307 = value_305.capacity
                                                                                    try:
                                                                                        value_305.cells.append(_Cell(value_306))
                                                                                        value_308 = len(value_305.cells)
                                                                                        value_305.capacity = value_307 if value_308 <= value_307 else max(value_308, max(1, value_307 * 2))
                                                                                        if value_305.capacity != value_307:
                                                                                            value_305.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                            value_80()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_309 = local_t2p_l14602_07d10edb61_21
                                value_310 = value_309 + 1.0
                                local_t2p_l14602_07d10edb61_21 = value_310
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e = False
def fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e(state, local_t2p_l14676_9986307c88_0, local_t2p_l14677_f458e4f277_1):
    "Generated function: fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e"
    global _linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e, unit_881de94e997a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e = True
    with state._heap.frame(state, (local_t2p_l14676_9986307c88_0, local_t2p_l14677_f458e4f277_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14676_9986307c88_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l14676_9986307c88_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_881de94e997a.fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_8)
                        value_10 = value_9 + ""
                        value_11 = "RegExp.prototype.flags getter called on non-object " + value_10
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        _roots.operands[0].append(value_13)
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
                        value_14 = [_Cell(item) for item in ("hasIndices", "global", "ignoreCase", "multiline", "dotAll", "unicode",)]
                        value_15 = _Vector(value_14, 6)
                        local_t2p_l14678_9f640d0d73_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l14678_9f640d0d73_15)
                    value_18 = value_17
                local_t2p_l14679_c54f1dea5d_18 = value_18
                _roots.scopes[-1].append(local_t2p_l14679_c54f1dea5d_18)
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
                local_t2p_l14680_963bd5edb6_19 = "dgimsu"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14681_23ee47d1fc_20 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l14680_963bd5edb6_19
                        value_23 = value_22.encode('utf-16-le')
                        def value_24(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_25 = value_24(value_23)
                        local_t2p_l14682_5ad4b0e3e0_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l14682_5ad4b0e3e0_25)
                    value_28 = value_27
                local_t2p_l14683_85a8ee7f9d_28 = value_28
                _roots.scopes[-1].append(local_t2p_l14683_85a8ee7f9d_28)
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
                    local_t2p_l14684_ac123bb202_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l14684_ac123bb202_29
                            value_32 = local_t2p_l14679_c54f1dea5d_18
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l14676_9986307c88_0.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _storage._copy_722c8d56560652(value_39, False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l14679_c54f1dea5d_18
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l14684_ac123bb202_29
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
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50)
                                if value_51:
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l14681_23ee47d1fc_20
                                        value_53 = local_t2p_l14683_85a8ee7f9d_28
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l14684_ac123bb202_29
                                        value_56 = value_55
                                        if math.isnan(value_56):
                                            value_56 = 0
                                        elif math.isinf(value_56):
                                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                        else:
                                            value_56 = int(value_56)
                                        value_57 = int(value_56) & ((1 << 64) - 1)
                                        value_58 = local_t2p_l14684_ac123bb202_29
                                        value_59 = value_58 + 1.0
                                        value_60 = value_59
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_57 < 0 or value_61 < value_57 or value_61 > len(value_54.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_62 = _roots.keep(bytearray())
                                        for value_63 in range(value_57, value_61):
                                            value_64 = _roots.keep(value_54.cells[value_63].get())
                                            if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_65 = int(value_64)
                                            value_62.append(value_65 & 255)
                                            value_62.append(value_65 >> 8)
                                        try:
                                            value_66 = value_62.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_67 = value_52 + value_66
                                        local_t2p_l14681_23ee47d1fc_20 = value_67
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
                                value_68 = local_t2p_l14684_ac123bb202_29
                                value_69 = value_68 + 1.0
                                local_t2p_l14684_ac123bb202_29 = value_69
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
                value_70 = local_t2p_l14676_9986307c88_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("sticky")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75)
                local_t2p_l14685_669d01446d_76 = value_76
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
                value_78 = local_t2p_l14676_9986307c88_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _storage._copy_722c8d56560652(value_78, False)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("unicodeSets")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_83)
                local_t2p_l14686_8d4e1a404d_84 = value_84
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
                value_86 = local_t2p_l14686_8d4e1a404d_84
                if value_86:
                    try:
                        value_87 = local_t2p_l14681_23ee47d1fc_20
                        value_88 = value_87 + "v"
                        local_t2p_l14681_23ee47d1fc_20 = value_88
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
                value_89 = local_t2p_l14685_669d01446d_76
                if value_89:
                    try:
                        value_90 = local_t2p_l14681_23ee47d1fc_20
                        value_91 = value_90 + "y"
                        local_t2p_l14681_23ee47d1fc_20 = value_91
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
                value_92 = local_t2p_l14681_23ee47d1fc_20
                value_93 = value_92
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                _roots.operands[0].append(value_94)
                return value_94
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1 = False
def fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1 = True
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
                value_3 = _Cell("ignoreCase")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get ignoreCase")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("i")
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

def fn_t2p_rt_regexp_ts_legacyFoldRows_2260___i_ba265547d0(state):
    "Generated function: fn_t2p_rt_regexp_ts_legacyFoldRows_2260___i_ba265547d0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71412_44a0c498f0_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71412_44a0c498f0_1)
                    value_4 = value_3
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ed12b92554 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ed12b92554(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ed12b92554"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ed12b92554, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ed12b92554:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_ed12b92554 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b2d74d1949 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b2d74d1949(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b2d74d1949"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b2d74d1949, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b2d74d1949:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b2d74d1949 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6aa5f6660f = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6aa5f6660f(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6aa5f6660f"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6aa5f6660f, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6aa5f6660f:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6aa5f6660f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b863def033 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b863def033(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b863def033"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b863def033, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b863def033:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_b863def033 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd(state)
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
