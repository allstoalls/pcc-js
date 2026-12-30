# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56 = False
def fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, local_t2p_l21_5df930dc86_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56"
    global _linked_fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21_5df930dc86_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_3)
                if value_4:
                    try:
                        value_5 = local_t2p_l21_5df930dc86_0.get()
                        value_6 = value_5 - 48.0
                        return value_6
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
                value_7 = local_t2p_l21_5df930dc86_0.get()
                value_8 = value_7 >= 97.0
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l21_5df930dc86_0.get()
                    value_11 = value_10 <= 102.0
                    value_9 = value_11
                if value_9:
                    try:
                        value_12 = local_t2p_l21_5df930dc86_0.get()
                        value_13 = value_12 - 97.0
                        value_14 = value_13 + 10.0
                        return value_14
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
                value_15 = local_t2p_l21_5df930dc86_0.get()
                value_16 = value_15 - 65.0
                value_17 = value_16 + 10.0
                return value_17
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

def fn_t2p_rt_regexp_ts_sourceCodePoint_11170___7d8bdf267e(state, local_t2p_l82_620cd159b2_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_sourceCodePoint_11170___7d8bdf267e"
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l82_620cd159b2_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l82_620cd159b2_0.get()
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
                local_t2p_l83_8862fa430a_11 = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l82_620cd159b2_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l82_620cd159b2_0.get()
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
                value_22 = local_t2p_l82_620cd159b2_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l83_8862fa430a_11
                    value_27 = value_26 >= 55296.0
                    value_25 = value_27
                value_28 = value_25
                if value_25:
                    value_29 = local_t2p_l83_8862fa430a_11
                    value_30 = value_29 <= 56319.0
                    value_28 = value_30
                value_31 = value_28
                if value_28:
                    value_32 = local_t2p_l82_620cd159b2_0.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                    value_35 = local_t2p_l82_620cd159b2_0.get()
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
                        value_43 = local_t2p_l82_620cd159b2_0.get()
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        value_47 = local_t2p_l82_620cd159b2_0.get()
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
                        local_t2p_l84_b80febd6a6_52 = value_52
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l84_b80febd6a6_52
                        value_55 = value_54 >= 56320.0
                        value_56 = value_55
                        if value_55:
                            value_57 = local_t2p_l84_b80febd6a6_52
                            value_58 = value_57 <= 57343.0
                            value_56 = value_58
                        if value_56:
                            try:
                                value_59 = None
                                try:
                                    value_61 = local_t2p_l82_620cd159b2_0.get()
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    value_60 = value_62
                                except PortableFault as value_63:
                                    value_59 = value_63
                                    value_60 = None
                                value_64 = local_t2p_l82_620cd159b2_0.get()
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
                                value_68 = local_t2p_l83_8862fa430a_11
                                value_69 = value_68 - 55296.0
                                value_70 = value_69 * 1024.0
                                value_71 = local_t2p_l84_b80febd6a6_52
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
                value_75 = local_t2p_l83_8862fa430a_11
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

_linked_fn_t2p_rt_regexp_ts_compilePattern_31802____78ba8acfbe = False
def fn_t2p_rt_regexp_ts_compilePattern_31802____78ba8acfbe(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1):
    "Generated function: fn_t2p_rt_regexp_ts_compilePattern_31802____78ba8acfbe"
    global _linked_fn_t2p_rt_regexp_ts_compilePattern_31802____78ba8acfbe, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_4f482208d373, unit_5a6dc32cde16, unit_8464c6923070, unit_8bbb157562b1, unit_ac73ed8aef22, unit_ba81cffc06f1, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_f3e69b8f1871, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_compilePattern_31802____78ba8acfbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_compilePattern_31802____78ba8acfbe = True
    with state._heap.frame(state, (local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l275_13f950b6f8_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l275_13f950b6f8_2
                            value_5 = state.global_t2p_rt_regexp_ts_compiledSources_2061____f9c8ae2487.get()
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
                                value_12 = state.global_t2p_rt_regexp_ts_compiledSources_2061____f9c8ae2487.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l275_13f950b6f8_2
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
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l273_599ca134c8_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_18, value_20)
                                value_22 = value_21
                                if value_21:
                                    value_23 = state.global_t2p_rt_regexp_ts_compiledFlags_2144____84859af525.get()
                                    _stmt_stack[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l275_13f950b6f8_2
                                    value_26 = value_25
                                    if math.isnan(value_26):
                                        value_26 = 0
                                    elif math.isinf(value_26):
                                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                    else:
                                        value_26 = int(value_26)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    if value_27 < 0 or value_27 >= len(value_24.cells):
                                        raise PortableFault(1, None)
                                    value_28 = value_24.cells[value_27].get()
                                    value_29 = local_t2p_l274_814c01004e_1.get()
                                    value_30 = value_28 == value_29
                                    value_22 = value_30
                                if value_22:
                                    try:
                                        value_31 = state.global_t2p_rt_regexp_ts_compiledPrograms_2099___5d3a2a52bf.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = local_t2p_l275_13f950b6f8_2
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
                                        _roots.operands[0].append(value_36)
                                        return value_36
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
                                value_37 = local_t2p_l275_13f950b6f8_2
                                value_38 = value_37 + 1.0
                                local_t2p_l275_13f950b6f8_2 = value_38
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
                        value_39 = local_t2p_l274_814c01004e_1.get()
                        value_40 = value_39.encode('utf-16-le')
                        def value_41(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_42 = value_41(value_40)
                        local_t2p_l276_55f02fefb6_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l276_55f02fefb6_42)
                    value_45 = value_44
                local_t2p_l277_0aa4415d08_45 = _roots.bind(_Cell(value_45))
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
                local_t2p_l278_ed361bf816_46 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l279_6d31a1df08_47 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l280_ccb2842d97_48 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l281_864fd093f5_49 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l282_eccd916f33_50 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l283_a60f7df81f_51 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l284_dfa7d30a39_52 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l285_2425caa580_53 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_55 = local_t2p_l285_2425caa580_53
                            value_56 = local_t2p_l277_0aa4415d08_45.get()
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_58 = len(value_57.cells)
                            value_59 = int(value_58) & ((1 << 64) - 1)
                            value_60 = float(value_59)
                            value_61 = value_55 < value_60
                            value_62 = value_61
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_62:
                            break
                        try:
                            try:
                                value_63 = local_t2p_l277_0aa4415d08_45.get()
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                value_65 = local_t2p_l285_2425caa580_53
                                value_66 = value_65
                                if math.isnan(value_66):
                                    value_66 = 0
                                elif math.isinf(value_66):
                                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                else:
                                    value_66 = int(value_66)
                                value_67 = int(value_66) & ((1 << 64) - 1)
                                if value_67 < 0 or value_67 >= len(value_64.cells):
                                    raise PortableFault(1, None)
                                value_68 = value_64.cells[value_67].get()
                                local_t2p_l286_8dc26dbca8_68 = value_68
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l287_01dde00aec_69 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_71 = local_t2p_l286_8dc26dbca8_68
                                value_72 = value_71 == 103.0
                                if value_72:
                                    try:
                                        value_73 = local_t2p_l278_ed361bf816_46
                                        local_t2p_l287_01dde00aec_69 = value_73
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l278_ed361bf816_46 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l286_8dc26dbca8_68
                                        value_75 = value_74 == 105.0
                                        if value_75:
                                            def value_76():
                                                nonlocal local_t2p_l278_ed361bf816_46, local_t2p_l279_6d31a1df08_47, local_t2p_l280_ccb2842d97_48, local_t2p_l281_864fd093f5_49, local_t2p_l282_eccd916f33_50, local_t2p_l283_a60f7df81f_51, local_t2p_l284_dfa7d30a39_52, local_t2p_l285_2425caa580_53, local_t2p_l286_8dc26dbca8_68, local_t2p_l287_01dde00aec_69
                                                try:
                                                    value_77 = local_t2p_l279_6d31a1df08_47
                                                    local_t2p_l287_01dde00aec_69 = value_77
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l279_6d31a1df08_47 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_76()
                                        else:
                                            def value_78():
                                                nonlocal local_t2p_l278_ed361bf816_46, local_t2p_l279_6d31a1df08_47, local_t2p_l280_ccb2842d97_48, local_t2p_l281_864fd093f5_49, local_t2p_l282_eccd916f33_50, local_t2p_l283_a60f7df81f_51, local_t2p_l284_dfa7d30a39_52, local_t2p_l285_2425caa580_53, local_t2p_l286_8dc26dbca8_68, local_t2p_l287_01dde00aec_69
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l286_8dc26dbca8_68
                                                    value_80 = value_79 == 109.0
                                                    if value_80:
                                                        try:
                                                            value_81 = local_t2p_l280_ccb2842d97_48
                                                            local_t2p_l287_01dde00aec_69 = value_81
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            local_t2p_l280_ccb2842d97_48 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_82 = local_t2p_l286_8dc26dbca8_68
                                                            value_83 = value_82 == 115.0
                                                            if value_83:
                                                                try:
                                                                    value_84 = local_t2p_l281_864fd093f5_49
                                                                    local_t2p_l287_01dde00aec_69 = value_84
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    local_t2p_l281_864fd093f5_49 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_85 = local_t2p_l286_8dc26dbca8_68
                                                                    value_86 = value_85 == 117.0
                                                                    if value_86:
                                                                        try:
                                                                            value_87 = local_t2p_l282_eccd916f33_50
                                                                            value_88 = value_87
                                                                            if not value_87:
                                                                                value_89 = local_t2p_l283_a60f7df81f_51
                                                                                value_88 = value_89
                                                                            local_t2p_l287_01dde00aec_69 = value_88
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            local_t2p_l282_eccd916f33_50 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_90 = local_t2p_l286_8dc26dbca8_68
                                                                            value_91 = value_90 == 118.0
                                                                            if value_91:
                                                                                try:
                                                                                    value_92 = local_t2p_l283_a60f7df81f_51
                                                                                    value_93 = value_92
                                                                                    if not value_92:
                                                                                        value_94 = local_t2p_l282_eccd916f33_50
                                                                                        value_93 = value_94
                                                                                    local_t2p_l287_01dde00aec_69 = value_93
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                try:
                                                                                    local_t2p_l283_a60f7df81f_51 = True
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_95 = local_t2p_l286_8dc26dbca8_68
                                                                                    value_96 = value_95 == 121.0
                                                                                    if value_96:
                                                                                        def value_97():
                                                                                            nonlocal local_t2p_l278_ed361bf816_46, local_t2p_l279_6d31a1df08_47, local_t2p_l280_ccb2842d97_48, local_t2p_l281_864fd093f5_49, local_t2p_l282_eccd916f33_50, local_t2p_l283_a60f7df81f_51, local_t2p_l284_dfa7d30a39_52, local_t2p_l285_2425caa580_53, local_t2p_l286_8dc26dbca8_68, local_t2p_l287_01dde00aec_69
                                                                                            try:
                                                                                                value_98 = local_t2p_l284_dfa7d30a39_52
                                                                                                local_t2p_l287_01dde00aec_69 = value_98
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            try:
                                                                                                local_t2p_l284_dfa7d30a39_52 = True
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_97()
                                                                                    else:
                                                                                        def value_99():
                                                                                            nonlocal local_t2p_l278_ed361bf816_46, local_t2p_l279_6d31a1df08_47, local_t2p_l280_ccb2842d97_48, local_t2p_l281_864fd093f5_49, local_t2p_l282_eccd916f33_50, local_t2p_l283_a60f7df81f_51, local_t2p_l284_dfa7d30a39_52, local_t2p_l285_2425caa580_53, local_t2p_l286_8dc26dbca8_68, local_t2p_l287_01dde00aec_69
                                                                                            with _roots.heap.statement_context:
                                                                                                value_100 = local_t2p_l286_8dc26dbca8_68
                                                                                                value_101 = value_100 == 100.0
                                                                                                if value_101:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_102 = local_t2p_l277_0aa4415d08_45.get()
                                                                                                        _stmt_stack[-1].append(value_102)
                                                                                                        if value_102 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_103 = value_102.get()
                                                                                                        _stmt_stack[-1].append(value_103)
                                                                                                        value_104 = local_t2p_l285_2425caa580_53
                                                                                                        value_105 = value_104
                                                                                                        if math.isnan(value_105):
                                                                                                            value_105 = 0
                                                                                                        elif math.isinf(value_105):
                                                                                                            value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                                                                                        else:
                                                                                                            value_105 = int(value_105)
                                                                                                        value_106 = int(value_105) & ((1 << 64) - 1)
                                                                                                        value_107 = local_t2p_l285_2425caa580_53
                                                                                                        value_108 = value_107 + 1.0
                                                                                                        value_109 = value_108
                                                                                                        if math.isnan(value_109):
                                                                                                            value_109 = 0
                                                                                                        elif math.isinf(value_109):
                                                                                                            value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                                                                        else:
                                                                                                            value_109 = int(value_109)
                                                                                                        value_110 = int(value_109) & ((1 << 64) - 1)
                                                                                                        if value_106 < 0 or value_110 < value_106 or value_110 > len(value_103.cells):
                                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                        value_111 = _roots.keep(bytearray())
                                                                                                        for value_112 in range(value_106, value_110):
                                                                                                            value_113 = _roots.keep(value_103.cells[value_112].get())
                                                                                                            if not (0 <= value_113 <= 65535) or int(value_113) != value_113:
                                                                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                            value_114 = int(value_113)
                                                                                                            value_111.append(value_114 & 255)
                                                                                                            value_111.append(value_114 >> 8)
                                                                                                        try:
                                                                                                            value_115 = value_111.decode('utf-16-le')
                                                                                                        except UnicodeDecodeError:
                                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                        value_116 = value_115 + " is not translated yet"
                                                                                                        value_117 = "t2p: the regular expression flag " + value_116
                                                                                                        value_118 = _Cell(value_117)
                                                                                                        _stmt_stack[-1].append(value_118)
                                                                                                        value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_118)
                                                                                                        _stmt_stack[-1].append(value_119)
                                                                                                else:
                                                                                                    try:
                                                                                                        local_t2p_l287_01dde00aec_69 = True
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                        value_99()
                                            value_78()
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l287_01dde00aec_69
                                if value_120:
                                    _stmt_stack.append([])
                                    try:
                                        value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11(state)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell(value_121)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = local_t2p_l274_814c01004e_1.get()
                                        value_124 = value_123 + "'"
                                        value_125 = "Invalid flags supplied to RegExp constructor '" + value_124
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_122, value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_128)
                                        _stmt_stack[-1].append(value_129)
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
                                value_130 = local_t2p_l285_2425caa580_53
                                value_131 = value_130 + 1.0
                                local_t2p_l285_2425caa580_53 = value_131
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
                value_132 = local_t2p_l273_599ca134c8_0.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_133)
                _stmt_stack[-1].append(value_134)
                local_t2p_l288_8122bdc4d3_134 = value_134
                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_134)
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
                        value_136 = local_t2p_l288_8122bdc4d3_134
                        value_137 = local_t2p_l282_eccd916f33_50
                        value_138 = value_137
                        if not value_137:
                            value_139 = local_t2p_l283_a60f7df81f_51
                            value_138 = value_139
                        value_140 = local_t2p_l283_a60f7df81f_51
                        value_141 = local_t2p_l279_6d31a1df08_47
                        value_142 = local_t2p_l281_864fd093f5_49
                        value_143 = local_t2p_l280_ccb2842d97_48
                        with _roots.heap.scope_context:
                            try:
                                value_144 = _Vector([], 0)
                                local_t2p_l289_4cb4af9464_144 = _roots.bind(_Cell(value_144))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_146 = _roots.keep(local_t2p_l289_4cb4af9464_144)
                            value_147 = value_146
                        value_148 = local_t2p_l273_599ca134c8_0.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l274_814c01004e_1.get()
                        value_150 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2753____12e8f64d1e(value_136, 0.0, value_138, value_140, value_141, value_142, value_143, 0.0, value_147, 0.0, value_148, value_149, 0.0, 0.0, False))
                        local_t2p_l290_3751000242_150 = _roots.bind(_Cell(value_150))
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
                    value_152 = _roots.keep(local_t2p_l290_3751000242_150)
                    value_153 = value_152
                local_t2p_l291_5809a249c8_153 = _roots.bind(_Cell(value_153))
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
                value_155 = None
                try:
                    value_157 = local_t2p_l291_5809a249c8_153.get()
                    _stmt_stack[-1].append(value_157)
                    if value_157 is None:
                        raise PortableFault(1, None)
                    value_158 = value_157.get()
                    _stmt_stack[-1].append(value_158)
                    value_156 = value_158
                except PortableFault as value_159:
                    value_155 = value_159
                    value_156 = None
                value_160 = local_t2p_l291_5809a249c8_153.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_8464c6923070.fn_t2p_rt_regexp_ts_scanGroups_6010____120a6a7da5(state, value_161)
                _stmt_stack[-1].append(value_162)
                if value_155 is not None:
                    raise value_155
                value_156._cell(8).value = value_162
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
                    local_t2p_l292_88a9b18506_162 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_164 = local_t2p_l292_88a9b18506_162
                            value_165 = local_t2p_l291_5809a249c8_153.get()
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            value_167 = (value_166._fields[8].get() if value_166._addressed & (1 << 8) else value_166._fields[8])
                            if value_167 is None:
                                raise PortableFault(1, None)
                            value_168 = value_167.get()
                            value_169 = len(value_168.cells)
                            value_170 = int(value_169) & ((1 << 64) - 1)
                            value_171 = float(value_170)
                            value_172 = value_164 < value_171
                            value_173 = value_172
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_173:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l293_f687b2b006_173 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_175 = local_t2p_l293_f687b2b006_173
                                            value_176 = local_t2p_l292_88a9b18506_162
                                            value_177 = value_175 < value_176
                                            value_178 = value_177
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_178:
                                            break
                                        try:
                                            def value_179():
                                                nonlocal local_t2p_l278_ed361bf816_46, local_t2p_l279_6d31a1df08_47, local_t2p_l280_ccb2842d97_48, local_t2p_l281_864fd093f5_49, local_t2p_l282_eccd916f33_50, local_t2p_l283_a60f7df81f_51, local_t2p_l284_dfa7d30a39_52, local_t2p_l292_88a9b18506_162, local_t2p_l293_f687b2b006_173
                                                with _roots.heap.statement_context:
                                                    value_180 = local_t2p_l291_5809a249c8_153.get()
                                                    _stmt_stack[-1].append(value_180)
                                                    if value_180 is None:
                                                        raise PortableFault(1, None)
                                                    value_181 = value_180.get()
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = (value_181._fields[8].get() if value_181._addressed & (1 << 8) else value_181._fields[8])
                                                    _stmt_stack[-1].append(value_182)
                                                    if value_182 is None:
                                                        raise PortableFault(1, None)
                                                    value_183 = value_182.get()
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = local_t2p_l292_88a9b18506_162
                                                    value_185 = value_184
                                                    if math.isnan(value_185):
                                                        value_185 = 0
                                                    elif math.isinf(value_185):
                                                        value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                                                    else:
                                                        value_185 = int(value_185)
                                                    value_186 = int(value_185) & ((1 << 64) - 1)
                                                    if value_186 < 0 or value_186 >= len(value_183.cells):
                                                        raise PortableFault(1, None)
                                                    value_187 = value_183.cells[value_186].get()
                                                    value_188 = value_187 != ""
                                                    value_189 = value_188
                                                    if value_188:
                                                        value_190 = local_t2p_l291_5809a249c8_153.get()
                                                        _stmt_stack[-1].append(value_190)
                                                        if value_190 is None:
                                                            raise PortableFault(1, None)
                                                        value_191 = value_190.get()
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = (value_191._fields[8].get() if value_191._addressed & (1 << 8) else value_191._fields[8])
                                                        _stmt_stack[-1].append(value_192)
                                                        if value_192 is None:
                                                            raise PortableFault(1, None)
                                                        value_193 = value_192.get()
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = local_t2p_l292_88a9b18506_162
                                                        value_195 = value_194
                                                        if math.isnan(value_195):
                                                            value_195 = 0
                                                        elif math.isinf(value_195):
                                                            value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                                                        else:
                                                            value_195 = int(value_195)
                                                        value_196 = int(value_195) & ((1 << 64) - 1)
                                                        if value_196 < 0 or value_196 >= len(value_193.cells):
                                                            raise PortableFault(1, None)
                                                        value_197 = value_193.cells[value_196].get()
                                                        value_198 = local_t2p_l291_5809a249c8_153.get()
                                                        _stmt_stack[-1].append(value_198)
                                                        if value_198 is None:
                                                            raise PortableFault(1, None)
                                                        value_199 = value_198.get()
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = (value_199._fields[8].get() if value_199._addressed & (1 << 8) else value_199._fields[8])
                                                        _stmt_stack[-1].append(value_200)
                                                        if value_200 is None:
                                                            raise PortableFault(1, None)
                                                        value_201 = value_200.get()
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = local_t2p_l293_f687b2b006_173
                                                        value_203 = value_202
                                                        if math.isnan(value_203):
                                                            value_203 = 0
                                                        elif math.isinf(value_203):
                                                            value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
                                                        else:
                                                            value_203 = int(value_203)
                                                        value_204 = int(value_203) & ((1 << 64) - 1)
                                                        if value_204 < 0 or value_204 >= len(value_201.cells):
                                                            raise PortableFault(1, None)
                                                        value_205 = value_201.cells[value_204].get()
                                                        value_206 = value_197 == value_205
                                                        value_189 = value_206
                                                    if value_189:
                                                        with _roots.heap.statement_context:
                                                            value_207 = local_t2p_l291_5809a249c8_153.get()
                                                            _stmt_stack[-1].append(value_207)
                                                            value_208 = _Cell(value_207)
                                                            _stmt_stack[-1].append(value_208)
                                                            value_209 = _Cell("Duplicate capture group name")
                                                            _stmt_stack[-1].append(value_209)
                                                            value_210 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_208, value_209)
                                                            _stmt_stack[-1].append(value_210)
                                                    else:
                                                        pass
                                            value_179()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_211():
                                                nonlocal local_t2p_l278_ed361bf816_46, local_t2p_l279_6d31a1df08_47, local_t2p_l280_ccb2842d97_48, local_t2p_l281_864fd093f5_49, local_t2p_l282_eccd916f33_50, local_t2p_l283_a60f7df81f_51, local_t2p_l284_dfa7d30a39_52, local_t2p_l292_88a9b18506_162, local_t2p_l293_f687b2b006_173
                                                try:
                                                    value_212 = local_t2p_l293_f687b2b006_173
                                                    value_213 = value_212 + 1.0
                                                    local_t2p_l293_f687b2b006_173 = value_213
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_211()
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
                                value_214 = local_t2p_l292_88a9b18506_162
                                value_215 = value_214 + 1.0
                                local_t2p_l292_88a9b18506_162 = value_215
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
                value_216 = local_t2p_l291_5809a249c8_153.get()
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31(state, value_217)
                _stmt_stack[-1].append(value_218)
                local_t2p_l294_45012bf809_218 = value_218
                _roots.scopes[-1].append(local_t2p_l294_45012bf809_218)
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
                value_220 = local_t2p_l291_5809a249c8_153.get()
                _stmt_stack[-1].append(value_220)
                if value_220 is None:
                    raise PortableFault(1, None)
                value_221 = value_220.get()
                _stmt_stack[-1].append(value_221)
                value_222 = (value_221._fields[1].get() if value_221._addressed & (1 << 1) else value_221._fields[1])
                value_223 = local_t2p_l288_8122bdc4d3_134
                if value_223 is None:
                    raise PortableFault(1, None)
                value_224 = value_223.get()
                _stmt_stack[-1].append(value_224)
                value_225 = len(value_224.cells)
                value_226 = int(value_225) & ((1 << 64) - 1)
                value_227 = float(value_226)
                value_228 = value_222 < value_227
                if value_228:
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l291_5809a249c8_153.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell("Unmatched ')'")
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_230, value_231)
                        _stmt_stack[-1].append(value_232)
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
                        value_233 = _Cell(6.0)
                        value_234 = _Cell(0.0)
                        value_235 = _Vector([value_233, value_234], 2)
                        local_t2p_l295_2000fa4f39_235 = _roots.bind(_Cell(value_235))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_237 = _roots.keep(local_t2p_l295_2000fa4f39_235)
                    value_238 = value_237
                local_t2p_l296_e9b6d1fa5b_238 = value_238
                _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_238)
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
                value_240 = local_t2p_l296_e9b6d1fa5b_238
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = local_t2p_l294_45012bf809_218
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_241, value_243)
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
                value_245 = local_t2p_l296_e9b6d1fa5b_238
                if value_245 is None:
                    raise PortableFault(1, None)
                value_246 = value_245.get()
                _stmt_stack[-1].append(value_246)
                value_247 = value_246.capacity
                try:
                    value_246.cells.append(_Cell(6.0))
                    value_248 = len(value_246.cells)
                    value_246.capacity = value_247 if value_248 <= value_247 else max(value_248, max(1, value_247 * 2))
                    if value_246.capacity != value_247:
                        value_246.owner = object()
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
                value_249 = local_t2p_l296_e9b6d1fa5b_238
                if value_249 is None:
                    raise PortableFault(1, None)
                value_250 = value_249.get()
                _stmt_stack[-1].append(value_250)
                value_251 = value_250.capacity
                try:
                    value_250.cells.append(_Cell(1.0))
                    value_252 = len(value_250.cells)
                    value_250.capacity = value_251 if value_252 <= value_251 else max(value_252, max(1, value_251 * 2))
                    if value_250.capacity != value_251:
                        value_250.owner = object()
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
                value_253 = local_t2p_l296_e9b6d1fa5b_238
                if value_253 is None:
                    raise PortableFault(1, None)
                value_254 = value_253.get()
                _stmt_stack[-1].append(value_254)
                value_255 = value_254.capacity
                try:
                    value_254.cells.append(_Cell(0.0))
                    value_256 = len(value_254.cells)
                    value_254.capacity = value_255 if value_256 <= value_255 else max(value_256, max(1, value_255 * 2))
                    if value_254.capacity != value_255:
                        value_254.owner = object()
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
                        value_257 = local_t2p_l296_e9b6d1fa5b_238
                        value_258 = local_t2p_l291_5809a249c8_153.get()
                        if value_258 is None:
                            raise PortableFault(1, None)
                        value_259 = value_258.get()
                        value_260 = (value_259._fields[7].get() if value_259._addressed & (1 << 7) else value_259._fields[7])
                        value_261 = value_260 + 1.0
                        value_262 = value_261 * 2.0
                        value_263 = local_t2p_l291_5809a249c8_153.get()
                        if value_263 is None:
                            raise PortableFault(1, None)
                        value_264 = value_263.get()
                        value_265 = (value_264._fields[9].get() if value_264._addressed & (1 << 9) else value_264._fields[9])
                        value_266 = local_t2p_l282_eccd916f33_50
                        value_267 = value_266
                        if not value_266:
                            value_268 = local_t2p_l283_a60f7df81f_51
                            value_267 = value_268
                        value_269 = local_t2p_l279_6d31a1df08_47
                        value_270 = local_t2p_l291_5809a249c8_153.get()
                        if value_270 is None:
                            raise PortableFault(1, None)
                        value_271 = value_270.get()
                        value_272 = (value_271._fields[8].get() if value_271._addressed & (1 << 8) else value_271._fields[8])
                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13703____498ad43f7a(value_257, value_262, value_265, value_267, value_269, value_272)
                        local_t2p_l297_2848b409cc_273 = _roots.bind(_Cell(value_273))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_275 = _roots.keep(local_t2p_l297_2848b409cc_273)
                    value_276 = value_275
                local_t2p_l298_485020c907_276 = value_276
                _roots.scopes[-1].append(local_t2p_l298_485020c907_276)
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
                value_278 = state.global_t2p_rt_regexp_ts_compiledSources_2061____f9c8ae2487.get()
                _stmt_stack[-1].append(value_278)
                if value_278 is None:
                    raise PortableFault(1, None)
                value_279 = value_278.get()
                _stmt_stack[-1].append(value_279)
                value_280 = local_t2p_l273_599ca134c8_0.get()
                _stmt_stack[-1].append(value_280)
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
            _stmt_stack.append([])
            try:
                value_283 = state.global_t2p_rt_regexp_ts_compiledFlags_2144____84859af525.get()
                _stmt_stack[-1].append(value_283)
                if value_283 is None:
                    raise PortableFault(1, None)
                value_284 = value_283.get()
                _stmt_stack[-1].append(value_284)
                value_285 = local_t2p_l274_814c01004e_1.get()
                value_286 = value_284.capacity
                try:
                    value_284.cells.append(_Cell(value_285))
                    value_287 = len(value_284.cells)
                    value_284.capacity = value_286 if value_287 <= value_286 else max(value_287, max(1, value_286 * 2))
                    if value_284.capacity != value_286:
                        value_284.owner = object()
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
                value_288 = state.global_t2p_rt_regexp_ts_compiledPrograms_2099___5d3a2a52bf.get()
                _stmt_stack[-1].append(value_288)
                if value_288 is None:
                    raise PortableFault(1, None)
                value_289 = value_288.get()
                _stmt_stack[-1].append(value_289)
                value_290 = local_t2p_l298_485020c907_276
                value_291 = value_289.capacity
                try:
                    value_289.cells.append(_Cell(value_290))
                    value_292 = len(value_289.cells)
                    value_289.capacity = value_291 if value_292 <= value_291 else max(value_292, max(1, value_291 * 2))
                    if value_289.capacity != value_291:
                        value_289.owner = object()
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
                value_293 = local_t2p_l298_485020c907_276
                _roots.operands[0].append(value_293)
                return value_293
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

