# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_alternative_6532____b234da7740 = False
def fn_t2p_rt_regexp_ts_alternative_6532____b234da7740(state, local_t2p_l7312_970844076a_0):
    "Generated function: fn_t2p_rt_regexp_ts_alternative_6532____b234da7740"
    global _linked_fn_t2p_rt_regexp_ts_alternative_6532____b234da7740, unit_e6652cdee45c, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_alternative_6532____b234da7740:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_alternative_6532____b234da7740 = True
    with state._heap.frame(state, (local_t2p_l7312_970844076a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l7313_b8cc8e6036_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l7313_b8cc8e6036_2)
                    value_5 = value_4
                local_t2p_l7314_b87d432871_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_7:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_8 = local_t2p_l7312_970844076a_0.get()
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = _Cell(value_8)
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_9)
                                    local_t2p_l7315_ad8ff65107_10 = value_10
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_12 = local_t2p_l7315_ad8ff65107_10
                                    value_13 = value_12 < 0.0
                                    value_14 = value_13
                                    if not value_13:
                                        value_15 = local_t2p_l7315_ad8ff65107_10
                                        value_16 = value_15 == 124.0
                                        value_14 = value_16
                                    value_17 = value_14
                                    if not value_14:
                                        value_18 = local_t2p_l7315_ad8ff65107_10
                                        value_19 = value_18 == 41.0
                                        value_17 = value_19
                                    if value_17:
                                        def value_20():
                                            nonlocal local_t2p_l7315_ad8ff65107_10
                                            _stmt_stack.append([])
                                            try:
                                                value_21 = local_t2p_l7314_b87d432871_5.get()
                                                _stmt_stack[-1].append(value_21)
                                                raise _Return(value_21)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_20()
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
                                    value_22 = local_t2p_l7312_970844076a_0.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_efc399a19347.fn_t2p_rt_regexp_ts_term_7401____6a9664794e(state, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    local_t2p_l7316_64e89bc838_24 = _roots.bind(_Cell(value_24))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_26 = local_t2p_l7312_970844076a_0.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = (value_27._fields[13].get() if value_27._addressed & (1 << 13) else value_27._fields[13])
                                    if value_28:
                                        def value_29():
                                            nonlocal local_t2p_l7315_ad8ff65107_10
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_30 = _Vector([], 0)
                                                            local_t2p_l7317_2cfd6e263d_30 = _roots.bind(_Cell(value_30))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_32 = _roots.keep(local_t2p_l7317_2cfd6e263d_30)
                                                        value_33 = value_32
                                                    local_t2p_l7318_7ffcfcc577_33 = value_33
                                                    _roots.scopes[-1].append(local_t2p_l7318_7ffcfcc577_33)
                                                _stmt_stack.append([])
                                                try:
                                                    value_35 = local_t2p_l7318_7ffcfcc577_33
                                                    value_36 = _Cell(value_35)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = local_t2p_l7316_64e89bc838_24.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = _Cell(value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_36, value_38)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_40 = local_t2p_l7318_7ffcfcc577_33
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l7314_b87d432871_5.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_41, value_43)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_45 = local_t2p_l7318_7ffcfcc577_33
                                                    local_t2p_l7314_b87d432871_5.value = value_45
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_29()
                                    else:
                                        def value_46():
                                            nonlocal local_t2p_l7315_ad8ff65107_10
                                            _stmt_stack.append([])
                                            try:
                                                value_47 = local_t2p_l7314_b87d432871_5.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l7316_64e89bc838_24.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_48, value_50)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_46()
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

