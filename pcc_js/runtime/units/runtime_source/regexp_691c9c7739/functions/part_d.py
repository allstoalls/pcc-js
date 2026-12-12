# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7 = False
def fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7(state, local_t2p_l7573_d62cbf3836_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7"
    global _linked_fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7 = True
    with state._heap.frame(state, (local_t2p_l7573_d62cbf3836_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7573_d62cbf3836_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l7573_d62cbf3836_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l7574_f5e69e5a94_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l7574_f5e69e5a94_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l7574_f5e69e5a94_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 22
                            if value_14:
                                try:
                                    value_15 = local_t2p_l7574_f5e69e5a94_9
                                    if value_15.tag != 22:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.cells[0].get()
                                    return value_16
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
                value_17 = _Cell("RegExp.prototype.source getter called on non-RegExp object")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_17)
                _stmt_stack[-1].append(value_18)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_regexp_ts_flagsOf_34991____8bf1482002(state, local_t2p_l7586_ecb1c87253_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_flagsOf_34991____8bf1482002"
    with state._heap.frame(state, (local_t2p_l7586_ecb1c87253_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7586_ecb1c87253_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l7586_ecb1c87253_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l7587_67abdcb9f0_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l7587_67abdcb9f0_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l7587_67abdcb9f0_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 22
                            if value_14:
                                try:
                                    value_15 = local_t2p_l7587_67abdcb9f0_9
                                    if value_15.tag != 22:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.cells[1].get()
                                    return value_16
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

_linked_fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f = False
def fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f(state, local_t2p_l7802_a4b7ffe4bb_0, local_t2p_l7803_a2a97b6307_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f"
    global _linked_fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_efc399a19347, unit_f27a6b9cd6f7, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f = True
    with state._heap.frame(state, (local_t2p_l7802_a4b7ffe4bb_0, local_t2p_l7803_a2a97b6307_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7803_a2a97b6307_1.get()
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
                    value_10 = local_t2p_l7803_a2a97b6307_1.get()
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
                local_t2p_l7804_15149e1fa1_16 = value_9
                _roots.scopes[-1].append(local_t2p_l7804_15149e1fa1_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l7804_15149e1fa1_16
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsIsRegExp_112027____38e083f74e(state, value_20)
                local_t2p_l7805_1fc4f28141_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l7805_1fc4f28141_21
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l7803_a2a97b6307_1.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = len(value_26.cells)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_29 < 2.0
                    value_31 = value_30
                    if not value_30:
                        value_32 = local_t2p_l7803_a2a97b6307_1.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = 1.0
                        if math.isnan(value_34):
                            value_34 = 0
                        elif math.isinf(value_34):
                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                        else:
                            value_34 = int(value_34)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        if value_35 < 0 or value_35 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_36 = value_33.cells[value_35].get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                        value_38 = value_37 == 0
                        value_31 = value_38
                    value_24 = value_31
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l7804_15149e1fa1_16
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell("constructor")
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2(state)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _storage._equal_37f69ecb266d05(value_43, value_44)
                        if value_45:
                            try:
                                value_46 = local_t2p_l7804_15149e1fa1_16
                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                _roots.operands[0].append(value_47)
                                return value_47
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
                value_48 = local_t2p_l7803_a2a97b6307_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7805_1fc4f28141_21
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_efc399a19347.fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528(state, value_49, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57055____8c6256d14e = False
def fn_t2p_rt_regexp_ts_t2p_top_57055____8c6256d14e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57055____8c6256d14e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57055____8c6256d14e, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57055____8c6256d14e:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57055____8c6256d14e = True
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
                value_3 = _Cell("unicodeSets")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get unicodeSets")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("v")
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_58156____fb69c11966 = False
def fn_t2p_rt_regexp_ts_t2p_top_58156____fb69c11966(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_58156____fb69c11966"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_58156____fb69c11966, unit_5a6dc32cde16, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_58156____fb69c11966:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_58156____fb69c11966 = True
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
                value_3 = _Cell("RegExp.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79 = False
def fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79(state, local_t2p_l7810_96dcddffd0_0, local_t2p_l7811_1b3acb755b_1, local_t2p_l7812_6244c79f60_2):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79"
    global _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79, unit_51fda80c043a, unit_5229676a188f, unit_8bbb157562b1, unit_9770eb13ba5c, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_43857____6973533d79 = True
    with state._heap.frame(state, (local_t2p_l7810_96dcddffd0_0, local_t2p_l7811_1b3acb755b_1, local_t2p_l7812_6244c79f60_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7810_96dcddffd0_0.get()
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
                        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_7)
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
                value_9 = local_t2p_l7810_96dcddffd0_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208(state, value_13, value_14)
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
                    value_18 = local_t2p_l7810_96dcddffd0_0.get()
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
                                    value_25 = local_t2p_l7810_96dcddffd0_0.get()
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
                                value_28 = local_t2p_l7810_96dcddffd0_0.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                _stmt_stack[-1].append(value_30)
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l7810_96dcddffd0_0.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_efc399a19347.fn_t2p_rt_regexp_ts_exec_39337____242a6161bb(state, value_32, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l7813_459bf154c0_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l7813_459bf154c0_37)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_39 = local_t2p_l7813_459bf154c0_37
                                value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                                value_41 = value_40 == 1
                                if value_41:
                                    _stmt_stack.append([])
                                    try:
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(True)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208(state, value_43, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        raise _Return(value_45)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_46 = local_t2p_l7810_96dcddffd0_0.get()
                                _stmt_stack[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l7813_459bf154c0_37
                                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375(state, value_51)
                                        value_53 = value_52 == ""
                                        if value_53:
                                            def value_54():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_55 = local_t2p_l7810_96dcddffd0_0.get()
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                                                value_58 = value_57.encode('utf-16-le')
                                                                def value_59(raw):
                                                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                value_60 = value_59(value_58)
                                                                local_t2p_l7814_4765fa51c2_60 = _roots.bind(_Cell(value_60))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_62 = _roots.keep(local_t2p_l7814_4765fa51c2_60)
                                                            value_63 = value_62
                                                        local_t2p_l7815_dc36e2673d_63 = value_63
                                                        _roots.scopes[-1].append(local_t2p_l7815_dc36e2673d_63)
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l7810_96dcddffd0_0.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        if value_65 is None:
                                                            raise PortableFault(1, None)
                                                        value_66 = value_65.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell("lastIndex")
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = local_t2p_l7815_dc36e2673d_63
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = local_t2p_l7810_96dcddffd0_0.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        if value_73 is None:
                                                            raise PortableFault(1, None)
                                                        value_74 = value_73.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _Cell("lastIndex")
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_77, value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_80)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = local_t2p_l7810_96dcddffd0_0.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        if value_83 is None:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = (value_84._fields[3].get() if value_84._addressed & (1 << 3) else value_84._fields[3])
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_5229676a188f.fn_t2p_rt_regexp_ts_advance_40919____fdad6bc0e0(state, value_72, value_82, value_86)
                                                        value_88 = value_87
                                                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_88,))
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_69, value_70, value_90)
                                            value_54()
                                        else:
                                            pass
                                    try:
                                        value_92 = None
                                        try:
                                            value_94 = local_t2p_l7810_96dcddffd0_0.get()
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_93 = value_95
                                        except PortableFault as value_96:
                                            value_92 = value_96
                                            value_93 = None
                                        if value_92 is not None:
                                            raise value_92
                                        value_93._cell(4).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l7813_459bf154c0_37
                                value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(False)
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208(state, value_99, value_100)
                                _stmt_stack[-1].append(value_101)
                                raise _Return(value_101)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_102 = None
                                try:
                                    value_104 = local_t2p_l7810_96dcddffd0_0.get()
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.get()
                                    value_103 = value_105
                                except PortableFault as value_106:
                                    value_102 = value_106
                                    value_103 = None
                                if value_102 is not None:
                                    raise value_102
                                value_103._cell(5).value = False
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

_linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_ea024de88c = False
def fn_t2p_rt_regexp_ts_regExpIteratorPrototype_ea024de88c(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpIteratorPrototype_ea024de88c"
    global _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_ea024de88c, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_ea024de88c:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_ea024de88c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56141_done___in_d538190036 = False
def fn_t2p_rt_regexp_ts_t2p_top_56141_done___in_d538190036(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56141_done___in_d538190036"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56141_done___in_d538190036, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56141_done___in_d538190036:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56141_done___in_d538190036 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_56141____8dfeb213d4(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56663_done___in_dd383451c0 = False
def fn_t2p_rt_regexp_ts_t2p_top_56663_done___in_dd383451c0(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56663_done___in_dd383451c0"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56663_done___in_dd383451c0, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56663_done___in_dd383451c0:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56663_done___in_dd383451c0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_56663____2534307f15(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57308_done___in_ef22b9bc42 = False
def fn_t2p_rt_regexp_ts_t2p_top_57308_done___in_ef22b9bc42(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57308_done___in_ef22b9bc42"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57308_done___in_ef22b9bc42, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57308_done___in_ef22b9bc42:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57308_done___in_ef22b9bc42 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_57308____05806cd6b5(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57443_done___in_1f60604068 = False
def fn_t2p_rt_regexp_ts_t2p_top_57443_done___in_1f60604068(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57443_done___in_1f60604068"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57443_done___in_1f60604068, unit_74a9ef478e7d
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57443_done___in_1f60604068:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57443_done___in_1f60604068 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_top_57443____0ca6521729(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1612aa2912 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1612aa2912(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1612aa2912"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1612aa2912, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1612aa2912:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1612aa2912 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpGlobalCache_1524__e1586011ff(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_304309c4ea = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_304309c4ea(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_304309c4ea"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_304309c4ea, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_304309c4ea:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_304309c4ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_compiledSources_1873____39f0753ce4(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_829539ea83 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_829539ea83(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_829539ea83"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_829539ea83, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_829539ea83:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_829539ea83 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_56792_done___in_5cbdb98a8f(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4f4ae518f6 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4f4ae518f6(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4f4ae518f6"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4f4ae518f6, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4f4ae518f6:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_4f4ae518f6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_58156_done___in_c9581b8829(state)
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
