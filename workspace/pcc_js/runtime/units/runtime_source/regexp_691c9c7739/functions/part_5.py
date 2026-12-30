# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b"
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = local_t2p_l16_0ee134e0ea_1.get()
                value_7 = value_5 + value_6
                value_8 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_7 < value_14
                if value_15:
                    value_17 = local_t2p_l15_c11a0aeb31_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = local_t2p_l15_c11a0aeb31_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = local_t2p_l16_0ee134e0ea_1.get()
                    value_25 = value_23 + value_24
                    value_26 = value_25
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_20.cells):
                        raise PortableFault(1, None)
                    value_28 = value_20.cells[value_27].get()
                    value_16 = value_28
                else:
                    value_29 = -(1.0)
                    value_16 = value_29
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

_linked_fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a = False
def fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, local_t2p_l20_414de710bd_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a"
    global _linked_fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a = True
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l20_414de710bd_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_3)
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l20_414de710bd_0.get()
                    value_7 = value_6 >= 97.0
                    value_8 = value_7
                    if value_7:
                        value_9 = local_t2p_l20_414de710bd_0.get()
                        value_10 = value_9 <= 102.0
                        value_8 = value_10
                    value_5 = value_8
                value_11 = value_5
                if not value_5:
                    value_12 = local_t2p_l20_414de710bd_0.get()
                    value_13 = value_12 >= 65.0
                    value_14 = value_13
                    if value_13:
                        value_15 = local_t2p_l20_414de710bd_0.get()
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