_linked_fn_t2p_rt_regexp_ts_group_12565____159926d96d = False
def fn_t2p_rt_regexp_ts_group_12565____159926d96d(state, local_t2p_l7374_60ae8455b3_0):
    "Generated function: fn_t2p_rt_regexp_ts_group_12565____159926d96d"
    global _linked_fn_t2p_rt_regexp_ts_group_12565____159926d96d, unit_e6652cdee45c, unit_e9a86ac3d944, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_group_12565____159926d96d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_group_12565____159926d96d = True
    with state._heap.frame(state, (local_t2p_l7374_60ae8455b3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l7374_60ae8455b3_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l7374_60ae8455b3_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 + 1.0
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l7374_60ae8455b3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(63.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_12, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l7374_60ae8455b3_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(58.0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_16, value_17)
                        if value_18:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l7374_60ae8455b3_0.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f(state, value_20)
                                    _stmt_stack[-1].append(value_21)
                                    local_t2p_l7375_875fff59c1_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l7375_875fff59c1_21)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_23 = local_t2p_l7374_60ae8455b3_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(41.0)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_24, value_25)
                                    value_27 = not (value_26)
                                    if value_27:
                                        def value_28():
                                            _stmt_stack.append([])
                                            try:
                                                value_29 = local_t2p_l7374_60ae8455b3_0.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = _Cell("Unterminated group")
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_30, value_31)
                                                _stmt_stack[-1].append(value_32)
                                                _roots.operands[0].append(value_32)
                                                return (value_32,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_28()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_33 = local_t2p_l7375_875fff59c1_21
                                    _roots.operands[0].append(value_33)
                                    return value_33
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
                        value_34 = local_t2p_l7374_60ae8455b3_0.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(60.0)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_35, value_36)
                        if value_37:
                            try:
                                value_38 = local_t2p_l7374_60ae8455b3_0.get()
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                local_t2p_l7376_b7dd55d66e_40 = value_40
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_42 = local_t2p_l7374_60ae8455b3_0.get()
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                                        value_45 = local_t2p_l7374_60ae8455b3_0.get()
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        value_49 = len(value_48.cells)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        value_51 = float(value_50)
                                        value_52 = value_44 < value_51
                                        value_53 = value_52
                                        if value_52:
                                            value_54 = local_t2p_l7374_60ae8455b3_0.get()
                                            if value_54 is None:
                                                raise PortableFault(1, None)
                                            value_55 = value_54.get()
                                            value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            value_58 = local_t2p_l7374_60ae8455b3_0.get()
                                            if value_58 is None:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.get()
                                            value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                                            value_61 = value_60
                                            if math.isnan(value_61):
                                                value_61 = 0
                                            elif math.isinf(value_61):
                                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                            else:
                                                value_61 = int(value_61)
                                            value_62 = int(value_61) & ((1 << 64) - 1)
                                            if value_62 < 0 or value_62 >= len(value_57.cells):
                                                raise PortableFault(1, None)
                                            value_63 = value_57.cells[value_62].get()
                                            value_64 = value_63 != 62.0
                                            value_53 = value_64
                                        value_65 = value_53
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_65:
                                        break
                                    try:
                                        def value_66():
                                            nonlocal local_t2p_l7376_b7dd55d66e_40
                                            try:
                                                value_67 = None
                                                try:
                                                    value_69 = local_t2p_l7374_60ae8455b3_0.get()
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    value_68 = value_70
                                                except PortableFault as value_71:
                                                    value_67 = value_71
                                                    value_68 = None
                                                value_72 = local_t2p_l7374_60ae8455b3_0.get()
                                                if value_72 is None:
                                                    raise PortableFault(1, None)
                                                value_73 = value_72.get()
                                                value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                                value_75 = value_74 + 1.0
                                                if value_67 is not None:
                                                    raise value_67
                                                value_68._cell(1).value = value_75
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_66()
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
                                value_76 = local_t2p_l7374_60ae8455b3_0.get()
                                _stmt_stack[-1].append(value_76)
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                                value_79 = local_t2p_l7374_60ae8455b3_0.get()
                                _stmt_stack[-1].append(value_79)
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                                _stmt_stack[-1].append(value_81)
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = len(value_82.cells)
                                value_84 = int(value_83) & ((1 << 64) - 1)
                                value_85 = float(value_84)
                                value_86 = value_78 >= value_85
                                value_87 = value_86
                                if not value_86:
                                    value_88 = local_t2p_l7374_60ae8455b3_0.get()
                                    _stmt_stack[-1].append(value_88)
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                                    value_91 = local_t2p_l7376_b7dd55d66e_40
                                    value_92 = value_90 == value_91
                                    value_87 = value_92
                                if value_87:
                                    _stmt_stack.append([])
                                    try:
                                        value_93 = local_t2p_l7374_60ae8455b3_0.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell("Invalid capture group name")
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_94, value_95)
                                        _stmt_stack[-1].append(value_96)
                                        _roots.operands[0].append(value_96)
                                        return value_96
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_97 = None
                                try:
                                    value_99 = local_t2p_l7374_60ae8455b3_0.get()
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_98 = value_100
                                except PortableFault as value_101:
                                    value_97 = value_101
                                    value_98 = None
                                value_102 = local_t2p_l7374_60ae8455b3_0.get()
                                if value_102 is None:
                                    raise PortableFault(1, None)
                                value_103 = value_102.get()
                                value_104 = (value_103._fields[1].get() if value_103._addressed & (1 << 1) else value_103._fields[1])
                                value_105 = value_104 + 1.0
                                if value_97 is not None:
                                    raise value_97
                                value_98._cell(1).value = value_105
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l7374_60ae8455b3_0.get()
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell("Invalid group")
                                _stmt_stack[-1].append(value_108)
                                value_109 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_107, value_108)
                                _stmt_stack[-1].append(value_109)
                                _roots.operands[0].append(value_109)
                                return value_109
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_110 = None
                try:
                    value_112 = local_t2p_l7374_60ae8455b3_0.get()
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112.get()
                    value_111 = value_113
                except PortableFault as value_114:
                    value_110 = value_114
                    value_111 = None
                value_115 = local_t2p_l7374_60ae8455b3_0.get()
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                value_117 = (value_116._fields[6].get() if value_116._addressed & (1 << 6) else value_116._fields[6])
                value_118 = value_117 + 1.0
                if value_110 is not None:
                    raise value_110
                value_111._cell(6).value = value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_119 = local_t2p_l7374_60ae8455b3_0.get()
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                value_121 = (value_120._fields[6].get() if value_120._addressed & (1 << 6) else value_120._fields[6])
                local_t2p_l7377_d580c5f938_121 = value_121
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = local_t2p_l7374_60ae8455b3_0.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f(state, value_124)
                _stmt_stack[-1].append(value_125)
                local_t2p_l7378_d9980dafdb_125 = value_125
                _roots.scopes[-1].append(local_t2p_l7378_d9980dafdb_125)
            except (_Return, _Thrown) as _stmt_error:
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
                value_127 = local_t2p_l7374_60ae8455b3_0.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(41.0)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_128, value_129)
                value_131 = not (value_130)
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l7374_60ae8455b3_0.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("Unterminated group")
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                        _roots.operands[0].append(value_135)
                        return value_135
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_136 = _Cell(6.0)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l7377_d580c5f938_121
                        value_138 = value_137 * 2.0
                        value_139 = local_t2p_l7374_60ae8455b3_0.get()
                        _stmt_stack[-1].append(value_139)
                        if value_139 is None:
                            raise PortableFault(1, None)
                        value_140 = value_139.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = (value_140._fields[13].get() if value_140._addressed & (1 << 13) else value_140._fields[13])
                        if value_141:
                            value_142 = 1.0
                        else:
                            value_142 = 0.0
                        value_143 = value_138 + value_142
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _roots.keep(_Vector([value_136, value_144], 2))
                        local_t2p_l7379_9955d505fc_145 = _roots.bind(_Cell(value_145))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_147 = _roots.keep(local_t2p_l7379_9955d505fc_145)
                    value_148 = value_147
                local_t2p_l7380_fa60f7e1bd_148 = value_148
                _roots.scopes[-1].append(local_t2p_l7380_fa60f7e1bd_148)
            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l7380_fa60f7e1bd_148
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l7378_d9980dafdb_125
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_151, value_153)
            except (_Return, _Thrown) as _stmt_error:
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
                value_155 = local_t2p_l7380_fa60f7e1bd_148
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = value_156.capacity
                try:
                    value_156.cells.append(_Cell(6.0))
                    value_158 = len(value_156.cells)
                    value_156.capacity = value_157 if value_158 <= value_157 else max(value_158, max(1, value_157 * 2))
                    if value_156.capacity != value_157:
                        value_156.owner = object()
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
                value_159 = local_t2p_l7380_fa60f7e1bd_148
                if value_159 is None:
                    raise PortableFault(1, None)
                value_160 = value_159.get()
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l7377_d580c5f938_121
                value_162 = value_161 * 2.0
                value_163 = local_t2p_l7374_60ae8455b3_0.get()
                _stmt_stack[-1].append(value_163)
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                _stmt_stack[-1].append(value_164)
                value_165 = (value_164._fields[13].get() if value_164._addressed & (1 << 13) else value_164._fields[13])
                if value_165:
                    value_166 = 0.0
                else:
                    value_166 = 1.0
                value_167 = value_162 + value_166
                value_168 = value_160.capacity
                try:
                    value_160.cells.append(_Cell(value_167))
                    value_169 = len(value_160.cells)
                    value_160.capacity = value_168 if value_169 <= value_168 else max(value_169, max(1, value_168 * 2))
                    if value_160.capacity != value_168:
                        value_160.owner = object()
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
                value_170 = local_t2p_l7380_fa60f7e1bd_148
                _roots.operands[0].append(value_170)
                return value_170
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

