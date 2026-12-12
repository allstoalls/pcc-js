# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb = False
def fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb"
    global _linked_fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb = True
    with state._heap.frame(state, (local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l636_6650c94c34_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l637_47b830c661_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(3).value = value_8
                value_4._string_slots = None
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l636_6650c94c34_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa._empty_0
                if value_9 is not None:
                    raise value_9
                value_10._cell(4).value = _storage._store_8c7fb0d0e310fd(value_10._cell(4).value, value_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776 = False
def fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state):
    "Generated function: fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776"
    global _linked_fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277 = False
def fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277(state, local_t2p_l780_fbfd6948bc_0, local_t2p_l781_c47e86511d_1, local_t2p_l782_9fb05ece17_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277"
    global _linked_fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277 = True
    with state._heap.frame(state, (local_t2p_l780_fbfd6948bc_0, local_t2p_l781_c47e86511d_1, local_t2p_l782_9fb05ece17_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l780_fbfd6948bc_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l781_c47e86511d_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_argumentAlias_25201____da00df1f7d(state, value_5, value_7)
                local_t2p_l783_2669cbf378_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l780_fbfd6948bc_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = _storage._copy_798546d244897c(value_12, False)
                local_t2p_l784_c1f4f6aa18_13 = value_13
                _roots.scopes[-1].append(local_t2p_l784_c1f4f6aa18_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l783_2669cbf378_8
                value_16 = value_15 >= 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l784_c1f4f6aa18_13
                    value_20 = _storage._read_tag_798546d244897c(value_18, _stmt_stack[-1])
                    value_21 = value_20 == 31
                    value_17 = value_21
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l784_c1f4f6aa18_13
                        if value_22.tag != 31:
                            raise PortableFault(1, None)
                        value_23 = value_22.cells[0].get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l783_2669cbf378_8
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
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l782_9fb05ece17_2.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_33 = value_30.invoke(value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsGet_34262____cd33998a50 = False
def fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, local_t2p_l862_a313879781_0, local_t2p_l863_185c50f04b_1):
    "Generated function: fn_t2p_rt_core_ts_jsGet_34262____cd33998a50"
    global _linked_fn_t2p_rt_core_ts_jsGet_34262____cd33998a50, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsGet_34262____cd33998a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsGet_34262____cd33998a50 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.own_data(local_t2p_l862_a313879781_0.get(), local_t2p_l863_185c50f04b_1, string=True)
            if _value is not None:
                _result = _storage._copy_37f69ecb266d05(_value, False)
                state._heap.poll((state, local_t2p_l862_a313879781_0, local_t2p_l863_185c50f04b_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l862_a313879781_0, local_t2p_l863_185c50f04b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l862_a313879781_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l862_a313879781_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l863_185c50f04b_1.get()
                        value_10 = value_9
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l862_a313879781_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_8, value_12, value_15)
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
                value_17 = local_t2p_l862_a313879781_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l863_185c50f04b_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsArraySetLength_48824____0ec720b4ec = False
def fn_t2p_rt_core_ts_jsArraySetLength_48824____0ec720b4ec(state, local_t2p_l945_8ae1cd3c16_0, local_t2p_l946_98d75d0a2a_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArraySetLength_48824____0ec720b4ec"
    global _linked_fn_t2p_rt_core_ts_jsArraySetLength_48824____0ec720b4ec, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsArraySetLength_48824____0ec720b4ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsArraySetLength_48824____0ec720b4ec = True
    with state._heap.frame(state, (local_t2p_l945_8ae1cd3c16_0, local_t2p_l946_98d75d0a2a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l945_8ae1cd3c16_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l946_98d75d0a2a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb(state, value_5, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayDefineLength_49755___126691a9c7 = False
def fn_t2p_rt_core_ts_arrayDefineLength_49755___126691a9c7(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3, local_t2p_l959_2bb5b029e5_4, local_t2p_l960_822107ecc4_5, local_t2p_l961_2d46d8b4ae_6, local_t2p_l962_0bd80b9ec5_7):
    "Generated function: fn_t2p_rt_core_ts_arrayDefineLength_49755___126691a9c7"
    global _linked_fn_t2p_rt_core_ts_arrayDefineLength_49755___126691a9c7, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayDefineLength_49755___126691a9c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayDefineLength_49755___126691a9c7 = True
    with state._heap.frame(state, (local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3, local_t2p_l959_2bb5b029e5_4, local_t2p_l960_822107ecc4_5, local_t2p_l961_2d46d8b4ae_6, local_t2p_l962_0bd80b9ec5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l955_ed4038ec66_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 6
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l955_ed4038ec66_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 6:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                    _stmt_stack[-1].append(value_16)
                    value_18 = _storage._read_tag_798546d244897c(value_16, _stmt_stack[-1])
                    value_19 = value_18 != 3
                    value_12 = value_19
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("t2p: missing array length descriptor")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l955_ed4038ec66_0.get()
                if value_22.tag != 6:
                    raise PortableFault(1, None)
                value_23 = value_22._read(0)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                if value_25.tag != 3:
                    raise PortableFault(1, None)
                value_26 = value_25.cells[2].get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                local_t2p_l963_56f6105e34_28 = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l956_b36f784e82_1.get()
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l957_c869e195b8_2.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, value_33)
                        local_t2p_l963_56f6105e34_28 = value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_35 = local_t2p_l963_56f6105e34_28
                        value_36 = local_t2p_l957_c869e195b8_2.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_38)
                        value_40 = value_35 != value_39
                        if value_40:
                            _stmt_stack.append([])
                            try:
                                value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("Invalid array length")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_45)
                                _stmt_stack[-1].append(value_46)
                                _roots.operands[0].append(value_46)
                                return value_46
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_47 = local_t2p_l955_ed4038ec66_0.get()
                if value_47.tag != 6:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = (value_49._fields[5].get() if value_49._addressed & (1 << 5) else value_49._fields[5])
                if value_50.tag != 3:
                    raise PortableFault(1, None)
                value_51 = value_50.cells[2].get()
                local_t2p_l964_7a71a6f838_51 = value_51
                _roots.scopes[-1].append(local_t2p_l964_7a71a6f838_51)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l962_0bd80b9ec5_7.get()
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l960_822107ecc4_5.get()
                    value_54 = value_55
                value_56 = value_54
                if not value_54:
                    value_57 = local_t2p_l961_2d46d8b4ae_6.get()
                    value_56 = value_57
                value_58 = value_56
                if not value_56:
                    value_59 = local_t2p_l964_7a71a6f838_51
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    _stmt_stack[-1].append(value_60)
                    value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                    value_62 = not (value_61)
                    value_63 = value_62
                    if value_62:
                        value_64 = local_t2p_l958_98f1915cd5_3.get()
                        value_65 = value_64
                        if value_64:
                            value_66 = local_t2p_l959_2bb5b029e5_4.get()
                            value_65 = value_66
                        value_67 = value_65
                        if not value_65:
                            value_68 = local_t2p_l956_b36f784e82_1.get()
                            value_69 = value_68
                            if value_68:
                                value_70 = local_t2p_l963_56f6105e34_28
                                value_71 = local_t2p_l964_7a71a6f838_51
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                                value_74 = value_70 != value_73
                                value_69 = value_74
                            value_67 = value_69
                        value_63 = value_67
                    value_58 = value_63
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_75 = _Cell("Cannot redefine property: length")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_75)
                        _stmt_stack[-1].append(value_76)
                        _roots.operands[0].append(value_76)
                        return value_76
                    except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l956_b36f784e82_1.get()
                if value_77:
                    value_79 = local_t2p_l955_ed4038ec66_0.get()
                    _stmt_stack[-1].append(value_79)
                    if value_79.tag != 6:
                        raise PortableFault(1, None)
                    value_80 = value_79._read(0)
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l963_56f6105e34_28
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3(state, value_81, value_83)
                    value_78 = value_84
                else:
                    value_85 = -(1.0)
                    value_78 = value_85
                local_t2p_l965_1be1a4cd78_85 = value_78
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l958_98f1915cd5_3.get()
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l959_2bb5b029e5_4.get()
                    value_90 = not (value_89)
                    value_88 = value_90
                if value_88:
                    try:
                        value_91 = None
                        try:
                            value_93 = local_t2p_l964_7a71a6f838_51
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            value_92 = value_94
                        except PortableFault as value_95:
                            value_91 = value_95
                            value_92 = None
                        if value_91 is not None:
                            raise value_91
                        value_92._cell(4).value = False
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
                value_96 = local_t2p_l965_1be1a4cd78_85
                value_97 = value_96 >= 0.0
                if value_97:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_98 = local_t2p_l965_1be1a4cd78_85
                                local_t2p_l966_8e3c83d514_98 = value_98
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_100 = local_t2p_l966_8e3c83d514_98
                            value_101 = value_100 == 0.0
                            if value_101:
                                value_102 = "0"
                            else:
                                value_103 = local_t2p_l966_8e3c83d514_98
                                value_104 = _roots.keep(_t2p_float_text(value_103, 64, "Decimal"))
                                value_102 = value_104
                            value_105 = _roots.keep(value_102)
                        value_106 = "Cannot delete property '" + value_105
                        value_107 = value_106 + "' of [object Array]"
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_108)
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l955_ed4038ec66_0.get()
                value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                _roots.operands[0].append(value_111)
                return value_111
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

_linked_fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571 = False
def fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1, local_t2p_l1026_e9986fd524_2, local_t2p_l1027_13f322c0dc_3, local_t2p_l1028_479a90378c_4, local_t2p_l1029_2426763fb3_5):
    "Generated function: fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571"
    global _linked_fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571 = True
    with state._heap.frame(state, (local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1, local_t2p_l1026_e9986fd524_2, local_t2p_l1027_13f322c0dc_3, local_t2p_l1028_479a90378c_4, local_t2p_l1029_2426763fb3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1024_b77f686448_0.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1029_2426763fb3_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1027_13f322c0dc_3.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1026_e9986fd524_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(5, [value_12, value_14, value_16, value_18])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_10, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = value_21
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_22,))
                _stmt_stack[-1].append(value_23)
                local_t2p_l1030_27ce635381_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1030_27ce635381_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l1030_27ce635381_23
                if value_25.tag != 6:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1024_b77f686448_0.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1025_d9659c70bd_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_27, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l1027_13f322c0dc_3.get()
                if value_33:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l1031_6529ea265b_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_34)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_36 = local_t2p_l1031_6529ea265b_34
                            value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                            value_38 = value_37 == 6
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l1031_6529ea265b_34
                                    if value_39.tag != 6:
                                        raise PortableFault(1, None)
                                    value_40 = value_39._read(0)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l1030_27ce635381_23
                                    value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(True)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(True)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_41, value_42, value_45, value_46, value_47, value_48)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_50 = local_t2p_l1030_27ce635381_23
                            if value_50.tag != 6:
                                raise PortableFault(1, None)
                            value_51 = value_50._read(0)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("prototype")
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l1031_6529ea265b_34
                            value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(False)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(True)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(False)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_52, value_53, value_56, value_57, value_58, value_59)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_61 = local_t2p_l1028_479a90378c_4.get()
                            value_62 = not (value_61)
                            if value_62:
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l1030_27ce635381_23
                                    value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("sloppy source function")
                                    _stmt_stack[-1].append(value_66)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_67 = _Cell("caller")
                                            value_68 = _Cell("arguments")
                                            value_69 = _Vector([value_67, value_68], 2)
                                            local_t2p_l1032_ef2c76b35d_69 = _roots.bind(_Cell(value_69))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_71 = _roots.keep(local_t2p_l1032_ef2c76b35d_69)
                                        value_72 = value_71
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82(state, value_65, value_66, value_73)
                                    _stmt_stack[-1].append(value_74)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_75 = local_t2p_l1030_27ce635381_23
                                    value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_78 = _Cell("toPrimitive")
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell("toStringTag")
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell("hasInstance")
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _roots.keep(_Vector([value_80, value_83, value_86], 3))
                                            local_t2p_l1033_2226c52d3e_87 = _roots.bind(_Cell(value_87))
                                        value_89 = _roots.keep(local_t2p_l1033_2226c52d3e_87)
                                        value_90 = value_89
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_77, value_91)
                                    _stmt_stack[-1].append(value_92)
                                except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_93 = local_t2p_l1030_27ce635381_23
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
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

_linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd = False
def fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd(state, local_t2p_l1054_6d22659b4b_0, local_t2p_l1055_c754651b30_1, local_t2p_l1056_07a6cac437_2, local_t2p_l1057_38a370793d_3):
    "Generated function: fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd"
    global _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd = True
    with state._heap.frame(state, (local_t2p_l1054_6d22659b4b_0, local_t2p_l1055_c754651b30_1, local_t2p_l1056_07a6cac437_2, local_t2p_l1057_38a370793d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1058_45c2ad1b1e_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l1058_45c2ad1b1e_4
                            value_7 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l1058_45c2ad1b1e_4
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
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                value_22 = local_t2p_l1054_6d22659b4b_0.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    try:
                                        value_24 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = local_t2p_l1058_45c2ad1b1e_4
                                        value_27 = value_26
                                        if math.isnan(value_27):
                                            value_27 = 0
                                        elif math.isinf(value_27):
                                            value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                        else:
                                            value_27 = int(value_27)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        if value_28 < 0 or value_28 >= len(value_25.cells):
                                            raise PortableFault(1, None)
                                        value_29 = value_25.cells[value_28].get()
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l1058_45c2ad1b1e_4
                                value_34 = value_33 + 1.0
                                local_t2p_l1058_45c2ad1b1e_4 = value_34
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
                value_35 = local_t2p_l1055_c754651b30_1.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1056_07a6cac437_2.get()
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1057_38a370793d_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_36, value_38, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l1059_28710943fe_41 = value_41
                _roots.scopes[-1].append(local_t2p_l1059_28710943fe_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = state.global_t2p_rt_core_ts_moduleFunctionValues_6009_d703d8b604.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                with _roots.heap.scope_context:
                    try:
                        value_45 = local_t2p_l1054_6d22659b4b_0.get()
                        value_46 = local_t2p_l1059_28710943fe_41
                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ModuleFunctionValue_60032_25446ceae1(value_45, value_47)
                        local_t2p_l1060_b52a25be5c_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l1060_b52a25be5c_48)
                    value_51 = value_50
                value_52 = value_44.capacity
                try:
                    value_44.cells.append(_Cell(value_51))
                    value_53 = len(value_44.cells)
                    value_44.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                    if value_44.capacity != value_52:
                        value_44.owner = object()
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
                value_54 = local_t2p_l1059_28710943fe_41
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[0].append(value_55)
                return value_55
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

_linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_901406160b = False
def fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_901406160b(state, local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3):
    "Generated function: fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_901406160b"
    global _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_901406160b, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_901406160b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_901406160b = True
    with state._heap.frame(state, (local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1083_5432959034_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1084_e30b5e190e_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1085_1218bcd9c5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_66171____1afac1e49c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = value_15.clone() if value_15 is not None else None
                        value_17 = _Cell(value_16)
                        return value_14(value_17)
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_66171____1afac1e49c, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_66171____1afac1e49c), (state, capture0,))
                value_18 = _roots.keep(value_14(value_13))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_7, value_9, value_10, value_11, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1087_3316335c97_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1087_3316335c97_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l1087_3316335c97_20
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 != 6
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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
                value_26 = None
                try:
                    value_28 = local_t2p_l1087_3316335c97_20
                    if value_28.tag != 6:
                        raise PortableFault(1, None)
                    value_29 = value_28._read(0)
                    _stmt_stack[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_27 = value_30
                except PortableFault as value_31:
                    value_26 = value_31
                    value_27 = None
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789(state, value_32)
                _stmt_stack[-1].append(value_33)
                if value_26 is not None:
                    raise value_26
                value_27._cell(0).value = _storage._store_37f69ecb266d05(value_27._cell(0).value, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l1087_3316335c97_20
                if value_34.tag != 6:
                    raise PortableFault(1, None)
                value_35 = value_34._read(0)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("prototype")
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1086_57a3be4a1d_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(False)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_36, value_37, value_40, value_41, value_42, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l1087_3316335c97_20
                if value_45.tag != 6:
                    raise PortableFault(1, None)
                value_46 = value_45._read(0)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("GeneratorFunction.instance")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_47, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l1087_3316335c97_20
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _roots.operands[0].append(value_51)
                return value_51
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

_linked_fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9 = False
def fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, local_t2p_l1137_12b0df9f81_0, local_t2p_l1138_803c20f5a9_1, local_t2p_l1139_adc0719576_2, local_t2p_l1140_d1dba124eb_3, local_t2p_l1141_7fa8b14fcb_4):
    "Generated function: fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9"
    global _linked_fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9 = True
    with state._heap.frame(state, (local_t2p_l1137_12b0df9f81_0, local_t2p_l1138_803c20f5a9_1, local_t2p_l1139_adc0719576_2, local_t2p_l1140_d1dba124eb_3, local_t2p_l1141_7fa8b14fcb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1137_12b0df9f81_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1137_12b0df9f81_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1138_803c20f5a9_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1139_adc0719576_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_12, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l1141_7fa8b14fcb_4.get()
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: this noncallable source expression needs its original callsite diagnostic")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l1140_d1dba124eb_3.get()
                value_24 = value_23 + " is not a function"
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsSuperConstruct_78449____c8cbe0f573 = False
def fn_t2p_rt_core_ts_jsSuperConstruct_78449____c8cbe0f573(state, local_t2p_l1178_c094519707_0, local_t2p_l1179_e093c216ba_1, local_t2p_l1180_69ee3a64e9_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstruct_78449____c8cbe0f573"
    global _linked_fn_t2p_rt_core_ts_jsSuperConstruct_78449____c8cbe0f573, unit_3d0c4d3b503e, unit_73e301235121, unit_ac2a4879f67a, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstruct_78449____c8cbe0f573:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSuperConstruct_78449____c8cbe0f573 = True
    with state._heap.frame(state, (local_t2p_l1178_c094519707_0, local_t2p_l1179_e093c216ba_1, local_t2p_l1180_69ee3a64e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1178_c094519707_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_requireConstructBody_7464_771427c002(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l1178_c094519707_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l1178_c094519707_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 == 6
                if value_14:
                    with _roots.heap.scope_context:
                        try:
                            value_15 = local_t2p_l1178_c094519707_0.get()
                            if value_15.tag != 6:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                            value_19 = _storage._copy_798546d244897c(value_18, False)
                            local_t2p_l1181_a60fc97425_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l1181_a60fc97425_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l1181_a60fc97425_19
                            value_23 = _storage._read_tag_798546d244897c(value_21, _stmt_stack[-1])
                            value_24 = value_23 == 6
                            if value_24:
                                _stmt_stack.append([])
                                try:
                                    value_25 = _Cell("t2p: bound super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    return None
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
                            value_27 = local_t2p_l1181_a60fc97425_19
                            value_29 = _storage._read_tag_798546d244897c(value_27, _stmt_stack[-1])
                            value_30 = value_29 == 5
                            if value_30:
                                _stmt_stack.append([])
                                try:
                                    value_31 = _Cell("t2p: source function super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_31)
                                    _stmt_stack[-1].append(value_32)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    return None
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
                            value_33 = local_t2p_l1181_a60fc97425_19
                            value_35 = _storage._read_tag_798546d244897c(value_33, _stmt_stack[-1])
                            value_36 = value_35 == 10
                            if value_36:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l1181_a60fc97425_19
                                    if value_37.tag != 10:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.cells[2].get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l1179_e093c216ba_1.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l1180_69ee3a64e9_2.get()
                                    _stmt_stack[-1].append(value_41)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_38.invoke(value_40, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l1179_e093c216ba_1.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f(state, value_43, value_46)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    return None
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
                            value_48 = local_t2p_l1181_a60fc97425_19
                            value_50 = _storage._read_tag_798546d244897c(value_48, _stmt_stack[-1])
                            value_51 = value_50 == 11
                            if value_51:
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l1181_a60fc97425_19
                                    if value_52.tag != 11:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.cells[1].get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l1179_e093c216ba_1.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l1180_69ee3a64e9_2.get()
                                    _stmt_stack[-1].append(value_56)
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_53.invoke(value_55, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l1179_e093c216ba_1.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_superResult_80382____4e4cfb898f(state, value_58, value_61)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    return None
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
                value_63 = _Cell("Super constructor is not a constructor")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_63)
                _stmt_stack[-1].append(value_64)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8 = False
def fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8(state, local_t2p_l1195_3eea0226e0_0, local_t2p_l1196_a0afc2fcaa_1):
    "Generated function: fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8"
    global _linked_fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8, unit_232313f05355, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8 = True
    with state._heap.frame(state, (local_t2p_l1195_3eea0226e0_0, local_t2p_l1196_a0afc2fcaa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1195_3eea0226e0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_5)
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell(False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_8)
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
                value_10 = local_t2p_l1196_a0afc2fcaa_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1195_3eea0226e0_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_ordinaryInstanceOf_81267__82892953d0(state, value_14, value_17)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_19)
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

_linked_fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4 = False
def fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state):
    "Generated function: fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4"
    global _linked_fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_477cc2338fb90c(value_1, _roots.operands[-1])
                value_3 = value_2 == 1
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4.tag != 1:
                            raise PortableFault(1, None)
                        value_5 = value_4._read(0)
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.invoke("Error")
                        _stmt_stack[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Error")
                        _stmt_stack[-1].append(value_10)
                        def value_11():
                            def invoke(argument0, argument1):
                                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_11()
                            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090(state, value_10, value_13, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.value, value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                        value_21 = value_20 == 6
                        if value_21:
                            _stmt_stack.append([])
                            try:
                                value_22 = state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.get()
                                _stmt_stack[-1].append(value_22)
                                if value_22.tag != 6:
                                    raise PortableFault(1, None)
                                value_23 = value_22._read(0)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("Error")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_24, value_25)
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_27 = state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.get()
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406 = False
def fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, local_t2p_l1233_02930c609c_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406"
    global _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406, unit_ac73ed8aef22, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406 = True
    with state._heap.frame(state, (local_t2p_l1233_02930c609c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsReferenceErrorClass_865_7bd5ac437e(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1233_02930c609c_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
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

def fn_t2p_rt_core_ts_jsPrimitiveEqual_89150____3f83554c32(state, local_t2p_l1241_07ee27cf61_0, local_t2p_l1242_d079ed5c2a_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsPrimitiveEqual_89150____3f83554c32"
    with state._heap.frame(state, (local_t2p_l1241_07ee27cf61_0, local_t2p_l1242_d079ed5c2a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1241_07ee27cf61_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    try:
                        value_6 = local_t2p_l1242_d079ed5c2a_1.get()
                        value_7 = _storage._read_tag_37f69ecb266d05(value_6, None)
                        value_8 = value_7 == 0
                        return value_8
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
                value_9 = local_t2p_l1241_07ee27cf61_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 1
                if value_11:
                    try:
                        value_12 = local_t2p_l1242_d079ed5c2a_1.get()
                        value_13 = _storage._read_tag_37f69ecb266d05(value_12, None)
                        value_14 = value_13 == 1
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
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1241_07ee27cf61_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 2
                if value_17:
                    try:
                        value_18 = local_t2p_l1242_d079ed5c2a_1.get()
                        value_19 = _storage._read_tag_37f69ecb266d05(value_18, None)
                        value_20 = value_19 == 2
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l1241_07ee27cf61_0.get()
                            if value_22.tag != 2:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            value_24 = local_t2p_l1242_d079ed5c2a_1.get()
                            if value_24.tag != 2:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            value_26 = value_23 == value_25
                            value_21 = value_26
                        return value_21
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
                value_27 = local_t2p_l1241_07ee27cf61_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 3
                if value_29:
                    try:
                        value_30 = local_t2p_l1242_d079ed5c2a_1.get()
                        value_31 = _storage._read_tag_37f69ecb266d05(value_30, None)
                        value_32 = value_31 == 3
                        value_33 = value_32
                        if value_32:
                            value_34 = local_t2p_l1241_07ee27cf61_0.get()
                            if value_34.tag != 3:
                                raise PortableFault(1, None)
                            value_35 = value_34._read(0)
                            value_36 = local_t2p_l1242_d079ed5c2a_1.get()
                            if value_36.tag != 3:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            value_38 = value_35 == value_37
                            value_33 = value_38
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
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l1241_07ee27cf61_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                value_41 = value_40 == 4
                if value_41:
                    try:
                        value_42 = local_t2p_l1242_d079ed5c2a_1.get()
                        value_43 = _storage._read_tag_37f69ecb266d05(value_42, None)
                        value_44 = value_43 == 4
                        value_45 = value_44
                        if value_44:
                            value_46 = local_t2p_l1241_07ee27cf61_0.get()
                            if value_46.tag != 4:
                                raise PortableFault(1, None)
                            value_47 = value_46._read(0)
                            value_48 = local_t2p_l1242_d079ed5c2a_1.get()
                            if value_48.tag != 4:
                                raise PortableFault(1, None)
                            value_49 = value_48._read(0)
                            value_50 = value_47 == value_49
                            value_45 = value_50
                        return value_45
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
                value_51 = local_t2p_l1241_07ee27cf61_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._read_tag_37f69ecb266d05(value_51, _roots.operands[-1])
                value_53 = value_52 == 5
                if value_53:
                    try:
                        value_54 = local_t2p_l1242_d079ed5c2a_1.get()
                        value_55 = _storage._read_tag_37f69ecb266d05(value_54, None)
                        value_56 = value_55 == 5
                        value_57 = value_56
                        if value_56:
                            value_58 = local_t2p_l1241_07ee27cf61_0.get()
                            if value_58.tag != 5:
                                raise PortableFault(1, None)
                            value_59 = value_58._read(0)
                            value_60 = local_t2p_l1242_d079ed5c2a_1.get()
                            if value_60.tag != 5:
                                raise PortableFault(1, None)
                            value_61 = value_60._read(0)
                            value_62 = _reference_identity(value_59) == _reference_identity(value_61)
                            value_57 = value_62
                        return value_57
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
                value_63 = local_t2p_l1242_d079ed5c2a_1.get()
                value_64 = _storage._read_tag_37f69ecb266d05(value_63, None)
                value_65 = value_64 == 6
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l1241_07ee27cf61_0.get()
                    if value_67.tag != 6:
                        raise PortableFault(1, None)
                    value_68 = value_67._read(0)
                    value_69 = local_t2p_l1242_d079ed5c2a_1.get()
                    if value_69.tag != 6:
                        raise PortableFault(1, None)
                    value_70 = value_69._read(0)
                    value_71 = _reference_identity(value_68) == _reference_identity(value_70)
                    value_66 = value_71
                return value_66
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

_linked_fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47 = False
def fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, local_t2p_l1332_d3a753b02b_0, local_t2p_l1333_9295fcca58_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47"
    global _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47 = True
    with state._heap.frame(state, (local_t2p_l1332_d3a753b02b_0, local_t2p_l1333_9295fcca58_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l1332_d3a753b02b_0.get()
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                local_t2p_l1334_c303ee934b_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_6 = local_t2p_l1334_c303ee934b_4.get()
                        value_7 = _storage._read_tag_37f69ecb266d05(value_6, None)
                        value_8 = value_7 == 6
                        value_9 = value_8
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_9:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l1334_c303ee934b_4.get()
                            _stmt_stack[-1].append(value_10)
                            if value_10.tag != 6:
                                raise PortableFault(1, None)
                            value_11 = value_10._read(0)
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                            _stmt_stack[-1].append(value_13)
                            value_15 = _storage._read_tag_798546d244897c(value_13, _stmt_stack[-1])
                            value_16 = value_15 == 1
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l1334_c303ee934b_4.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = local_t2p_l1333_9295fcca58_1.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyHas_173257____6c4131378c(state, value_19, value_22)
                                    return value_23
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_24 = local_t2p_l1334_c303ee934b_4.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l1333_9295fcca58_1.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c(state, value_26, value_29)
                            if value_30:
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
                            value_31 = local_t2p_l1334_c303ee934b_4.get()
                            _stmt_stack[-1].append(value_31)
                            if value_31.tag != 6:
                                raise PortableFault(1, None)
                            value_32 = value_31._read(0)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_33)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l1334_c303ee934b_4.value = _storage._store_37f69ecb266d05(local_t2p_l1334_c303ee934b_4.value, value_34)
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026 = False
def fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026(state, local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1):
    "Generated function: fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026"
    global _linked_fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_stringPadEnd_119923____1a2d9ae026 = True
    with state._heap.frame(state, (local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1539_13f4ece946_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1540_6320537a83_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("padEnd")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_padUnits_118870____8cedc3dda1(state, value_5, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arraySome_145587____670d839906 = False
def fn_t2p_rt_core_ts_arraySome_145587____670d839906(state, local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1):
    "Generated function: fn_t2p_rt_core_ts_arraySome_145587____670d839906"
    global _linked_fn_t2p_rt_core_ts_arraySome_145587____670d839906, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arraySome_145587____670d839906:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arraySome_145587____670d839906 = True
    with state._heap.frame(state, (local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1838_93c4bf17fb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1840_519ddbc968_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l1839_d5e07013e0_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1841_37671b7c6f_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1841_37671b7c6f_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l1841_37671b7c6f_11
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l1839_d5e07013e0_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1842_ea6b8f385e_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1842_ea6b8f385e_20)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1843_a2928fea3d_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l1843_a2928fea3d_21
                            value_24 = local_t2p_l1840_519ddbc968_6
                            value_25 = value_23 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l1838_93c4bf17fb_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l1843_a2928fea3d_21
                                        local_t2p_l1844_94b0f3c920_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l1844_94b0f3c920_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l1844_94b0f3c920_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_29, value_39)
                                value_41 = value_40
                                if value_40:
                                    value_42 = local_t2p_l1841_37671b7c6f_11
                                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1842_ea6b8f385e_20
                                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l1838_93c4bf17fb_0.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = local_t2p_l1843_a2928fea3d_21
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_50, value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = local_t2p_l1843_a2928fea3d_21
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l1838_93c4bf17fb_0.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _roots.keep(_Vector([value_54, value_58, value_61], 3))
                                            local_t2p_l1845_fb27d92f6e_62 = _roots.bind(_Cell(value_62))
                                        value_64 = _roots.keep(local_t2p_l1845_fb27d92f6e_62)
                                        value_65 = value_64
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_44, value_47, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_68)
                                    value_41 = value_69
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_70 = _Cell(True)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_70)
                                        _stmt_stack[-1].append(value_71)
                                        _roots.operands[0].append(value_71)
                                        return value_71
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
                                value_72 = local_t2p_l1843_a2928fea3d_21
                                value_73 = value_72 + 1.0
                                local_t2p_l1843_a2928fea3d_21 = value_73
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
                value_74 = _Cell(False)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f = False
def fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f(state, local_t2p_l1961_2b72974e14_0, local_t2p_l1962_a090753d35_1):
    "Generated function: fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f"
    global _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f = True
    with state._heap.frame(state, (local_t2p_l1961_2b72974e14_0, local_t2p_l1962_a090753d35_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("[object Undefined]")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_6)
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
                value_8 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 1
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("[object Null]")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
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
                local_t2p_l1963_76f0b6ca26_12 = "Object"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 4
                if value_16:
                    try:
                        local_t2p_l1963_76f0b6ca26_12 = "String"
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
                value_17 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 == 3
                if value_19:
                    try:
                        local_t2p_l1963_76f0b6ca26_12 = "Number"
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
                value_20 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 == 2
                if value_22:
                    try:
                        local_t2p_l1963_76f0b6ca26_12 = "Boolean"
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
                value_23 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_25)
                if value_26:
                    try:
                        local_t2p_l1963_76f0b6ca26_12 = "Array"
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
                value_27 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 6
                if value_29:
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l1961_2b72974e14_0.get()
                            if value_30.tag != 6:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
                            value_34 = _storage._copy_798546d244897c(value_33, False)
                            local_t2p_l1964_7d83f17a53_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l1964_7d83f17a53_34)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l1961_2b72974e14_0.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_38)
                            if value_39:
                                try:
                                    local_t2p_l1963_76f0b6ca26_12 = "Function"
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
                            value_40 = local_t2p_l1964_7d83f17a53_34
                            value_42 = _storage._read_tag_798546d244897c(value_40, _stmt_stack[-1])
                            value_43 = value_42 == 22
                            if value_43:
                                try:
                                    local_t2p_l1963_76f0b6ca26_12 = "RegExp"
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
                            value_44 = local_t2p_l1964_7d83f17a53_34
                            value_46 = _storage._read_tag_798546d244897c(value_44, _stmt_stack[-1])
                            value_47 = value_46 == 2
                            if value_47:
                                try:
                                    local_t2p_l1963_76f0b6ca26_12 = "Date"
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
                            value_48 = local_t2p_l1964_7d83f17a53_34
                            value_50 = _storage._read_tag_798546d244897c(value_48, _stmt_stack[-1])
                            value_51 = value_50 == 12
                            value_52 = value_51
                            if not value_51:
                                value_53 = local_t2p_l1964_7d83f17a53_34
                                value_55 = _storage._read_tag_798546d244897c(value_53, _stmt_stack[-1])
                                value_56 = value_55 == 32
                                value_57 = value_56
                                if value_56:
                                    value_58 = local_t2p_l1961_2b72974e14_0.get()
                                    _stmt_stack[-1].append(value_58)
                                    if value_58.tag != 6:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    _stmt_stack[-1].append(value_59)
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
                                    value_62 = value_61 == "Error"
                                    value_57 = value_62
                                value_52 = value_57
                            if value_52:
                                try:
                                    local_t2p_l1963_76f0b6ca26_12 = "Error"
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
                            value_63 = local_t2p_l1964_7d83f17a53_34
                            value_65 = _storage._read_tag_798546d244897c(value_63, _stmt_stack[-1])
                            value_66 = value_65 == 31
                            if value_66:
                                try:
                                    local_t2p_l1963_76f0b6ca26_12 = "Arguments"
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
                            value_67 = local_t2p_l1964_7d83f17a53_34
                            value_69 = _storage._read_tag_798546d244897c(value_67, _stmt_stack[-1])
                            value_70 = value_69 == 21
                            if value_70:
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l1964_7d83f17a53_34
                                    if value_71.tag != 21:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.cells[0].get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _storage._read_tag_37f69ecb266d05(value_72, _roots.operands[-1])
                                    value_74 = value_73 == 4
                                    if value_74:
                                        def value_75():
                                            nonlocal local_t2p_l1963_76f0b6ca26_12
                                            try:
                                                local_t2p_l1963_76f0b6ca26_12 = "String"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_75()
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
                                    value_76 = local_t2p_l1964_7d83f17a53_34
                                    if value_76.tag != 21:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.cells[0].get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _storage._read_tag_37f69ecb266d05(value_77, _roots.operands[-1])
                                    value_79 = value_78 == 3
                                    if value_79:
                                        def value_80():
                                            nonlocal local_t2p_l1963_76f0b6ca26_12
                                            try:
                                                local_t2p_l1963_76f0b6ca26_12 = "Number"
                                            finally:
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
                                    value_81 = local_t2p_l1964_7d83f17a53_34
                                    if value_81.tag != 21:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.cells[0].get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _storage._read_tag_37f69ecb266d05(value_82, _roots.operands[-1])
                                    value_84 = value_83 == 2
                                    if value_84:
                                        def value_85():
                                            nonlocal local_t2p_l1963_76f0b6ca26_12
                                            try:
                                                local_t2p_l1963_76f0b6ca26_12 = "Boolean"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_85()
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
                value_86 = local_t2p_l1961_2b72974e14_0.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_89)
                value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_88, value_91)
                _stmt_stack[-1].append(value_92)
                local_t2p_l1965_cec1d26e1f_92 = value_92
                _roots.scopes[-1].append(local_t2p_l1965_cec1d26e1f_92)
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l1965_cec1d26e1f_92
                value_95 = _storage._read_tag_37f69ecb266d05(value_94, _roots.operands[-1])
                value_96 = value_95 == 4
                if value_96:
                    try:
                        value_97 = local_t2p_l1965_cec1d26e1f_92
                        if value_97.tag != 4:
                            raise PortableFault(1, None)
                        value_98 = value_97._read(0)
                        local_t2p_l1963_76f0b6ca26_12 = value_98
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
                value_99 = local_t2p_l1963_76f0b6ca26_12
                value_100 = "[object " + value_99
                value_101 = value_100 + "]"
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_102)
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

_linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885 = False
def fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885(state, local_t2p_l1966_03eb18d02c_0, local_t2p_l1967_f4d726422e_1):
    "Generated function: fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885"
    global _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885, unit_73e301235121, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_1556_028ffa0885 = True
    with state._heap.frame(state, (local_t2p_l1966_03eb18d02c_0, local_t2p_l1967_f4d726422e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1966_03eb18d02c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_5)
                _stmt_stack[-1].append(value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l1966_03eb18d02c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 6
                if value_9:
                    try:
                        value_10 = local_t2p_l1966_03eb18d02c_0.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = _Cell("t2p: Object.prototype.valueOf primitive boxing is not translated yet")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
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

_linked_fn_t2p_rt_core_ts_functionCall_155844____0f648e2773 = False
def fn_t2p_rt_core_ts_functionCall_155844____0f648e2773(state, local_t2p_l1968_aa7fe8e065_0, local_t2p_l1969_f58017f353_1):
    "Generated function: fn_t2p_rt_core_ts_functionCall_155844____0f648e2773"
    global _linked_fn_t2p_rt_core_ts_functionCall_155844____0f648e2773, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_functionCall_155844____0f648e2773:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_functionCall_155844____0f648e2773 = True
    with state._heap.frame(state, (local_t2p_l1968_aa7fe8e065_0, local_t2p_l1969_f58017f353_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1970_b71adb3bff_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1970_b71adb3bff_3)
                    value_6 = value_5
                local_t2p_l1971_717629dd55_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1971_717629dd55_6)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1972_777f13de07_7 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l1972_777f13de07_7
                            value_10 = local_t2p_l1969_f58017f353_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l1971_717629dd55_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l1969_f58017f353_1.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l1972_777f13de07_7
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_25))
                                    value_27 = len(value_18.cells)
                                    value_18.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                                    if value_18.capacity != value_26:
                                        value_18.owner = object()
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
                                value_28 = local_t2p_l1972_777f13de07_7
                                value_29 = value_28 + 1.0
                                local_t2p_l1972_777f13de07_7 = value_29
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
                value_30 = local_t2p_l1968_aa7fe8e065_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1969_f58017f353_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1971_717629dd55_6
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_32, value_37, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753 = False
def fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, local_t2p_l2085_1636a98ccb_0, local_t2p_l2086_1afdb1e639_1):
    "Generated function: fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753"
    global _linked_fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753, unit_73e301235121, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753 = True
    with state._heap.frame(state, (local_t2p_l2085_1636a98ccb_0, local_t2p_l2086_1afdb1e639_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2085_1636a98ccb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2086_1afdb1e639_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2087_7ab6240dc0_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2087_7ab6240dc0_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l2087_7ab6240dc0_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                local_t2p_l2088_c9c74dd12a_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2088_c9c74dd12a_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l2087_7ab6240dc0_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                local_t2p_l2089_45b0b1a2e8_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2089_45b0b1a2e8_18
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2086_1afdb1e639_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyTrap_169531____68c80fef95(state, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = value_25.tag
                value_27 = value_26 != 0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2086_1afdb1e639_1.get()
                        value_29 = "t2p: Proxy " + value_28
                        value_30 = value_29 + " trap execution needs its native invariant profile"
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_31)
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
                value_33 = local_t2p_l2088_c9c74dd12a_13
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_t2p_rt_core_ts_proxyCall_174232____bb162a35e8 = False
def fn_t2p_rt_core_ts_proxyCall_174232____bb162a35e8(state, local_t2p_l2130_58ab0aff0d_0, local_t2p_l2131_81d0144348_1, local_t2p_l2132_a3de062bdb_2):
    "Generated function: fn_t2p_rt_core_ts_proxyCall_174232____bb162a35e8"
    global _linked_fn_t2p_rt_core_ts_proxyCall_174232____bb162a35e8, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyCall_174232____bb162a35e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyCall_174232____bb162a35e8 = True
    with state._heap.frame(state, (local_t2p_l2130_58ab0aff0d_0, local_t2p_l2131_81d0144348_1, local_t2p_l2132_a3de062bdb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2130_58ab0aff0d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("apply")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2133_a1f614e70a_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2133_a1f614e70a_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l2133_a1f614e70a_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                local_t2p_l2134_d72e05915b_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2134_d72e05915b_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l2133_a1f614e70a_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                local_t2p_l2135_a8c0a85d66_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2135_a8c0a85d66_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2135_a8c0a85d66_18
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("apply")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyTrap_169531____68c80fef95(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2136_a5b7911545_24 = value_24
                _roots.scopes[-1].append(local_t2p_l2136_a5b7911545_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l2136_a5b7911545_24
                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    value_30 = local_t2p_l2134_d72e05915b_13
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l2131_81d0144348_1.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l2132_a3de062bdb_2.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_32, value_35, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_29 = value_38
                else:
                    value_39 = local_t2p_l2136_a5b7911545_24
                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l2135_a8c0a85d66_18
                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l2134_d72e05915b_13
                            value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l2131_81d0144348_1.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l2132_a3de062bdb_2.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_proxyArgumentArray_174064_2537ceeaef(state, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_47, value_50, value_54], 3))
                            local_t2p_l2137_bb41b57ae8_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l2137_bb41b57ae8_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_41, value_44, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_29 = value_60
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

_linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78 = False
def fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78(state, local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1):
    "Generated function: fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78"
    global _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78 = True
    with state._heap.frame(state, (local_t2p_l2175_b072bcca05_0, local_t2p_l2176_62e1e9d264_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor Proxy requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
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

_linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318 = False
def fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318(state, local_t2p_l2184_9f42a4bd69_0, local_t2p_l2185_58c475bb7c_1):
    "Generated function: fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318"
    global _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318 = True
    with state._heap.frame(state, (local_t2p_l2184_9f42a4bd69_0, local_t2p_l2185_58c475bb7c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("'caller', 'callee', and 'arguments' properties may not be accessed on strict mode functions or the arguments objects for calls to them")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184074____bd48ae349a = False
def fn_t2p_rt_core_ts_t2p_top_184074____bd48ae349a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184074____bd48ae349a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184074____bd48ae349a, unit_232313f05355, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184074____bd48ae349a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_184074____bd48ae349a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_objectHasOwnProperty_2329_c456f5e47e), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_184377____d9c376ce23 = False
def fn_t2p_rt_core_ts_t2p_top_184377____d9c376ce23(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184377____d9c376ce23"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184377____d9c376ce23, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184377____d9c376ce23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_184377____d9c376ce23 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("name")
                _stmt_stack[-1].append(value_3)
                value_4 = ""
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_185666____b3387e8270 = False
def fn_t2p_rt_core_ts_t2p_top_185666____b3387e8270(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185666____b3387e8270"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185666____b3387e8270, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185666____b3387e8270:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_185666____b3387e8270 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("flatMap")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_186048____f7d7c0b277 = False
def fn_t2p_rt_core_ts_t2p_top_186048____f7d7c0b277(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186048____f7d7c0b277"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186048____f7d7c0b277, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186048____f7d7c0b277:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_186048____f7d7c0b277 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("slice")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_186093____07ce0550f8 = False
def fn_t2p_rt_core_ts_t2p_top_186093____07ce0550f8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186093____07ce0550f8"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186093____07ce0550f8, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186093____07ce0550f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186093____07ce0550f8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("splice")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySplice_151050____e652954524(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySplice_151050____e652954524, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySplice_151050____e652954524), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c = False
def fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c(state, local_t2p_l2213_3f617efb4d_0, local_t2p_l2214_f5d40c78d1_1):
    "Generated function: fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c"
    global _linked_fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c = True
    with state._heap.frame(state, (local_t2p_l2213_3f617efb4d_0, local_t2p_l2214_f5d40c78d1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2213_3f617efb4d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("array-entries")
                _stmt_stack[-1].append(value_8)
                value_9 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, value_7, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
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

_linked_fn_t2p_rt_core_ts_jsForOfStartAt_196157____2eead06744 = False
def fn_t2p_rt_core_ts_jsForOfStartAt_196157____2eead06744(state, local_t2p_l2249_a7ee77522f_0, local_t2p_l2250_bc78649bad_1):
    "Generated function: fn_t2p_rt_core_ts_jsForOfStartAt_196157____2eead06744"
    global _linked_fn_t2p_rt_core_ts_jsForOfStartAt_196157____2eead06744, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForOfStartAt_196157____2eead06744:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForOfStartAt_196157____2eead06744 = True
    with state._heap.frame(state, (local_t2p_l2249_a7ee77522f_0, local_t2p_l2250_bc78649bad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2249_a7ee77522f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2250_bc78649bad_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75 = False
def fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, local_t2p_l2274_fd9289a24d_0, local_t2p_l2275_b868aa19b7_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75"
    global _linked_fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75 = True
    with state._heap.frame(state, (local_t2p_l2274_fd9289a24d_0, local_t2p_l2275_b868aa19b7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2274_fd9289a24d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2275_b868aa19b7_1.get()
                        value_7 = local_t2p_l2274_fd9289a24d_0.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7.tag != 4:
                            raise PortableFault(1, None)
                        value_8 = value_7._read(0)
                        value_9 = len(value_8)
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = value_6 < value_11
                        if value_12:
                            value_14 = local_t2p_l2275_b868aa19b7_1.get()
                            value_13 = value_14
                        else:
                            value_15 = -(1.0)
                            value_13 = value_15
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
            with _roots.heap.statement_context:
                value_16 = local_t2p_l2274_fd9289a24d_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 6
                if value_18:
                    with _roots.heap.scope_context:
                        try:
                            value_19 = local_t2p_l2274_fd9289a24d_0.get()
                            if value_19.tag != 6:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                            value_23 = _storage._copy_798546d244897c(value_22, False)
                            local_t2p_l2276_d5d6ecaea4_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l2276_d5d6ecaea4_23)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l2276_d5d6ecaea4_23
                            value_27 = _storage._read_tag_798546d244897c(value_25, _stmt_stack[-1])
                            value_28 = value_27 == 26
                            if value_28:
                                with _roots.heap.scope_context:
                                    try:
                                        value_29 = local_t2p_l2276_d5d6ecaea4_23
                                        if value_29.tag != 26:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.cells[0].get()
                                        local_t2p_l2277_ea4ee45495_30 = value_30
                                        _roots.scopes[-1].append(local_t2p_l2277_ea4ee45495_30)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_32 = None
                                        try:
                                            value_34 = local_t2p_l2277_ea4ee45495_30
                                            if value_34 is None:
                                                raise PortableFault(1, None)
                                            value_35 = value_34.get()
                                            value_33 = value_35
                                        except PortableFault as value_36:
                                            value_32 = value_36
                                            value_33 = None
                                        if value_32 is not None:
                                            raise value_32
                                        value_33._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = local_t2p_l2277_ea4ee45495_30
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l2277_ea4ee45495_30
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        def value_47():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_48 = _Vector([], 0)
                                                    local_t2p_l2278_1ac2de322d_48 = _roots.bind(_Cell(value_48))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_50 = _roots.keep(local_t2p_l2278_1ac2de322d_48)
                                                value_51 = value_50
                                            return value_51
                                        value_52 = _roots.keep(value_47())
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_41, value_46, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        local_t2p_l2279_cf686790b4_54 = _roots.bind(_Cell(value_54))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_56 = local_t2p_l2279_cf686790b4_54.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _storage._read_tag_37f69ecb266d05(value_56, _roots.operands[-1])
                                        value_58 = value_57 != 6
                                        if value_58:
                                            def value_59():
                                                _stmt_stack.append([])
                                                try:
                                                    value_60 = local_t2p_l2279_cf686790b4_54.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _Cell(value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_iteratorResultDisplay_197_c233d63dd3(state, value_62)
                                                    value_64 = "Iterator result " + value_63
                                                    value_65 = value_64 + " is not an object"
                                                    value_66 = _Cell(value_65)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_68 = -(1.0)
                                                    return (value_68,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_59()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_69 = local_t2p_l2279_cf686790b4_54.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell("done")
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_71, value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_74)
                                        if value_75:
                                            def value_76():
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = -(1.0)
                                                    return (value_77,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_76()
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
                                        value_78 = None
                                        try:
                                            value_80 = local_t2p_l2277_ea4ee45495_30
                                            if value_80 is None:
                                                raise PortableFault(1, None)
                                            value_81 = value_80.get()
                                            value_79 = value_81
                                        except PortableFault as value_82:
                                            value_78 = value_82
                                            value_79 = None
                                        value_83 = local_t2p_l2279_cf686790b4_54.get()
                                        value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                        if value_78 is not None:
                                            raise value_78
                                        value_79._cell(2).value = _storage._store_37f69ecb266d05(value_79._cell(2).value, value_84)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_85 = None
                                        try:
                                            value_87 = local_t2p_l2277_ea4ee45495_30
                                            if value_87 is None:
                                                raise PortableFault(1, None)
                                            value_88 = value_87.get()
                                            value_86 = value_88
                                        except PortableFault as value_89:
                                            value_85 = value_89
                                            value_86 = None
                                        if value_85 is not None:
                                            raise value_85
                                        value_86._cell(3).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_90 = local_t2p_l2275_b868aa19b7_1.get()
                                        return value_90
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
                            value_91 = local_t2p_l2276_d5d6ecaea4_23
                            value_93 = _storage._read_tag_798546d244897c(value_91, _stmt_stack[-1])
                            value_94 = value_93 == 3
                            if value_94:
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l2275_b868aa19b7_1.get()
                                    value_96 = local_t2p_l2276_d5d6ecaea4_23
                                    if value_96.tag != 3:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.cells[2].get()
                                    _stmt_stack[-1].append(value_97)
                                    if value_97 is None:
                                        raise PortableFault(1, None)
                                    value_98 = value_97.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                    value_100 = value_95 < value_99
                                    if value_100:
                                        value_102 = local_t2p_l2275_b868aa19b7_1.get()
                                        value_101 = value_102
                                    else:
                                        value_103 = -(1.0)
                                        value_101 = value_103
                                    return value_101
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_104 = local_t2p_l2276_d5d6ecaea4_23
                            value_106 = _storage._read_tag_798546d244897c(value_104, _stmt_stack[-1])
                            value_107 = value_106 == 17
                            value_108 = value_107
                            if not value_107:
                                value_109 = local_t2p_l2276_d5d6ecaea4_23
                                value_111 = _storage._read_tag_798546d244897c(value_109, _stmt_stack[-1])
                                value_112 = value_111 == 18
                                value_108 = value_112
                            if value_108:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_113 = local_t2p_l2276_d5d6ecaea4_23
                                        value_115 = _storage._read_tag_798546d244897c(value_113, _stmt_stack[-1])
                                        value_116 = value_115 == 17
                                        if value_116:
                                            value_118 = local_t2p_l2276_d5d6ecaea4_23
                                            if value_118.tag != 17:
                                                raise PortableFault(1, None)
                                            value_119 = value_118.cells[0].get()
                                            _stmt_stack[-1].append(value_119)
                                            value_117 = value_119
                                        else:
                                            value_120 = local_t2p_l2274_fd9289a24d_0.get()
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setData_200307____ae306008d6(state, value_122)
                                            _stmt_stack[-1].append(value_123)
                                            value_117 = value_123
                                        local_t2p_l2280_3e4f9a1b51_123 = _roots.bind(_Cell(value_117))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_125():
                                            try:
                                                value_126 = local_t2p_l2275_b868aa19b7_1.get()
                                                local_t2p_l2281_1e151c0f9a_126 = value_126
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_128 = local_t2p_l2281_1e151c0f9a_126
                                                        value_129 = local_t2p_l2280_3e4f9a1b51_123.get()
                                                        if value_129 is None:
                                                            raise PortableFault(1, None)
                                                        value_130 = value_129.get()
                                                        value_131 = (value_130._fields[0].get() if value_130._addressed & (1 << 0) else value_130._fields[0])
                                                        if value_131 is None:
                                                            raise PortableFault(1, None)
                                                        value_132 = value_131.get()
                                                        value_133 = len(value_132.cells)
                                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                                        value_135 = float(value_134)
                                                        value_136 = value_128 < value_135
                                                        value_137 = value_136
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_137:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_138 = local_t2p_l2280_3e4f9a1b51_123.get()
                                                            _stmt_stack[-1].append(value_138)
                                                            if value_138 is None:
                                                                raise PortableFault(1, None)
                                                            value_139 = value_138.get()
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = (value_139._fields[2].get() if value_139._addressed & (1 << 2) else value_139._fields[2])
                                                            _stmt_stack[-1].append(value_140)
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = local_t2p_l2281_1e151c0f9a_126
                                                            value_143 = value_142
                                                            if math.isnan(value_143):
                                                                value_143 = 0
                                                            elif math.isinf(value_143):
                                                                value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                                                            else:
                                                                value_143 = int(value_143)
                                                            value_144 = int(value_143) & ((1 << 64) - 1)
                                                            if value_144 < 0 or value_144 >= len(value_141.cells):
                                                                raise PortableFault(1, None)
                                                            value_145 = value_141.cells[value_144].get()
                                                            if value_145:
                                                                with _roots.heap.statement_context:
                                                                    value_146 = local_t2p_l2281_1e151c0f9a_126
                                                                    return (value_146,)
                                                            else:
                                                                pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_147 = local_t2p_l2281_1e151c0f9a_126
                                                            value_148 = value_147 + 1.0
                                                            local_t2p_l2281_1e151c0f9a_126 = value_148
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        _forwarded = value_125()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    try:
                                        value_149 = -(1.0)
                                        return value_149
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l2274_fd9289a24d_0.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_152)
                value_154 = "" + value_153
                value_155 = value_154 + " is not iterable"
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_156)
                _stmt_stack[-1].append(value_157)
            except (_Return, _Thrown) as _stmt_error:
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
                value_158 = -(1.0)
                return value_158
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

_linked_fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c = False
def fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, local_t2p_l2284_7efd6eda57_0, local_t2p_l2285_cb2d10ff71_1):
    "Generated function: fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c"
    global _linked_fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c = True
    with state._heap.frame(state, (local_t2p_l2284_7efd6eda57_0, local_t2p_l2285_cb2d10ff71_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2284_7efd6eda57_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l2284_7efd6eda57_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        value_8 = local_t2p_l2285_cb2d10ff71_1.get()
                        value_9 = value_8
                        if math.isnan(value_9):
                            value_9 = 0
                        elif math.isinf(value_9):
                            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                        else:
                            value_9 = int(value_9)
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        if value_10 < 0 or value_10 >= len(value_7):
                            raise PortableFault(1, None)
                        value_11 = value_7[value_10]
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[0].append(value_13)
                        return value_13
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
                value_14 = local_t2p_l2284_7efd6eda57_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 6
                if value_16:
                    with _roots.heap.scope_context:
                        try:
                            value_17 = local_t2p_l2284_7efd6eda57_0.get()
                            if value_17.tag != 6:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                            value_21 = _storage._copy_798546d244897c(value_20, False)
                            local_t2p_l2286_8007a5bccd_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l2286_8007a5bccd_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l2286_8007a5bccd_21
                            value_25 = _storage._read_tag_798546d244897c(value_23, _stmt_stack[-1])
                            value_26 = value_25 == 26
                            if value_26:
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = local_t2p_l2286_8007a5bccd_21
                                        if value_27.tag != 26:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.cells[0].get()
                                        local_t2p_l2287_275f1999bb_28 = value_28
                                        _roots.scopes[-1].append(local_t2p_l2287_275f1999bb_28)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_30 = None
                                        try:
                                            value_32 = local_t2p_l2287_275f1999bb_28
                                            if value_32 is None:
                                                raise PortableFault(1, None)
                                            value_33 = value_32.get()
                                            value_31 = value_33
                                        except PortableFault as value_34:
                                            value_30 = value_34
                                            value_31 = None
                                        if value_30 is not None:
                                            raise value_30
                                        value_31._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_35 = local_t2p_l2287_275f1999bb_28
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell("value")
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_39, value_40)
                                        _stmt_stack[-1].append(value_41)
                                        local_t2p_l2288_a507475d5f_41 = value_41
                                        _roots.scopes[-1].append(local_t2p_l2288_a507475d5f_41)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_43 = None
                                        try:
                                            value_45 = local_t2p_l2287_275f1999bb_28
                                            if value_45 is None:
                                                raise PortableFault(1, None)
                                            value_46 = value_45.get()
                                            value_44 = value_46
                                        except PortableFault as value_47:
                                            value_43 = value_47
                                            value_44 = None
                                        if value_43 is not None:
                                            raise value_43
                                        value_44._cell(3).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_48 = local_t2p_l2288_a507475d5f_41
                                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                        _roots.operands[0].append(value_49)
                                        return value_49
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
                            value_50 = local_t2p_l2286_8007a5bccd_21
                            value_52 = _storage._read_tag_798546d244897c(value_50, _stmt_stack[-1])
                            value_53 = value_52 == 3
                            if value_53:
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l2284_7efd6eda57_0.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l2285_cb2d10ff71_1.get()
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_56, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    _roots.operands[0].append(value_59)
                                    return value_59
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_60 = local_t2p_l2286_8007a5bccd_21
                            value_62 = _storage._read_tag_798546d244897c(value_60, _stmt_stack[-1])
                            value_63 = value_62 == 17
                            if value_63:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_64 = local_t2p_l2286_8007a5bccd_21
                                            if value_64.tag != 17:
                                                raise PortableFault(1, None)
                                            value_65 = value_64.cells[0].get()
                                            if value_65 is None:
                                                raise PortableFault(1, None)
                                            value_66 = value_65.get()
                                            value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                            if value_67 is None:
                                                raise PortableFault(1, None)
                                            value_68 = value_67.get()
                                            value_69 = local_t2p_l2285_cb2d10ff71_1.get()
                                            value_70 = value_69
                                            if math.isnan(value_70):
                                                value_70 = 0
                                            elif math.isinf(value_70):
                                                value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                            else:
                                                value_70 = int(value_70)
                                            value_71 = int(value_70) & ((1 << 64) - 1)
                                            if value_71 < 0 or value_71 >= len(value_68.cells):
                                                raise PortableFault(1, None)
                                            value_72 = value_68.cells[value_71].get()
                                            value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                                            value_74 = _Cell(value_73)
                                            value_75 = local_t2p_l2286_8007a5bccd_21
                                            if value_75.tag != 17:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.cells[0].get()
                                            if value_76 is None:
                                                raise PortableFault(1, None)
                                            value_77 = value_76.get()
                                            value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                                            if value_78 is None:
                                                raise PortableFault(1, None)
                                            value_79 = value_78.get()
                                            value_80 = local_t2p_l2285_cb2d10ff71_1.get()
                                            value_81 = value_80
                                            if math.isnan(value_81):
                                                value_81 = 0
                                            elif math.isinf(value_81):
                                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                            else:
                                                value_81 = int(value_81)
                                            value_82 = int(value_81) & ((1 << 64) - 1)
                                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                                raise PortableFault(1, None)
                                            value_83 = value_79.cells[value_82].get()
                                            value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                            value_85 = _Cell(value_84)
                                            value_86 = _Vector([value_74, value_85], 2)
                                            local_t2p_l2289_1cf227b0d9_86 = _roots.bind(_Cell(value_86))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_88 = _roots.keep(local_t2p_l2289_1cf227b0d9_86)
                                        value_89 = value_88
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_90)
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
                            value_92 = local_t2p_l2286_8007a5bccd_21
                            value_94 = _storage._read_tag_798546d244897c(value_92, _stmt_stack[-1])
                            value_95 = value_94 == 18
                            if value_95:
                                try:
                                    value_96 = local_t2p_l2286_8007a5bccd_21
                                    if value_96.tag != 18:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.cells[0].get()
                                    if value_97 is None:
                                        raise PortableFault(1, None)
                                    value_98 = value_97.get()
                                    value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_101 = local_t2p_l2285_cb2d10ff71_1.get()
                                    value_102 = value_101
                                    if math.isnan(value_102):
                                        value_102 = 0
                                    elif math.isinf(value_102):
                                        value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                                    else:
                                        value_102 = int(value_102)
                                    value_103 = int(value_102) & ((1 << 64) - 1)
                                    if value_103 < 0 or value_103 >= len(value_100.cells):
                                        raise PortableFault(1, None)
                                    value_104 = value_100.cells[value_103].get()
                                    value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                                    _roots.operands[0].append(value_105)
                                    return value_105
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
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_106)
                return value_106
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

_linked_fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0 = False
def fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0(state, local_t2p_l2334_7c5c646add_0, local_t2p_l2335_208d976d6f_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0"
    global _linked_fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0 = True
    with state._heap.frame(state, (local_t2p_l2334_7c5c646add_0, local_t2p_l2335_208d976d6f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2334_7c5c646add_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2335_208d976d6f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647(state, value_5, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7 = False
def fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7(state, local_t2p_l2422_d11a2ed80d_0, local_t2p_l2423_81d544b1c5_1):
    "Generated function: fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7"
    global _linked_fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7, unit_978244ecfe9e, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mapSet_216221____d73d24fcb7 = True
    with state._heap.frame(state, (local_t2p_l2422_d11a2ed80d_0, local_t2p_l2423_81d544b1c5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2422_d11a2ed80d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("set")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2423_81d544b1c5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2423_81d544b1c5_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3(state, value_8, value_13, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l2422_d11a2ed80d_0.get()
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c = False
def fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c(state, local_t2p_l2577_5dbd7d6354_0, local_t2p_l2578_5d88f8a45d_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c"
    global _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c = True
    with state._heap.frame(state, (local_t2p_l2577_5dbd7d6354_0, local_t2p_l2578_5d88f8a45d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        if not _stmt_heap.force_collection:
            _target = local_t2p_l2577_5dbd7d6354_0.get()
            if _target.tag == 6:
                _slot = _descriptor_index.ordinary_slot(local_t2p_l2577_5dbd7d6354_0, local_t2p_l2578_5d88f8a45d_1, object_value=True)
                if _slot is not None:
                    _stmt_heap.poll()
                    return _slot >= 0
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2577_5dbd7d6354_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2579_b61526281f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2579_b61526281f_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2579_b61526281f_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 4
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2578_5d88f8a45d_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                        value_13 = value_12 == 4
                        if value_13:
                            value_15 = local_t2p_l2578_5d88f8a45d_1.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15.tag != 4:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_17)
                            value_14 = value_18
                        else:
                            value_19 = -(1.0)
                            value_14 = value_19
                        local_t2p_l2580_19b44a1460_19 = value_14
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l2578_5d88f8a45d_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("length")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_23, value_24)
                        value_26 = value_25
                        if not value_25:
                            value_27 = local_t2p_l2580_19b44a1460_19
                            value_28 = value_27 >= 0.0
                            value_29 = value_28
                            if value_28:
                                value_30 = local_t2p_l2580_19b44a1460_19
                                value_31 = local_t2p_l2579_b61526281f_6
                                if value_31.tag != 4:
                                    raise PortableFault(1, None)
                                value_32 = value_31._read(0)
                                value_33 = _roots.keep(len(value_32.encode('utf-16-le')) // 2)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                value_35 = float(value_34)
                                value_36 = value_30 < value_35
                                value_29 = value_36
                            value_26 = value_29
                        return value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l2579_b61526281f_6
                value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                value_39 = value_38 != 6
                if value_39:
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
            try:
                value_40 = local_t2p_l2579_b61526281f_6
                if value_40.tag != 6:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                value_44 = _storage._copy_798546d244897c(value_43, False)
                local_t2p_l2581_f154437e68_44 = value_44
                _roots.scopes[-1].append(local_t2p_l2581_f154437e68_44)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l2581_f154437e68_44
                value_48 = _storage._read_tag_798546d244897c(value_46, _stmt_stack[-1])
                value_49 = value_48 == 1
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2579_b61526281f_6
                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l2578_5d88f8a45d_1.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyDescriptor_175074____c2daade908(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = value_56.tag
                        value_58 = value_57 != 0
                        return value_58
                    except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l2581_f154437e68_44
                value_61 = _storage._read_tag_798546d244897c(value_59, _stmt_stack[-1])
                value_62 = value_61 == 30
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l2578_5d88f8a45d_1.get()
                    _stmt_stack[-1].append(value_64)
                    value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                    value_66 = value_65 == 4
                    value_63 = value_66
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l2581_f154437e68_44
                        if value_67.tag != 30:
                            raise PortableFault(1, None)
                        value_68 = value_67.cells[0].get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l2578_5d88f8a45d_1.get()
                        _stmt_stack[-1].append(value_70)
                        if value_70.tag != 4:
                            raise PortableFault(1, None)
                        value_71 = value_70._read(0)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_69, value_72)
                        local_t2p_l2582_efe31122bf_73 = value_73
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_75 = local_t2p_l2582_efe31122bf_73
                        value_76 = value_75 < 0.0
                        if value_76:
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
                        value_77 = local_t2p_l2581_f154437e68_44
                        if value_77.tag != 30:
                            raise PortableFault(1, None)
                        value_78 = value_77.cells[0].get()
                        _stmt_stack[-1].append(value_78)
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l2582_efe31122bf_73
                        value_81 = value_80
                        if math.isnan(value_81):
                            value_81 = 0
                        elif math.isinf(value_81):
                            value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                        else:
                            value_81 = int(value_81)
                        value_82 = int(value_81) & ((1 << 64) - 1)
                        if value_82 < 0 or value_82 >= len(value_79.cells):
                            raise PortableFault(1, None)
                        value_83 = value_79.cells[value_82].get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(True)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l2581_f154437e68_44
                value_89 = _storage._read_tag_798546d244897c(value_87, _stmt_stack[-1])
                value_90 = value_89 == 3
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l2578_5d88f8a45d_1.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _storage._read_tag_37f69ecb266d05(value_91, _roots.operands[-1])
                        value_93 = value_92 == 4
                        if value_93:
                            value_95 = local_t2p_l2578_5d88f8a45d_1.get()
                            _stmt_stack[-1].append(value_95)
                            if value_95.tag != 4:
                                raise PortableFault(1, None)
                            value_96 = value_95._read(0)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_97)
                            value_94 = value_98
                        else:
                            value_99 = -(1.0)
                            value_94 = value_99
                        local_t2p_l2583_dabd083a48_99 = value_94
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_101 = local_t2p_l2578_5d88f8a45d_1.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("length")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_103, value_104)
                        value_106 = value_105
                        if not value_105:
                            value_107 = local_t2p_l2583_dabd083a48_99
                            value_108 = value_107 >= 0.0
                            value_109 = value_108
                            if value_108:
                                value_110 = local_t2p_l2583_dabd083a48_99
                                value_111 = local_t2p_l2581_f154437e68_44
                                if value_111.tag != 3:
                                    raise PortableFault(1, None)
                                value_112 = value_111.cells[0].get()
                                _stmt_stack[-1].append(value_112)
                                if value_112 is None:
                                    raise PortableFault(1, None)
                                value_113 = value_112.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = len(value_113.cells)
                                value_115 = int(value_114) & ((1 << 64) - 1)
                                value_116 = float(value_115)
                                value_117 = value_110 < value_116
                                value_109 = value_117
                            value_118 = value_109
                            if value_109:
                                value_119 = local_t2p_l2581_f154437e68_44
                                if value_119.tag != 3:
                                    raise PortableFault(1, None)
                                value_120 = value_119.cells[1].get()
                                _stmt_stack[-1].append(value_120)
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l2583_dabd083a48_99
                                value_123 = value_122
                                if math.isnan(value_123):
                                    value_123 = 0
                                elif math.isinf(value_123):
                                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                else:
                                    value_123 = int(value_123)
                                value_124 = int(value_123) & ((1 << 64) - 1)
                                if value_124 < 0 or value_124 >= len(value_121.cells):
                                    raise PortableFault(1, None)
                                value_125 = value_121.cells[value_124].get()
                                value_118 = value_125
                            value_106 = value_118
                        if value_106:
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
                value_126 = local_t2p_l2579_b61526281f_6
                if value_126.tag != 6:
                    raise PortableFault(1, None)
                value_127 = value_126._read(0)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l2578_5d88f8a45d_1.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_128, value_131)
                local_t2p_l2584_b154e8de5a_132 = value_132
            except (_Return, _Thrown) as _stmt_error:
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
                value_134 = local_t2p_l2584_b154e8de5a_132
                value_135 = value_134 >= 0.0
                return value_135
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

_linked_fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4 = False
def fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4(state, local_t2p_l2710_67b7d7cf94_0, local_t2p_l2711_8a6a3db1e7_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4"
    global _linked_fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectIsFrozen_251533____d276ad9ba4 = True
    with state._heap.frame(state, (local_t2p_l2710_67b7d7cf94_0, local_t2p_l2711_8a6a3db1e7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2711_8a6a3db1e7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_testObjectIntegrity_25026_347ff76caa(state, value_7, value_8)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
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

_linked_fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a = False
def fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a(state, local_t2p_l2933_9b1cc9eca3_0, local_t2p_l2934_7e0236214c_1):
    "Generated function: fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a"
    global _linked_fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_mathSign_273151____3dbbc5665a = True
    with state._heap.frame(state, (local_t2p_l2933_9b1cc9eca3_0, local_t2p_l2934_7e0236214c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2934_7e0236214c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberArg_272292____73249199c5(state, value_4, value_5)
                local_t2p_l2935_618f3a027c_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2935_618f3a027c_6
                value_9 = value_8 > 0.0
                if value_9:
                    try:
                        value_10 = 1.0
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_10,))
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = local_t2p_l2935_618f3a027c_6
                value_13 = value_12 < 0.0
                if value_13:
                    try:
                        value_14 = -(1.0)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_15,))
                        _roots.operands[0].append(value_16)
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
            try:
                value_17 = local_t2p_l2935_618f3a027c_6
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_18,))
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_t2p_rt_core_ts_numberValueOf_276808____177bd68f3a = False
def fn_t2p_rt_core_ts_numberValueOf_276808____177bd68f3a(state, local_t2p_l2967_7e3f89cce7_0, local_t2p_l2968_14d9bf9c0d_1):
    "Generated function: fn_t2p_rt_core_ts_numberValueOf_276808____177bd68f3a"
    global _linked_fn_t2p_rt_core_ts_numberValueOf_276808____177bd68f3a, unit_232313f05355, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_numberValueOf_276808____177bd68f3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_numberValueOf_276808____177bd68f3a = True
    with state._heap.frame(state, (local_t2p_l2967_7e3f89cce7_0, local_t2p_l2968_14d9bf9c0d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2967_7e3f89cce7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("valueOf")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b(state, value_5, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_8)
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

_linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1199_a245c198ae = False
def fn_t2p_rt_core_ts_rangeErrorClassCache_1199_a245c198ae(state):
    "Generated function: fn_t2p_rt_core_ts_rangeErrorClassCache_1199_a245c198ae"
    global _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1199_a245c198ae, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1199_a245c198ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_rangeErrorClassCache_1199_a245c198ae = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_referenceErrorClassCache__0b97eff116 = False
def fn_t2p_rt_core_ts_referenceErrorClassCache__0b97eff116(state):
    "Generated function: fn_t2p_rt_core_ts_referenceErrorClassCache__0b97eff116"
    global _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__0b97eff116, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__0b97eff116:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__0b97eff116 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_parseFloatCache_12659___i_e4666a3329 = False
def fn_t2p_rt_core_ts_parseFloatCache_12659___i_e4666a3329(state):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCache_12659___i_e4666a3329"
    global _linked_fn_t2p_rt_core_ts_parseFloatCache_12659___i_e4666a3329, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseFloatCache_12659___i_e4666a3329:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseFloatCache_12659___i_e4666a3329 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_objectPrototype_13686___i_e3019f540c = False
def fn_t2p_rt_core_ts_objectPrototype_13686___i_e3019f540c(state):
    "Generated function: fn_t2p_rt_core_ts_objectPrototype_13686___i_e3019f540c"
    global _linked_fn_t2p_rt_core_ts_objectPrototype_13686___i_e3019f540c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectPrototype_13686___i_e3019f540c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectPrototype_13686___i_e3019f540c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _stmt_stack[-1].append(value_1)
                        with _roots.heap.scope_context:
                            try:
                                value_2 = _Vector([], 0)
                                local_t2p_l45792_7f3d7a1172_2 = _roots.bind(_Cell(value_2))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4 = _roots.keep(local_t2p_l45792_7f3d7a1172_2)
                            value_5 = value_4
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa._empty_0
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_8)
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l45793_2db61cb154_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l45793_2db61cb154_9)
                            value_12 = value_11
                        with _roots.heap.scope_context:
                            try:
                                value_13 = _Vector([], 0)
                                local_t2p_l45794_92af3b6628_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l45794_92af3b6628_13)
                            value_16 = value_15
                        value_17 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8(value_1, "", "", value_5, value_6, value_7, value_8, "", True, False, "", value_12, value_16))
                        local_t2p_l45795_a7179351ab_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l45795_a7179351ab_17)
                    value_20 = value_19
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_185435_done___ini_6e6e757dac = False
def fn_t2p_rt_core_ts_t2p_top_185435_done___ini_6e6e757dac(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185435_done___ini_6e6e757dac"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185435_done___ini_6e6e757dac, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185435_done___ini_6e6e757dac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_185435_done___ini_6e6e757dac = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_185435____890563ad2b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188491_done___ini_a82938b95b = False
def fn_t2p_rt_core_ts_t2p_top_188491_done___ini_a82938b95b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188491_done___ini_a82938b95b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188491_done___ini_a82938b95b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188491_done___ini_a82938b95b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_188491_done___ini_a82938b95b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_188491____54b340a8f4(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_292799_done___ini_199a3189b3 = False
def fn_t2p_rt_core_ts_t2p_top_292799_done___ini_199a3189b3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292799_done___ini_199a3189b3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292799_done___ini_199a3189b3, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292799_done___ini_199a3189b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_292799_done___ini_199a3189b3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_292799____ee8d872ebd(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e3427bce78 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e3427bce78(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e3427bce78"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e3427bce78, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e3427bce78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e3427bce78 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_73b82139e0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_938832823d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_938832823d(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_938832823d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_938832823d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_938832823d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_938832823d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_errorPrototype_83688___in_8afbf60461(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1bce63a424 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1bce63a424(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1bce63a424"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1bce63a424, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1bce63a424:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1bce63a424 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_185300_done___ini_0e9da51cbd(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e18526ee35(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e18526ee35"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_185435_done___ini_6e6e757dac(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e165212ccf = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e165212ccf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e165212ccf"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e165212ccf, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e165212ccf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e165212ccf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_185578_done___ini_a12d92524d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f203816f9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f203816f9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f203816f9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f203816f9, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f203816f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4f203816f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_185895_done___ini_775d1b31fe(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_893d9966e3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_893d9966e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_893d9966e3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_893d9966e3, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_893d9966e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_893d9966e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_185948_done___ini_2703ec75ed(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_de7fe2dd98 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_de7fe2dd98(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_de7fe2dd98"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_de7fe2dd98, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_de7fe2dd98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_de7fe2dd98 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_186140_done___ini_6867bb903d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d3f72558 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d3f72558(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d3f72558"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d3f72558, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d3f72558:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a7d3f72558 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_186864_done___ini_ad0f2f301f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_27f7c7cfab = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_27f7c7cfab(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_27f7c7cfab"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_27f7c7cfab, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_27f7c7cfab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_27f7c7cfab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_187524_done___ini_f828ac54ec(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f22ef01425 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f22ef01425(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f22ef01425"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f22ef01425, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f22ef01425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f22ef01425 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_188666_done___ini_7340e9cd2d(state)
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