_linked_fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2 = False
def fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2):
    "Generated function: fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2"
    global _linked_fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2, unit_4f482208d373, unit_5229676a188f, unit_74a9ef478e7d, unit_881de94e997a, unit_ac73ed8aef22, unit_db2dacd70e19, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2 = True
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l88_53a4f681e3_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = -(1.0)
                local_t2p_l89_8ab40717a2_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l85_d19e62c43f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_8)
                local_t2p_l90_7eadb0def4_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l90_7eadb0def4_9
                value_12 = value_11 == 42.0
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l85_d19e62c43f_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_14 = value_16
                        except PortableFault as value_17:
                            value_13 = value_17
                            value_14 = None
                        value_18 = local_t2p_l85_d19e62c43f_0.get()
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
                else:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l90_7eadb0def4_9
                        value_23 = value_22 == 43.0
                        if value_23:
                            try:
                                value_24 = None
                                try:
                                    value_26 = local_t2p_l85_d19e62c43f_0.get()
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    value_25 = value_27
                                except PortableFault as value_28:
                                    value_24 = value_28
                                    value_25 = None
                                value_29 = local_t2p_l85_d19e62c43f_0.get()
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                value_32 = value_31 + 1.0
                                if value_24 is not None:
                                    raise value_24
                                value_25._cell(1).value = value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l88_53a4f681e3_3 = 1.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l90_7eadb0def4_9
                                value_34 = value_33 == 63.0
                                if value_34:
                                    try:
                                        value_35 = None
                                        try:
                                            value_37 = local_t2p_l85_d19e62c43f_0.get()
                                            if value_37 is None:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.get()
                                            value_36 = value_38
                                        except PortableFault as value_39:
                                            value_35 = value_39
                                            value_36 = None
                                        value_40 = local_t2p_l85_d19e62c43f_0.get()
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                        value_43 = value_42 + 1.0
                                        if value_35 is not None:
                                            raise value_35
                                        value_36._cell(1).value = value_43
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l89_8ab40717a2_5 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l90_7eadb0def4_9
                                        value_45 = value_44 == 123.0
                                        value_46 = value_45
                                        if value_45:
                                            value_47 = local_t2p_l85_d19e62c43f_0.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_5229676a188f.fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0(state, value_48)
                                            value_46 = value_49
                                        if value_46:
                                            def value_50():
                                                nonlocal local_t2p_l88_53a4f681e3_3, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_9
                                                try:
                                                    value_51 = None
                                                    try:
                                                        value_53 = local_t2p_l85_d19e62c43f_0.get()
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        value_52 = value_54
                                                    except PortableFault as value_55:
                                                        value_51 = value_55
                                                        value_52 = None
                                                    value_56 = local_t2p_l85_d19e62c43f_0.get()
                                                    if value_56 is None:
                                                        raise PortableFault(1, None)
                                                    value_57 = value_56.get()
                                                    value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                                    value_59 = value_58 + 1.0
                                                    if value_51 is not None:
                                                        raise value_51
                                                    value_52._cell(1).value = value_59
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_60 = local_t2p_l85_d19e62c43f_0.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_number_8333____30f16e07ef(state, value_61)
                                                    local_t2p_l88_53a4f681e3_3 = value_62
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_63 = local_t2p_l88_53a4f681e3_3
                                                    local_t2p_l89_8ab40717a2_5 = value_63
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_64 = local_t2p_l85_d19e62c43f_0.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _Cell(44.0)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_65, value_66)
                                                    if value_67:
                                                        with _roots.heap.statement_context:
                                                            value_68 = local_t2p_l85_d19e62c43f_0.get()
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_69)
                                                            value_71 = value_70 == 125.0
                                                            if value_71:
                                                                value_73 = -(1.0)
                                                                value_72 = value_73
                                                            else:
                                                                value_74 = local_t2p_l85_d19e62c43f_0.get()
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_number_8333____30f16e07ef(state, value_75)
                                                                value_72 = value_76
                                                            local_t2p_l89_8ab40717a2_5 = value_72
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = local_t2p_l85_d19e62c43f_0.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(125.0)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_78, value_79)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_81 = local_t2p_l89_8ab40717a2_5
                                                    value_82 = value_81 >= 0.0
                                                    value_83 = value_82
                                                    if value_82:
                                                        value_84 = local_t2p_l89_8ab40717a2_5
                                                        value_85 = local_t2p_l88_53a4f681e3_3
                                                        value_86 = value_84 < value_85
                                                        value_83 = value_86
                                                    if value_83:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l85_d19e62c43f_0.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = _Cell("numbers out of order in {} quantifier")
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_88, value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            _roots.operands[0].append(value_90)
                                                            return (value_90,)
                                                    else:
                                                        pass
                                            _forwarded = value_50()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            def value_91():
                                                nonlocal local_t2p_l88_53a4f681e3_3, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_9
                                                _stmt_stack.append([])
                                                try:
                                                    value_92 = local_t2p_l86_e42fdd540d_1.get()
                                                    _stmt_stack[-1].append(value_92)
                                                    _roots.operands[0].append(value_92)
                                                    return (value_92,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_91()
                                            if _forwarded is not None:
                                                return _forwarded[0]
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l88_53a4f681e3_3
                value_94 = value_93 > 1000000.0
                value_95 = value_94
                if not value_94:
                    value_96 = local_t2p_l89_8ab40717a2_5
                    value_97 = value_96 > 1000000.0
                    value_95 = value_97
                value_98 = value_95
                if not value_95:
                    value_99 = local_t2p_l88_53a4f681e3_3
                    value_100 = local_t2p_l86_e42fdd540d_1.get()
                    _stmt_stack[-1].append(value_100)
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = len(value_101.cells)
                    value_103 = int(value_102) & ((1 << 64) - 1)
                    value_104 = float(value_103)
                    value_105 = value_104 + 3.0
                    value_106 = value_99 * value_105
                    value_107 = value_106 > 1000000.0
                    value_98 = value_107
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_108 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_108)
                        _stmt_stack[-1].append(value_109)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_110 = _Vector([], 0)
                                local_t2p_l91_73f9084c56_110 = _roots.bind(_Cell(value_110))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_112 = _roots.keep(local_t2p_l91_73f9084c56_110)
                            value_113 = value_112
                        _roots.operands[0].append(value_113)
                        return value_113
                    except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l85_d19e62c43f_0.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(63.0)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_115, value_116)
                value_118 = not (value_117)
                local_t2p_l92_887e886a3b_118 = value_118
            except (_Return, _Thrown) as _stmt_error:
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
                        value_120 = _Vector([], 0)
                        local_t2p_l93_bae8f70828_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l93_bae8f70828_120)
                    value_123 = value_122
                local_t2p_l94_457d2acd90_123 = value_123
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l85_d19e62c43f_0.get()
                _stmt_stack[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _stmt_stack[-1].append(value_126)
                value_127 = (value_126._fields[7].get() if value_126._addressed & (1 << 7) else value_126._fields[7])
                value_128 = local_t2p_l87_b8501ed3b0_2.get()
                value_129 = value_127 >= value_128
                if value_129:
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l94_457d2acd90_123
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = value_131.capacity
                        try:
                            value_131.cells.append(_Cell(12.0))
                            value_133 = len(value_131.cells)
                            value_131.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                            if value_131.capacity != value_132:
                                value_131.owner = object()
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
                        value_134 = local_t2p_l94_457d2acd90_123
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l87_b8501ed3b0_2.get()
                        value_137 = value_136 * 2.0
                        value_138 = value_135.capacity
                        try:
                            value_135.cells.append(_Cell(value_137))
                            value_139 = len(value_135.cells)
                            value_135.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                            if value_135.capacity != value_138:
                                value_135.owner = object()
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
                        value_140 = local_t2p_l94_457d2acd90_123
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l85_d19e62c43f_0.get()
                        _stmt_stack[-1].append(value_142)
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = (value_143._fields[7].get() if value_143._addressed & (1 << 7) else value_143._fields[7])
                        value_145 = value_144 + 1.0
                        value_146 = value_145 * 2.0
                        value_147 = value_141.capacity
                        try:
                            value_141.cells.append(_Cell(value_146))
                            value_148 = len(value_141.cells)
                            value_141.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                            if value_141.capacity != value_147:
                                value_141.owner = object()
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
                value_149 = local_t2p_l89_8ab40717a2_5
                value_150 = value_149 < 0.0
                if value_150:
                    value_152 = local_t2p_l88_53a4f681e3_3
                    value_151 = value_152
                else:
                    value_153 = local_t2p_l89_8ab40717a2_5
                    value_151 = value_153
                value_154 = value_151 > 1.0
                value_155 = value_154
                if value_154:
                    value_156 = local_t2p_l89_8ab40717a2_5
                    value_157 = value_156 < 0.0
                    if value_157:
                        value_159 = local_t2p_l88_53a4f681e3_3
                        value_158 = value_159
                    else:
                        value_160 = local_t2p_l89_8ab40717a2_5
                        value_158 = value_160
                    value_161 = local_t2p_l86_e42fdd540d_1.get()
                    _stmt_stack[-1].append(value_161)
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161.get()
                    _stmt_stack[-1].append(value_162)
                    value_163 = len(value_162.cells)
                    value_164 = int(value_163) & ((1 << 64) - 1)
                    value_165 = float(value_164)
                    value_166 = local_t2p_l94_457d2acd90_123
                    if value_166 is None:
                        raise PortableFault(1, None)
                    value_167 = value_166.get()
                    _stmt_stack[-1].append(value_167)
                    value_168 = len(value_167.cells)
                    value_169 = int(value_168) & ((1 << 64) - 1)
                    value_170 = float(value_169)
                    value_171 = value_165 + value_170
                    value_172 = value_171 + 7.0
                    value_173 = value_158 * value_172
                    value_174 = value_173 > 128.0
                    value_155 = value_174
                if value_155:
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l85_d19e62c43f_0.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l86_e42fdd540d_1.get()
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = local_t2p_l94_457d2acd90_123
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l88_53a4f681e3_3
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = local_t2p_l89_8ab40717a2_5
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l92_887e886a3b_118
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_counted_13820____3a0e2c2c55(state, value_176, value_178, value_180, value_182, value_184, value_186)
                        _stmt_stack[-1].append(value_187)
                        _roots.operands[0].append(value_187)
                        return value_187
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_188 = _Vector([], 0)
                        local_t2p_l95_83189293b8_188 = _roots.bind(_Cell(value_188))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_190 = _roots.keep(local_t2p_l95_83189293b8_188)
                    value_191 = value_190
                local_t2p_l96_15cb31a92e_191 = value_191
                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_191)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l97_710aa6b62f_192 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_194 = local_t2p_l97_710aa6b62f_192
                            value_195 = local_t2p_l88_53a4f681e3_3
                            value_196 = value_194 < value_195
                            value_197 = value_196
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_197:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l96_15cb31a92e_191
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = local_t2p_l94_457d2acd90_123
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_199, value_201)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_203 = local_t2p_l96_15cb31a92e_191
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l86_e42fdd540d_1.get()
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_204, value_206)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_208 = local_t2p_l97_710aa6b62f_192
                                value_209 = value_208 + 1.0
                                local_t2p_l97_710aa6b62f_192 = value_209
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
                value_210 = local_t2p_l89_8ab40717a2_5
                value_211 = local_t2p_l88_53a4f681e3_3
                value_212 = value_210 == value_211
                if value_212:
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l85_d19e62c43f_0.get()
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = local_t2p_l96_15cb31a92e_191
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_881de94e997a.fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454(state, value_214, value_216)
                        _stmt_stack[-1].append(value_217)
                        _roots.operands[0].append(value_217)
                        return value_217
                    except (_Return, _Thrown) as _stmt_error:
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
                value_218 = local_t2p_l89_8ab40717a2_5
                value_219 = value_218 < 0.0
                if value_219:
                    with _roots.heap.scope_context:
                        try:
                            value_220 = local_t2p_l85_d19e62c43f_0.get()
                            if value_220 is None:
                                raise PortableFault(1, None)
                            value_221 = value_220.get()
                            value_222 = (value_221._fields[9].get() if value_221._addressed & (1 << 9) else value_221._fields[9])
                            local_t2p_l98_fb80d8a83a_222 = value_222
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_224 = None
                            try:
                                value_226 = local_t2p_l85_d19e62c43f_0.get()
                                if value_226 is None:
                                    raise PortableFault(1, None)
                                value_227 = value_226.get()
                                value_225 = value_227
                            except PortableFault as value_228:
                                value_224 = value_228
                                value_225 = None
                            value_229 = local_t2p_l85_d19e62c43f_0.get()
                            if value_229 is None:
                                raise PortableFault(1, None)
                            value_230 = value_229.get()
                            value_231 = (value_230._fields[9].get() if value_230._addressed & (1 << 9) else value_230._fields[9])
                            value_232 = value_231 + 1.0
                            if value_224 is not None:
                                raise value_224
                            value_225._cell(9).value = value_232
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_233 = _Cell(13.0)
                                    value_234 = local_t2p_l98_fb80d8a83a_222
                                    value_235 = _Cell(value_234)
                                    value_236 = _Vector([value_233, value_235], 2)
                                    local_t2p_l99_92f082e013_236 = _roots.bind(_Cell(value_236))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_238 = _roots.keep(local_t2p_l99_92f082e013_236)
                                value_239 = value_238
                            local_t2p_l100_b145b592de_239 = value_239
                            _roots.scopes[-1].append(local_t2p_l100_b145b592de_239)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_241 = local_t2p_l100_b145b592de_239
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = local_t2p_l94_457d2acd90_123
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_242, value_244)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_246 = local_t2p_l100_b145b592de_239
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l86_e42fdd540d_1.get()
                            _stmt_stack[-1].append(value_248)
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_247, value_249)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_251 = local_t2p_l100_b145b592de_239
                            if value_251 is None:
                                raise PortableFault(1, None)
                            value_252 = value_251.get()
                            _stmt_stack[-1].append(value_252)
                            value_253 = value_252.capacity
                            try:
                                value_252.cells.append(_Cell(14.0))
                                value_254 = len(value_252.cells)
                                value_252.capacity = value_253 if value_254 <= value_253 else max(value_254, max(1, value_253 * 2))
                                if value_252.capacity != value_253:
                                    value_252.owner = object()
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
                            value_255 = local_t2p_l100_b145b592de_239
                            if value_255 is None:
                                raise PortableFault(1, None)
                            value_256 = value_255.get()
                            _stmt_stack[-1].append(value_256)
                            value_257 = local_t2p_l98_fb80d8a83a_222
                            value_258 = value_256.capacity
                            try:
                                value_256.cells.append(_Cell(value_257))
                                value_259 = len(value_256.cells)
                                value_256.capacity = value_258 if value_259 <= value_258 else max(value_259, max(1, value_258 * 2))
                                if value_256.capacity != value_258:
                                    value_256.owner = object()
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
                            value_260 = local_t2p_l100_b145b592de_239
                            if value_260 is None:
                                raise PortableFault(1, None)
                            value_261 = value_260.get()
                            value_262 = len(value_261.cells)
                            value_263 = int(value_262) & ((1 << 64) - 1)
                            value_264 = float(value_263)
                            value_265 = 3.0 + value_264
                            value_266 = value_265 + 2.0
                            local_t2p_l101_11840e347f_266 = value_266
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_268 = local_t2p_l96_15cb31a92e_191
                            if value_268 is None:
                                raise PortableFault(1, None)
                            value_269 = value_268.get()
                            _stmt_stack[-1].append(value_269)
                            value_270 = value_269.capacity
                            try:
                                value_269.cells.append(_Cell(4.0))
                                value_271 = len(value_269.cells)
                                value_269.capacity = value_270 if value_271 <= value_270 else max(value_271, max(1, value_270 * 2))
                                if value_269.capacity != value_270:
                                    value_269.owner = object()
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
                            value_272 = local_t2p_l96_15cb31a92e_191
                            if value_272 is None:
                                raise PortableFault(1, None)
                            value_273 = value_272.get()
                            _stmt_stack[-1].append(value_273)
                            value_274 = local_t2p_l92_887e886a3b_118
                            if value_274:
                                value_275 = 3.0
                            else:
                                value_276 = local_t2p_l101_11840e347f_266
                                value_275 = value_276
                            value_277 = value_273.capacity
                            try:
                                value_273.cells.append(_Cell(value_275))
                                value_278 = len(value_273.cells)
                                value_273.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                                if value_273.capacity != value_277:
                                    value_273.owner = object()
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
                            value_279 = local_t2p_l96_15cb31a92e_191
                            if value_279 is None:
                                raise PortableFault(1, None)
                            value_280 = value_279.get()
                            _stmt_stack[-1].append(value_280)
                            value_281 = local_t2p_l92_887e886a3b_118
                            if value_281:
                                value_283 = local_t2p_l101_11840e347f_266
                                value_282 = value_283
                            else:
                                value_282 = 3.0
                            value_284 = value_280.capacity
                            try:
                                value_280.cells.append(_Cell(value_282))
                                value_285 = len(value_280.cells)
                                value_280.capacity = value_284 if value_285 <= value_284 else max(value_285, max(1, value_284 * 2))
                                if value_280.capacity != value_284:
                                    value_280.owner = object()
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
                            value_286 = local_t2p_l96_15cb31a92e_191
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = local_t2p_l100_b145b592de_239
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_287, value_289)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_291 = local_t2p_l96_15cb31a92e_191
                            if value_291 is None:
                                raise PortableFault(1, None)
                            value_292 = value_291.get()
                            _stmt_stack[-1].append(value_292)
                            value_293 = value_292.capacity
                            try:
                                value_292.cells.append(_Cell(5.0))
                                value_294 = len(value_292.cells)
                                value_292.capacity = value_293 if value_294 <= value_293 else max(value_294, max(1, value_293 * 2))
                                if value_292.capacity != value_293:
                                    value_292.owner = object()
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
                            value_295 = local_t2p_l96_15cb31a92e_191
                            if value_295 is None:
                                raise PortableFault(1, None)
                            value_296 = value_295.get()
                            _stmt_stack[-1].append(value_296)
                            value_297 = local_t2p_l100_b145b592de_239
                            if value_297 is None:
                                raise PortableFault(1, None)
                            value_298 = value_297.get()
                            _stmt_stack[-1].append(value_298)
                            value_299 = len(value_298.cells)
                            value_300 = int(value_299) & ((1 << 64) - 1)
                            value_301 = float(value_300)
                            value_302 = 3.0 + value_301
                            value_303 = -(value_302)
                            value_304 = value_296.capacity
                            try:
                                value_296.cells.append(_Cell(value_303))
                                value_305 = len(value_296.cells)
                                value_296.capacity = value_304 if value_305 <= value_304 else max(value_305, max(1, value_304 * 2))
                                if value_296.capacity != value_304:
                                    value_296.owner = object()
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
                            value_306 = local_t2p_l85_d19e62c43f_0.get()
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = local_t2p_l96_15cb31a92e_191
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_881de94e997a.fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454(state, value_307, value_309)
                            _stmt_stack[-1].append(value_310)
                            _roots.operands[0].append(value_310)
                            return value_310
                        except (_Return, _Thrown) as _stmt_error:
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
                value_311 = local_t2p_l89_8ab40717a2_5
                value_312 = local_t2p_l88_53a4f681e3_3
                value_313 = value_311 - value_312
                local_t2p_l102_cfdbf1cea5_313 = value_313
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_315 = local_t2p_l94_457d2acd90_123
                if value_315 is None:
                    raise PortableFault(1, None)
                value_316 = value_315.get()
                value_317 = len(value_316.cells)
                value_318 = int(value_317) & ((1 << 64) - 1)
                value_319 = float(value_318)
                value_320 = 7.0 + value_319
                value_321 = local_t2p_l86_e42fdd540d_1.get()
                if value_321 is None:
                    raise PortableFault(1, None)
                value_322 = value_321.get()
                value_323 = len(value_322.cells)
                value_324 = int(value_323) & ((1 << 64) - 1)
                value_325 = float(value_324)
                value_326 = value_320 + value_325
                local_t2p_l103_c6600a5705_326 = value_326
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_328 = local_t2p_l96_15cb31a92e_191
                if value_328 is None:
                    raise PortableFault(1, None)
                value_329 = value_328.get()
                _stmt_stack[-1].append(value_329)
                value_330 = len(value_329.cells)
                value_331 = int(value_330) & ((1 << 64) - 1)
                value_332 = float(value_331)
                value_333 = local_t2p_l102_cfdbf1cea5_313
                value_334 = local_t2p_l103_c6600a5705_326
                value_335 = value_333 * value_334
                value_336 = value_332 + value_335
                value_337 = value_336 > 1000000.0
                if value_337:
                    _stmt_stack.append([])
                    try:
                        value_338 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_338)
                        _stmt_stack[-1].append(value_339)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_340 = _Vector([], 0)
                                local_t2p_l104_7e36effbcb_340 = _roots.bind(_Cell(value_340))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_342 = _roots.keep(local_t2p_l104_7e36effbcb_340)
                            value_343 = value_342
                        _roots.operands[0].append(value_343)
                        return value_343
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l105_94afa48e74_343 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_345 = local_t2p_l105_94afa48e74_343
                            value_346 = local_t2p_l102_cfdbf1cea5_313
                            value_347 = value_345 < value_346
                            value_348 = value_347
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_348:
                            break
                        try:
                            try:
                                value_349 = local_t2p_l85_d19e62c43f_0.get()
                                if value_349 is None:
                                    raise PortableFault(1, None)
                                value_350 = value_349.get()
                                value_351 = (value_350._fields[9].get() if value_350._addressed & (1 << 9) else value_350._fields[9])
                                local_t2p_l106_ce297db04e_351 = value_351
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_353 = None
                                try:
                                    value_355 = local_t2p_l85_d19e62c43f_0.get()
                                    if value_355 is None:
                                        raise PortableFault(1, None)
                                    value_356 = value_355.get()
                                    value_354 = value_356
                                except PortableFault as value_357:
                                    value_353 = value_357
                                    value_354 = None
                                value_358 = local_t2p_l85_d19e62c43f_0.get()
                                if value_358 is None:
                                    raise PortableFault(1, None)
                                value_359 = value_358.get()
                                value_360 = (value_359._fields[9].get() if value_359._addressed & (1 << 9) else value_359._fields[9])
                                value_361 = value_360 + 1.0
                                if value_353 is not None:
                                    raise value_353
                                value_354._cell(9).value = value_361
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_362 = local_t2p_l102_cfdbf1cea5_313
                                value_363 = local_t2p_l105_94afa48e74_343
                                value_364 = value_362 - value_363
                                value_365 = local_t2p_l103_c6600a5705_326
                                value_366 = value_364 * value_365
                                local_t2p_l107_4e12ac27c8_366 = value_366
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_368 = local_t2p_l96_15cb31a92e_191
                                if value_368 is None:
                                    raise PortableFault(1, None)
                                value_369 = value_368.get()
                                _stmt_stack[-1].append(value_369)
                                value_370 = value_369.capacity
                                try:
                                    value_369.cells.append(_Cell(4.0))
                                    value_371 = len(value_369.cells)
                                    value_369.capacity = value_370 if value_371 <= value_370 else max(value_371, max(1, value_370 * 2))
                                    if value_369.capacity != value_370:
                                        value_369.owner = object()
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
                                value_372 = local_t2p_l96_15cb31a92e_191
                                if value_372 is None:
                                    raise PortableFault(1, None)
                                value_373 = value_372.get()
                                _stmt_stack[-1].append(value_373)
                                value_374 = local_t2p_l92_887e886a3b_118
                                if value_374:
                                    value_375 = 3.0
                                else:
                                    value_376 = local_t2p_l107_4e12ac27c8_366
                                    value_375 = value_376
                                value_377 = value_373.capacity
                                try:
                                    value_373.cells.append(_Cell(value_375))
                                    value_378 = len(value_373.cells)
                                    value_373.capacity = value_377 if value_378 <= value_377 else max(value_378, max(1, value_377 * 2))
                                    if value_373.capacity != value_377:
                                        value_373.owner = object()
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
                                value_379 = local_t2p_l96_15cb31a92e_191
                                if value_379 is None:
                                    raise PortableFault(1, None)
                                value_380 = value_379.get()
                                _stmt_stack[-1].append(value_380)
                                value_381 = local_t2p_l92_887e886a3b_118
                                if value_381:
                                    value_383 = local_t2p_l107_4e12ac27c8_366
                                    value_382 = value_383
                                else:
                                    value_382 = 3.0
                                value_384 = value_380.capacity
                                try:
                                    value_380.cells.append(_Cell(value_382))
                                    value_385 = len(value_380.cells)
                                    value_380.capacity = value_384 if value_385 <= value_384 else max(value_385, max(1, value_384 * 2))
                                    if value_380.capacity != value_384:
                                        value_380.owner = object()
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
                                value_386 = local_t2p_l96_15cb31a92e_191
                                if value_386 is None:
                                    raise PortableFault(1, None)
                                value_387 = value_386.get()
                                _stmt_stack[-1].append(value_387)
                                value_388 = value_387.capacity
                                try:
                                    value_387.cells.append(_Cell(13.0))
                                    value_389 = len(value_387.cells)
                                    value_387.capacity = value_388 if value_389 <= value_388 else max(value_389, max(1, value_388 * 2))
                                    if value_387.capacity != value_388:
                                        value_387.owner = object()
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
                                value_390 = local_t2p_l96_15cb31a92e_191
                                if value_390 is None:
                                    raise PortableFault(1, None)
                                value_391 = value_390.get()
                                _stmt_stack[-1].append(value_391)
                                value_392 = local_t2p_l106_ce297db04e_351
                                value_393 = value_391.capacity
                                try:
                                    value_391.cells.append(_Cell(value_392))
                                    value_394 = len(value_391.cells)
                                    value_391.capacity = value_393 if value_394 <= value_393 else max(value_394, max(1, value_393 * 2))
                                    if value_391.capacity != value_393:
                                        value_391.owner = object()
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
                                value_395 = local_t2p_l96_15cb31a92e_191
                                value_396 = _Cell(value_395)
                                _stmt_stack[-1].append(value_396)
                                value_397 = local_t2p_l94_457d2acd90_123
                                value_398 = _Cell(value_397)
                                _stmt_stack[-1].append(value_398)
                                value_399 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_396, value_398)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_400 = local_t2p_l96_15cb31a92e_191
                                value_401 = _Cell(value_400)
                                _stmt_stack[-1].append(value_401)
                                value_402 = local_t2p_l86_e42fdd540d_1.get()
                                _stmt_stack[-1].append(value_402)
                                value_403 = _Cell(value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_401, value_403)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_405 = local_t2p_l96_15cb31a92e_191
                                if value_405 is None:
                                    raise PortableFault(1, None)
                                value_406 = value_405.get()
                                _stmt_stack[-1].append(value_406)
                                value_407 = value_406.capacity
                                try:
                                    value_406.cells.append(_Cell(14.0))
                                    value_408 = len(value_406.cells)
                                    value_406.capacity = value_407 if value_408 <= value_407 else max(value_408, max(1, value_407 * 2))
                                    if value_406.capacity != value_407:
                                        value_406.owner = object()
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
                                value_409 = local_t2p_l96_15cb31a92e_191
                                if value_409 is None:
                                    raise PortableFault(1, None)
                                value_410 = value_409.get()
                                _stmt_stack[-1].append(value_410)
                                value_411 = local_t2p_l106_ce297db04e_351
                                value_412 = value_410.capacity
                                try:
                                    value_410.cells.append(_Cell(value_411))
                                    value_413 = len(value_410.cells)
                                    value_410.capacity = value_412 if value_413 <= value_412 else max(value_413, max(1, value_412 * 2))
                                    if value_410.capacity != value_412:
                                        value_410.owner = object()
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
                                value_414 = local_t2p_l105_94afa48e74_343
                                value_415 = value_414 + 1.0
                                local_t2p_l105_94afa48e74_343 = value_415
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
                value_416 = local_t2p_l85_d19e62c43f_0.get()
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = local_t2p_l96_15cb31a92e_191
                value_419 = _Cell(value_418)
                _stmt_stack[-1].append(value_419)
                value_420 = unit_881de94e997a.fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454(state, value_417, value_419)
                _stmt_stack[-1].append(value_420)
                _roots.operands[0].append(value_420)
                return value_420
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68 = False
def fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, local_t2p_l420_2323411c5e_0):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68 = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l420_2323411c5e_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l421_8683cd7679_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l421_8683cd7679_5)
                    value_8 = value_7
                local_t2p_l422_e0d8907585_8 = value_8
                _roots.scopes[-1].append(local_t2p_l422_e0d8907585_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l422_e0d8907585_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 - 1.0
                local_t2p_l423_fc274b76e1_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_17 = local_t2p_l423_fc274b76e1_15
                        value_18 = value_17 > 0.0
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l422_e0d8907585_8
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = local_t2p_l423_fc274b76e1_15
                            value_23 = value_22
                            if math.isnan(value_23):
                                value_23 = 0
                            elif math.isinf(value_23):
                                value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                            else:
                                value_23 = int(value_23)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            if value_24 < 0 or value_24 >= len(value_21.cells):
                                raise PortableFault(1, None)
                            value_25 = value_21.cells[value_24].get()
                            value_26 = value_25 != 47.0
                            value_19 = value_26
                        value_27 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l423_fc274b76e1_15
                            value_29 = value_28 - 1.0
                            local_t2p_l423_fc274b76e1_15 = value_29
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l422_e0d8907585_8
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
                value_34 = local_t2p_l423_fc274b76e1_15
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_33 < 0 or value_36 < value_33 or value_36 > len(value_31.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_37 = _roots.keep(bytearray())
                for value_38 in range(value_33, value_36):
                    value_39 = _roots.keep(value_31.cells[value_38].get())
                    if not (0 <= value_39 <= 65535) or int(value_39) != value_39:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_40 = int(value_39)
                    value_37.append(value_40 & 255)
                    value_37.append(value_40 >> 8)
                try:
                    value_41 = value_37.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l422_e0d8907585_8
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l423_fc274b76e1_15
                value_46 = value_45 + 1.0
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = local_t2p_l422_e0d8907585_8
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = len(value_50.cells)
                value_52 = int(value_51) & ((1 << 64) - 1)
                value_53 = float(value_52)
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_48 < 0 or value_55 < value_48 or value_55 > len(value_44.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_56 = _roots.keep(bytearray())
                for value_57 in range(value_48, value_55):
                    value_58 = _roots.keep(value_44.cells[value_57].get())
                    if not (0 <= value_58 <= 65535) or int(value_58) != value_58:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_59 = int(value_58)
                    value_56.append(value_59 & 255)
                    value_56.append(value_59 >> 8)
                try:
                    value_60 = value_56.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_jsRegExpNew_46115____448907987d(state, value_42, value_61)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2 = False
def fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2(state, local_t2p_l469_aa49a37ac2_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2"
    global _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_50541____cf6c5935a2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l469_aa49a37ac2_0.get()
            value_3 = state.global_t2p_rt_regexp_ts_builtinExec_50486____71d01df8b7.get()
            value_4 = _storage._equal_e18b50ad06c684(value_2, value_3)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l469_aa49a37ac2_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67 = False
def fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67(state, local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67"
    global _linked_fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_regExpToString_51425____e83be8dc67 = True
    with state._heap.frame(state, (local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1,)) as _roots:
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
                value_6 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("source")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_5, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l480_3616a0eccc_13 = value_13
                _roots.scopes[-1].append(local_t2p_l480_3616a0eccc_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l480_3616a0eccc_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = "/"
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                _stmt_stack[-1].append(value_18)
                state._heap.poll()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("flags")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_21, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_substitute_56278____72bd67d469 = False
def fn_t2p_rt_regexp_ts_substitute_56278____72bd67d469(state, local_t2p_l523_dc52ff6926_0, local_t2p_l524_fe15ee999e_1, local_t2p_l525_a3d70e171d_2, local_t2p_l526_573d1a5220_3, local_t2p_l527_e0c5459c24_4, local_t2p_l528_c499f3437c_5, local_t2p_l529_e1ecbfe862_6) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_substitute_56278____72bd67d469"
    global _linked_fn_t2p_rt_regexp_ts_substitute_56278____72bd67d469, unit_4f482208d373, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_regexp_ts_substitute_56278____72bd67d469:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_regexp_ts_substitute_56278____72bd67d469 = True
    with state._heap.frame(state, (local_t2p_l523_dc52ff6926_0, local_t2p_l524_fe15ee999e_1, local_t2p_l525_a3d70e171d_2, local_t2p_l526_573d1a5220_3, local_t2p_l527_e0c5459c24_4, local_t2p_l528_c499f3437c_5, local_t2p_l529_e1ecbfe862_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l525_a3d70e171d_2.get()
                value_9 = local_t2p_l523_dc52ff6926_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_8 + value_13
                local_t2p_l530_ba9203539e_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l526_573d1a5220_3.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                local_t2p_l531_fc838e851f_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l532_691e756ac2_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l532_691e756ac2_21
                            value_24 = local_t2p_l528_c499f3437c_5.get()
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
                                value_31 = local_t2p_l528_c499f3437c_5.get()
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                value_33 = local_t2p_l532_691e756ac2_21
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
                                local_t2p_l533_ecda6dd5e5_36 = value_36
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l533_ecda6dd5e5_36
                                value_39 = value_38 != 36.0
                                value_40 = value_39
                                if not value_39:
                                    value_41 = local_t2p_l532_691e756ac2_21
                                    value_42 = value_41 + 1.0
                                    value_43 = local_t2p_l528_c499f3437c_5.get()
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
                                        value_49 = local_t2p_l529_e1ecbfe862_6.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l533_ecda6dd5e5_36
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
                                value_54 = local_t2p_l528_c499f3437c_5.get()
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                value_56 = local_t2p_l532_691e756ac2_21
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
                                local_t2p_l534_4bfc2a95c8_60 = value_60
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_62 = local_t2p_l534_4bfc2a95c8_60
                                value_63 = value_62 == 36.0
                                if value_63:
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l529_e1ecbfe862_6.get()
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
                                        value_68 = local_t2p_l532_691e756ac2_21
                                        value_69 = value_68 + 1.0
                                        local_t2p_l532_691e756ac2_21 = value_69
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l534_4bfc2a95c8_60
                                        value_71 = value_70 == 38.0
                                        if value_71:
                                            def value_72():
                                                nonlocal local_t2p_l530_ba9203539e_14, local_t2p_l531_fc838e851f_20, local_t2p_l532_691e756ac2_21, local_t2p_l533_ecda6dd5e5_36, local_t2p_l534_4bfc2a95c8_60
                                                _stmt_stack.append([])
                                                try:
                                                    value_73 = local_t2p_l529_e1ecbfe862_6.get()
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell(value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = local_t2p_l523_dc52ff6926_0.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_74, value_76)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_78 = local_t2p_l532_691e756ac2_21
                                                    value_79 = value_78 + 1.0
                                                    local_t2p_l532_691e756ac2_21 = value_79
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_72()
                                        else:
                                            def value_80():
                                                nonlocal local_t2p_l530_ba9203539e_14, local_t2p_l531_fc838e851f_20, local_t2p_l532_691e756ac2_21, local_t2p_l533_ecda6dd5e5_36, local_t2p_l534_4bfc2a95c8_60
                                                with _roots.heap.statement_context:
                                                    value_81 = local_t2p_l534_4bfc2a95c8_60
                                                    value_82 = value_81 == 96.0
                                                    if value_82:
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l535_ce7ac7303c_82 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_84 = local_t2p_l535_ce7ac7303c_82
                                                                        value_85 = local_t2p_l525_a3d70e171d_2.get()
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
                                                                            value_88 = local_t2p_l529_e1ecbfe862_6.get()
                                                                            _stmt_stack[-1].append(value_88)
                                                                            if value_88 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_89 = value_88.get()
                                                                            _stmt_stack[-1].append(value_89)
                                                                            value_90 = local_t2p_l524_fe15ee999e_1.get()
                                                                            _stmt_stack[-1].append(value_90)
                                                                            if value_90 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_91 = value_90.get()
                                                                            _stmt_stack[-1].append(value_91)
                                                                            value_92 = local_t2p_l535_ce7ac7303c_82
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
                                                                            value_98 = local_t2p_l535_ce7ac7303c_82
                                                                            value_99 = value_98 + 1.0
                                                                            local_t2p_l535_ce7ac7303c_82 = value_99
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
                                                            value_100 = local_t2p_l532_691e756ac2_21
                                                            value_101 = value_100 + 1.0
                                                            local_t2p_l532_691e756ac2_21 = value_101
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l534_4bfc2a95c8_60
                                                            value_103 = value_102 == 39.0
                                                            if value_103:
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        value_104 = local_t2p_l530_ba9203539e_14
                                                                        local_t2p_l536_9efe786c56_104 = value_104
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_106 = local_t2p_l536_9efe786c56_104
                                                                                value_107 = local_t2p_l524_fe15ee999e_1.get()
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
                                                                                    value_114 = local_t2p_l529_e1ecbfe862_6.get()
                                                                                    _stmt_stack[-1].append(value_114)
                                                                                    if value_114 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_115 = value_114.get()
                                                                                    _stmt_stack[-1].append(value_115)
                                                                                    value_116 = local_t2p_l524_fe15ee999e_1.get()
                                                                                    _stmt_stack[-1].append(value_116)
                                                                                    if value_116 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_117 = value_116.get()
                                                                                    _stmt_stack[-1].append(value_117)
                                                                                    value_118 = local_t2p_l536_9efe786c56_104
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
                                                                                    value_124 = local_t2p_l536_9efe786c56_104
                                                                                    value_125 = value_124 + 1.0
                                                                                    local_t2p_l536_9efe786c56_104 = value_125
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
                                                                    value_126 = local_t2p_l532_691e756ac2_21
                                                                    value_127 = value_126 + 1.0
                                                                    local_t2p_l532_691e756ac2_21 = value_127
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_128 = local_t2p_l534_4bfc2a95c8_60
                                                                    value_129 = value_128 >= 48.0
                                                                    value_130 = value_129
                                                                    if value_129:
                                                                        value_131 = local_t2p_l534_4bfc2a95c8_60
                                                                        value_132 = value_131 <= 57.0
                                                                        value_130 = value_132
                                                                    if value_130:
                                                                        try:
                                                                            value_133 = local_t2p_l534_4bfc2a95c8_60
                                                                            value_134 = value_133 - 48.0
                                                                            local_t2p_l537_b6bbef3564_134 = value_134
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            local_t2p_l538_5b7157ca52_135 = 1.0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_137 = local_t2p_l532_691e756ac2_21
                                                                            value_138 = value_137 + 2.0
                                                                            value_139 = local_t2p_l528_c499f3437c_5.get()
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
                                                                                value_146 = local_t2p_l528_c499f3437c_5.get()
                                                                                _stmt_stack[-1].append(value_146)
                                                                                if value_146 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_147 = value_146.get()
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = local_t2p_l532_691e756ac2_21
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
                                                                                value_155 = local_t2p_l528_c499f3437c_5.get()
                                                                                _stmt_stack[-1].append(value_155)
                                                                                if value_155 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_156 = value_155.get()
                                                                                _stmt_stack[-1].append(value_156)
                                                                                value_157 = local_t2p_l532_691e756ac2_21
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
                                                                                    value_163 = local_t2p_l537_b6bbef3564_134
                                                                                    value_164 = value_163 * 10.0
                                                                                    value_165 = local_t2p_l528_c499f3437c_5.get()
                                                                                    if value_165 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_166 = value_165.get()
                                                                                    value_167 = local_t2p_l532_691e756ac2_21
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
                                                                                    local_t2p_l539_8d81df9e6d_173 = value_173
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_175 = local_t2p_l539_8d81df9e6d_173
                                                                                    value_176 = value_175 >= 1.0
                                                                                    value_177 = value_176
                                                                                    if value_176:
                                                                                        value_178 = local_t2p_l539_8d81df9e6d_173
                                                                                        value_179 = local_t2p_l531_fc838e851f_20
                                                                                        value_180 = value_178 <= value_179
                                                                                        value_177 = value_180
                                                                                    if value_177:
                                                                                        def value_181():
                                                                                            nonlocal local_t2p_l530_ba9203539e_14, local_t2p_l531_fc838e851f_20, local_t2p_l532_691e756ac2_21, local_t2p_l533_ecda6dd5e5_36, local_t2p_l534_4bfc2a95c8_60, local_t2p_l537_b6bbef3564_134, local_t2p_l538_5b7157ca52_135, local_t2p_l539_8d81df9e6d_173
                                                                                            try:
                                                                                                value_182 = local_t2p_l539_8d81df9e6d_173
                                                                                                local_t2p_l537_b6bbef3564_134 = value_182
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            try:
                                                                                                local_t2p_l538_5b7157ca52_135 = 2.0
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
                                                                            value_183 = local_t2p_l537_b6bbef3564_134
                                                                            value_184 = value_183 >= 1.0
                                                                            value_185 = value_184
                                                                            if value_184:
                                                                                value_186 = local_t2p_l537_b6bbef3564_134
                                                                                value_187 = local_t2p_l531_fc838e851f_20
                                                                                value_188 = value_186 <= value_187
                                                                                value_185 = value_188
                                                                            if value_185:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_189 = local_t2p_l526_573d1a5220_3.get()
                                                                                        if value_189 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_190 = value_189.get()
                                                                                        value_191 = local_t2p_l537_b6bbef3564_134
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
                                                                                        local_t2p_l540_bee0969299_195 = _roots.bind(_Cell(value_195))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_197 = local_t2p_l540_bee0969299_195.get()
                                                                                        _stmt_stack[-1].append(value_197)
                                                                                        value_198 = value_197.tag
                                                                                        value_199 = value_198 != 0
                                                                                        if value_199:
                                                                                            def value_200():
                                                                                                nonlocal local_t2p_l530_ba9203539e_14, local_t2p_l531_fc838e851f_20, local_t2p_l532_691e756ac2_21, local_t2p_l533_ecda6dd5e5_36, local_t2p_l534_4bfc2a95c8_60, local_t2p_l537_b6bbef3564_134, local_t2p_l538_5b7157ca52_135
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_201 = local_t2p_l529_e1ecbfe862_6.get()
                                                                                                    _stmt_stack[-1].append(value_201)
                                                                                                    value_202 = _Cell(value_201)
                                                                                                    _stmt_stack[-1].append(value_202)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_203 = local_t2p_l540_bee0969299_195.get()
                                                                                                            _stmt_stack[-1].append(value_203)
                                                                                                            value_204 = _Cell(value_203)
                                                                                                            _stmt_stack[-1].append(value_204)
                                                                                                            value_205 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_204)
                                                                                                            value_206 = value_205.encode('utf-16-le')
                                                                                                            def value_207(raw):
                                                                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                                                            value_208 = _roots.keep(value_207(value_206))
                                                                                                            local_t2p_l541_21c83f85b0_208 = _roots.bind(_Cell(value_208))
                                                                                                        value_210 = _roots.keep(local_t2p_l541_21c83f85b0_208)
                                                                                                        value_211 = value_210
                                                                                                    value_212 = _Cell(value_211)
                                                                                                    _stmt_stack[-1].append(value_212)
                                                                                                    value_213 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_202, value_212)
                                                                                            value_200()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_214 = local_t2p_l532_691e756ac2_21
                                                                                        value_215 = local_t2p_l538_5b7157ca52_135
                                                                                        value_216 = value_214 + value_215
                                                                                        local_t2p_l532_691e756ac2_21 = value_216
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_217 = local_t2p_l529_e1ecbfe862_6.get()
                                                                                    _stmt_stack[-1].append(value_217)
                                                                                    if value_217 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_218 = value_217.get()
                                                                                    _stmt_stack[-1].append(value_218)
                                                                                    value_219 = local_t2p_l533_ecda6dd5e5_36
                                                                                    value_220 = value_218.capacity
                                                                                    try:
                                                                                        value_218.cells.append(_Cell(value_219))
                                                                                        value_221 = len(value_218.cells)
                                                                                        value_218.capacity = value_220 if value_221 <= value_220 else max(value_221, max(1, value_220 * 2))
                                                                                        if value_218.capacity != value_220:
                                                                                            value_218.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_222 = local_t2p_l534_4bfc2a95c8_60
                                                                            value_223 = value_222 == 60.0
                                                                            value_224 = value_223
                                                                            if value_223:
                                                                                value_225 = local_t2p_l527_e0c5459c24_4.get()
                                                                                _stmt_stack[-1].append(value_225)
                                                                                value_226 = value_225.tag
                                                                                value_227 = value_226 != 0
                                                                                value_224 = value_227
                                                                            if value_224:
                                                                                try:
                                                                                    value_228 = local_t2p_l532_691e756ac2_21
                                                                                    value_229 = value_228 + 2.0
                                                                                    local_t2p_l542_38d677de85_229 = value_229
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        try:
                                                                                            value_231 = local_t2p_l542_38d677de85_229
                                                                                            value_232 = local_t2p_l528_c499f3437c_5.get()
                                                                                            if value_232 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_233 = value_232.get()
                                                                                            value_234 = len(value_233.cells)
                                                                                            value_235 = int(value_234) & ((1 << 64) - 1)
                                                                                            value_236 = float(value_235)
                                                                                            value_237 = value_231 < value_236
                                                                                            value_238 = value_237
                                                                                            if value_237:
                                                                                                value_239 = local_t2p_l528_c499f3437c_5.get()
                                                                                                if value_239 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_240 = value_239.get()
                                                                                                value_241 = local_t2p_l542_38d677de85_229
                                                                                                value_242 = value_241
                                                                                                if math.isnan(value_242):
                                                                                                    value_242 = 0
                                                                                                elif math.isinf(value_242):
                                                                                                    value_242 = ((1 << 64) - 1) if value_242 > 0 else 0
                                                                                                else:
                                                                                                    value_242 = int(value_242)
                                                                                                value_243 = int(value_242) & ((1 << 64) - 1)
                                                                                                if value_243 < 0 or value_243 >= len(value_240.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_244 = value_240.cells[value_243].get()
                                                                                                value_245 = value_244 != 62.0
                                                                                                value_238 = value_245
                                                                                            value_246 = value_238
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        if not value_246:
                                                                                            break
                                                                                        try:
                                                                                            def value_247():
                                                                                                nonlocal local_t2p_l530_ba9203539e_14, local_t2p_l531_fc838e851f_20, local_t2p_l532_691e756ac2_21, local_t2p_l533_ecda6dd5e5_36, local_t2p_l534_4bfc2a95c8_60, local_t2p_l542_38d677de85_229
                                                                                                try:
                                                                                                    value_248 = local_t2p_l542_38d677de85_229
                                                                                                    value_249 = value_248 + 1.0
                                                                                                    local_t2p_l542_38d677de85_229 = value_249
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_247()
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
                                                                                    value_250 = local_t2p_l542_38d677de85_229
                                                                                    value_251 = local_t2p_l528_c499f3437c_5.get()
                                                                                    _stmt_stack[-1].append(value_251)
                                                                                    if value_251 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_252 = value_251.get()
                                                                                    _stmt_stack[-1].append(value_252)
                                                                                    value_253 = len(value_252.cells)
                                                                                    value_254 = int(value_253) & ((1 << 64) - 1)
                                                                                    value_255 = float(value_254)
                                                                                    value_256 = value_250 >= value_255
                                                                                    if value_256:
                                                                                        def value_257():
                                                                                            nonlocal local_t2p_l530_ba9203539e_14, local_t2p_l531_fc838e851f_20, local_t2p_l532_691e756ac2_21, local_t2p_l533_ecda6dd5e5_36, local_t2p_l534_4bfc2a95c8_60, local_t2p_l542_38d677de85_229
                                                                                            with _roots.heap.statement_context:
                                                                                                value_258 = local_t2p_l529_e1ecbfe862_6.get()
                                                                                                _stmt_stack[-1].append(value_258)
                                                                                                if value_258 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_259 = value_258.get()
                                                                                                _stmt_stack[-1].append(value_259)
                                                                                                value_260 = local_t2p_l533_ecda6dd5e5_36
                                                                                                value_261 = value_259.capacity
                                                                                                try:
                                                                                                    value_259.cells.append(_Cell(value_260))
                                                                                                    value_262 = len(value_259.cells)
                                                                                                    value_259.capacity = value_261 if value_262 <= value_261 else max(value_262, max(1, value_261 * 2))
                                                                                                    if value_259.capacity != value_261:
                                                                                                        value_259.owner = object()
                                                                                                except (MemoryError, OverflowError):
                                                                                                    raise PortableFault(1, None)
                                                                                        value_257()
                                                                                    else:
                                                                                        def value_263():
                                                                                            nonlocal local_t2p_l530_ba9203539e_14, local_t2p_l531_fc838e851f_20, local_t2p_l532_691e756ac2_21, local_t2p_l533_ecda6dd5e5_36, local_t2p_l534_4bfc2a95c8_60, local_t2p_l542_38d677de85_229
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_264 = local_t2p_l527_e0c5459c24_4.get()
                                                                                                    _stmt_stack[-1].append(value_264)
                                                                                                    value_265 = _Cell(value_264)
                                                                                                    _stmt_stack[-1].append(value_265)
                                                                                                    value_266 = local_t2p_l528_c499f3437c_5.get()
                                                                                                    _stmt_stack[-1].append(value_266)
                                                                                                    if value_266 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_267 = value_266.get()
                                                                                                    _stmt_stack[-1].append(value_267)
                                                                                                    value_268 = local_t2p_l532_691e756ac2_21
                                                                                                    value_269 = value_268 + 2.0
                                                                                                    value_270 = value_269
                                                                                                    if math.isnan(value_270):
                                                                                                        value_270 = 0
                                                                                                    elif math.isinf(value_270):
                                                                                                        value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
                                                                                                    else:
                                                                                                        value_270 = int(value_270)
                                                                                                    value_271 = int(value_270) & ((1 << 64) - 1)
                                                                                                    value_272 = local_t2p_l542_38d677de85_229
                                                                                                    value_273 = value_272
                                                                                                    if math.isnan(value_273):
                                                                                                        value_273 = 0
                                                                                                    elif math.isinf(value_273):
                                                                                                        value_273 = ((1 << 64) - 1) if value_273 > 0 else 0
                                                                                                    else:
                                                                                                        value_273 = int(value_273)
                                                                                                    value_274 = int(value_273) & ((1 << 64) - 1)
                                                                                                    if value_271 < 0 or value_274 < value_271 or value_274 > len(value_267.cells):
                                                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                    value_275 = _roots.keep(bytearray())
                                                                                                    for value_276 in range(value_271, value_274):
                                                                                                        value_277 = _roots.keep(value_267.cells[value_276].get())
                                                                                                        if not (0 <= value_277 <= 65535) or int(value_277) != value_277:
                                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                        value_278 = int(value_277)
                                                                                                        value_275.append(value_278 & 255)
                                                                                                        value_275.append(value_278 >> 8)
                                                                                                    try:
                                                                                                        value_279 = value_275.decode('utf-16-le')
                                                                                                    except UnicodeDecodeError:
                                                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                    value_280 = _Cell(value_279)
                                                                                                    _stmt_stack[-1].append(value_280)
                                                                                                    value_281 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_265, value_280)
                                                                                                    _stmt_stack[-1].append(value_281)
                                                                                                    local_t2p_l543_2f6cc98940_281 = value_281
                                                                                                    _roots.scopes[-1].append(local_t2p_l543_2f6cc98940_281)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_283 = local_t2p_l543_2f6cc98940_281
                                                                                                    value_284 = value_283.tag
                                                                                                    value_285 = value_284 != 0
                                                                                                    if value_285:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_286 = local_t2p_l529_e1ecbfe862_6.get()
                                                                                                            _stmt_stack[-1].append(value_286)
                                                                                                            value_287 = _Cell(value_286)
                                                                                                            _stmt_stack[-1].append(value_287)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_288 = local_t2p_l543_2f6cc98940_281
                                                                                                                    value_289 = _Cell(value_288)
                                                                                                                    _stmt_stack[-1].append(value_289)
                                                                                                                    value_290 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_289)
                                                                                                                    value_291 = value_290.encode('utf-16-le')
                                                                                                                    def value_292(raw):
                                                                                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                                                                    value_293 = _roots.keep(value_292(value_291))
                                                                                                                    local_t2p_l544_4bfd037262_293 = _roots.bind(_Cell(value_293))
                                                                                                                value_295 = _roots.keep(local_t2p_l544_4bfd037262_293)
                                                                                                                value_296 = value_295
                                                                                                            value_297 = _Cell(value_296)
                                                                                                            _stmt_stack[-1].append(value_297)
                                                                                                            value_298 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_287, value_297)
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    value_299 = local_t2p_l542_38d677de85_229
                                                                                                    local_t2p_l532_691e756ac2_21 = value_299
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                        value_263()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_300 = local_t2p_l529_e1ecbfe862_6.get()
                                                                                    _stmt_stack[-1].append(value_300)
                                                                                    if value_300 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_301 = value_300.get()
                                                                                    _stmt_stack[-1].append(value_301)
                                                                                    value_302 = local_t2p_l533_ecda6dd5e5_36
                                                                                    value_303 = value_301.capacity
                                                                                    try:
                                                                                        value_301.cells.append(_Cell(value_302))
                                                                                        value_304 = len(value_301.cells)
                                                                                        value_301.capacity = value_303 if value_304 <= value_303 else max(value_304, max(1, value_303 * 2))
                                                                                        if value_301.capacity != value_303:
                                                                                            value_301.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                            value_80()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_305 = local_t2p_l532_691e756ac2_21
                                value_306 = value_305 + 1.0
                                local_t2p_l532_691e756ac2_21 = value_306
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67135____0c688ff5f2 = False
def fn_t2p_rt_regexp_ts_t2p_top_67135____0c688ff5f2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67135____0c688ff5f2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67135____0c688ff5f2, unit_5a6dc32cde16, unit_8464c6923070, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67135____0c688ff5f2:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67135____0c688ff5f2 = True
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
                value_3 = _Cell("multiline")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get multiline")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("m")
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68749____9c5ec37ce4 = False
def fn_t2p_rt_regexp_ts_t2p_top_68749____9c5ec37ce4(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68749____9c5ec37ce4"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68749____9c5ec37ce4, unit_51fda80c043a, unit_5229676a188f, unit_5a6dc32cde16, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68749____9c5ec37ce4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68749____9c5ec37ce4 = True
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
                value_3 = _Cell("split")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.split]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSplit_60813_660ac62b02), (state, ))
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

def fn_t2p_rt_regexp_ts_compiledSources_2061____8cae46219e(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledSources_2061____8cae46219e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66293_done___in_35c72fb55b = False
def fn_t2p_rt_regexp_ts_t2p_top_66293_done___in_35c72fb55b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66293_done___in_35c72fb55b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66293_done___in_35c72fb55b, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66293_done___in_35c72fb55b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66293_done___in_35c72fb55b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_66293____997f6e563e(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66424_done___in_40e79389de = False
def fn_t2p_rt_regexp_ts_t2p_top_66424_done___in_40e79389de(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66424_done___in_40e79389de"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66424_done___in_40e79389de, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66424_done___in_40e79389de:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66424_done___in_40e79389de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_66424____beb371a1c5(state)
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