_linked_fn_t2p_rt_regexp_ts_classEscape_17360____539db78dc4 = False
def fn_t2p_rt_regexp_ts_classEscape_17360____539db78dc4(state, local_t2p_l7399_965f31cfbd_0):
    "Generated function: fn_t2p_rt_regexp_ts_classEscape_17360____539db78dc4"
    global _linked_fn_t2p_rt_regexp_ts_classEscape_17360____539db78dc4, unit_8464c6923070, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_classEscape_17360____539db78dc4:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_classEscape_17360____539db78dc4 = True
    with state._heap.frame(state, (local_t2p_l7399_965f31cfbd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7399_965f31cfbd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_3)
                local_t2p_l7400_c6768c8373_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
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
                        value_6 = _Vector([], 0)
                        local_t2p_l7401_7c97012bd0_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l7401_7c97012bd0_6)
                    value_9 = value_8
                local_t2p_l7402_8450816f43_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l7400_c6768c8373_4
                value_12 = value_11 == 100.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l7400_c6768c8373_4
                    value_15 = value_14 == 68.0
                    value_13 = value_15
                if value_13:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Cell(48.0)
                                value_17 = _Cell(57.0)
                                value_18 = _Vector([value_16, value_17], 2)
                                local_t2p_l7403_426360319a_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l7403_426360319a_18)
                            value_21 = value_20
                        local_t2p_l7402_8450816f43_9.value = value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l7400_c6768c8373_4
                        value_23 = value_22 == 119.0
                        value_24 = value_23
                        if not value_23:
                            value_25 = local_t2p_l7400_c6768c8373_4
                            value_26 = value_25 == 87.0
                            value_24 = value_26
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = [_Cell(item) for item in (48.0, 57.0, 65.0, 90.0, 95.0, 95.0, 97.0, 122.0,)]
                                        value_28 = _Vector(value_27, 8)
                                        local_t2p_l7404_8fa8ff60a3_28 = _roots.bind(_Cell(value_28))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_30 = _roots.keep(local_t2p_l7404_8fa8ff60a3_28)
                                    value_31 = value_30
                                local_t2p_l7402_8450816f43_9.value = value_31
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l7400_c6768c8373_4
                                value_33 = value_32 == 115.0
                                value_34 = value_33
                                if not value_33:
                                    value_35 = local_t2p_l7400_c6768c8373_4
                                    value_36 = value_35 == 83.0
                                    value_34 = value_36
                                if value_34:
                                    with _roots.heap.statement_context:
                                        def value_37():
                                            nonlocal local_t2p_l7400_c6768c8373_4
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_38 = [_Cell(item) for item in (9.0, 13.0, 32.0, 32.0, 160.0, 160.0, 5760.0, 5760.0, 8192.0, 8202.0, 8232.0, 8233.0, 8239.0, 8239.0, 8287.0, 8287.0, 12288.0, 12288.0, 65279.0, 65279.0,)]
                                                    value_39 = _Vector(value_38, 20)
                                                    local_t2p_l7405_2115e33271_39 = _roots.bind(_Cell(value_39))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_41 = _roots.keep(local_t2p_l7405_2115e33271_39)
                                                value_42 = value_41
                                            return value_42
                                        value_43 = _roots.keep(value_37())
                                        local_t2p_l7402_8450816f43_9.value = value_43
                                else:
                                    with _roots.heap.statement_context:
                                        def value_44():
                                            nonlocal local_t2p_l7400_c6768c8373_4
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = _Vector([], 0)
                                                    local_t2p_l7406_f65323acc5_45 = _roots.bind(_Cell(value_45))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_47 = _roots.keep(local_t2p_l7406_f65323acc5_45)
                                                value_48 = value_47
                                            return value_48
                                        value_49 = _roots.keep(value_44())
                                        _roots.operands[0].append(value_49)
                                        return value_49
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l7400_c6768c8373_4
                value_51 = value_50 == 119.0
                value_52 = value_51
                if not value_51:
                    value_53 = local_t2p_l7400_c6768c8373_4
                    value_54 = value_53 == 87.0
                    value_52 = value_54
                value_55 = value_52
                if value_52:
                    value_56 = local_t2p_l7399_965f31cfbd_0.get()
                    _stmt_stack[-1].append(value_56)
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                    value_55 = value_58
                value_59 = value_55
                if value_55:
                    value_60 = local_t2p_l7399_965f31cfbd_0.get()
                    _stmt_stack[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
                    value_59 = value_62
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l7402_8450816f43_9.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = value_64.capacity
                        try:
                            value_64.cells.append(_Cell(383.0))
                            value_66 = len(value_64.cells)
                            value_64.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_64.capacity != value_65:
                                value_64.owner = object()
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
                        value_67 = local_t2p_l7402_8450816f43_9.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = value_68.capacity
                        try:
                            value_68.cells.append(_Cell(383.0))
                            value_70 = len(value_68.cells)
                            value_68.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                            if value_68.capacity != value_69:
                                value_68.owner = object()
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
                        value_71 = local_t2p_l7402_8450816f43_9.get()
                        _stmt_stack[-1].append(value_71)
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = value_72.capacity
                        try:
                            value_72.cells.append(_Cell(8490.0))
                            value_74 = len(value_72.cells)
                            value_72.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                            if value_72.capacity != value_73:
                                value_72.owner = object()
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
                        value_75 = local_t2p_l7402_8450816f43_9.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = value_76.capacity
                        try:
                            value_76.cells.append(_Cell(8490.0))
                            value_78 = len(value_76.cells)
                            value_76.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                            if value_76.capacity != value_77:
                                value_76.owner = object()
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
            try:
                value_79 = None
                try:
                    value_81 = local_t2p_l7399_965f31cfbd_0.get()
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81.get()
                    value_80 = value_82
                except PortableFault as value_83:
                    value_79 = value_83
                    value_80 = None
                value_84 = local_t2p_l7399_965f31cfbd_0.get()
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                value_87 = value_86 + 1.0
                if value_79 is not None:
                    raise value_79
                value_80._cell(1).value = value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l7400_c6768c8373_4
                value_89 = value_88 == 68.0
                value_90 = value_89
                if not value_89:
                    value_91 = local_t2p_l7400_c6768c8373_4
                    value_92 = value_91 == 87.0
                    value_90 = value_92
                value_93 = value_90
                if not value_90:
                    value_94 = local_t2p_l7400_c6768c8373_4
                    value_95 = value_94 == 83.0
                    value_93 = value_95
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l7402_8450816f43_9.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l7399_965f31cfbd_0.get()
                        _stmt_stack[-1].append(value_98)
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                        if value_100:
                            value_101 = 1114111.0
                        else:
                            value_101 = 65535.0
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_8464c6923070.fn_t2p_rt_regexp_ts_complement_18172____e925f4707b(state, value_97, value_102)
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
                value_104 = local_t2p_l7402_8450816f43_9.get()
                _roots.operands[0].append(value_104)
                return value_104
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

_linked_fn_t2p_rt_regexp_ts_sourceOf_34191____dd467ea273 = False
def fn_t2p_rt_regexp_ts_sourceOf_34191____dd467ea273(state, local_t2p_l7575_deea6f83b4_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_sourceOf_34191____dd467ea273"
    global _linked_fn_t2p_rt_regexp_ts_sourceOf_34191____dd467ea273, unit_e6652cdee45c, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_sourceOf_34191____dd467ea273:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_sourceOf_34191____dd467ea273 = True
    with state._heap.frame(state, (local_t2p_l7575_deea6f83b4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7575_deea6f83b4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7(state, value_4)
                local_t2p_l7576_40471147c5_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l7576_40471147c5_5
                value_8 = value_7 == ""
                if value_8:
                    try:
                        return "(?:)"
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
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l7576_40471147c5_5
                        value_10 = value_9.encode('utf-16-le')
                        def value_11(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_12 = value_11(value_10)
                        local_t2p_l7577_db910aac44_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l7577_db910aac44_12)
                    value_15 = value_14
                local_t2p_l7578_7c84885180_15 = value_15
                _roots.scopes[-1].append(local_t2p_l7578_7c84885180_15)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = _Vector([], 0)
                        local_t2p_l7579_25f84de3d1_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l7579_25f84de3d1_17)
                    value_20 = value_19
                local_t2p_l7580_e035e47dc0_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7581_24511bdbaf_21 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7582_c903678e7b_22 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7583_9ccda15f73_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l7583_9ccda15f73_23
                            value_26 = local_t2p_l7578_7c84885180_15
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l7578_7c84885180_15
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                value_35 = local_t2p_l7583_9ccda15f73_23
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
                                local_t2p_l7584_907de7d341_38 = value_38
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l7584_907de7d341_38
                                value_41 = value_40 == 10.0
                                value_42 = value_41
                                if not value_41:
                                    value_43 = local_t2p_l7584_907de7d341_38
                                    value_44 = value_43 == 13.0
                                    value_42 = value_44
                                value_45 = value_42
                                if not value_42:
                                    value_46 = local_t2p_l7584_907de7d341_38
                                    value_47 = value_46 == 8232.0
                                    value_45 = value_47
                                value_48 = value_45
                                if not value_45:
                                    value_49 = local_t2p_l7584_907de7d341_38
                                    value_50 = value_49 == 8233.0
                                    value_48 = value_50
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l7581_24511bdbaf_21
                                        value_52 = not (value_51)
                                        if value_52:
                                            def value_53():
                                                nonlocal local_t2p_l7576_40471147c5_5, local_t2p_l7581_24511bdbaf_21, local_t2p_l7582_c903678e7b_22, local_t2p_l7583_9ccda15f73_23, local_t2p_l7584_907de7d341_38
                                                with _roots.heap.statement_context:
                                                    value_54 = local_t2p_l7580_e035e47dc0_20.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_55 = value_54.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = value_55.capacity
                                                    try:
                                                        value_55.cells.append(_Cell(92.0))
                                                        value_57 = len(value_55.cells)
                                                        value_55.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                                        if value_55.capacity != value_56:
                                                            value_55.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_53()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l7580_e035e47dc0_20.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        def value_60():
                                            nonlocal local_t2p_l7576_40471147c5_5, local_t2p_l7581_24511bdbaf_21, local_t2p_l7582_c903678e7b_22, local_t2p_l7583_9ccda15f73_23, local_t2p_l7584_907de7d341_38
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_61 = local_t2p_l7584_907de7d341_38
                                                    value_62 = value_61 == 10.0
                                                    if value_62:
                                                        value_63 = "n"
                                                    else:
                                                        value_64 = local_t2p_l7584_907de7d341_38
                                                        value_65 = value_64 == 13.0
                                                        if value_65:
                                                            value_66 = "r"
                                                        else:
                                                            value_67 = local_t2p_l7584_907de7d341_38
                                                            value_68 = value_67 == 8232.0
                                                            if value_68:
                                                                value_69 = "u2028"
                                                            else:
                                                                value_69 = "u2029"
                                                            value_66 = value_69
                                                        value_63 = value_66
                                                    value_70 = value_63.encode('utf-16-le')
                                                    def value_71(raw):
                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                    value_72 = _roots.keep(value_71(value_70))
                                                    local_t2p_l7585_f540b50160_72 = _roots.bind(_Cell(value_72))
                                                value_74 = _roots.keep(local_t2p_l7585_f540b50160_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_60())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_59, value_77)
                                    try:
                                        local_t2p_l7581_24511bdbaf_21 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l7584_907de7d341_38
                                        value_80 = value_79 == 47.0
                                        value_81 = value_80
                                        if value_80:
                                            value_82 = local_t2p_l7581_24511bdbaf_21
                                            value_83 = not (value_82)
                                            value_81 = value_83
                                        value_84 = value_81
                                        if value_81:
                                            value_85 = local_t2p_l7582_c903678e7b_22
                                            value_86 = not (value_85)
                                            value_84 = value_86
                                        if value_84:
                                            def value_87():
                                                nonlocal local_t2p_l7576_40471147c5_5, local_t2p_l7581_24511bdbaf_21, local_t2p_l7582_c903678e7b_22, local_t2p_l7583_9ccda15f73_23, local_t2p_l7584_907de7d341_38
                                                with _roots.heap.statement_context:
                                                    value_88 = local_t2p_l7580_e035e47dc0_20.get()
                                                    _stmt_stack[-1].append(value_88)
                                                    if value_88 is None:
                                                        raise PortableFault(1, None)
                                                    value_89 = value_88.get()
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = value_89.capacity
                                                    try:
                                                        value_89.cells.append(_Cell(92.0))
                                                        value_91 = len(value_89.cells)
                                                        value_89.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                                        if value_89.capacity != value_90:
                                                            value_89.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_87()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_92 = local_t2p_l7580_e035e47dc0_20.get()
                                        _stmt_stack[-1].append(value_92)
                                        if value_92 is None:
                                            raise PortableFault(1, None)
                                        value_93 = value_92.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = local_t2p_l7584_907de7d341_38
                                        value_95 = value_93.capacity
                                        try:
                                            value_93.cells.append(_Cell(value_94))
                                            value_96 = len(value_93.cells)
                                            value_93.capacity = value_95 if value_96 <= value_95 else max(value_96, max(1, value_95 * 2))
                                            if value_93.capacity != value_95:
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
                                        value_97 = local_t2p_l7581_24511bdbaf_21
                                        value_98 = not (value_97)
                                        value_99 = value_98
                                        if value_98:
                                            value_100 = local_t2p_l7584_907de7d341_38
                                            value_101 = value_100 == 91.0
                                            value_99 = value_101
                                        if value_99:
                                            def value_102():
                                                nonlocal local_t2p_l7576_40471147c5_5, local_t2p_l7581_24511bdbaf_21, local_t2p_l7582_c903678e7b_22, local_t2p_l7583_9ccda15f73_23, local_t2p_l7584_907de7d341_38
                                                try:
                                                    local_t2p_l7582_c903678e7b_22 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_102()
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
                                        value_103 = local_t2p_l7581_24511bdbaf_21
                                        value_104 = not (value_103)
                                        value_105 = value_104
                                        if value_104:
                                            value_106 = local_t2p_l7584_907de7d341_38
                                            value_107 = value_106 == 93.0
                                            value_105 = value_107
                                        if value_105:
                                            def value_108():
                                                nonlocal local_t2p_l7576_40471147c5_5, local_t2p_l7581_24511bdbaf_21, local_t2p_l7582_c903678e7b_22, local_t2p_l7583_9ccda15f73_23, local_t2p_l7584_907de7d341_38
                                                try:
                                                    local_t2p_l7582_c903678e7b_22 = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_108()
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
                                        value_109 = local_t2p_l7581_24511bdbaf_21
                                        value_110 = not (value_109)
                                        value_111 = value_110
                                        if value_110:
                                            value_112 = local_t2p_l7584_907de7d341_38
                                            value_113 = value_112 == 92.0
                                            value_111 = value_113
                                        local_t2p_l7581_24511bdbaf_21 = value_111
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
                                value_114 = local_t2p_l7583_9ccda15f73_23
                                value_115 = value_114 + 1.0
                                local_t2p_l7583_9ccda15f73_23 = value_115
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
                value_116 = local_t2p_l7580_e035e47dc0_20.get()
                _stmt_stack[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = 0.0
                if math.isnan(value_118):
                    value_118 = 0
                elif math.isinf(value_118):
                    value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                else:
                    value_118 = int(value_118)
                value_119 = int(value_118) & ((1 << 64) - 1)
                value_120 = local_t2p_l7580_e035e47dc0_20.get()
                _stmt_stack[-1].append(value_120)
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120.get()
                _stmt_stack[-1].append(value_121)
                value_122 = len(value_121.cells)
                value_123 = int(value_122) & ((1 << 64) - 1)
                value_124 = float(value_123)
                value_125 = value_124
                if math.isnan(value_125):
                    value_125 = 0
                elif math.isinf(value_125):
                    value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                else:
                    value_125 = int(value_125)
                value_126 = int(value_125) & ((1 << 64) - 1)
                if value_119 < 0 or value_126 < value_119 or value_126 > len(value_117.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_127 = _roots.keep(bytearray())
                for value_128 in range(value_119, value_126):
                    value_129 = _roots.keep(value_117.cells[value_128].get())
                    if not (0 <= value_129 <= 65535) or int(value_129) != value_129:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_130 = int(value_129)
                    value_127.append(value_130 & 255)
                    value_127.append(value_130 >> 8)
                try:
                    value_131 = value_127.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_131
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2 = False
def fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2(state, local_t2p_l7761_7d90275fb1_0, local_t2p_l7762_b28295596a_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5229676a188f, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_e9a86ac3d944, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2 = True
    with state._heap.frame(state, (local_t2p_l7761_7d90275fb1_0, local_t2p_l7762_b28295596a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7762_b28295596a_1.get()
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
                    value_10 = local_t2p_l7762_b28295596a_1.get()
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
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
                local_t2p_l7763_62980dd4fd_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l7761_7d90275fb1_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpSpecies_42181____f5ba72c43c(state, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l7764_7f819c1617_23 = value_23
                _roots.scopes[-1].append(local_t2p_l7764_7f819c1617_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l7761_7d90275fb1_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("flags")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_30)
                local_t2p_l7765_ec8b1ff855_31 = value_31
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l7765_ec8b1ff855_31
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(117.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f(state, value_34, value_35)
                value_37 = value_36
                if not value_36:
                    value_38 = local_t2p_l7765_ec8b1ff855_31
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(118.0)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f(state, value_39, value_40)
                    value_37 = value_41
                local_t2p_l7766_6d825c5507_41 = value_37
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l7764_7f819c1617_23
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l7761_7d90275fb1_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l7765_ec8b1ff855_31
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(121.0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f(state, value_50, value_51)
                        if value_52:
                            value_54 = local_t2p_l7765_ec8b1ff855_31
                            value_53 = value_54
                        else:
                            value_55 = local_t2p_l7765_ec8b1ff855_31
                            value_56 = value_55 + "y"
                            value_53 = value_56
                        value_57 = value_53
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _roots.keep(_Vector([value_48, value_59], 2))
                        local_t2p_l7767_dd0c36267a_60 = _roots.bind(_Cell(value_60))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l7767_dd0c36267a_60)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_45, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l7768_80dd157cb4_65 = value_65
                _roots.scopes[-1].append(local_t2p_l7768_80dd157cb4_65)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l7762_b28295596a_1.get()
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = len(value_68.cells)
                value_70 = int(value_69) & ((1 << 64) - 1)
                value_71 = float(value_70)
                value_72 = value_71 > 1.0
                if value_72:
                    value_74 = local_t2p_l7762_b28295596a_1.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = 1.0
                    if math.isnan(value_76):
                        value_76 = 0
                    elif math.isinf(value_76):
                        value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                    else:
                        value_76 = int(value_76)
                    value_77 = int(value_76) & ((1 << 64) - 1)
                    if value_77 < 0 or value_77 >= len(value_75.cells):
                        raise PortableFault(1, None)
                    value_78 = value_75.cells[value_77].get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                    _stmt_stack[-1].append(value_79)
                    value_73 = value_79
                else:
                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_80)
                    value_73 = value_80
                local_t2p_l7769_453ccd1134_80 = value_73
                _roots.scopes[-1].append(local_t2p_l7769_453ccd1134_80)
            except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l7769_453ccd1134_80
                value_83 = _storage._read_tag_37f69ecb266d05(value_82, _roots.operands[-1])
                value_84 = value_83 == 0
                if value_84:
                    value_85 = 4294967295.0
                else:
                    value_86 = local_t2p_l7769_453ccd1134_80
                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                    _stmt_stack[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, value_88)
                    value_85 = value_89
                local_t2p_l7770_773450330f_89 = value_85
            except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l7763_62980dd4fd_18
                        value_92 = value_91.encode('utf-16-le')
                        def value_93(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_94 = value_93(value_92)
                        local_t2p_l7771_b3a3cdbca1_94 = _roots.bind(_Cell(value_94))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l7771_b3a3cdbca1_94)
                    value_97 = value_96
                local_t2p_l7772_8ed9b0ca21_97 = value_97
                _roots.scopes[-1].append(local_t2p_l7772_8ed9b0ca21_97)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = _Vector([], 0)
                        local_t2p_l7773_1ef6d49523_99 = _roots.bind(_Cell(value_99))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_101 = _roots.keep(local_t2p_l7773_1ef6d49523_99)
                    value_102 = value_101
                local_t2p_l7774_12951c48ff_102 = _roots.bind(_Cell(value_102))
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l7770_773450330f_89
                value_105 = value_104 == 0.0
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l7774_12951c48ff_102.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_107)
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
                value_109 = local_t2p_l7772_8ed9b0ca21_97
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = len(value_110.cells)
                value_112 = int(value_111) & ((1 << 64) - 1)
                value_113 = float(value_112)
                value_114 = value_113 == 0.0
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l7768_80dd157cb4_65
                        value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l7763_62980dd4fd_18
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_efc399a19347.fn_t2p_rt_regexp_ts_exec_39337____242a6161bb(state, value_117, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = value_120.tag
                        value_122 = value_121 == 1
                        if value_122:
                            _stmt_stack.append([])
                            try:
                                value_123 = local_t2p_l7774_12951c48ff_102.get()
                                _stmt_stack[-1].append(value_123)
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l7763_62980dd4fd_18
                                value_126 = value_125
                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_126,))
                                _stmt_stack[-1].append(value_127)
                                value_128 = value_124.capacity
                                try:
                                    value_124.cells.append(_Cell(value_127))
                                    value_129 = len(value_124.cells)
                                    value_124.capacity = value_128 if value_129 <= value_128 else max(value_129, max(1, value_128 * 2))
                                    if value_124.capacity != value_128:
                                        value_124.owner = object()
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
                        value_130 = local_t2p_l7774_12951c48ff_102.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_131)
                        _stmt_stack[-1].append(value_132)
                        _roots.operands[0].append(value_132)
                        return value_132
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7775_0999720cca_132 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l7776_49e386cdbb_133 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_135 = local_t2p_l7776_49e386cdbb_133
                        value_136 = local_t2p_l7772_8ed9b0ca21_97
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136.get()
                        value_138 = len(value_137.cells)
                        value_139 = int(value_138) & ((1 << 64) - 1)
                        value_140 = float(value_139)
                        value_141 = value_135 < value_140
                        value_142 = value_141
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_142:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l7768_80dd157cb4_65
                                value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell("lastIndex")
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l7776_49e386cdbb_133
                                value_148 = value_147
                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_148,))
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_145, value_146, value_150)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_152 = local_t2p_l7768_80dd157cb4_65
                                value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = local_t2p_l7763_62980dd4fd_18
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_efc399a19347.fn_t2p_rt_regexp_ts_exec_39337____242a6161bb(state, value_154, value_156)
                                _stmt_stack[-1].append(value_157)
                                local_t2p_l7777_6724bd2e7d_157 = _roots.bind(_Cell(value_157))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_159 = local_t2p_l7777_6724bd2e7d_157.get()
                                _stmt_stack[-1].append(value_159)
                                value_160 = _storage._read_tag_37f69ecb266d05(value_159, _roots.operands[-1])
                                value_161 = value_160 == 1
                                if value_161:
                                    _stmt_stack.append([])
                                    try:
                                        value_162 = local_t2p_l7772_8ed9b0ca21_97
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = local_t2p_l7776_49e386cdbb_133
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = local_t2p_l7766_6d825c5507_41
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_5229676a188f.fn_t2p_rt_regexp_ts_advance_40919____fdad6bc0e0(state, value_163, value_165, value_167)
                                        local_t2p_l7776_49e386cdbb_133 = value_168
                                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_169 = local_t2p_l7768_80dd157cb4_65
                                value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("lastIndex")
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_171, value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_174)
                                local_t2p_l7778_70f1d51c59_175 = value_175
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_177 = local_t2p_l7778_70f1d51c59_175
                                value_178 = local_t2p_l7772_8ed9b0ca21_97
                                if value_178 is None:
                                    raise PortableFault(1, None)
                                value_179 = value_178.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = len(value_179.cells)
                                value_181 = int(value_180) & ((1 << 64) - 1)
                                value_182 = float(value_181)
                                value_183 = value_177 > value_182
                                if value_183:
                                    try:
                                        value_184 = local_t2p_l7772_8ed9b0ca21_97
                                        if value_184 is None:
                                            raise PortableFault(1, None)
                                        value_185 = value_184.get()
                                        value_186 = len(value_185.cells)
                                        value_187 = int(value_186) & ((1 << 64) - 1)
                                        value_188 = float(value_187)
                                        local_t2p_l7778_70f1d51c59_175 = value_188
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
                                value_189 = local_t2p_l7778_70f1d51c59_175
                                value_190 = local_t2p_l7775_0999720cca_132
                                value_191 = value_189 == value_190
                                if value_191:
                                    _stmt_stack.append([])
                                    try:
                                        value_192 = local_t2p_l7772_8ed9b0ca21_97
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = local_t2p_l7776_49e386cdbb_133
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = local_t2p_l7766_6d825c5507_41
                                        value_197 = _Cell(value_196)
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = unit_5229676a188f.fn_t2p_rt_regexp_ts_advance_40919____fdad6bc0e0(state, value_193, value_195, value_197)
                                        local_t2p_l7776_49e386cdbb_133 = value_198
                                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_199 = local_t2p_l7774_12951c48ff_102.get()
                                _stmt_stack[-1].append(value_199)
                                if value_199 is None:
                                    raise PortableFault(1, None)
                                value_200 = value_199.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = local_t2p_l7772_8ed9b0ca21_97
                                if value_201 is None:
                                    raise PortableFault(1, None)
                                value_202 = value_201.get()
                                _stmt_stack[-1].append(value_202)
                                value_203 = local_t2p_l7775_0999720cca_132
                                value_204 = value_203
                                if math.isnan(value_204):
                                    value_204 = 0
                                elif math.isinf(value_204):
                                    value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                                else:
                                    value_204 = int(value_204)
                                value_205 = int(value_204) & ((1 << 64) - 1)
                                value_206 = local_t2p_l7776_49e386cdbb_133
                                value_207 = value_206
                                if math.isnan(value_207):
                                    value_207 = 0
                                elif math.isinf(value_207):
                                    value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                                else:
                                    value_207 = int(value_207)
                                value_208 = int(value_207) & ((1 << 64) - 1)
                                if value_205 < 0 or value_208 < value_205 or value_208 > len(value_202.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_209 = _roots.keep(bytearray())
                                for value_210 in range(value_205, value_208):
                                    value_211 = _roots.keep(value_202.cells[value_210].get())
                                    if not (0 <= value_211 <= 65535) or int(value_211) != value_211:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_212 = int(value_211)
                                    value_209.append(value_212 & 255)
                                    value_209.append(value_212 >> 8)
                                try:
                                    value_213 = value_209.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_214 = value_213
                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_214,))
                                _stmt_stack[-1].append(value_215)
                                value_216 = value_200.capacity
                                try:
                                    value_200.cells.append(_Cell(value_215))
                                    value_217 = len(value_200.cells)
                                    value_200.capacity = value_216 if value_217 <= value_216 else max(value_217, max(1, value_216 * 2))
                                    if value_200.capacity != value_216:
                                        value_200.owner = object()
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
                                value_218 = local_t2p_l7774_12951c48ff_102.get()
                                _stmt_stack[-1].append(value_218)
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                _stmt_stack[-1].append(value_219)
                                value_220 = len(value_219.cells)
                                value_221 = int(value_220) & ((1 << 64) - 1)
                                value_222 = float(value_221)
                                value_223 = local_t2p_l7770_773450330f_89
                                value_224 = value_222 == value_223
                                if value_224:
                                    _stmt_stack.append([])
                                    try:
                                        value_225 = local_t2p_l7774_12951c48ff_102.get()
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_226)
                                        _stmt_stack[-1].append(value_227)
                                        _roots.operands[0].append(value_227)
                                        return value_227
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_228 = local_t2p_l7778_70f1d51c59_175
                                local_t2p_l7775_0999720cca_132 = value_228
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_229 = local_t2p_l7777_6724bd2e7d_157.get()
                                _stmt_stack[-1].append(value_229)
                                value_230 = _storage._copy_37f69ecb266d05(value_229, False)
                                _stmt_stack[-1].append(value_230)
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell("length")
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_231, value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_234)
                                local_t2p_l7779_016b97af76_235 = value_235
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l7780_ea4d00b953_236 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_238 = local_t2p_l7780_ea4d00b953_236
                                            value_239 = local_t2p_l7779_016b97af76_235
                                            value_240 = value_238 < value_239
                                            value_241 = value_240
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_241:
                                            break
                                        try:
                                            def value_242():
                                                nonlocal local_t2p_l7763_62980dd4fd_18, local_t2p_l7765_ec8b1ff855_31, local_t2p_l7766_6d825c5507_41, local_t2p_l7770_773450330f_89, local_t2p_l7775_0999720cca_132, local_t2p_l7776_49e386cdbb_133, local_t2p_l7778_70f1d51c59_175, local_t2p_l7779_016b97af76_235, local_t2p_l7780_ea4d00b953_236
                                                with _roots.heap.statement_context:
                                                    value_243 = local_t2p_l7774_12951c48ff_102.get()
                                                    _stmt_stack[-1].append(value_243)
                                                    if value_243 is None:
                                                        raise PortableFault(1, None)
                                                    value_244 = value_243.get()
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l7777_6724bd2e7d_157.get()
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _storage._copy_37f69ecb266d05(value_245, False)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_248 = local_t2p_l7780_ea4d00b953_236
                                                            local_t2p_l7781_07c489332a_248 = value_248
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_250 = local_t2p_l7781_07c489332a_248
                                                        value_251 = value_250 == 0.0
                                                        if value_251:
                                                            value_252 = "0"
                                                        else:
                                                            value_253 = local_t2p_l7781_07c489332a_248
                                                            value_254 = _roots.keep(_t2p_float_text(value_253, 64, "Decimal"))
                                                            value_252 = value_254
                                                        value_255 = _roots.keep(value_252)
                                                    value_256 = "" + value_255
                                                    value_257 = value_256 + ""
                                                    value_258 = _Cell(value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_247, value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = value_244.capacity
                                                    try:
                                                        value_244.cells.append(_Cell(value_259))
                                                        value_261 = len(value_244.cells)
                                                        value_244.capacity = value_260 if value_261 <= value_260 else max(value_261, max(1, value_260 * 2))
                                                        if value_244.capacity != value_260:
                                                            value_244.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_262 = local_t2p_l7774_12951c48ff_102.get()
                                                    _stmt_stack[-1].append(value_262)
                                                    if value_262 is None:
                                                        raise PortableFault(1, None)
                                                    value_263 = value_262.get()
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = len(value_263.cells)
                                                    value_265 = int(value_264) & ((1 << 64) - 1)
                                                    value_266 = float(value_265)
                                                    value_267 = local_t2p_l7770_773450330f_89
                                                    value_268 = value_266 == value_267
                                                    if value_268:
                                                        with _roots.heap.statement_context:
                                                            value_269 = local_t2p_l7774_12951c48ff_102.get()
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = _Cell(value_269)
                                                            _stmt_stack[-1].append(value_270)
                                                            value_271 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_270)
                                                            _stmt_stack[-1].append(value_271)
                                                            _roots.operands[0].append(value_271)
                                                            return (value_271,)
                                                    else:
                                                        pass
                                            _forwarded = value_242()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_272():
                                                nonlocal local_t2p_l7763_62980dd4fd_18, local_t2p_l7765_ec8b1ff855_31, local_t2p_l7766_6d825c5507_41, local_t2p_l7770_773450330f_89, local_t2p_l7775_0999720cca_132, local_t2p_l7776_49e386cdbb_133, local_t2p_l7778_70f1d51c59_175, local_t2p_l7779_016b97af76_235, local_t2p_l7780_ea4d00b953_236
                                                try:
                                                    value_273 = local_t2p_l7780_ea4d00b953_236
                                                    value_274 = value_273 + 1.0
                                                    local_t2p_l7780_ea4d00b953_236 = value_274
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_272()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                value_275 = local_t2p_l7775_0999720cca_132
                                local_t2p_l7776_49e386cdbb_133 = value_275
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
                value_276 = local_t2p_l7774_12951c48ff_102.get()
                _stmt_stack[-1].append(value_276)
                if value_276 is None:
                    raise PortableFault(1, None)
                value_277 = value_276.get()
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l7772_8ed9b0ca21_97
                if value_278 is None:
                    raise PortableFault(1, None)
                value_279 = value_278.get()
                _stmt_stack[-1].append(value_279)
                value_280 = local_t2p_l7775_0999720cca_132
                value_281 = value_280
                if math.isnan(value_281):
                    value_281 = 0
                elif math.isinf(value_281):
                    value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                else:
                    value_281 = int(value_281)
                value_282 = int(value_281) & ((1 << 64) - 1)
                value_283 = local_t2p_l7772_8ed9b0ca21_97
                if value_283 is None:
                    raise PortableFault(1, None)
                value_284 = value_283.get()
                _stmt_stack[-1].append(value_284)
                value_285 = len(value_284.cells)
                value_286 = int(value_285) & ((1 << 64) - 1)
                value_287 = float(value_286)
                value_288 = value_287
                if math.isnan(value_288):
                    value_288 = 0
                elif math.isinf(value_288):
                    value_288 = ((1 << 64) - 1) if value_288 > 0 else 0
                else:
                    value_288 = int(value_288)
                value_289 = int(value_288) & ((1 << 64) - 1)
                if value_282 < 0 or value_289 < value_282 or value_289 > len(value_279.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_290 = _roots.keep(bytearray())
                for value_291 in range(value_282, value_289):
                    value_292 = _roots.keep(value_279.cells[value_291].get())
                    if not (0 <= value_292 <= 65535) or int(value_292) != value_292:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_293 = int(value_292)
                    value_290.append(value_293 & 255)
                    value_290.append(value_293 >> 8)
                try:
                    value_294 = value_290.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_295 = value_294
                value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_295,))
                _stmt_stack[-1].append(value_296)
                value_297 = value_277.capacity
                try:
                    value_277.cells.append(_Cell(value_296))
                    value_298 = len(value_277.cells)
                    value_277.capacity = value_297 if value_298 <= value_297 else max(value_298, max(1, value_297 * 2))
                    if value_277.capacity != value_297:
                        value_277.owner = object()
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
                value_299 = local_t2p_l7774_12951c48ff_102.get()
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_300)
                _stmt_stack[-1].append(value_301)
                _roots.operands[0].append(value_301)
                return value_301
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2 = False
def fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2(state, local_t2p_l7806_a155fe2d21_0, local_t2p_l7807_3821ff7754_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2"
    global _linked_fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2, unit_8bbb157562b1, unit_978244ecfe9e, unit_efc399a19347, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_regExpConstruct_54696___9adba14cc2 = True
    with state._heap.frame(state, (local_t2p_l7806_a155fe2d21_0, local_t2p_l7807_3821ff7754_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7807_3821ff7754_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7807_3821ff7754_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsIsRegExp_112027____38e083f74e(state, value_9)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_efc399a19347.fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528(state, value_4, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l7808_b0fe10cfea_12 = value_12
                _roots.scopes[-1].append(local_t2p_l7808_b0fe10cfea_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l7806_a155fe2d21_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 6
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l7808_b0fe10cfea_12
                    value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                    value_20 = value_19 == 6
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l7806_a155fe2d21_0.get()
                            if value_23.tag != 6:
                                raise PortableFault(1, None)
                            value_24 = value_23._read(0)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_22 = value_25
                        except PortableFault as value_26:
                            value_21 = value_26
                            value_22 = None
                        value_27 = local_t2p_l7808_b0fe10cfea_12
                        if value_27.tag != 6:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                        value_31 = _storage._copy_798546d244897c(value_30, False)
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(5).value = _storage._store_798546d244897c(value_22._cell(5).value, value_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l7806_a155fe2d21_0.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32.tag != 6:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l7808_b0fe10cfea_12
                        if value_35.tag != 6:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_34, value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l7806_a155fe2d21_0.get()
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        _roots.operands[0].append(value_42)
                        return value_42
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
                value_43 = local_t2p_l7808_b0fe10cfea_12
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[0].append(value_44)
                return value_44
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56403____5d07bba5b9 = False
def fn_t2p_rt_regexp_ts_t2p_top_56403____5d07bba5b9(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56403____5d07bba5b9"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56403____5d07bba5b9, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56403____5d07bba5b9:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56403____5d07bba5b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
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
                value_7 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagGetter_52729____72e78977b6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57193____ebece7f20e = False
def fn_t2p_rt_regexp_ts_t2p_top_57193____ebece7f20e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57193____ebece7f20e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57193____ebece7f20e, unit_5a6dc32cde16, unit_978244ecfe9e, unit_e9a86ac3d944, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57193____ebece7f20e:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57193____ebece7f20e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_5253dedac0.get()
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
                        return unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7, invoke, clone, state._function_code(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpIteratorNext_4283_52080c88b7), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57582____f5d966dafa = False
def fn_t2p_rt_regexp_ts_t2p_top_57582____f5d966dafa(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57582____f5d966dafa"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57582____f5d966dafa, unit_5a6dc32cde16, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_e9a86ac3d944, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57582____f5d966dafa:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57582____f5d966dafa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("matchAll")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.matchAll]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db, invoke, clone, state._function_code(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_2, value_5, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_1805_done___ini_4547741f0d = False
def fn_t2p_rt_regexp_ts_t2p_top_1805_done___ini_4547741f0d(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_1805_done___ini_4547741f0d"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_1805_done___ini_4547741f0d, unit_8464c6923070
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_1805_done___ini_4547741f0d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        _linked_fn_t2p_rt_regexp_ts_t2p_top_1805_done___ini_4547741f0d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_1805____a4353b8c6d(state)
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

def fn_t2p_rt_regexp_ts_t2p_top_57193_done___in_5a90c81256(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57193_done___in_5a90c81256"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_regexp_ts_t2p_top_57193____ebece7f20e(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_11ac7496f9 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_11ac7496f9(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_11ac7496f9"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_11ac7496f9, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_11ac7496f9:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_11ac7496f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_regExpPrototype_1581____f184a3b122(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1dfb16f0a2 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1dfb16f0a2(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1dfb16f0a2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1dfb16f0a2, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1dfb16f0a2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1dfb16f0a2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_compiledPrograms_1910___0fe724baf9(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0190ff612f = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0190ff612f(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0190ff612f"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0190ff612f, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0190ff612f:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_0190ff612f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_56536_done___in_c70b2a8981(state)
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