_linked_fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f = False
def fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f"
    global _linked_fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f = True
    with state._heap.frame(state, (local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l315_124c45f2b1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l316_152145f1e3_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l317_421895d534_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_charAt_34919____f622439dee(state, value_5, value_7, value_9)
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

_linked_fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d = False
def fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d(state, local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d"
    global _linked_fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_efc399a19347, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d = True
    with state._heap.frame(state, (local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l625_0c37b66775_1.get()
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
                    value_10 = local_t2p_l625_0c37b66775_1.get()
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
                    value_9 = value_14
                else:
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                local_t2p_l626_61cc1c48af_15 = value_9
                _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_15)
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
                value_17 = local_t2p_l626_61cc1c48af_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b(state, value_18)
                local_t2p_l627_ec02110cf1_19 = value_19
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
                value_21 = local_t2p_l627_ec02110cf1_19
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l625_0c37b66775_1.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = len(value_24.cells)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = float(value_26)
                    value_28 = value_27 < 2.0
                    value_29 = value_28
                    if not value_28:
                        value_30 = local_t2p_l625_0c37b66775_1.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = 1.0
                        if math.isnan(value_32):
                            value_32 = 0
                        elif math.isinf(value_32):
                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                        else:
                            value_32 = int(value_32)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        if value_33 < 0 or value_33 >= len(value_31.cells):
                            raise PortableFault(1, None)
                        value_34 = value_31.cells[value_33].get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = value_34.tag
                        value_36 = value_35 == 0
                        value_29 = value_36
                    value_22 = value_29
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l626_61cc1c48af_15
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("constructor")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_efc399a19347.fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee(state)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _storage._equal_e18b50ad06c684(value_40, value_41)
                        if value_42:
                            try:
                                value_43 = local_t2p_l626_61cc1c48af_15
                                _roots.operands[0].append(value_43)
                                return value_43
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
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l625_0c37b66775_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l627_ec02110cf1_19
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_fromArguments_64178____71a51f5516(state, value_45, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68607____ce57bdb2d3 = False
def fn_t2p_rt_regexp_ts_t2p_top_68607____ce57bdb2d3(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68607____ce57bdb2d3"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68607____ce57bdb2d3, unit_51fda80c043a, unit_5229676a188f, unit_5a6dc32cde16, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68607____ce57bdb2d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68607____ce57bdb2d3 = True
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
                value_3 = _Cell("search")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.search]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5568_ce86153791), (state, ))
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66523_done___in_62f4819809 = False
def fn_t2p_rt_regexp_ts_t2p_top_66523_done___in_62f4819809(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66523_done___in_62f4819809"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66523_done___in_62f4819809, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66523_done___in_62f4819809:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66523_done___in_62f4819809 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_66523____ca303ff489(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68888_done___in_85e65a1efb = False
def fn_t2p_rt_regexp_ts_t2p_top_68888_done___in_85e65a1efb(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68888_done___in_85e65a1efb"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68888_done___in_85e65a1efb, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68888_done___in_85e65a1efb:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68888_done___in_85e65a1efb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_t2p_top_68888____cd030616c6(state)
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
