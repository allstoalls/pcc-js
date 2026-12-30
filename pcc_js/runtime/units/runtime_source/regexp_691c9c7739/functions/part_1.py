# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754 = False
def fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, local_t2p_l14090_a19b6c7465_0):
    "Generated function: fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754"
    global _linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754, unit_4f482208d373, unit_74a9ef478e7d, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754 = True
    with state._heap.frame(state, (local_t2p_l14090_a19b6c7465_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l14090_a19b6c7465_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_4f482208d373.fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _roots.keep(_Vector([value_5], 1))
                        local_t2p_l14091_fe2cf5e10f_6 = _roots.bind(_Cell(value_6))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l14091_fe2cf5e10f_6)
                    value_9 = value_8
                local_t2p_l14092_db9035a6fe_9 = value_9
                _roots.scopes[-1].append(local_t2p_l14092_db9035a6fe_9)
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l14090_a19b6c7465_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(124.0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_12, value_13)
                        value_15 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l14092_db9035a6fe_9
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l14090_a19b6c7465_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_4f482208d373.fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885(state, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = value_17.capacity
                            try:
                                value_17.cells.append(_Cell(value_20))
                                value_22 = len(value_17.cells)
                                value_17.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                                if value_17.capacity != value_21:
                                    value_17.owner = object()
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
                value_23 = local_t2p_l14092_db9035a6fe_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_efc399a19347.fn_t2p_rt_regexp_ts_choices_7000____fc373ec304(state, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615 = False
def fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615(state, local_t2p_l14221_bf41a99e80_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615"
    global _linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615 = True
    with state._heap.frame(state, (local_t2p_l14221_bf41a99e80_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14221_bf41a99e80_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l14221_bf41a99e80_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_7)
                    value_9 = value_8 == 112.0
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l14221_bf41a99e80_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_12)
                        value_14 = value_13 == 80.0
                        value_10 = value_14
                    value_5 = value_10
                return value_5
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936 = False
def fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, local_t2p_l14222_1be8972f82_0):
    "Generated function: fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936"
    global _linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936, unit_51fda80c043a, unit_716063a2aab9, unit_e9a86ac3d944, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936 = True
    with state._heap.frame(state, (local_t2p_l14222_1be8972f82_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14223_8aad30726a_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l14223_8aad30726a_1
                            value_4 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.get()
                                    _stmt_stack[-1].append(value_11)
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = local_t2p_l14223_8aad30726a_1
                                    value_14 = value_13
                                    if math.isnan(value_14):
                                        value_14 = 0
                                    elif math.isinf(value_14):
                                        value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                    else:
                                        value_14 = int(value_14)
                                    value_15 = int(value_14) & ((1 << 64) - 1)
                                    if value_15 < 0 or value_15 >= len(value_12.cells):
                                        raise PortableFault(1, None)
                                    value_16 = value_12.cells[value_15].get()
                                    value_17 = local_t2p_l14222_1be8972f82_0.get()
                                    value_18 = value_16 != value_17
                                    if value_18:
                                        def value_19():
                                            nonlocal local_t2p_l14223_8aad30726a_1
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
                                        value_19()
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
                                            value_20 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.get()
                                            if value_20 is None:
                                                raise PortableFault(1, None)
                                            value_21 = value_20.get()
                                            value_22 = local_t2p_l14223_8aad30726a_1
                                            value_23 = value_22 + 1.0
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
                                            value_27 = value_26.encode('utf-16-le')
                                            def value_28(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_29 = value_28(value_27)
                                            local_t2p_l14224_23a0b55f35_29 = _roots.bind(_Cell(value_29))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_31 = _roots.keep(local_t2p_l14224_23a0b55f35_29)
                                        value_32 = value_31
                                    local_t2p_l14225_e536bb3e14_32 = _roots.bind(_Cell(value_32))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_34 = _Vector([], 0)
                                            local_t2p_l14226_fa432abc30_34 = _roots.bind(_Cell(value_34))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = _roots.keep(local_t2p_l14226_fa432abc30_34)
                                        value_37 = value_36
                                    local_t2p_l14227_fb72a66085_37 = _roots.bind(_Cell(value_37))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l14228_681e0a70a2_38 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l14229_de132086eb_39 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_41 = local_t2p_l14229_de132086eb_39
                                                value_42 = local_t2p_l14225_e536bb3e14_32.get()
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                value_44 = len(value_43.cells)
                                                value_45 = int(value_44) & ((1 << 64) - 1)
                                                value_46 = float(value_45)
                                                value_47 = value_41 <= value_46
                                                value_48 = value_47
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_48:
                                                break
                                            try:
                                                def value_49():
                                                    nonlocal local_t2p_l14223_8aad30726a_1, local_t2p_l14228_681e0a70a2_38, local_t2p_l14229_de132086eb_39
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l14229_de132086eb_39
                                                        value_51 = local_t2p_l14225_e536bb3e14_32.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        if value_51 is None:
                                                            raise PortableFault(1, None)
                                                        value_52 = value_51.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = len(value_52.cells)
                                                        value_54 = int(value_53) & ((1 << 64) - 1)
                                                        value_55 = float(value_54)
                                                        value_56 = value_50 < value_55
                                                        value_57 = value_56
                                                        if value_56:
                                                            value_58 = local_t2p_l14225_e536bb3e14_32.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = local_t2p_l14229_de132086eb_39
                                                            value_61 = value_60
                                                            if math.isnan(value_61):
                                                                value_61 = 0
                                                            elif math.isinf(value_61):
                                                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                            else:
                                                                value_61 = int(value_61)
                                                            value_62 = int(value_61) & ((1 << 64) - 1)
                                                            if value_62 < 0 or value_62 >= len(value_59.cells):
                                                                raise PortableFault(1, None)
                                                            value_63 = value_59.cells[value_62].get()
                                                            value_64 = value_63 != 32.0
                                                            value_57 = value_64
                                                        if value_57:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l14227_fb72a66085_37.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l14225_e536bb3e14_32.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l14228_681e0a70a2_38
                                                        value_70 = value_69
                                                        if math.isnan(value_70):
                                                            value_70 = 0
                                                        elif math.isinf(value_70):
                                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                                        else:
                                                            value_70 = int(value_70)
                                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                                        value_72 = local_t2p_l14229_de132086eb_39
                                                        value_73 = value_72
                                                        if math.isnan(value_73):
                                                            value_73 = 0
                                                        elif math.isinf(value_73):
                                                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                        else:
                                                            value_73 = int(value_73)
                                                        value_74 = int(value_73) & ((1 << 64) - 1)
                                                        if value_71 < 0 or value_74 < value_71 or value_74 > len(value_68.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_75 = _roots.keep(bytearray())
                                                        for value_76 in range(value_71, value_74):
                                                            value_77 = _roots.keep(value_68.cells[value_76].get())
                                                            if not (0 <= value_77 <= 65535) or int(value_77) != value_77:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_78 = int(value_77)
                                                            value_75.append(value_78 & 255)
                                                            value_75.append(value_78 >> 8)
                                                        try:
                                                            value_79 = value_75.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_66, value_82)
                                                    try:
                                                        value_84 = local_t2p_l14229_de132086eb_39
                                                        value_85 = value_84 + 1.0
                                                        local_t2p_l14228_681e0a70a2_38 = value_85
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_49()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l14223_8aad30726a_1, local_t2p_l14228_681e0a70a2_38, local_t2p_l14229_de132086eb_39
                                                    try:
                                                        value_87 = local_t2p_l14229_de132086eb_39
                                                        value_88 = value_87 + 1.0
                                                        local_t2p_l14229_de132086eb_39 = value_88
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_86()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l14227_fb72a66085_37.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    _roots.operands[0].append(value_91)
                                    return value_91
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_92 = local_t2p_l14223_8aad30726a_1
                                value_93 = value_92 + 2.0
                                local_t2p_l14223_8aad30726a_1 = value_93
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
                value_94 = local_t2p_l14222_1be8972f82_0.get()
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, value_95)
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

_linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e = False
def fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e(state, local_t2p_l14254_3936644823_0):
    "Generated function: fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e"
    global _linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e, unit_4f482208d373, unit_74a9ef478e7d, unit_8464c6923070, unit_9770eb13ba5c, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e = True
    with state._heap.frame(state, (local_t2p_l14254_3936644823_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l14254_3936644823_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l14254_3936644823_0.get()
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
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14254_3936644823_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615(state, value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l14254_3936644823_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l14255_af0e04c60d_20 = value_20
                _roots.scopes[-1].append(local_t2p_l14255_af0e04c60d_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l14255_af0e04c60d_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_26 > 0.0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l14255_af0e04c60d_20
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_29, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l14254_3936644823_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_35)
                local_t2p_l14256_e43d9cca4a_36 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l14256_e43d9cca4a_36
                value_39 = value_38 >= 49.0
                value_40 = value_39
                if value_39:
                    value_41 = local_t2p_l14256_e43d9cca4a_36
                    value_42 = value_41 <= 57.0
                    value_40 = value_42
                if value_40:
                    try:
                        value_43 = local_t2p_l14254_3936644823_0.get()
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                        local_t2p_l14257_bfaa58ff8e_45 = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_4f482208d373.fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, value_48)
                        local_t2p_l14258_2b79217a14_49 = value_49
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_51 = local_t2p_l14258_2b79217a14_49
                        value_52 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = (value_53._fields[8].get() if value_53._addressed & (1 << 8) else value_53._fields[8])
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = len(value_55.cells)
                        value_57 = int(value_56) & ((1 << 64) - 1)
                        value_58 = float(value_57)
                        value_59 = value_51 < value_58
                        if value_59:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_60 = local_t2p_l14254_3936644823_0.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
                                        if value_62:
                                            value_63 = 18.0
                                        else:
                                            value_63 = 10.0
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = local_t2p_l14258_2b79217a14_49
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _roots.keep(_Vector([value_64, value_66], 2))
                                        local_t2p_l14259_ca7633a61d_67 = _roots.bind(_Cell(value_67))
                                    value_69 = _roots.keep(local_t2p_l14259_ca7633a61d_67)
                                    value_70 = value_69
                                _roots.operands[0].append(value_70)
                                return value_70
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_71 = None
                        try:
                            value_73 = local_t2p_l14254_3936644823_0.get()
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_72 = value_74
                        except PortableFault as value_75:
                            value_71 = value_75
                            value_72 = None
                        value_76 = local_t2p_l14257_bfaa58ff8e_45
                        if value_71 is not None:
                            raise value_71
                        value_72._cell(1).value = value_76
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_77)
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                        if value_79:
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l14254_3936644823_0.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_81, value_82)
                                _stmt_stack[-1].append(value_83)
                                _roots.operands[0].append(value_83)
                                return value_83
                            except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_84 = local_t2p_l14256_e43d9cca4a_36
                value_85 = value_84 == 107.0
                value_86 = value_85
                if value_85:
                    value_87 = local_t2p_l14254_3936644823_0.get()
                    _stmt_stack[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hasNames_25824____7873aeebf6(state, value_88)
                    value_86 = value_89
                if value_86:
                    try:
                        value_90 = None
                        try:
                            value_92 = local_t2p_l14254_3936644823_0.get()
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92.get()
                            value_91 = value_93
                        except PortableFault as value_94:
                            value_90 = value_94
                            value_91 = None
                        value_95 = local_t2p_l14254_3936644823_0.get()
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                        value_98 = value_97 + 1.0
                        if value_90 is not None:
                            raise value_90
                        value_91._cell(1).value = value_98
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(60.0)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_100, value_101)
                        value_103 = not (value_102)
                        if value_103:
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l14254_3936644823_0.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell("Invalid named reference")
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_105, value_106)
                                _stmt_stack[-1].append(value_107)
                                _roots.operands[0].append(value_107)
                                return value_107
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = local_t2p_l14254_3936644823_0.get()
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108.get()
                        value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                        local_t2p_l14260_1814feb3be_110 = value_110
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_112 = local_t2p_l14254_3936644823_0.get()
                                if value_112 is None:
                                    raise PortableFault(1, None)
                                value_113 = value_112.get()
                                value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                                value_115 = local_t2p_l14254_3936644823_0.get()
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                value_117 = (value_116._fields[0].get() if value_116._addressed & (1 << 0) else value_116._fields[0])
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117.get()
                                value_119 = len(value_118.cells)
                                value_120 = int(value_119) & ((1 << 64) - 1)
                                value_121 = float(value_120)
                                value_122 = value_114 < value_121
                                value_123 = value_122
                                if value_122:
                                    value_124 = local_t2p_l14254_3936644823_0.get()
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    value_126 = (value_125._fields[0].get() if value_125._addressed & (1 << 0) else value_125._fields[0])
                                    if value_126 is None:
                                        raise PortableFault(1, None)
                                    value_127 = value_126.get()
                                    value_128 = local_t2p_l14254_3936644823_0.get()
                                    if value_128 is None:
                                        raise PortableFault(1, None)
                                    value_129 = value_128.get()
                                    value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                                    value_131 = value_130
                                    if math.isnan(value_131):
                                        value_131 = 0
                                    elif math.isinf(value_131):
                                        value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                                    else:
                                        value_131 = int(value_131)
                                    value_132 = int(value_131) & ((1 << 64) - 1)
                                    if value_132 < 0 or value_132 >= len(value_127.cells):
                                        raise PortableFault(1, None)
                                    value_133 = value_127.cells[value_132].get()
                                    value_134 = value_133 != 62.0
                                    value_123 = value_134
                                value_135 = value_123
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_135:
                                break
                            try:
                                try:
                                    value_136 = None
                                    try:
                                        value_138 = local_t2p_l14254_3936644823_0.get()
                                        if value_138 is None:
                                            raise PortableFault(1, None)
                                        value_139 = value_138.get()
                                        value_137 = value_139
                                    except PortableFault as value_140:
                                        value_136 = value_140
                                        value_137 = None
                                    value_141 = local_t2p_l14254_3936644823_0.get()
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    value_143 = (value_142._fields[1].get() if value_142._addressed & (1 << 1) else value_142._fields[1])
                                    value_144 = value_143 + 1.0
                                    if value_136 is not None:
                                        raise value_136
                                    value_137._cell(1).value = value_144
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
                        value_145 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l14260_1814feb3be_110
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_149)
                        if value_149 is None:
                            raise PortableFault(1, None)
                        value_150 = value_149.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = (value_150._fields[1].get() if value_150._addressed & (1 << 1) else value_150._fields[1])
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052(state, value_146, value_148, value_152)
                        local_t2p_l14261_108e05bb8a_153 = value_153
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_155 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(62.0)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_156, value_157)
                        value_159 = not (value_158)
                        if value_159:
                            _stmt_stack.append([])
                            try:
                                value_160 = local_t2p_l14254_3936644823_0.get()
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell("Invalid named reference")
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_161, value_162)
                                _stmt_stack[-1].append(value_163)
                                _roots.operands[0].append(value_163)
                                return value_163
                            except (_Return, _Thrown) as _stmt_error:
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
                        try:
                            local_t2p_l14262_8235b65fff_163 = 1.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_165 = local_t2p_l14262_8235b65fff_163
                                    value_166 = local_t2p_l14254_3936644823_0.get()
                                    if value_166 is None:
                                        raise PortableFault(1, None)
                                    value_167 = value_166.get()
                                    value_168 = (value_167._fields[8].get() if value_167._addressed & (1 << 8) else value_167._fields[8])
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168.get()
                                    value_170 = len(value_169.cells)
                                    value_171 = int(value_170) & ((1 << 64) - 1)
                                    value_172 = float(value_171)
                                    value_173 = value_165 < value_172
                                    value_174 = value_173
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_174:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_175 = local_t2p_l14254_3936644823_0.get()
                                        _stmt_stack[-1].append(value_175)
                                        if value_175 is None:
                                            raise PortableFault(1, None)
                                        value_176 = value_175.get()
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = (value_176._fields[8].get() if value_176._addressed & (1 << 8) else value_176._fields[8])
                                        _stmt_stack[-1].append(value_177)
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = local_t2p_l14262_8235b65fff_163
                                        value_180 = value_179
                                        if math.isnan(value_180):
                                            value_180 = 0
                                        elif math.isinf(value_180):
                                            value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                                        else:
                                            value_180 = int(value_180)
                                        value_181 = int(value_180) & ((1 << 64) - 1)
                                        if value_181 < 0 or value_181 >= len(value_178.cells):
                                            raise PortableFault(1, None)
                                        value_182 = value_178.cells[value_181].get()
                                        value_183 = local_t2p_l14261_108e05bb8a_153
                                        value_184 = value_182 == value_183
                                        if value_184:
                                            def value_185():
                                                nonlocal local_t2p_l14256_e43d9cca4a_36, local_t2p_l14260_1814feb3be_110, local_t2p_l14261_108e05bb8a_153, local_t2p_l14262_8235b65fff_163
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_186 = local_t2p_l14254_3936644823_0.get()
                                                            _stmt_stack[-1].append(value_186)
                                                            if value_186 is None:
                                                                raise PortableFault(1, None)
                                                            value_187 = value_186.get()
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = (value_187._fields[4].get() if value_187._addressed & (1 << 4) else value_187._fields[4])
                                                            if value_188:
                                                                value_189 = 18.0
                                                            else:
                                                                value_189 = 10.0
                                                            value_190 = _Cell(value_189)
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = local_t2p_l14262_8235b65fff_163
                                                            value_192 = _Cell(value_191)
                                                            _stmt_stack[-1].append(value_192)
                                                            value_193 = _roots.keep(_Vector([value_190, value_192], 2))
                                                            local_t2p_l14263_0d90ece8c4_193 = _roots.bind(_Cell(value_193))
                                                        value_195 = _roots.keep(local_t2p_l14263_0d90ece8c4_193)
                                                        value_196 = value_195
                                                    _roots.operands[0].append(value_196)
                                                    return (value_196,)
                                            _forwarded = value_185()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_197 = local_t2p_l14262_8235b65fff_163
                                        value_198 = value_197 + 1.0
                                        local_t2p_l14262_8235b65fff_163 = value_198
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
                        value_199 = local_t2p_l14254_3936644823_0.get()
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell("Invalid named capture referenced")
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_200, value_201)
                        _stmt_stack[-1].append(value_202)
                        _roots.operands[0].append(value_202)
                        return value_202
                    except (_Return, _Thrown) as _stmt_error:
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
                value_203 = local_t2p_l14254_3936644823_0.get()
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = local_t2p_l14254_3936644823_0.get()
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(False)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6(state, value_206, value_207)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, value_204, value_209)
                _stmt_stack[-1].append(value_210)
                _roots.operands[0].append(value_210)
                return value_210
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859(state, local_t2p_l14384_1f900c2126_0, local_t2p_l14385_6e79054024_1, local_t2p_l14386_3f1964fc6a_2, local_t2p_l14387_4cc7136a8e_3) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859"
    with state._heap.frame(state, (local_t2p_l14384_1f900c2126_0, local_t2p_l14385_6e79054024_1, local_t2p_l14386_3f1964fc6a_2, local_t2p_l14387_4cc7136a8e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l14388_830f1229bf_4 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = local_t2p_l14386_3f1964fc6a_2.get()
                local_t2p_l14389_b55f471bf9_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_8 = local_t2p_l14388_830f1229bf_4
                        value_9 = local_t2p_l14389_b55f471bf9_6
                        value_10 = value_8 < value_9
                        value_11 = value_10
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_11:
                        break
                    try:
                        try:
                            value_12 = local_t2p_l14388_830f1229bf_4
                            value_13 = local_t2p_l14389_b55f471bf9_6
                            value_14 = local_t2p_l14388_830f1229bf_4
                            value_15 = value_13 - value_14
                            value_16 = local_t2p_l14389_b55f471bf9_6
                            value_17 = local_t2p_l14388_830f1229bf_4
                            value_18 = value_16 - value_17
                            if 2.0 == 0.0:
                                value_19 = float('nan')
                            else:
                                try:
                                    value_19 = math.fmod(value_18, 2.0)
                                except ValueError:
                                    value_19 = float('nan')
                            value_20 = value_15 - value_19
                            if 2.0 == 0.0:
                                value_21 = float('nan') if value_20 == 0.0 or math.isnan(value_20) else math.copysign(float('inf'), value_20 * math.copysign(1.0, 2.0))
                            else:
                                value_21 = value_20 / 2.0
                            value_22 = value_12 + value_21
                            local_t2p_l14390_77023c189c_22 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l14387_4cc7136a8e_3.get()
                            value_25 = local_t2p_l14384_1f900c2126_0.get()
                            _stmt_stack[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l14385_6e79054024_1.get()
                            value_28 = value_27 + 3.0
                            value_29 = local_t2p_l14390_77023c189c_22
                            value_30 = 2.0 * value_29
                            value_31 = value_28 + value_30
                            value_32 = value_31
                            if math.isnan(value_32):
                                value_32 = 0
                            elif math.isinf(value_32):
                                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                            else:
                                value_32 = int(value_32)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            if value_33 < 0 or value_33 >= len(value_26.cells):
                                raise PortableFault(1, None)
                            value_34 = value_26.cells[value_33].get()
                            value_35 = value_24 < value_34
                            if value_35:
                                try:
                                    value_36 = local_t2p_l14390_77023c189c_22
                                    local_t2p_l14389_b55f471bf9_6 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l14387_4cc7136a8e_3.get()
                                    value_38 = local_t2p_l14384_1f900c2126_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l14385_6e79054024_1.get()
                                    value_41 = value_40 + 4.0
                                    value_42 = local_t2p_l14390_77023c189c_22
                                    value_43 = 2.0 * value_42
                                    value_44 = value_41 + value_43
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_39.cells[value_46].get()
                                    value_48 = value_37 > value_47
                                    if value_48:
                                        def value_49():
                                            nonlocal local_t2p_l14388_830f1229bf_4, local_t2p_l14389_b55f471bf9_6, local_t2p_l14390_77023c189c_22
                                            try:
                                                value_50 = local_t2p_l14390_77023c189c_22
                                                value_51 = value_50 + 1.0
                                                local_t2p_l14388_830f1229bf_4 = value_51
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_49()
                                    else:
                                        def value_52():
                                            nonlocal local_t2p_l14388_830f1229bf_4, local_t2p_l14389_b55f471bf9_6, local_t2p_l14390_77023c189c_22
                                            with _roots.heap.statement_context:
                                                raise _Return(True)
                                        value_52()
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf = False
def fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf, unit_232313f05355, unit_5a6dc32cde16, unit_881de94e997a, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf = True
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
                value_3 = _Cell("matchAll")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.matchAll]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_2, value_5, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e = False
def fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e = False
def fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd = False
def fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674 = False
def fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e = False
def fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_14d6087381 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_14d6087381(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_14d6087381"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_14d6087381, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_14d6087381:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_14d6087381 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_efc399a19347.fn_t2p_rt_regexp_ts_compiledPrograms_2143___d75e4bf98c(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1ddc1e38e0 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1ddc1e38e0(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1ddc1e38e0"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1ddc1e38e0, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1ddc1e38e0:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1ddc1e38e0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_68632_done___in_53f57f81fd(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6566be86c7 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6566be86c7(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6566be86c7"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6566be86c7, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6566be86c7:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6566be86c7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc(state)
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
