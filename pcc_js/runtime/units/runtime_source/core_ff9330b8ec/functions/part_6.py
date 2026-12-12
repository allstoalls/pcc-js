# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _key_comparison
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b = False
def fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, local_t2p_l669_b5eb9cb06d_0):
    "Generated function: fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b"
    global _linked_fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l669_b5eb9cb06d_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l669_b5eb9cb06d_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3 = False
def fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, local_t2p_l681_68a5fc9c41_0):
    "Generated function: fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3"
    global _linked_fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.ordinary_prototype(local_t2p_l681_68a5fc9c41_0)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l681_68a5fc9c41_0, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l681_68a5fc9c41_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l681_68a5fc9c41_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                _stmt_stack[-1].append(value_4)
                value_6 = _storage._read_tag_798546d244897c(value_4, _stmt_stack[-1])
                value_7 = value_6 == 1
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l681_68a5fc9c41_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyPrototype_175540____db836f6984(state, value_11)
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
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l681_68a5fc9c41_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                value_16 = value_15 != ""
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l681_68a5fc9c41_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                        value_20 = "t2p: " + value_19
                        value_21 = value_20 + " prototype identity is unproved"
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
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
            try:
                value_24 = local_t2p_l681_68a5fc9c41_0.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9 = False
def fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9"
    global _linked_fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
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
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_8,))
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

_linked_fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af = False
def fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af(state, local_t2p_l705_e7f5534963_0, local_t2p_l706_09657225a7_1, local_t2p_l707_808941561b_2):
    "Generated function: fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af"
    global _linked_fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af = True
    with state._heap.frame(state, (local_t2p_l705_e7f5534963_0, local_t2p_l706_09657225a7_1, local_t2p_l707_808941561b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l705_e7f5534963_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l706_09657225a7_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l708_5e30f2c0b4_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l708_5e30f2c0b4_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l707_808941561b_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l709_b1faa52625_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l709_b1faa52625_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(32, [value_8, value_13, value_14, value_15, value_17, value_22])
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_6, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = value_25
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_26,))
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7 = False
def fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, local_t2p_l800_01416cdfca_0, local_t2p_l801_04995216b3_1, local_t2p_l802_ff0ab0d4d6_2, local_t2p_l803_d977491218_3, local_t2p_l804_35ac0914a3_4, local_t2p_l805_7b21692dbc_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7"
    global _linked_fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7 = True
    with state._heap.frame(state, (local_t2p_l800_01416cdfca_0, local_t2p_l801_04995216b3_1, local_t2p_l802_ff0ab0d4d6_2, local_t2p_l803_d977491218_3, local_t2p_l804_35ac0914a3_4, local_t2p_l805_7b21692dbc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _slot = None
            if not _stmt_heap.force_collection:
                _slot = _descriptor_index.ordinary_slot(local_t2p_l800_01416cdfca_0, local_t2p_l801_04995216b3_1)
            if _slot is not None:
                local_t2p_l809_89e6ac0d34_145 = float(_slot)
                _stmt_heap.poll()
            else:
                _stmt_stack.append([])
                try:
                    value_7 = local_t2p_l800_01416cdfca_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                    value_12 = value_11 == 34
                    value_13 = value_12
                    if value_12:
                        value_14 = local_t2p_l801_04995216b3_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                        value_16 = value_15 == 4
                        value_13 = value_16
                    if value_13:
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l801_04995216b3_1.get()
                            _stmt_stack[-1].append(value_17)
                            if value_17.tag != 4:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            value_19 = "Failed to set a named property '" + value_18
                            value_20 = value_19 + "' on 'WindowProperties': Named property setter is not supported."
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_21)
                            _stmt_stack[-1].append(value_22)
                        except (_Return, _Thrown) as _stmt_error:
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
                try:
                    value_23 = local_t2p_l800_01416cdfca_0.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                    value_26 = _storage._copy_798546d244897c(value_25, False)
                    local_t2p_l806_16615175a1_26 = value_26
                    _roots.scopes[-1].append(local_t2p_l806_16615175a1_26)
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    value_28 = local_t2p_l806_16615175a1_26
                    value_30 = _storage._read_tag_798546d244897c(value_28, _stmt_stack[-1])
                    value_31 = value_30 == 16
                    if value_31:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l806_16615175a1_26
                            if value_32.tag != 16:
                                raise PortableFault(1, None)
                            value_33 = value_32.cells[4].get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l801_04995216b3_1.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l802_ff0ab0d4d6_2.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l803_d977491218_3.get()
                            value_39 = value_38
                            if value_38:
                                value_40 = local_t2p_l804_35ac0914a3_4.get()
                                value_39 = value_40
                            value_41 = value_39
                            if value_39:
                                value_42 = local_t2p_l805_7b21692dbc_5.get()
                                value_41 = value_42
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_43 = value_33.invoke(value_35, value_37, value_41, False)
                        except (_Return, _Thrown) as _stmt_error:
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
                    value_44 = local_t2p_l806_16615175a1_26
                    value_46 = _storage._read_tag_798546d244897c(value_44, _stmt_stack[-1])
                    value_47 = value_46 == 3
                    value_48 = value_47
                    if value_47:
                        value_49 = local_t2p_l801_04995216b3_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _storage._read_tag_37f69ecb266d05(value_49, _roots.operands[-1])
                        value_51 = value_50 == 4
                        value_48 = value_51
                    value_52 = value_48
                    if value_48:
                        value_53 = local_t2p_l801_04995216b3_1.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53.tag != 4:
                            raise PortableFault(1, None)
                        value_54 = value_53._read(0)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_55)
                        value_57 = value_56 >= 0.0
                        value_52 = value_57
                    if value_52:
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l803_d977491218_3.get()
                            value_59 = not (value_58)
                            value_60 = value_59
                            if not value_59:
                                value_61 = local_t2p_l804_35ac0914a3_4.get()
                                value_62 = not (value_61)
                                value_60 = value_62
                            value_63 = value_60
                            if not value_60:
                                value_64 = local_t2p_l805_7b21692dbc_5.get()
                                value_65 = not (value_64)
                                value_63 = value_65
                            if value_63:
                                _stmt_stack.append([])
                                try:
                                    value_66 = _Cell("t2p: defining array exotic descriptors is not translated yet")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_66)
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
                            value_68 = local_t2p_l800_01416cdfca_0.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l801_04995216b3_1.get()
                            _stmt_stack[-1].append(value_70)
                            if value_70.tag != 4:
                                raise PortableFault(1, None)
                            value_71 = value_70._read(0)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_72)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l802_ff0ab0d4d6_2.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayDefineData_45973____017dd32c7e(state, value_69, value_74, value_77)
                        except (_Return, _Thrown) as _stmt_error:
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
                    value_79 = local_t2p_l806_16615175a1_26
                    value_81 = _storage._read_tag_798546d244897c(value_79, _stmt_stack[-1])
                    value_82 = value_81 == 30
                    value_83 = value_82
                    if value_82:
                        value_84 = local_t2p_l801_04995216b3_1.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _storage._read_tag_37f69ecb266d05(value_84, _roots.operands[-1])
                        value_86 = value_85 == 4
                        value_83 = value_86
                    if value_83:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l806_16615175a1_26
                                if value_87.tag != 30:
                                    raise PortableFault(1, None)
                                value_88 = value_87.cells[0].get()
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l801_04995216b3_1.get()
                                _stmt_stack[-1].append(value_90)
                                if value_90.tag != 4:
                                    raise PortableFault(1, None)
                                value_91 = value_90._read(0)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_89, value_92)
                                local_t2p_l807_11a7516021_93 = value_93
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l807_11a7516021_93
                                value_96 = value_95 < 0.0
                                if value_96:
                                    _stmt_stack.append([])
                                    try:
                                        value_97 = local_t2p_l801_04995216b3_1.get()
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(value_98)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_99)
                                        value_101 = "Cannot redefine property: " + value_100
                                        value_102 = value_101 + ""
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_103)
                                        _stmt_stack[-1].append(value_104)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_105 = local_t2p_l806_16615175a1_26
                                if value_105.tag != 30:
                                    raise PortableFault(1, None)
                                value_106 = value_105.cells[0].get()
                                _stmt_stack[-1].append(value_106)
                                if value_106 is None:
                                    raise PortableFault(1, None)
                                value_107 = value_106.get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l807_11a7516021_93
                                value_109 = value_108
                                if math.isnan(value_109):
                                    value_109 = 0
                                elif math.isinf(value_109):
                                    value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                else:
                                    value_109 = int(value_109)
                                value_110 = int(value_109) & ((1 << 64) - 1)
                                if value_110 < 0 or value_110 >= len(value_107.cells):
                                    raise PortableFault(1, None)
                                value_111 = value_107.cells[value_110].get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(True)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_112, value_113)
                                _stmt_stack[-1].append(value_114)
                                local_t2p_l808_fcfd6368a8_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l808_fcfd6368a8_114)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l803_d977491218_3.get()
                                value_117 = not (value_116)
                                value_118 = value_117
                                if not value_117:
                                    value_119 = local_t2p_l804_35ac0914a3_4.get()
                                    value_120 = not (value_119)
                                    value_118 = value_120
                                value_121 = value_118
                                if not value_118:
                                    value_122 = local_t2p_l805_7b21692dbc_5.get()
                                    value_121 = value_122
                                value_123 = value_121
                                if not value_121:
                                    value_124 = local_t2p_l802_ff0ab0d4d6_2.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l808_fcfd6368a8_114
                                    value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_126, value_129)
                                    value_131 = not (value_130)
                                    value_123 = value_131
                                if value_123:
                                    _stmt_stack.append([])
                                    try:
                                        value_132 = local_t2p_l801_04995216b3_1.get()
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_134)
                                        value_136 = "Cannot redefine property: " + value_135
                                        value_137 = value_136 + ""
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_138)
                                        _stmt_stack[-1].append(value_139)
                                    except (_Return, _Thrown) as _stmt_error:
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
                    value_140 = local_t2p_l800_01416cdfca_0.get()
                    _stmt_stack[-1].append(value_140)
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = local_t2p_l801_04995216b3_1.get()
                    _stmt_stack[-1].append(value_142)
                    value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                    _stmt_stack[-1].append(value_143)
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_141, value_144)
                    local_t2p_l809_89e6ac0d34_145 = value_145
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_147 = local_t2p_l809_89e6ac0d34_145
                value_148 = value_147 < 0.0
                value_149 = value_148
                if value_148:
                    value_150 = local_t2p_l800_01416cdfca_0.get()
                    _stmt_stack[-1].append(value_150)
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150.get()
                    _stmt_stack[-1].append(value_151)
                    value_152 = (value_151._fields[8].get() if value_151._addressed & (1 << 8) else value_151._fields[8])
                    value_153 = not (value_152)
                    value_149 = value_153
                if value_149:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l801_04995216b3_1.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _storage._copy_37f69ecb266d05(value_154, False)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_156)
                        value_158 = "Cannot add property " + value_157
                        value_159 = value_158 + ", object is not extensible"
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_160)
                        _stmt_stack[-1].append(value_161)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_162 = local_t2p_l801_04995216b3_1.get()
                        value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                        value_164 = local_t2p_l802_ff0ab0d4d6_2.get()
                        value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_168 = local_t2p_l803_d977491218_3.get()
                        value_169 = local_t2p_l804_35ac0914a3_4.get()
                        value_170 = local_t2p_l805_7b21692dbc_5.get()
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_163, value_165, value_166, value_167, False, value_168, value_169, value_170, "")
                        local_t2p_l810_81e3dd0f30_171 = _roots.bind(_Cell(value_171))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_173 = _roots.keep(local_t2p_l810_81e3dd0f30_171)
                    value_174 = value_173
                local_t2p_l811_dbc73851c1_174 = value_174
                _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_174)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_176 = local_t2p_l809_89e6ac0d34_145
                value_177 = value_176 >= 0.0
                if value_177:
                    try:
                        value_178 = None
                        try:
                            value_180 = local_t2p_l800_01416cdfca_0.get()
                            if value_180 is None:
                                raise PortableFault(1, None)
                            value_181 = value_180.get()
                            value_182 = (value_181._fields[3].get() if value_181._addressed & (1 << 3) else value_181._fields[3])
                            if value_182 is None:
                                raise PortableFault(1, None)
                            value_183 = value_182.get()
                            value_179 = value_183
                        except PortableFault as value_184:
                            value_178 = value_184
                            value_179 = None
                        value_185 = local_t2p_l809_89e6ac0d34_145
                        value_186 = value_185
                        if math.isnan(value_186):
                            value_186 = 0
                        elif math.isinf(value_186):
                            value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                        else:
                            value_186 = int(value_186)
                        value_187 = int(value_186) & ((1 << 64) - 1)
                        value_188 = local_t2p_l811_dbc73851c1_174
                        if value_178 is not None:
                            raise value_178
                        if value_187 < 0 or value_187 >= len(value_179.cells):
                            raise PortableFault(1, None)
                        value_179.cells[value_187].value = value_188
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l800_01416cdfca_0.get()
                        _stmt_stack[-1].append(value_189)
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = (value_190._fields[3].get() if value_190._addressed & (1 << 3) else value_190._fields[3])
                        _stmt_stack[-1].append(value_191)
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l811_dbc73851c1_174
                        value_194 = value_192.capacity
                        try:
                            value_192.cells.append(_Cell(value_193))
                            value_195 = len(value_192.cells)
                            value_192.capacity = value_194 if value_195 <= value_194 else max(value_195, max(1, value_194 * 2))
                            if value_192.capacity != value_194:
                                value_192.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156 = False
def fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, local_t2p_l812_8be75d12a9_0, local_t2p_l813_c80be2be52_1, local_t2p_l814_96e50a172b_2, local_t2p_l815_2b5c5f8886_3, local_t2p_l816_7a38bb7514_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156"
    global _linked_fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156 = True
    with state._heap.frame(state, (local_t2p_l812_8be75d12a9_0, local_t2p_l813_c80be2be52_1, local_t2p_l814_96e50a172b_2, local_t2p_l815_2b5c5f8886_3, local_t2p_l816_7a38bb7514_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l812_8be75d12a9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l813_c80be2be52_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l814_96e50a172b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l815_2b5c5f8886_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l816_7a38bb7514_4.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_73e301235121.fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058(state, value_7, value_11, value_14, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994 = False
def fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, local_t2p_l850_0b696ecda2_0, local_t2p_l851_e0ba5d4a20_1, local_t2p_l852_424eb2d74c_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994"
    global _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.own_data(local_t2p_l850_0b696ecda2_0.get(), local_t2p_l851_e0ba5d4a20_1)
            if _value is not None:
                _result = _storage._copy_37f69ecb266d05(_value, False)
                state._heap.poll((state, local_t2p_l850_0b696ecda2_0, local_t2p_l851_e0ba5d4a20_1, local_t2p_l852_424eb2d74c_2, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l850_0b696ecda2_0, local_t2p_l851_e0ba5d4a20_1, local_t2p_l852_424eb2d74c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l850_0b696ecda2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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
            try:
                value_8 = local_t2p_l850_0b696ecda2_0.get()
                if value_8.tag != 6:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_798546d244897c(value_11, False)
                local_t2p_l853_a16b08583d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l853_a16b08583d_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l853_a16b08583d_12
                value_16 = _storage._read_tag_798546d244897c(value_14, _stmt_stack[-1])
                value_17 = value_16 == 1
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l850_0b696ecda2_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l851_e0ba5d4a20_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l852_424eb2d74c_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyGet_170452____facfa277ec(state, value_20, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l853_a16b08583d_12
                value_30 = _storage._read_tag_798546d244897c(value_28, _stmt_stack[-1])
                value_31 = value_30 == 30
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l851_e0ba5d4a20_1.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                    value_35 = value_34 == 4
                    value_32 = value_35
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l853_a16b08583d_12
                        if value_36.tag != 30:
                            raise PortableFault(1, None)
                        value_37 = value_36.cells[0].get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l851_e0ba5d4a20_1.get()
                        _stmt_stack[-1].append(value_39)
                        if value_39.tag != 4:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_38, value_41)
                        local_t2p_l854_15d1a88b43_42 = value_42
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l854_15d1a88b43_42
                        value_45 = value_44 < 0.0
                        if value_45:
                            value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _stmt_stack[-1].append(value_47)
                            value_46 = value_47
                        else:
                            value_48 = local_t2p_l853_a16b08583d_12
                            if value_48.tag != 30:
                                raise PortableFault(1, None)
                            value_49 = value_48.cells[0].get()
                            _stmt_stack[-1].append(value_49)
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l854_15d1a88b43_42
                            value_52 = value_51
                            if math.isnan(value_52):
                                value_52 = 0
                            elif math.isinf(value_52):
                                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                            else:
                                value_52 = int(value_52)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            if value_53 < 0 or value_53 >= len(value_50.cells):
                                raise PortableFault(1, None)
                            value_54 = value_50.cells[value_53].get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_46 = value_57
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
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l853_a16b08583d_12
                value_60 = _storage._read_tag_798546d244897c(value_58, _stmt_stack[-1])
                value_61 = value_60 == 3
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l851_e0ba5d4a20_1.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = _storage._read_tag_37f69ecb266d05(value_63, _roots.operands[-1])
                    value_65 = value_64 == 4
                    value_62 = value_65
                if value_62:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l851_e0ba5d4a20_1.get()
                        _stmt_stack[-1].append(value_66)
                        if value_66.tag != 4:
                            raise PortableFault(1, None)
                        value_67 = value_66._read(0)
                        value_68 = value_67 == "length"
                        if value_68:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l853_a16b08583d_12
                                if value_69.tag != 3:
                                    raise PortableFault(1, None)
                                value_70 = value_69.cells[2].get()
                                _stmt_stack[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_73)
                                _stmt_stack[-1].append(value_74)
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
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l851_e0ba5d4a20_1.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75.tag != 4:
                            raise PortableFault(1, None)
                        value_76 = value_75._read(0)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_77)
                        local_t2p_l855_9448e4b991_78 = value_78
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l855_9448e4b991_78
                        value_81 = value_80 >= 0.0
                        value_82 = value_81
                        if value_81:
                            value_83 = local_t2p_l855_9448e4b991_78
                            value_84 = local_t2p_l853_a16b08583d_12
                            if value_84.tag != 3:
                                raise PortableFault(1, None)
                            value_85 = value_84.cells[0].get()
                            _stmt_stack[-1].append(value_85)
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            _stmt_stack[-1].append(value_86)
                            value_87 = len(value_86.cells)
                            value_88 = int(value_87) & ((1 << 64) - 1)
                            value_89 = float(value_88)
                            value_90 = value_83 < value_89
                            value_82 = value_90
                        value_91 = value_82
                        if value_82:
                            value_92 = local_t2p_l853_a16b08583d_12
                            if value_92.tag != 3:
                                raise PortableFault(1, None)
                            value_93 = value_92.cells[1].get()
                            _stmt_stack[-1].append(value_93)
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l855_9448e4b991_78
                            value_96 = value_95
                            if math.isnan(value_96):
                                value_96 = 0
                            elif math.isinf(value_96):
                                value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                            else:
                                value_96 = int(value_96)
                            value_97 = int(value_96) & ((1 << 64) - 1)
                            if value_97 < 0 or value_97 >= len(value_94.cells):
                                raise PortableFault(1, None)
                            value_98 = value_94.cells[value_97].get()
                            value_91 = value_98
                        if value_91:
                            try:
                                value_99 = local_t2p_l853_a16b08583d_12
                                if value_99.tag != 3:
                                    raise PortableFault(1, None)
                                value_100 = value_99.cells[0].get()
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                value_102 = local_t2p_l855_9448e4b991_78
                                value_103 = value_102
                                if math.isnan(value_103):
                                    value_103 = 0
                                elif math.isinf(value_103):
                                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                                else:
                                    value_103 = int(value_103)
                                value_104 = int(value_103) & ((1 << 64) - 1)
                                if value_104 < 0 or value_104 >= len(value_101.cells):
                                    raise PortableFault(1, None)
                                value_105 = value_101.cells[value_104].get()
                                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                _roots.operands[0].append(value_106)
                                return value_106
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
                value_107 = local_t2p_l850_0b696ecda2_0.get()
                if value_107.tag != 6:
                    raise PortableFault(1, None)
                value_108 = value_107._read(0)
                local_t2p_l856_5b0935ece8_108 = _roots.bind(_Cell(value_108))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_110 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_110:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l856_5b0935ece8_108.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l851_e0ba5d4a20_1.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_112, value_115)
                                    local_t2p_l857_d26d744a14_116 = value_116
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_118 = local_t2p_l857_d26d744a14_116
                                    value_119 = value_118 >= 0.0
                                    if value_119:
                                        def value_120():
                                            nonlocal local_t2p_l857_d26d744a14_116
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_121 = local_t2p_l856_5b0935ece8_108.get()
                                                    if value_121 is None:
                                                        raise PortableFault(1, None)
                                                    value_122 = value_121.get()
                                                    value_123 = (value_122._fields[3].get() if value_122._addressed & (1 << 3) else value_122._fields[3])
                                                    if value_123 is None:
                                                        raise PortableFault(1, None)
                                                    value_124 = value_123.get()
                                                    value_125 = local_t2p_l857_d26d744a14_116
                                                    value_126 = value_125
                                                    if math.isnan(value_126):
                                                        value_126 = 0
                                                    elif math.isinf(value_126):
                                                        value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                    else:
                                                        value_126 = int(value_126)
                                                    value_127 = int(value_126) & ((1 << 64) - 1)
                                                    if value_127 < 0 or value_127 >= len(value_124.cells):
                                                        raise PortableFault(1, None)
                                                    value_128 = value_124.cells[value_127].get()
                                                    local_t2p_l858_b94bc366e1_128 = value_128
                                                    _roots.scopes[-1].append(local_t2p_l858_b94bc366e1_128)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_130 = local_t2p_l858_b94bc366e1_128
                                                    if value_130 is None:
                                                        raise PortableFault(1, None)
                                                    value_131 = value_130.get()
                                                    _stmt_stack[-1].append(value_131)
                                                    value_132 = (value_131._fields[8].get() if value_131._addressed & (1 << 8) else value_131._fields[8])
                                                    value_133 = value_132 == ""
                                                    value_134 = value_133
                                                    if value_133:
                                                        value_135 = local_t2p_l858_b94bc366e1_128
                                                        if value_135 is None:
                                                            raise PortableFault(1, None)
                                                        value_136 = value_135.get()
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = (value_136._fields[4].get() if value_136._addressed & (1 << 4) else value_136._fields[4])
                                                        value_138 = not (value_137)
                                                        value_134 = value_138
                                                    value_139 = value_134
                                                    if value_134:
                                                        value_140 = local_t2p_l856_5b0935ece8_108.get()
                                                        _stmt_stack[-1].append(value_140)
                                                        if value_140 is None:
                                                            raise PortableFault(1, None)
                                                        value_141 = value_140.get()
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = (value_141._fields[5].get() if value_141._addressed & (1 << 5) else value_141._fields[5])
                                                        _stmt_stack[-1].append(value_142)
                                                        value_144 = _storage._read_tag_798546d244897c(value_142, _stmt_stack[-1])
                                                        value_145 = value_144 != 31
                                                        value_139 = value_145
                                                    if value_139:
                                                        with _roots.heap.statement_context:
                                                            value_146 = local_t2p_l858_b94bc366e1_128
                                                            if value_146 is None:
                                                                raise PortableFault(1, None)
                                                            value_147 = value_146.get()
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = (value_147._fields[1].get() if value_147._addressed & (1 << 1) else value_147._fields[1])
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                                            _stmt_stack[-1].append(value_149)
                                                            _roots.operands[0].append(value_149)
                                                            return (value_149,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_150 = local_t2p_l858_b94bc366e1_128
                                                    if value_150 is None:
                                                        raise PortableFault(1, None)
                                                    value_151 = value_150.get()
                                                    _stmt_stack[-1].append(value_151)
                                                    value_152 = (value_151._fields[8].get() if value_151._addressed & (1 << 8) else value_151._fields[8])
                                                    value_153 = value_152 != ""
                                                    if value_153:
                                                        with _roots.heap.statement_context:
                                                            value_154 = local_t2p_l856_5b0935ece8_108.get()
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = _Cell(value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = local_t2p_l858_b94bc366e1_128
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_materializeGlobalProperty_23eee0fea1(state, value_155, value_157)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_159 = local_t2p_l858_b94bc366e1_128
                                                    if value_159 is None:
                                                        raise PortableFault(1, None)
                                                    value_160 = value_159.get()
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = (value_160._fields[8].get() if value_160._addressed & (1 << 8) else value_160._fields[8])
                                                    value_162 = value_161 != ""
                                                    if value_162:
                                                        with _roots.heap.statement_context:
                                                            value_163 = local_t2p_l858_b94bc366e1_128
                                                            if value_163 is None:
                                                                raise PortableFault(1, None)
                                                            value_164 = value_163.get()
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = (value_164._fields[8].get() if value_164._addressed & (1 << 8) else value_164._fields[8])
                                                            value_166 = "t2p: " + value_165
                                                            value_167 = value_166 + " needs its original builtin value protocol"
                                                            value_168 = _Cell(value_167)
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            _roots.operands[0].append(value_169)
                                                            return (value_169,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_170 = local_t2p_l858_b94bc366e1_128
                                                    if value_170 is None:
                                                        raise PortableFault(1, None)
                                                    value_171 = value_170.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = (value_171._fields[4].get() if value_171._addressed & (1 << 4) else value_171._fields[4])
                                                    value_173 = not (value_172)
                                                    if value_173:
                                                        with _roots.heap.statement_context:
                                                            value_174 = local_t2p_l856_5b0935ece8_108.get()
                                                            _stmt_stack[-1].append(value_174)
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = local_t2p_l858_b94bc366e1_128
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownDataValue_25504____8f5a90a91d(state, value_175, value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            _roots.operands[0].append(value_178)
                                                            return (value_178,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_179 = local_t2p_l858_b94bc366e1_128
                                                    if value_179 is None:
                                                        raise PortableFault(1, None)
                                                    value_180 = value_179.get()
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = (value_180._fields[2].get() if value_180._addressed & (1 << 2) else value_180._fields[2])
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = _storage._read_tag_37f69ecb266d05(value_181, _roots.operands[-1])
                                                    value_183 = value_182 == 0
                                                    if value_183:
                                                        with _roots.heap.statement_context:
                                                            value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                            _stmt_stack[-1].append(value_184)
                                                            _roots.operands[0].append(value_184)
                                                            return (value_184,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_185 = local_t2p_l858_b94bc366e1_128
                                                    if value_185 is None:
                                                        raise PortableFault(1, None)
                                                    value_186 = value_185.get()
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = (value_186._fields[2].get() if value_186._addressed & (1 << 2) else value_186._fields[2])
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = _Cell(value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    value_190 = local_t2p_l852_424eb2d74c_2.get()
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = _storage._copy_37f69ecb266d05(value_190, False)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = _Cell(value_191)
                                                    _stmt_stack[-1].append(value_192)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_193 = _Vector([], 0)
                                                            local_t2p_l859_766004e18a_193 = _roots.bind(_Cell(value_193))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_195 = _roots.keep(local_t2p_l859_766004e18a_193)
                                                        value_196 = value_195
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_189, value_192, value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    _roots.operands[0].append(value_198)
                                                    return (value_198,)
                                        _forwarded = value_120()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l856_5b0935ece8_108.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_200)
                                    _stmt_stack[-1].append(value_201)
                                    local_t2p_l860_be2c5d7a16_201 = _roots.bind(_Cell(value_201))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_203 = local_t2p_l860_be2c5d7a16_201.get()
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _storage._read_tag_37f69ecb266d05(value_203, _roots.operands[-1])
                                    value_205 = value_204 != 6
                                    if value_205:
                                        def value_206():
                                            nonlocal local_t2p_l857_d26d744a14_116
                                            _stmt_stack.append([])
                                            try:
                                                value_207 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                _stmt_stack[-1].append(value_207)
                                                _roots.operands[0].append(value_207)
                                                return (value_207,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_206()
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
                                    value_208 = local_t2p_l860_be2c5d7a16_201.get()
                                    if value_208.tag != 6:
                                        raise PortableFault(1, None)
                                    value_209 = value_208._read(0)
                                    local_t2p_l856_5b0935ece8_108.value = value_209
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_210 = local_t2p_l856_5b0935ece8_108.get()
                                    if value_210 is None:
                                        raise PortableFault(1, None)
                                    value_211 = value_210.get()
                                    value_212 = (value_211._fields[5].get() if value_211._addressed & (1 << 5) else value_211._fields[5])
                                    value_213 = _storage._copy_798546d244897c(value_212, False)
                                    local_t2p_l861_4b34706d3a_213 = value_213
                                    _roots.scopes[-1].append(local_t2p_l861_4b34706d3a_213)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_215 = local_t2p_l861_4b34706d3a_213
                                    value_217 = _storage._read_tag_798546d244897c(value_215, _stmt_stack[-1])
                                    value_218 = value_217 == 3
                                    value_219 = value_218
                                    if not value_218:
                                        value_220 = local_t2p_l861_4b34706d3a_213
                                        value_222 = _storage._read_tag_798546d244897c(value_220, _stmt_stack[-1])
                                        value_223 = value_222 == 30
                                        value_219 = value_223
                                    value_224 = value_219
                                    if not value_219:
                                        value_225 = local_t2p_l861_4b34706d3a_213
                                        value_227 = _storage._read_tag_798546d244897c(value_225, _stmt_stack[-1])
                                        value_228 = value_227 == 1
                                        value_224 = value_228
                                    if value_224:
                                        def value_229():
                                            nonlocal local_t2p_l857_d26d744a14_116
                                            _stmt_stack.append([])
                                            try:
                                                value_230 = local_t2p_l860_be2c5d7a16_201.get()
                                                _stmt_stack[-1].append(value_230)
                                                value_231 = _storage._copy_37f69ecb266d05(value_230, False)
                                                _stmt_stack[-1].append(value_231)
                                                value_232 = _Cell(value_231)
                                                _stmt_stack[-1].append(value_232)
                                                value_233 = local_t2p_l851_e0ba5d4a20_1.get()
                                                _stmt_stack[-1].append(value_233)
                                                value_234 = _storage._copy_37f69ecb266d05(value_233, False)
                                                _stmt_stack[-1].append(value_234)
                                                value_235 = _Cell(value_234)
                                                _stmt_stack[-1].append(value_235)
                                                value_236 = local_t2p_l852_424eb2d74c_2.get()
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = _storage._copy_37f69ecb266d05(value_236, False)
                                                _stmt_stack[-1].append(value_237)
                                                value_238 = _Cell(value_237)
                                                _stmt_stack[-1].append(value_238)
                                                value_239 = fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_232, value_235, value_238)
                                                _stmt_stack[-1].append(value_239)
                                                _roots.operands[0].append(value_239)
                                                return (value_239,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_229()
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

_linked_fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3 = False
def fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3(state, local_t2p_l931_ee078de018_0, local_t2p_l932_91bedf4b7a_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3"
    global _linked_fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3, unit_73e301235121, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayResize_47669____3be30f10b3 = True
    with state._heap.frame(state, (local_t2p_l931_ee078de018_0, local_t2p_l932_91bedf4b7a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l931_ee078de018_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _storage._copy_798546d244897c(value_5, False)
                local_t2p_l933_33669da8e1_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l933_33669da8e1_6.get()
                _stmt_stack[-1].append(value_8)
                value_10 = _storage._read_tag_798546d244897c(value_8, _stmt_stack[-1])
                value_11 = value_10 != 3
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: missing array resize storage")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = -(1.0)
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
                value_15 = -(1.0)
                local_t2p_l934_aad8be63d6_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_17 = local_t2p_l932_91bedf4b7a_1.get()
                value_18 = local_t2p_l933_33669da8e1_6.get()
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 3:
                    raise PortableFault(1, None)
                value_19 = value_18.cells[2].get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = value_17 < value_21
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l933_33669da8e1_6.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23.tag != 3:
                            raise PortableFault(1, None)
                        value_24 = value_23.cells[2].get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                        if value_26:
                            with _roots.heap.statement_context:
                                try:
                                    value_27 = local_t2p_l932_91bedf4b7a_1.get()
                                    local_t2p_l935_a115a2bb49_27 = value_27
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_29 = local_t2p_l935_a115a2bb49_27
                                            value_30 = local_t2p_l933_33669da8e1_6.get()
                                            if value_30.tag != 3:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.cells[0].get()
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            value_33 = len(value_32.cells)
                                            value_34 = int(value_33) & ((1 << 64) - 1)
                                            value_35 = float(value_34)
                                            value_36 = value_29 < value_35
                                            value_37 = value_36
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_37:
                                            break
                                        try:
                                            def value_38():
                                                nonlocal local_t2p_l934_aad8be63d6_15, local_t2p_l935_a115a2bb49_27
                                                with _roots.heap.statement_context:
                                                    value_39 = local_t2p_l933_33669da8e1_6.get()
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.cells[1].get()
                                                    _stmt_stack[-1].append(value_40)
                                                    if value_40 is None:
                                                        raise PortableFault(1, None)
                                                    value_41 = value_40.get()
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l935_a115a2bb49_27
                                                    value_43 = value_42
                                                    if math.isnan(value_43):
                                                        value_43 = 0
                                                    elif math.isinf(value_43):
                                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                                    else:
                                                        value_43 = int(value_43)
                                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                                    if value_44 < 0 or value_44 >= len(value_41.cells):
                                                        raise PortableFault(1, None)
                                                    value_45 = value_41.cells[value_44].get()
                                                    if value_45:
                                                        try:
                                                            value_46 = local_t2p_l935_a115a2bb49_27
                                                            local_t2p_l934_aad8be63d6_15 = value_46
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_38()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_47():
                                                nonlocal local_t2p_l934_aad8be63d6_15, local_t2p_l935_a115a2bb49_27
                                                try:
                                                    value_48 = local_t2p_l935_a115a2bb49_27
                                                    value_49 = value_48 + 1.0
                                                    local_t2p_l935_a115a2bb49_27 = value_49
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_47()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l936_06c9f58fca_49 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_51 = local_t2p_l936_06c9f58fca_49
                                    value_52 = local_t2p_l931_ee078de018_0.get()
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = len(value_55.cells)
                                    value_57 = int(value_56) & ((1 << 64) - 1)
                                    value_58 = float(value_57)
                                    value_59 = value_51 < value_58
                                    value_60 = value_59
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_60:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_61 = local_t2p_l931_ee078de018_0.get()
                                            if value_61 is None:
                                                raise PortableFault(1, None)
                                            value_62 = value_61.get()
                                            value_63 = (value_62._fields[3].get() if value_62._addressed & (1 << 3) else value_62._fields[3])
                                            if value_63 is None:
                                                raise PortableFault(1, None)
                                            value_64 = value_63.get()
                                            value_65 = local_t2p_l936_06c9f58fca_49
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
                                            local_t2p_l937_05a72c8605_68 = value_68
                                            _roots.scopes[-1].append(local_t2p_l937_05a72c8605_68)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_70 = local_t2p_l937_05a72c8605_68
                                            if value_70 is None:
                                                raise PortableFault(1, None)
                                            value_71 = value_70.get()
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _storage._read_tag_37f69ecb266d05(value_72, _roots.operands[-1])
                                            value_74 = value_73 == 4
                                            if value_74:
                                                value_76 = local_t2p_l937_05a72c8605_68
                                                if value_76 is None:
                                                    raise PortableFault(1, None)
                                                value_77 = value_76.get()
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                                _stmt_stack[-1].append(value_78)
                                                if value_78.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_79 = value_78._read(0)
                                                value_80 = _Cell(value_79)
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_80)
                                                value_75 = value_81
                                            else:
                                                value_82 = -(1.0)
                                                value_75 = value_82
                                            local_t2p_l938_4acf75f896_82 = value_75
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_84 = local_t2p_l938_4acf75f896_82
                                            value_85 = local_t2p_l932_91bedf4b7a_1.get()
                                            value_86 = value_84 >= value_85
                                            value_87 = value_86
                                            if value_86:
                                                value_88 = local_t2p_l937_05a72c8605_68
                                                if value_88 is None:
                                                    raise PortableFault(1, None)
                                                value_89 = value_88.get()
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = (value_89._fields[7].get() if value_89._addressed & (1 << 7) else value_89._fields[7])
                                                value_91 = not (value_90)
                                                value_87 = value_91
                                            value_92 = value_87
                                            if value_87:
                                                value_93 = local_t2p_l938_4acf75f896_82
                                                value_94 = local_t2p_l934_aad8be63d6_15
                                                value_95 = value_93 > value_94
                                                value_92 = value_95
                                            if value_92:
                                                def value_96():
                                                    nonlocal local_t2p_l934_aad8be63d6_15, local_t2p_l936_06c9f58fca_49, local_t2p_l938_4acf75f896_82
                                                    try:
                                                        value_97 = local_t2p_l938_4acf75f896_82
                                                        local_t2p_l934_aad8be63d6_15 = value_97
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_96()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_98 = local_t2p_l936_06c9f58fca_49
                                        value_99 = value_98 + 1.0
                                        local_t2p_l936_06c9f58fca_49 = value_99
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_100 = local_t2p_l934_aad8be63d6_15
                value_101 = value_100 < 0.0
                if value_101:
                    value_103 = local_t2p_l932_91bedf4b7a_1.get()
                    value_102 = value_103
                else:
                    value_104 = local_t2p_l934_aad8be63d6_15
                    value_105 = value_104 + 1.0
                    value_102 = value_105
                local_t2p_l939_cbe7f05893_105 = value_102
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l939_cbe7f05893_105
                value_108 = local_t2p_l933_33669da8e1_6.get()
                _stmt_stack[-1].append(value_108)
                if value_108.tag != 3:
                    raise PortableFault(1, None)
                value_109 = value_108.cells[2].get()
                _stmt_stack[-1].append(value_109)
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                _stmt_stack[-1].append(value_110)
                value_111 = (value_110._fields[0].get() if value_110._addressed & (1 << 0) else value_110._fields[0])
                value_112 = value_107 > value_111
                if value_112:
                    try:
                        value_113 = None
                        try:
                            value_115 = local_t2p_l933_33669da8e1_6.get()
                            if value_115.tag != 3:
                                raise PortableFault(1, None)
                            value_116 = value_115.cells[2].get()
                            if value_116 is None:
                                raise PortableFault(1, None)
                            value_117 = value_116.get()
                            value_114 = value_117
                        except PortableFault as value_118:
                            value_113 = value_118
                            value_114 = None
                        if value_113 is not None:
                            raise value_113
                        value_114._cell(1).value = False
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
                while True:
                    try:
                        value_119 = local_t2p_l933_33669da8e1_6.get()
                        if value_119.tag != 3:
                            raise PortableFault(1, None)
                        value_120 = value_119.cells[0].get()
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120.get()
                        value_122 = len(value_121.cells)
                        value_123 = int(value_122) & ((1 << 64) - 1)
                        value_124 = float(value_123)
                        value_125 = local_t2p_l939_cbe7f05893_105
                        value_126 = value_124 > value_125
                        value_127 = value_126
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_127:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_128 = local_t2p_l933_33669da8e1_6.get()
                            _stmt_stack[-1].append(value_128)
                            if value_128.tag != 3:
                                raise PortableFault(1, None)
                            value_129 = value_128.cells[0].get()
                            _stmt_stack[-1].append(value_129)
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = len(value_130.cells)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            value_133 = value_132 > 0
                            if value_133:
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l933_33669da8e1_6.get()
                                    _stmt_stack[-1].append(value_134)
                                    if value_134.tag != 3:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.cells[0].get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l933_33669da8e1_6.get()
                                    _stmt_stack[-1].append(value_136)
                                    if value_136.tag != 3:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.cells[0].get()
                                    _stmt_stack[-1].append(value_137)
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = len(value_138.cells)
                                    value_140 = int(value_139) & ((1 << 64) - 1)
                                    value_141 = value_140 - 1
                                    value_142 = int(value_141) & ((1 << 64) - 1)
                                    if value_135 is None:
                                        raise PortableFault(1, None)
                                    value_143 = value_135.get()
                                    _stmt_stack[-1].append(value_143)
                                    if value_142 < 0 or value_142 > len(value_143.cells):
                                        raise PortableFault(1, None)
                                    for value_144 in value_143.cells[value_142:]:
                                        value_144.clear()
                                    del value_143.cells[value_142:]
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_145 = local_t2p_l933_33669da8e1_6.get()
                            _stmt_stack[-1].append(value_145)
                            if value_145.tag != 3:
                                raise PortableFault(1, None)
                            value_146 = value_145.cells[1].get()
                            _stmt_stack[-1].append(value_146)
                            if value_146 is None:
                                raise PortableFault(1, None)
                            value_147 = value_146.get()
                            _stmt_stack[-1].append(value_147)
                            value_148 = len(value_147.cells)
                            value_149 = int(value_148) & ((1 << 64) - 1)
                            value_150 = value_149 > 0
                            if value_150:
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l933_33669da8e1_6.get()
                                    _stmt_stack[-1].append(value_151)
                                    if value_151.tag != 3:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.cells[1].get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = local_t2p_l933_33669da8e1_6.get()
                                    _stmt_stack[-1].append(value_153)
                                    if value_153.tag != 3:
                                        raise PortableFault(1, None)
                                    value_154 = value_153.cells[1].get()
                                    _stmt_stack[-1].append(value_154)
                                    if value_154 is None:
                                        raise PortableFault(1, None)
                                    value_155 = value_154.get()
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = len(value_155.cells)
                                    value_157 = int(value_156) & ((1 << 64) - 1)
                                    value_158 = value_157 - 1
                                    value_159 = int(value_158) & ((1 << 64) - 1)
                                    if value_152 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_152.get()
                                    _stmt_stack[-1].append(value_160)
                                    if value_159 < 0 or value_159 > len(value_160.cells):
                                        raise PortableFault(1, None)
                                    for value_161 in value_160.cells[value_159:]:
                                        value_161.clear()
                                    del value_160.cells[value_159:]
                                except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_162 = _Vector([], 0)
                        local_t2p_l940_d44095e315_162 = _roots.bind(_Cell(value_162))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_164 = _roots.keep(local_t2p_l940_d44095e315_162)
                    value_165 = value_164
                local_t2p_l941_c4eb588b19_165 = _roots.bind(_Cell(value_165))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l942_ac09700e8a_166 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_168 = local_t2p_l942_ac09700e8a_166
                            value_169 = local_t2p_l931_ee078de018_0.get()
                            if value_169 is None:
                                raise PortableFault(1, None)
                            value_170 = value_169.get()
                            value_171 = (value_170._fields[3].get() if value_170._addressed & (1 << 3) else value_170._fields[3])
                            if value_171 is None:
                                raise PortableFault(1, None)
                            value_172 = value_171.get()
                            value_173 = len(value_172.cells)
                            value_174 = int(value_173) & ((1 << 64) - 1)
                            value_175 = float(value_174)
                            value_176 = value_168 < value_175
                            value_177 = value_176
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_177:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_178 = local_t2p_l931_ee078de018_0.get()
                                    if value_178 is None:
                                        raise PortableFault(1, None)
                                    value_179 = value_178.get()
                                    value_180 = (value_179._fields[3].get() if value_179._addressed & (1 << 3) else value_179._fields[3])
                                    if value_180 is None:
                                        raise PortableFault(1, None)
                                    value_181 = value_180.get()
                                    value_182 = local_t2p_l942_ac09700e8a_166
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
                                    local_t2p_l943_4bfd2f2df0_185 = _roots.bind(_Cell(value_185))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_187 = local_t2p_l943_4bfd2f2df0_185.get()
                                    _stmt_stack[-1].append(value_187)
                                    if value_187 is None:
                                        raise PortableFault(1, None)
                                    value_188 = value_187.get()
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = (value_188._fields[0].get() if value_188._addressed & (1 << 0) else value_188._fields[0])
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _storage._read_tag_37f69ecb266d05(value_189, _roots.operands[-1])
                                    value_191 = value_190 == 4
                                    if value_191:
                                        value_193 = local_t2p_l943_4bfd2f2df0_185.get()
                                        _stmt_stack[-1].append(value_193)
                                        if value_193 is None:
                                            raise PortableFault(1, None)
                                        value_194 = value_193.get()
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = (value_194._fields[0].get() if value_194._addressed & (1 << 0) else value_194._fields[0])
                                        _stmt_stack[-1].append(value_195)
                                        if value_195.tag != 4:
                                            raise PortableFault(1, None)
                                        value_196 = value_195._read(0)
                                        value_197 = _Cell(value_196)
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_197)
                                        value_192 = value_198
                                    else:
                                        value_199 = -(1.0)
                                        value_192 = value_199
                                    local_t2p_l944_216d3a158f_199 = value_192
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_201 = local_t2p_l944_216d3a158f_199
                                    value_202 = value_201 < 0.0
                                    value_203 = value_202
                                    if not value_202:
                                        value_204 = local_t2p_l944_216d3a158f_199
                                        value_205 = local_t2p_l939_cbe7f05893_105
                                        value_206 = value_204 < value_205
                                        value_203 = value_206
                                    if value_203:
                                        def value_207():
                                            nonlocal local_t2p_l934_aad8be63d6_15, local_t2p_l939_cbe7f05893_105, local_t2p_l942_ac09700e8a_166, local_t2p_l944_216d3a158f_199
                                            with _roots.heap.statement_context:
                                                value_208 = local_t2p_l941_c4eb588b19_165.get()
                                                _stmt_stack[-1].append(value_208)
                                                if value_208 is None:
                                                    raise PortableFault(1, None)
                                                value_209 = value_208.get()
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = local_t2p_l943_4bfd2f2df0_185.get()
                                                _stmt_stack[-1].append(value_210)
                                                value_211 = value_209.capacity
                                                try:
                                                    value_209.cells.append(_Cell(value_210))
                                                    value_212 = len(value_209.cells)
                                                    value_209.capacity = value_211 if value_212 <= value_211 else max(value_212, max(1, value_211 * 2))
                                                    if value_209.capacity != value_211:
                                                        value_209.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_207()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_213 = local_t2p_l942_ac09700e8a_166
                                value_214 = value_213 + 1.0
                                local_t2p_l942_ac09700e8a_166 = value_214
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
                value_215 = local_t2p_l931_ee078de018_0.get()
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = local_t2p_l941_c4eb588b19_165.get()
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_216, value_218)
            except (_Return, _Thrown) as _stmt_error:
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
                value_220 = None
                try:
                    value_222 = local_t2p_l933_33669da8e1_6.get()
                    if value_222.tag != 3:
                        raise PortableFault(1, None)
                    value_223 = value_222.cells[2].get()
                    if value_223 is None:
                        raise PortableFault(1, None)
                    value_224 = value_223.get()
                    value_221 = value_224
                except PortableFault as value_225:
                    value_220 = value_225
                    value_221 = None
                value_226 = local_t2p_l939_cbe7f05893_105
                if value_220 is not None:
                    raise value_220
                value_221._cell(0).value = value_226
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_227 = local_t2p_l934_aad8be63d6_15
                return value_227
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

_linked_fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756 = False
def fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, local_t2p_l983_a39571ced0_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756"
    global _linked_fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756 = True
    with state._heap.frame(state, (local_t2p_l983_a39571ced0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l984_4cbc439eff_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l984_4cbc439eff_2)
                    value_5 = value_4
                local_t2p_l985_b7ab385b8e_5 = value_5
                _roots.scopes[-1].append(local_t2p_l985_b7ab385b8e_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l986_7abf4359b2_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l986_7abf4359b2_6
                            value_9 = local_t2p_l983_a39571ced0_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l985_b7ab385b8e_5
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = value_17.capacity
                                try:
                                    value_17.cells.append(_Cell(True))
                                    value_19 = len(value_17.cells)
                                    value_17.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                                    if value_17.capacity != value_18:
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
                            try:
                                value_20 = local_t2p_l986_7abf4359b2_6
                                value_21 = value_20 + 1.0
                                local_t2p_l986_7abf4359b2_6 = value_21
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
                value_22 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_22)
                value_23 = value_22
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l983_a39571ced0_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l985_b7ab385b8e_5
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l983_a39571ced0_0.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = len(value_31.cells)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        value_34 = float(value_33)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(value_34, True, False, False, True)
                        local_t2p_l987_128bf4d0e4_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l987_128bf4d0e4_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(3, [value_27, value_29, value_39])
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_25, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = value_42
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_43,))
                _stmt_stack[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_4717169628 = False
def fn_t2p_rt_core_ts_jsInstallGeneratorIterato_4717169628(state, local_t2p_l1081_3a73078b19_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallGeneratorIterato_4717169628"
    global _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_4717169628, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_4717169628:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_4717169628 = True
    with state._heap.frame(state, (local_t2p_l1081_3a73078b19_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789(state, value_2)
                _stmt_stack[-1].append(value_3)
                local_t2p_l1082_f5e6d694dc_3 = value_3
                _roots.scopes[-1].append(local_t2p_l1082_f5e6d694dc_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1082_f5e6d694dc_3
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 6
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1082_f5e6d694dc_3
                        if value_8.tag != 6:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("prototype")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1081_3a73078b19_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(True)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_10, value_11, value_14, value_15, value_16, value_17)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_requireDerivedPrototype_7_c2992cb6ab = False
def fn_t2p_rt_core_ts_requireDerivedPrototype_7_c2992cb6ab(state, local_t2p_l1124_23445257a5_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedPrototype_7_c2992cb6ab"
    global _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_7_c2992cb6ab, unit_73e301235121, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_7_c2992cb6ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_7_c2992cb6ab = True
    with state._heap.frame(state, (local_t2p_l1124_23445257a5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1124_23445257a5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1124_23445257a5_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                    value_12 = value_11 != 1
                    value_5 = value_12
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1124_23445257a5_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13.tag != 6:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("prototype")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_15, value_16)
                        local_t2p_l1125_d5b13939e9_17 = value_17
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1125_d5b13939e9_17
                        value_20 = value_19 >= 0.0
                        if value_20:
                            with _roots.heap.scope_context:
                                try:
                                    value_21 = local_t2p_l1124_23445257a5_0.get()
                                    if value_21.tag != 6:
                                        raise PortableFault(1, None)
                                    value_22 = value_21._read(0)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l1125_d5b13939e9_17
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
                                    local_t2p_l1126_0bb08889cf_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l1126_0bb08889cf_29)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l1126_0bb08889cf_29
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                                    value_34 = not (value_33)
                                    value_35 = value_34
                                    if value_34:
                                        value_36 = local_t2p_l1126_0bb08889cf_29
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = (value_37._fields[7].get() if value_37._addressed & (1 << 7) else value_37._fields[7])
                                        value_39 = not (value_38)
                                        value_35 = value_39
                                    value_40 = value_35
                                    if value_35:
                                        value_41 = local_t2p_l1126_0bb08889cf_29
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = (value_42._fields[6].get() if value_42._addressed & (1 << 6) else value_42._fields[6])
                                        value_44 = not (value_43)
                                        value_40 = value_44
                                    value_45 = value_40
                                    if value_40:
                                        value_46 = local_t2p_l1126_0bb08889cf_29
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = (value_47._fields[8].get() if value_47._addressed & (1 << 8) else value_47._fields[8])
                                        value_49 = value_48 == ""
                                        value_45 = value_49
                                    value_50 = value_45
                                    if value_45:
                                        value_51 = local_t2p_l1126_0bb08889cf_29
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._read_tag_37f69ecb266d05(value_53, _roots.operands[-1])
                                        value_55 = value_54 == 6
                                        value_50 = value_55
                                    if value_50:
                                        def value_56():
                                            nonlocal local_t2p_l1125_d5b13939e9_17
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_56()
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
                value_57 = _Cell("t2p: derived construction needs an immutable own newTarget prototype until delayed allocation is admitted")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_57)
                _stmt_stack[-1].append(value_58)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, local_t2p_l1210_f2562269ef_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016"
    with state._heap.frame(state, (local_t2p_l1210_f2562269ef_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1210_f2562269ef_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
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
                value_5 = local_t2p_l1210_f2562269ef_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5.tag != 6:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                value_10 = _storage._read_tag_798546d244897c(value_8, _stmt_stack[-1])
                value_11 = value_10 == 1
                if value_11:
                    try:
                        value_12 = local_t2p_l1210_f2562269ef_0.get()
                        if value_12.tag != 6:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                        if value_15.tag != 1:
                            raise PortableFault(1, None)
                        value_16 = value_15.cells[0].get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
                        return value_18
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
                value_19 = local_t2p_l1210_f2562269ef_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19.tag != 6:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                _stmt_stack[-1].append(value_22)
                value_24 = _storage._read_tag_798546d244897c(value_22, _stmt_stack[-1])
                value_25 = value_24 == 6
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1210_f2562269ef_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26.tag != 6:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                        _stmt_stack[-1].append(value_29)
                        if value_29.tag != 6:
                            raise PortableFault(1, None)
                        value_30 = value_29.cells[0].get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_32)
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
                value_34 = local_t2p_l1210_f2562269ef_0.get()
                _stmt_stack[-1].append(value_34)
                if value_34.tag != 6:
                    raise PortableFault(1, None)
                value_35 = value_34._read(0)
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                _stmt_stack[-1].append(value_37)
                value_39 = _storage._read_tag_798546d244897c(value_37, _stmt_stack[-1])
                value_40 = value_39 == 5
                if value_40:
                    try:
                        value_41 = local_t2p_l1210_f2562269ef_0.get()
                        if value_41.tag != 6:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[5].get() if value_43._addressed & (1 << 5) else value_43._fields[5])
                        if value_44.tag != 5:
                            raise PortableFault(1, None)
                        value_45 = value_44.cells[2].get()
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
            try:
                value_46 = local_t2p_l1210_f2562269ef_0.get()
                if value_46.tag != 6:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[5].get() if value_48._addressed & (1 << 5) else value_48._fields[5])
                value_51 = _storage._read_tag_798546d244897c(value_49, None)
                value_52 = value_51 == 11
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l1210_f2562269ef_0.get()
                    if value_54.tag != 6:
                        raise PortableFault(1, None)
                    value_55 = value_54._read(0)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    value_57 = (value_56._fields[5].get() if value_56._addressed & (1 << 5) else value_56._fields[5])
                    value_59 = _storage._read_tag_798546d244897c(value_57, None)
                    value_60 = value_59 == 10
                    value_53 = value_60
                value_61 = value_53
                if not value_53:
                    value_62 = local_t2p_l1210_f2562269ef_0.get()
                    if value_62.tag != 6:
                        raise PortableFault(1, None)
                    value_63 = value_62._read(0)
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    value_65 = (value_64._fields[5].get() if value_64._addressed & (1 << 5) else value_64._fields[5])
                    value_67 = _storage._read_tag_798546d244897c(value_65, None)
                    value_68 = value_67 == 8
                    value_61 = value_68
                return value_61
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

_linked_fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5 = False
def fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5(state, local_t2p_l1215_3a5ab4ce02_0, local_t2p_l1216_857f50a0c3_1):
    "Generated function: fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5"
    global _linked_fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_errorConstruct_84532____705a0a88a5 = True
    with state._heap.frame(state, (local_t2p_l1215_3a5ab4ce02_0, local_t2p_l1216_857f50a0c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1215_3a5ab4ce02_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1216_857f50a0c3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1215_3a5ab4ce02_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 == 6
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1215_3a5ab4ce02_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 6:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("Error.instance")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_14, value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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

_linked_fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578 = False
def fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, local_t2p_l1240_56958605a0_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578"
    global _linked_fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578 = True
    with state._heap.frame(state, (local_t2p_l1240_56958605a0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1240_56958605a0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 5
                if value_4:
                    value_6 = local_t2p_l1240_56958605a0_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 5:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_8)
                    value_5 = value_9
                else:
                    value_10 = local_t2p_l1240_56958605a0_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_12)
                    value_5 = value_13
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

_linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3 = False
def fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3(state, local_t2p_l1297_92a6578337_0, local_t2p_l1298_908198bfe8_1, local_t2p_l1299_edf5fcfe9a_2):
    "Generated function: fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3"
    global _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3 = True
    with state._heap.frame(state, (local_t2p_l1297_92a6578337_0, local_t2p_l1298_908198bfe8_1, local_t2p_l1299_edf5fcfe9a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1297_92a6578337_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    try:
                        value_7 = local_t2p_l1297_92a6578337_0.get()
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[0].append(value_8)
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
                value_9 = local_t2p_l1297_92a6578337_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("toPrimitive")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1300_e1827f414e_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1300_e1827f414e_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1300_e1827f414e_15
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 != 0
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l1300_e1827f414e_15
                    value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                    value_23 = value_22 != 1
                    value_20 = value_23
                if value_20:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l1300_e1827f414e_15
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_26)
                            value_28 = not (value_27)
                            if value_28:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1299_edf5fcfe9a_2.get()
                                    value_30 = local_t2p_l1300_e1827f414e_15
                                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3(state, value_32)
                                    value_34 = value_29 + value_33
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    _roots.operands[0].append(value_36)
                                    return value_36
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l1300_e1827f414e_15
                            value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l1297_92a6578337_0.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l1298_908198bfe8_1.get()
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _roots.keep(_Vector([value_46], 1))
                                    local_t2p_l1301_92099740ff_47 = _roots.bind(_Cell(value_47))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = _roots.keep(local_t2p_l1301_92099740ff_47)
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_39, value_42, value_51)
                            _stmt_stack[-1].append(value_52)
                            local_t2p_l1302_fa0bc6be84_52 = value_52
                            _roots.scopes[-1].append(local_t2p_l1302_fa0bc6be84_52)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l1302_fa0bc6be84_52
                            value_55 = _storage._read_tag_37f69ecb266d05(value_54, _roots.operands[-1])
                            value_56 = value_55 != 6
                            if value_56:
                                try:
                                    value_57 = local_t2p_l1302_fa0bc6be84_52
                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                    _roots.operands[0].append(value_58)
                                    return value_58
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
                            value_59 = local_t2p_l1299_edf5fcfe9a_2.get()
                            value_60 = value_59 + "Cannot convert object to primitive value"
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_61)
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
                value_63 = local_t2p_l1297_92a6578337_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l1298_908198bfe8_1.get()
                value_67 = value_66 == "string"
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l1299_edf5fcfe9a_2.get()
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6(state, value_65, value_68, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0 = False
def fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0(state, local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1):
    "Generated function: fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0"
    global _linked_fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringMatchAll_126697____a92ca552f0 = True
    with state._heap.frame(state, (local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1648_8c5590b543_0.get()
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
                value_7 = local_t2p_l1649_35b3f8847f_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1650_2056037574_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1650_2056037574_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1650_2056037574_10
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsIsRegExp_112027____38e083f74e(state, value_14)
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l1650_2056037574_10
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("flags")
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l1651_c6cff4643a_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l1651_c6cff4643a_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_24 = local_t2p_l1651_c6cff4643a_22
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_26)
                                    value_28 = value_27.encode('utf-16-le')
                                    def value_29(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_30 = _roots.keep(value_29(value_28))
                                    local_t2p_l1652_9702237bc9_30 = _roots.bind(_Cell(value_30))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l1652_9702237bc9_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = _Cell(103.0)
                                    value_36 = _Vector([value_35], 1)
                                    local_t2p_l1653_8a65f493a7_36 = _roots.bind(_Cell(value_36))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_38 = _roots.keep(local_t2p_l1653_8a65f493a7_36)
                                value_39 = value_38
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(0.0)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_34, value_40, value_41)
                            value_43 = value_42 < 0.0
                            if value_43:
                                _stmt_stack.append([])
                                try:
                                    value_44 = _Cell("String.prototype.matchAll called with a non-global RegExp argument")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    _roots.operands[0].append(value_45)
                                    return value_45
                                except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l1650_2056037574_10
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("matchAll")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l1654_2f434f69d8_50 = value_50
                _roots.scopes[-1].append(local_t2p_l1654_2f434f69d8_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1654_2f434f69d8_50
                value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                value_54 = value_53 != 0
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l1654_2f434f69d8_50
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l1650_2056037574_10
                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = local_t2p_l1648_8c5590b543_0.get()
                                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                value_63 = _Cell(value_62)
                                value_64 = _Vector([value_63], 1)
                                local_t2p_l1655_2e621b3027_64 = _roots.bind(_Cell(value_64))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_66 = _roots.keep(local_t2p_l1655_2e621b3027_64)
                            value_67 = value_66
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_57, value_60, value_68)
                        _stmt_stack[-1].append(value_69)
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l1648_8c5590b543_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_72)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l1656_22616d5f26_75 = value_75
                _roots.scopes[-1].append(local_t2p_l1656_22616d5f26_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                _stmt_stack[-1].append(value_79)
                value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l1650_2056037574_10
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("g")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _roots.keep(_Vector([value_83, value_86], 2))
                        local_t2p_l1657_176301b59b_87 = _roots.bind(_Cell(value_87))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l1657_176301b59b_87)
                    value_90 = value_89
                if value_79 is None:
                    raise PortableFault(1, None)
                value_91 = value_79.invoke(value_80, value_90)
                _stmt_stack[-1].append(value_91)
                local_t2p_l1658_8720df9d88_91 = value_91
                _roots.scopes[-1].append(local_t2p_l1658_8720df9d88_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l1658_8720df9d88_91
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("matchAll")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_95, value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l1658_8720df9d88_91
                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                with _roots.heap.scope_context:
                    try:
                        value_104 = local_t2p_l1656_22616d5f26_75
                        value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                        value_106 = _Cell(value_105)
                        value_107 = _Vector([value_106], 1)
                        local_t2p_l1659_bbf23fe095_107 = _roots.bind(_Cell(value_107))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_109 = _roots.keep(local_t2p_l1659_bbf23fe095_107)
                    value_110 = value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_100, value_103, value_111)
                _stmt_stack[-1].append(value_112)
                _roots.operands[0].append(value_112)
                return value_112
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23 = False
def fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23(state, local_t2p_l1676_cd24b91367_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23"
    global _linked_fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23 = True
    with state._heap.frame(state, (local_t2p_l1676_cd24b91367_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1676_cd24b91367_0.get()
                value_3 = value_2 < 128.0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1676_cd24b91367_0.get()
                        value_5 = value_4 >= 97.0
                        value_6 = value_5
                        if value_5:
                            value_7 = local_t2p_l1676_cd24b91367_0.get()
                            value_8 = value_7 <= 122.0
                            value_6 = value_8
                        if value_6:
                            value_10 = local_t2p_l1676_cd24b91367_0.get()
                            value_11 = value_10 - 32.0
                            value_9 = value_11
                        else:
                            value_12 = local_t2p_l1676_cd24b91367_0.get()
                            value_9 = value_12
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
                value_13 = local_t2p_l1676_cd24b91367_0.get()
                value_14 = value_13 < 256.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1676_cd24b91367_0.get()
                        value_16 = value_15 == 181.0
                        if value_16:
                            try:
                                return 924.0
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
                        value_17 = local_t2p_l1676_cd24b91367_0.get()
                        value_18 = value_17 == 255.0
                        if value_18:
                            try:
                                return 376.0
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
                        value_19 = local_t2p_l1676_cd24b91367_0.get()
                        value_20 = value_19 >= 224.0
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l1676_cd24b91367_0.get()
                            value_23 = value_22 <= 254.0
                            value_21 = value_23
                        value_24 = value_21
                        if value_21:
                            value_25 = local_t2p_l1676_cd24b91367_0.get()
                            value_26 = value_25 != 247.0
                            value_24 = value_26
                        if value_24:
                            try:
                                value_27 = local_t2p_l1676_cd24b91367_0.get()
                                value_28 = value_27 - 32.0
                                return value_28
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
                        value_29 = local_t2p_l1676_cd24b91367_0.get()
                        return value_29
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
                value_30 = local_t2p_l1676_cd24b91367_0.get()
                value_31 = value_30 < 384.0
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l1676_cd24b91367_0.get()
                        value_33 = value_32 == 305.0
                        if value_33:
                            try:
                                return 73.0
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
                        value_34 = local_t2p_l1676_cd24b91367_0.get()
                        value_35 = value_34 == 383.0
                        if value_35:
                            try:
                                return 83.0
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
                        value_36 = local_t2p_l1676_cd24b91367_0.get()
                        value_37 = value_36 >= 256.0
                        value_38 = value_37
                        if value_37:
                            value_39 = local_t2p_l1676_cd24b91367_0.get()
                            value_40 = value_39 <= 311.0
                            value_38 = value_40
                        value_41 = value_38
                        if not value_38:
                            value_42 = local_t2p_l1676_cd24b91367_0.get()
                            value_43 = value_42 >= 330.0
                            value_44 = value_43
                            if value_43:
                                value_45 = local_t2p_l1676_cd24b91367_0.get()
                                value_46 = value_45 <= 375.0
                                value_44 = value_46
                            value_41 = value_44
                        if value_41:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l1676_cd24b91367_0.get()
                                if 2.0 == 0.0:
                                    value_48 = float('nan')
                                else:
                                    try:
                                        value_48 = math.fmod(value_47, 2.0)
                                    except ValueError:
                                        value_48 = float('nan')
                                value_49 = value_48 == 1.0
                                if value_49:
                                    value_51 = local_t2p_l1676_cd24b91367_0.get()
                                    value_52 = value_51 - 1.0
                                    value_50 = value_52
                                else:
                                    value_53 = local_t2p_l1676_cd24b91367_0.get()
                                    value_50 = value_53
                                return value_50
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l1676_cd24b91367_0.get()
                        value_55 = value_54 >= 313.0
                        value_56 = value_55
                        if value_55:
                            value_57 = local_t2p_l1676_cd24b91367_0.get()
                            value_58 = value_57 <= 328.0
                            value_56 = value_58
                        value_59 = value_56
                        if not value_56:
                            value_60 = local_t2p_l1676_cd24b91367_0.get()
                            value_61 = value_60 >= 377.0
                            value_62 = value_61
                            if value_61:
                                value_63 = local_t2p_l1676_cd24b91367_0.get()
                                value_64 = value_63 <= 382.0
                                value_62 = value_64
                            value_59 = value_62
                        if value_59:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l1676_cd24b91367_0.get()
                                if 2.0 == 0.0:
                                    value_66 = float('nan')
                                else:
                                    try:
                                        value_66 = math.fmod(value_65, 2.0)
                                    except ValueError:
                                        value_66 = float('nan')
                                value_67 = value_66 == 0.0
                                if value_67:
                                    value_69 = local_t2p_l1676_cd24b91367_0.get()
                                    value_70 = value_69 - 1.0
                                    value_68 = value_70
                                else:
                                    value_71 = local_t2p_l1676_cd24b91367_0.get()
                                    value_68 = value_71
                                return value_68
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = local_t2p_l1676_cd24b91367_0.get()
                        return value_72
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
                value_73 = local_t2p_l1676_cd24b91367_0.get()
                value_74 = value_73 >= 902.0
                value_75 = value_74
                if value_74:
                    value_76 = local_t2p_l1676_cd24b91367_0.get()
                    value_77 = value_76 <= 974.0
                    value_75 = value_77
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l1676_cd24b91367_0.get()
                        value_79 = value_78 >= 945.0
                        value_80 = value_79
                        if value_79:
                            value_81 = local_t2p_l1676_cd24b91367_0.get()
                            value_82 = value_81 <= 969.0
                            value_80 = value_82
                        value_83 = value_80
                        if value_80:
                            value_84 = local_t2p_l1676_cd24b91367_0.get()
                            value_85 = value_84 != 962.0
                            value_83 = value_85
                        if value_83:
                            try:
                                value_86 = local_t2p_l1676_cd24b91367_0.get()
                                value_87 = value_86 - 32.0
                                return value_87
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
                        value_88 = local_t2p_l1676_cd24b91367_0.get()
                        value_89 = value_88 == 962.0
                        if value_89:
                            try:
                                return 931.0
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
                        value_90 = local_t2p_l1676_cd24b91367_0.get()
                        value_91 = value_90 == 940.0
                        if value_91:
                            try:
                                return 902.0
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
                        value_92 = local_t2p_l1676_cd24b91367_0.get()
                        value_93 = value_92 >= 941.0
                        value_94 = value_93
                        if value_93:
                            value_95 = local_t2p_l1676_cd24b91367_0.get()
                            value_96 = value_95 <= 943.0
                            value_94 = value_96
                        if value_94:
                            try:
                                value_97 = local_t2p_l1676_cd24b91367_0.get()
                                value_98 = value_97 - 37.0
                                return value_98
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
                        value_99 = local_t2p_l1676_cd24b91367_0.get()
                        value_100 = value_99 == 972.0
                        if value_100:
                            try:
                                return 908.0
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
                        value_101 = local_t2p_l1676_cd24b91367_0.get()
                        value_102 = value_101 == 973.0
                        value_103 = value_102
                        if not value_102:
                            value_104 = local_t2p_l1676_cd24b91367_0.get()
                            value_105 = value_104 == 974.0
                            value_103 = value_105
                        if value_103:
                            try:
                                value_106 = local_t2p_l1676_cd24b91367_0.get()
                                value_107 = value_106 - 63.0
                                return value_107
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
                        value_108 = local_t2p_l1676_cd24b91367_0.get()
                        value_109 = value_108 == 970.0
                        value_110 = value_109
                        if not value_109:
                            value_111 = local_t2p_l1676_cd24b91367_0.get()
                            value_112 = value_111 == 971.0
                            value_110 = value_112
                        if value_110:
                            try:
                                value_113 = local_t2p_l1676_cd24b91367_0.get()
                                value_114 = value_113 - 32.0
                                return value_114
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
                        value_115 = local_t2p_l1676_cd24b91367_0.get()
                        value_116 = value_115 == 912.0
                        value_117 = value_116
                        if not value_116:
                            value_118 = local_t2p_l1676_cd24b91367_0.get()
                            value_119 = value_118 == 944.0
                            value_117 = value_119
                        if value_117:
                            try:
                                value_120 = -(1.0)
                                return value_120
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
                        value_121 = local_t2p_l1676_cd24b91367_0.get()
                        return value_121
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
                value_122 = local_t2p_l1676_cd24b91367_0.get()
                value_123 = value_122 >= 1024.0
                value_124 = value_123
                if value_123:
                    value_125 = local_t2p_l1676_cd24b91367_0.get()
                    value_126 = value_125 <= 1327.0
                    value_124 = value_126
                if value_124:
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l1676_cd24b91367_0.get()
                        value_128 = value_127 >= 1072.0
                        value_129 = value_128
                        if value_128:
                            value_130 = local_t2p_l1676_cd24b91367_0.get()
                            value_131 = value_130 <= 1103.0
                            value_129 = value_131
                        if value_129:
                            try:
                                value_132 = local_t2p_l1676_cd24b91367_0.get()
                                value_133 = value_132 - 32.0
                                return value_133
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
                        value_134 = local_t2p_l1676_cd24b91367_0.get()
                        value_135 = value_134 >= 1104.0
                        value_136 = value_135
                        if value_135:
                            value_137 = local_t2p_l1676_cd24b91367_0.get()
                            value_138 = value_137 <= 1119.0
                            value_136 = value_138
                        if value_136:
                            try:
                                value_139 = local_t2p_l1676_cd24b91367_0.get()
                                value_140 = value_139 - 80.0
                                return value_140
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
                        value_141 = local_t2p_l1676_cd24b91367_0.get()
                        value_142 = value_141 == 1231.0
                        if value_142:
                            try:
                                return 1216.0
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
                        value_143 = local_t2p_l1676_cd24b91367_0.get()
                        value_144 = value_143 >= 1120.0
                        value_145 = value_144
                        if value_144:
                            value_146 = local_t2p_l1676_cd24b91367_0.get()
                            value_147 = value_146 <= 1153.0
                            value_145 = value_147
                        value_148 = value_145
                        if not value_145:
                            value_149 = local_t2p_l1676_cd24b91367_0.get()
                            value_150 = value_149 >= 1162.0
                            value_151 = value_150
                            if value_150:
                                value_152 = local_t2p_l1676_cd24b91367_0.get()
                                value_153 = value_152 <= 1215.0
                                value_151 = value_153
                            value_148 = value_151
                        value_154 = value_148
                        if not value_148:
                            value_155 = local_t2p_l1676_cd24b91367_0.get()
                            value_156 = value_155 >= 1232.0
                            value_157 = value_156
                            if value_156:
                                value_158 = local_t2p_l1676_cd24b91367_0.get()
                                value_159 = value_158 <= 1327.0
                                value_157 = value_159
                            value_154 = value_157
                        if value_154:
                            _stmt_stack.append([])
                            try:
                                value_160 = local_t2p_l1676_cd24b91367_0.get()
                                if 2.0 == 0.0:
                                    value_161 = float('nan')
                                else:
                                    try:
                                        value_161 = math.fmod(value_160, 2.0)
                                    except ValueError:
                                        value_161 = float('nan')
                                value_162 = value_161 == 1.0
                                if value_162:
                                    value_164 = local_t2p_l1676_cd24b91367_0.get()
                                    value_165 = value_164 - 1.0
                                    value_163 = value_165
                                else:
                                    value_166 = local_t2p_l1676_cd24b91367_0.get()
                                    value_163 = value_166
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
                    _stmt_stack.append([])
                    try:
                        value_167 = local_t2p_l1676_cd24b91367_0.get()
                        value_168 = value_167 >= 1217.0
                        value_169 = value_168
                        if value_168:
                            value_170 = local_t2p_l1676_cd24b91367_0.get()
                            value_171 = value_170 <= 1230.0
                            value_169 = value_171
                        if value_169:
                            _stmt_stack.append([])
                            try:
                                value_172 = local_t2p_l1676_cd24b91367_0.get()
                                if 2.0 == 0.0:
                                    value_173 = float('nan')
                                else:
                                    try:
                                        value_173 = math.fmod(value_172, 2.0)
                                    except ValueError:
                                        value_173 = float('nan')
                                value_174 = value_173 == 0.0
                                if value_174:
                                    value_176 = local_t2p_l1676_cd24b91367_0.get()
                                    value_177 = value_176 - 1.0
                                    value_175 = value_177
                                else:
                                    value_178 = local_t2p_l1676_cd24b91367_0.get()
                                    value_175 = value_178
                                return value_175
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_179 = local_t2p_l1676_cd24b91367_0.get()
                        return value_179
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
                value_180 = local_t2p_l1676_cd24b91367_0.get()
                value_181 = value_180 >= 65345.0
                value_182 = value_181
                if value_181:
                    value_183 = local_t2p_l1676_cd24b91367_0.get()
                    value_184 = value_183 <= 65370.0
                    value_182 = value_184
                if value_182:
                    try:
                        value_185 = local_t2p_l1676_cd24b91367_0.get()
                        value_186 = value_185 - 32.0
                        return value_186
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
                value_187 = local_t2p_l1676_cd24b91367_0.get()
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_de618a50001c.fn_t2p_rt_core_ts_caseNotYet_128830____d1927bbe16(state, value_188)
                if value_189:
                    value_191 = -(1.0)
                    value_190 = value_191
                else:
                    value_192 = local_t2p_l1676_cd24b91367_0.get()
                    value_190 = value_192
                return value_190
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58 = False
def fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58(state, local_t2p_l1685_791d5f4095_0, local_t2p_l1686_fc54688f4c_1, local_t2p_l1687_333aa36c35_2):
    "Generated function: fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58"
    global _linked_fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58 = True
    with state._heap.frame(state, (local_t2p_l1685_791d5f4095_0, local_t2p_l1686_fc54688f4c_1, local_t2p_l1687_333aa36c35_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1685_791d5f4095_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1686_fc54688f4c_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_6, value_8)
                local_t2p_l1688_0a5879c86c_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l1688_0a5879c86c_9
                        value_12 = value_11.encode('utf-16-le')
                        def value_13(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_14 = value_13(value_12)
                        local_t2p_l1689_c3f853fbdd_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l1689_c3f853fbdd_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_codePoints_133528____5391fa3a64(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1690_235914cbbd_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1690_235914cbbd_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_21 = _Vector([], 0)
                        local_t2p_l1691_5103abea50_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l1691_5103abea50_21)
                    value_24 = value_23
                local_t2p_l1692_eda90cdc6e_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1692_eda90cdc6e_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1693_155f42afa1_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l1693_155f42afa1_25
                            value_28 = local_t2p_l1690_235914cbbd_19
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            try:
                                value_35 = local_t2p_l1690_235914cbbd_19
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                value_37 = local_t2p_l1693_155f42afa1_25
                                value_38 = value_37
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                if value_39 < 0 or value_39 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_40 = value_36.cells[value_39].get()
                                local_t2p_l1694_652d4f0a7a_40 = value_40
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l1687_333aa36c35_2.get()
                                value_43 = value_42
                                if value_42:
                                    value_44 = local_t2p_l1694_652d4f0a7a_40
                                    value_45 = value_44 == 223.0
                                    value_43 = value_45
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_46 = local_t2p_l1692_eda90cdc6e_24
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = value_47.capacity
                                        try:
                                            value_47.cells.append(_Cell(83.0))
                                            value_49 = len(value_47.cells)
                                            value_47.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                                            if value_47.capacity != value_48:
                                                value_47.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l1692_eda90cdc6e_24
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = value_51.capacity
                                        try:
                                            value_51.cells.append(_Cell(83.0))
                                            value_53 = len(value_51.cells)
                                            value_51.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                            if value_51.capacity != value_52:
                                                value_51.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_54 = local_t2p_l1687_333aa36c35_2.get()
                                value_55 = value_54
                                if value_54:
                                    value_56 = local_t2p_l1694_652d4f0a7a_40
                                    value_57 = value_56 == 329.0
                                    value_55 = value_57
                                if value_55:
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l1692_eda90cdc6e_24
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = value_59.capacity
                                        try:
                                            value_59.cells.append(_Cell(700.0))
                                            value_61 = len(value_59.cells)
                                            value_59.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                            if value_59.capacity != value_60:
                                                value_59.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_62 = local_t2p_l1692_eda90cdc6e_24
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = value_63.capacity
                                        try:
                                            value_63.cells.append(_Cell(78.0))
                                            value_65 = len(value_63.cells)
                                            value_63.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                                            if value_63.capacity != value_64:
                                                value_63.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_66 = local_t2p_l1687_333aa36c35_2.get()
                                value_67 = not (value_66)
                                value_68 = value_67
                                if value_67:
                                    value_69 = local_t2p_l1694_652d4f0a7a_40
                                    value_70 = value_69 == 931.0
                                    value_68 = value_70
                                if value_68:
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l1693_155f42afa1_25
                                        value_72 = value_71 > 0.0
                                        value_73 = value_72
                                        if value_72:
                                            value_74 = local_t2p_l1690_235914cbbd_19
                                            if value_74 is None:
                                                raise PortableFault(1, None)
                                            value_75 = value_74.get()
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = local_t2p_l1693_155f42afa1_25
                                            value_77 = value_76 - 1.0
                                            value_78 = value_77
                                            if math.isnan(value_78):
                                                value_78 = 0
                                            elif math.isinf(value_78):
                                                value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                            else:
                                                value_78 = int(value_78)
                                            value_79 = int(value_78) & ((1 << 64) - 1)
                                            if value_79 < 0 or value_79 >= len(value_75.cells):
                                                raise PortableFault(1, None)
                                            value_80 = value_75.cells[value_79].get()
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_isCasedLetter_130071____0f4caf2be6(state, value_81)
                                            value_73 = value_82
                                        local_t2p_l1695_0aae7a2891_82 = value_73
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l1693_155f42afa1_25
                                        value_85 = value_84 + 1.0
                                        value_86 = local_t2p_l1690_235914cbbd_19
                                        if value_86 is None:
                                            raise PortableFault(1, None)
                                        value_87 = value_86.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = len(value_87.cells)
                                        value_89 = int(value_88) & ((1 << 64) - 1)
                                        value_90 = float(value_89)
                                        value_91 = value_85 < value_90
                                        value_92 = value_91
                                        if value_91:
                                            value_93 = local_t2p_l1690_235914cbbd_19
                                            if value_93 is None:
                                                raise PortableFault(1, None)
                                            value_94 = value_93.get()
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = local_t2p_l1693_155f42afa1_25
                                            value_96 = value_95 + 1.0
                                            value_97 = value_96
                                            if math.isnan(value_97):
                                                value_97 = 0
                                            elif math.isinf(value_97):
                                                value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                            else:
                                                value_97 = int(value_97)
                                            value_98 = int(value_97) & ((1 << 64) - 1)
                                            if value_98 < 0 or value_98 >= len(value_94.cells):
                                                raise PortableFault(1, None)
                                            value_99 = value_94.cells[value_98].get()
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_isCasedLetter_130071____0f4caf2be6(state, value_100)
                                            value_92 = value_101
                                        local_t2p_l1696_7c082f9cd6_101 = value_92
                                    with _roots.heap.statement_context:
                                        value_103 = local_t2p_l1692_eda90cdc6e_24
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l1695_0aae7a2891_82
                                        value_106 = value_105
                                        if value_105:
                                            value_107 = local_t2p_l1696_7c082f9cd6_101
                                            value_108 = not (value_107)
                                            value_106 = value_108
                                        if value_106:
                                            value_109 = 962.0
                                        else:
                                            value_109 = 963.0
                                        value_110 = value_104.capacity
                                        try:
                                            value_104.cells.append(_Cell(value_109))
                                            value_111 = len(value_104.cells)
                                            value_104.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
                                            if value_104.capacity != value_110:
                                                value_104.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_112 = local_t2p_l1687_333aa36c35_2.get()
                                if value_112:
                                    value_114 = local_t2p_l1694_652d4f0a7a_40
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23(state, value_115)
                                    value_113 = value_116
                                else:
                                    value_117 = local_t2p_l1694_652d4f0a7a_40
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04(state, value_118)
                                    value_113 = value_119
                                local_t2p_l1697_c311290fba_119 = value_113
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l1697_c311290fba_119
                                value_122 = value_121 < 0.0
                                if value_122:
                                    with _roots.heap.statement_context:
                                        def value_123():
                                            nonlocal local_t2p_l1688_0a5879c86c_9, local_t2p_l1693_155f42afa1_25, local_t2p_l1694_652d4f0a7a_40, local_t2p_l1697_c311290fba_119
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_124 = local_t2p_l1694_652d4f0a7a_40
                                                    local_t2p_l1698_874b103f2b_124 = value_124
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_126 = local_t2p_l1698_874b103f2b_124
                                                value_127 = value_126 == 0.0
                                                if value_127:
                                                    value_128 = "0"
                                                else:
                                                    value_129 = local_t2p_l1698_874b103f2b_124
                                                    value_130 = _roots.keep(_t2p_float_text(value_129, 64, "Decimal"))
                                                    value_128 = value_130
                                                value_131 = _roots.keep(value_128)
                                            return value_131
                                        value_132 = _roots.keep(value_123())
                                        value_133 = "t2p: case mapping of U+" + value_132
                                        value_134 = value_133 + " is not translated yet"
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_135)
                                        _stmt_stack[-1].append(value_136)
                                        _roots.operands[0].append(value_136)
                                        return value_136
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
                                value_137 = local_t2p_l1692_eda90cdc6e_24
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l1697_c311290fba_119
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_pushCodePoint_133234____94bf3d90ba(state, value_138, value_140)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_142 = local_t2p_l1693_155f42afa1_25
                                value_143 = value_142 + 1.0
                                local_t2p_l1693_155f42afa1_25 = value_143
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
                value_144 = local_t2p_l1692_eda90cdc6e_24
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(0.0)
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l1692_eda90cdc6e_24
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147.get()
                _stmt_stack[-1].append(value_148)
                value_149 = len(value_148.cells)
                value_150 = int(value_149) & ((1 << 64) - 1)
                value_151 = float(value_150)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_145, value_146, value_152)
                _stmt_stack[-1].append(value_153)
                _roots.operands[0].append(value_153)
                return value_153
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__d72d29aaf5 = False
def fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__d72d29aaf5(state, local_t2p_l1703_c1481a5fc4_0):
    "Generated function: fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__d72d29aaf5"
    global _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__d72d29aaf5, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__d72d29aaf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__d72d29aaf5 = True
    with state._heap.frame(state, (local_t2p_l1703_c1481a5fc4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1703_c1481a5fc4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l1704_1b585e45bc_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1704_1b585e45bc_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8(state, value_4, value_9)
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

_linked_fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92 = False
def fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92(state, local_t2p_l1721_2091e83c55_0, local_t2p_l1722_6f7e1af8a8_1):
    "Generated function: fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92"
    global _linked_fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringFromCodePoint_13624_e7d47f5f92 = True
    with state._heap.frame(state, (local_t2p_l1721_2091e83c55_0, local_t2p_l1722_6f7e1af8a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1723_8c3b309948_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1723_8c3b309948_3)
                    value_6 = value_5
                local_t2p_l1724_6f8d172757_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1724_6f8d172757_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1725_8f6917fb6b_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l1725_8f6917fb6b_7
                            value_10 = local_t2p_l1722_6f7e1af8a8_1.get()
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
                                value_17 = local_t2p_l1722_6f7e1af8a8_1.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l1725_8f6917fb6b_7
                                value_20 = value_19
                                if math.isnan(value_20):
                                    value_20 = 0
                                elif math.isinf(value_20):
                                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                else:
                                    value_20 = int(value_20)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                if value_21 < 0 or value_21 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_22 = value_18.cells[value_21].get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_24)
                                local_t2p_l1726_00abcf0e1f_25 = value_25
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l1726_00abcf0e1f_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isIntegral_45426____b4bb1d0623(state, value_28)
                                value_30 = not (value_29)
                                value_31 = value_30
                                if not value_30:
                                    value_32 = local_t2p_l1726_00abcf0e1f_25
                                    value_33 = value_32 < 0.0
                                    value_31 = value_33
                                value_34 = value_31
                                if not value_31:
                                    value_35 = local_t2p_l1726_00abcf0e1f_25
                                    value_36 = value_35 > 1114111.0
                                    value_34 = value_36
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        def value_39():
                                            nonlocal local_t2p_l1725_8f6917fb6b_7, local_t2p_l1726_00abcf0e1f_25
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_40 = local_t2p_l1726_00abcf0e1f_25
                                                    local_t2p_l1727_5c9ab8bba3_40 = value_40
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_42 = local_t2p_l1727_5c9ab8bba3_40
                                                value_43 = value_42 == 0.0
                                                if value_43:
                                                    value_44 = "0"
                                                else:
                                                    value_45 = local_t2p_l1727_5c9ab8bba3_40
                                                    value_46 = _roots.keep(_t2p_float_text(value_45, 64, "Decimal"))
                                                    value_44 = value_46
                                                value_47 = _roots.keep(value_44)
                                            return value_47
                                        value_48 = _roots.keep(value_39())
                                        value_49 = "Invalid code point " + value_48
                                        value_50 = value_49 + ""
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_38, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        _roots.operands[0].append(value_54)
                                        return value_54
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
                                value_55 = local_t2p_l1724_6f8d172757_6
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l1726_00abcf0e1f_25
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_pushCodePoint_133234____94bf3d90ba(state, value_56, value_58)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_60 = local_t2p_l1725_8f6917fb6b_7
                                value_61 = value_60 + 1.0
                                local_t2p_l1725_8f6917fb6b_7 = value_61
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
                value_62 = local_t2p_l1724_6f8d172757_6
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(0.0)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l1724_6f8d172757_6
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = len(value_66.cells)
                value_68 = int(value_67) & ((1 << 64) - 1)
                value_69 = float(value_68)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_63, value_64, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68 = False
def fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68(state, local_t2p_l1814_a6b4e07565_0, local_t2p_l1815_54b1aa7ace_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68"
    global _linked_fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFlatMap_143952____0d97348c68 = True
    with state._heap.frame(state, (local_t2p_l1814_a6b4e07565_0, local_t2p_l1815_54b1aa7ace_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1814_a6b4e07565_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1816_4de8ee08d1_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1815_54b1aa7ace_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1817_f1d8fe27b6_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1817_f1d8fe27b6_11.get()
                _stmt_stack[-1].append(value_13)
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
                value_17 = local_t2p_l1815_54b1aa7ace_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1818_e739cb0fcb_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1814_a6b4e07565_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1819_a9f6c5765b_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1820_ade621eb4f_27 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1821_0790a6e4dc_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_30 = local_t2p_l1821_0790a6e4dc_28
                            value_31 = local_t2p_l1816_4de8ee08d1_6
                            value_32 = value_30 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = local_t2p_l1821_0790a6e4dc_28
                                            local_t2p_l1822_f71eb15f2a_34 = value_34
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = local_t2p_l1822_f71eb15f2a_34
                                        value_37 = value_36 == 0.0
                                        if value_37:
                                            value_38 = "0"
                                        else:
                                            value_39 = local_t2p_l1822_f71eb15f2a_34
                                            value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                                            value_38 = value_40
                                        value_41 = _roots.keep(value_38)
                                    value_42 = "" + value_41
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l1823_5641d3b67c_44 = _roots.bind(_Cell(value_44))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_46 = local_t2p_l1814_a6b4e07565_0.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l1823_5641d3b67c_44.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_48, value_51)
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l1816_4de8ee08d1_6, local_t2p_l1820_ade621eb4f_27, local_t2p_l1821_0790a6e4dc_28
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_54 = local_t2p_l1817_f1d8fe27b6_11.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = local_t2p_l1818_e739cb0fcb_20.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_60 = local_t2p_l1814_a6b4e07565_0.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = _Cell(value_61)
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = local_t2p_l1823_5641d3b67c_44.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = _Cell(value_64)
                                                            _stmt_stack[-1].append(value_65)
                                                            value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_62, value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = local_t2p_l1821_0790a6e4dc_28
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_69)
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = _Cell(value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = local_t2p_l1814_a6b4e07565_0.get()
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = _roots.keep(_Vector([value_67, value_71, value_74], 3))
                                                            local_t2p_l1824_952d32cf88_75 = _roots.bind(_Cell(value_75))
                                                        value_77 = _roots.keep(local_t2p_l1824_952d32cf88_75)
                                                        value_78 = value_77
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_56, value_59, value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    local_t2p_l1825_e924b29b3d_80 = _roots.bind(_Cell(value_80))
                                                with _roots.heap.statement_context:
                                                    value_82 = local_t2p_l1825_e924b29b3d_80.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_84)
                                                    if value_85:
                                                        with _roots.heap.statement_context:
                                                            value_86 = local_t2p_l1825_e924b29b3d_80.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_88)
                                                            local_t2p_l1826_6cd1953177_89 = value_89
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l1827_f7662526a7_90 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_92 = local_t2p_l1827_f7662526a7_90
                                                                        value_93 = local_t2p_l1826_6cd1953177_89
                                                                        value_94 = value_92 < value_93
                                                                        value_95 = value_94
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_95:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_96 = local_t2p_l1827_f7662526a7_90
                                                                                        local_t2p_l1828_cf725f22ef_96 = value_96
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_98 = local_t2p_l1828_cf725f22ef_96
                                                                                    value_99 = value_98 == 0.0
                                                                                    if value_99:
                                                                                        value_100 = "0"
                                                                                    else:
                                                                                        value_101 = local_t2p_l1828_cf725f22ef_96
                                                                                        value_102 = _roots.keep(_t2p_float_text(value_101, 64, "Decimal"))
                                                                                        value_100 = value_102
                                                                                    value_103 = _roots.keep(value_100)
                                                                                value_104 = "" + value_103
                                                                                value_105 = _Cell(value_104)
                                                                                _stmt_stack[-1].append(value_105)
                                                                                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_105)
                                                                                _stmt_stack[-1].append(value_106)
                                                                                local_t2p_l1829_2c9532b21a_106 = _roots.bind(_Cell(value_106))
                                                                            with _roots.heap.statement_context:
                                                                                value_108 = local_t2p_l1825_e924b29b3d_80.get()
                                                                                _stmt_stack[-1].append(value_108)
                                                                                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                                                                _stmt_stack[-1].append(value_109)
                                                                                value_110 = _Cell(value_109)
                                                                                _stmt_stack[-1].append(value_110)
                                                                                value_111 = local_t2p_l1829_2c9532b21a_106.get()
                                                                                _stmt_stack[-1].append(value_111)
                                                                                value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                                                                _stmt_stack[-1].append(value_112)
                                                                                value_113 = _Cell(value_112)
                                                                                _stmt_stack[-1].append(value_113)
                                                                                value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_110, value_113)
                                                                                if value_114:
                                                                                    def value_115():
                                                                                        nonlocal local_t2p_l1816_4de8ee08d1_6, local_t2p_l1820_ade621eb4f_27, local_t2p_l1821_0790a6e4dc_28, local_t2p_l1826_6cd1953177_89, local_t2p_l1827_f7662526a7_90
                                                                                        with _roots.heap.statement_context:
                                                                                            value_116 = local_t2p_l1819_a9f6c5765b_26.get()
                                                                                            _stmt_stack[-1].append(value_116)
                                                                                            value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                                                                                            _stmt_stack[-1].append(value_117)
                                                                                            value_118 = _Cell(value_117)
                                                                                            _stmt_stack[-1].append(value_118)
                                                                                            value_119 = local_t2p_l1820_ade621eb4f_27
                                                                                            value_120 = _Cell(value_119)
                                                                                            _stmt_stack[-1].append(value_120)
                                                                                            value_121 = local_t2p_l1825_e924b29b3d_80.get()
                                                                                            _stmt_stack[-1].append(value_121)
                                                                                            value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                                                                            _stmt_stack[-1].append(value_122)
                                                                                            value_123 = _Cell(value_122)
                                                                                            _stmt_stack[-1].append(value_123)
                                                                                            value_124 = local_t2p_l1829_2c9532b21a_106.get()
                                                                                            _stmt_stack[-1].append(value_124)
                                                                                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                                                                            _stmt_stack[-1].append(value_125)
                                                                                            value_126 = _Cell(value_125)
                                                                                            _stmt_stack[-1].append(value_126)
                                                                                            value_127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_123, value_126)
                                                                                            _stmt_stack[-1].append(value_127)
                                                                                            value_128 = _Cell(value_127)
                                                                                            _stmt_stack[-1].append(value_128)
                                                                                            value_129 = local_t2p_l1826_6cd1953177_89
                                                                                            value_130 = _Cell(value_129)
                                                                                            _stmt_stack[-1].append(value_130)
                                                                                            value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731(state, value_118, value_120, value_128, value_130)
                                                                                            local_t2p_l1820_ade621eb4f_27 = value_131
                                                                                    value_115()
                                                                                else:
                                                                                    pass
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_132 = local_t2p_l1827_f7662526a7_90
                                                                            value_133 = value_132 + 1.0
                                                                            local_t2p_l1827_f7662526a7_90 = value_133
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_134 = local_t2p_l1819_a9f6c5765b_26.get()
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                                            _stmt_stack[-1].append(value_135)
                                                            value_136 = _Cell(value_135)
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = local_t2p_l1820_ade621eb4f_27
                                                            value_138 = _Cell(value_137)
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = local_t2p_l1825_e924b29b3d_80.get()
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                                            _stmt_stack[-1].append(value_140)
                                                            value_141 = _Cell(value_140)
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = local_t2p_l1816_4de8ee08d1_6
                                                            value_143 = _Cell(value_142)
                                                            _stmt_stack[-1].append(value_143)
                                                            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFlatMapAppend_143586_bc06445731(state, value_136, value_138, value_141, value_143)
                                                            local_t2p_l1820_ade621eb4f_27 = value_144
                                        value_53()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_145 = local_t2p_l1821_0790a6e4dc_28
                                value_146 = value_145 + 1.0
                                local_t2p_l1821_0790a6e4dc_28 = value_146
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
                value_147 = local_t2p_l1819_a9f6c5765b_26.get()
                value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                _roots.operands[0].append(value_148)
                return value_148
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

_linked_fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a = False
def fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a(state, local_t2p_l1846_c34a4e86d0_0, local_t2p_l1847_695a0eb042_1):
    "Generated function: fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a"
    global _linked_fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayEvery_145971____82b017173a = True
    with state._heap.frame(state, (local_t2p_l1846_c34a4e86d0_0, local_t2p_l1847_695a0eb042_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1846_c34a4e86d0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1848_9e43fe2c72_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1847_695a0eb042_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1849_0bfb7e6490_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1849_0bfb7e6490_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1849_0bfb7e6490_11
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
                value_17 = local_t2p_l1847_695a0eb042_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1850_2aec6ece6e_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1850_2aec6ece6e_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1851_a3abf82a2e_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l1851_a3abf82a2e_21
                            value_24 = local_t2p_l1848_9e43fe2c72_6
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
                                value_27 = local_t2p_l1846_c34a4e86d0_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l1851_a3abf82a2e_21
                                        local_t2p_l1852_16a853ecf2_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l1852_16a853ecf2_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l1852_16a853ecf2_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_29, value_39)
                                value_41 = value_40
                                if value_40:
                                    value_42 = local_t2p_l1849_0bfb7e6490_11
                                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1850_2aec6ece6e_20
                                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l1846_c34a4e86d0_0.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = local_t2p_l1851_a3abf82a2e_21
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_50, value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = local_t2p_l1851_a3abf82a2e_21
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l1846_c34a4e86d0_0.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _roots.keep(_Vector([value_54, value_58, value_61], 3))
                                            local_t2p_l1853_8f5ffdd6e7_62 = _roots.bind(_Cell(value_62))
                                        value_64 = _roots.keep(local_t2p_l1853_8f5ffdd6e7_62)
                                        value_65 = value_64
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_44, value_47, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_68)
                                    value_70 = not (value_69)
                                    value_41 = value_70
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_71 = _Cell(False)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_71)
                                        _stmt_stack[-1].append(value_72)
                                        _roots.operands[0].append(value_72)
                                        return value_72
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
                                value_73 = local_t2p_l1851_a3abf82a2e_21
                                value_74 = value_73 + 1.0
                                local_t2p_l1851_a3abf82a2e_21 = value_74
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
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_75)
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

_linked_fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d = False
def fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d(state, local_t2p_l1938_52ba017917_0, local_t2p_l1939_9246affe1b_1):
    "Generated function: fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d"
    global _linked_fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d = True
    with state._heap.frame(state, (local_t2p_l1938_52ba017917_0, local_t2p_l1939_9246affe1b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1938_52ba017917_0.get()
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
                value_7 = local_t2p_l1938_52ba017917_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 6
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: concat primitive boxing needs its source object protocol")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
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
                value_12 = local_t2p_l1938_52ba017917_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1940_2435d75da1_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1941_e81d1b1fb1_17 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_19 = -(1.0)
                    local_t2p_l1942_30afcc0432_19 = value_19
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l1942_30afcc0432_19
                            value_22 = local_t2p_l1939_9246affe1b_1.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1942_30afcc0432_19
                                    value_30 = value_29 < 0.0
                                    if value_30:
                                        value_32 = local_t2p_l1938_52ba017917_0.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                        _stmt_stack[-1].append(value_33)
                                        value_31 = value_33
                                    else:
                                        value_34 = local_t2p_l1939_9246affe1b_1.get()
                                        _stmt_stack[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l1942_30afcc0432_19
                                        value_37 = value_36
                                        if math.isnan(value_37):
                                            value_37 = 0
                                        elif math.isinf(value_37):
                                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                        else:
                                            value_37 = int(value_37)
                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                        if value_38 < 0 or value_38 >= len(value_35.cells):
                                            raise PortableFault(1, None)
                                        value_39 = value_35.cells[value_38].get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                        _stmt_stack[-1].append(value_40)
                                        value_31 = value_40
                                    local_t2p_l1943_6e28042bce_40 = _roots.bind(_Cell(value_31))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l1944_e286f8afbd_41 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_43 = local_t2p_l1943_6e28042bce_40.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._read_tag_37f69ecb266d05(value_43, _roots.operands[-1])
                                    value_45 = value_44 == 6
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l1941_e81d1b1fb1_17, local_t2p_l1942_30afcc0432_19, local_t2p_l1944_e286f8afbd_41
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_47 = local_t2p_l1943_6e28042bce_40.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell("isConcatSpreadable")
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_49, value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    local_t2p_l1945_c177fcdab3_53 = value_53
                                                    _roots.scopes[-1].append(local_t2p_l1945_c177fcdab3_53)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_55 = local_t2p_l1945_c177fcdab3_53
                                                    value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                                                    value_57 = value_56 == 0
                                                    if value_57:
                                                        value_59 = local_t2p_l1943_6e28042bce_40.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_61)
                                                        value_58 = value_62
                                                    else:
                                                        value_63 = local_t2p_l1945_c177fcdab3_53
                                                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_65)
                                                        value_58 = value_66
                                                    local_t2p_l1944_e286f8afbd_41 = value_58
                                        value_46()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_67 = local_t2p_l1944_e286f8afbd_41
                                    if value_67:
                                        def value_68():
                                            nonlocal local_t2p_l1941_e81d1b1fb1_17, local_t2p_l1942_30afcc0432_19, local_t2p_l1944_e286f8afbd_41
                                            _stmt_stack.append([])
                                            try:
                                                value_69 = local_t2p_l1943_6e28042bce_40.get()
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell("length")
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_71, value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_74)
                                                local_t2p_l1946_3867da3718_75 = value_75
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_77 = local_t2p_l1946_3867da3718_75
                                                value_78 = value_77 < 0.0
                                                if value_78:
                                                    try:
                                                        local_t2p_l1946_3867da3718_75 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_79 = local_t2p_l1946_3867da3718_75
                                                value_80 = local_t2p_l1941_e81d1b1fb1_17
                                                value_81 = 9007199254740991.0 - value_80
                                                value_82 = value_79 > value_81
                                                if value_82:
                                                    with _roots.heap.statement_context:
                                                        value_83 = _Cell("Invalid array length")
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        _roots.operands[0].append(value_84)
                                                        return (value_84,)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l1947_7d23d56ec0_84 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_86 = local_t2p_l1947_7d23d56ec0_84
                                                            value_87 = local_t2p_l1946_3867da3718_75
                                                            value_88 = value_86 < value_87
                                                            value_89 = value_88
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_89:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_90 = local_t2p_l1947_7d23d56ec0_84
                                                                            local_t2p_l1948_3a6e1f72a0_90 = value_90
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_92 = local_t2p_l1948_3a6e1f72a0_90
                                                                        value_93 = value_92 == 0.0
                                                                        if value_93:
                                                                            value_94 = "0"
                                                                        else:
                                                                            value_95 = local_t2p_l1948_3a6e1f72a0_90
                                                                            value_96 = _roots.keep(_t2p_float_text(value_95, 64, "Decimal"))
                                                                            value_94 = value_96
                                                                        value_97 = _roots.keep(value_94)
                                                                    value_98 = "" + value_97
                                                                    value_99 = _Cell(value_98)
                                                                    _stmt_stack[-1].append(value_99)
                                                                    value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_99)
                                                                    _stmt_stack[-1].append(value_100)
                                                                    local_t2p_l1949_63bca7a4ee_100 = value_100
                                                                    _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_100)
                                                                with _roots.heap.statement_context:
                                                                    value_102 = local_t2p_l1943_6e28042bce_40.get()
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                                                    _stmt_stack[-1].append(value_103)
                                                                    value_104 = _Cell(value_103)
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = local_t2p_l1949_63bca7a4ee_100
                                                                    value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = _Cell(value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_104, value_107)
                                                                    if value_108:
                                                                        with _roots.heap.statement_context:
                                                                            value_109 = local_t2p_l1940_2435d75da1_16.get()
                                                                            _stmt_stack[-1].append(value_109)
                                                                            value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                                                            _stmt_stack[-1].append(value_110)
                                                                            value_111 = _Cell(value_110)
                                                                            _stmt_stack[-1].append(value_111)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_112 = local_t2p_l1941_e81d1b1fb1_17
                                                                                    local_t2p_l1950_d33c759ad1_112 = value_112
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_114 = local_t2p_l1950_d33c759ad1_112
                                                                                value_115 = value_114 == 0.0
                                                                                if value_115:
                                                                                    value_116 = "0"
                                                                                else:
                                                                                    value_117 = local_t2p_l1950_d33c759ad1_112
                                                                                    value_118 = _roots.keep(_t2p_float_text(value_117, 64, "Decimal"))
                                                                                    value_116 = value_118
                                                                                value_119 = _roots.keep(value_116)
                                                                            value_120 = "" + value_119
                                                                            value_121 = _Cell(value_120)
                                                                            _stmt_stack[-1].append(value_121)
                                                                            value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_121)
                                                                            _stmt_stack[-1].append(value_122)
                                                                            value_123 = _Cell(value_122)
                                                                            _stmt_stack[-1].append(value_123)
                                                                            value_124 = local_t2p_l1943_6e28042bce_40.get()
                                                                            _stmt_stack[-1].append(value_124)
                                                                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                                                            _stmt_stack[-1].append(value_125)
                                                                            value_126 = _Cell(value_125)
                                                                            _stmt_stack[-1].append(value_126)
                                                                            value_127 = local_t2p_l1949_63bca7a4ee_100
                                                                            value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                                                            _stmt_stack[-1].append(value_128)
                                                                            value_129 = _Cell(value_128)
                                                                            _stmt_stack[-1].append(value_129)
                                                                            value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_126, value_129)
                                                                            _stmt_stack[-1].append(value_130)
                                                                            value_131 = _Cell(value_130)
                                                                            _stmt_stack[-1].append(value_131)
                                                                            value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_111, value_123, value_131)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_133 = local_t2p_l1940_2435d75da1_16.get()
                                                                            _stmt_stack[-1].append(value_133)
                                                                            value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                                                                            _stmt_stack[-1].append(value_134)
                                                                            value_135 = _Cell(value_134)
                                                                            _stmt_stack[-1].append(value_135)
                                                                            value_136 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_7624fe44d1(state, value_135)
                                                                try:
                                                                    value_137 = local_t2p_l1941_e81d1b1fb1_17
                                                                    value_138 = value_137 + 1.0
                                                                    local_t2p_l1941_e81d1b1fb1_17 = value_138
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
                                                                value_139 = local_t2p_l1947_7d23d56ec0_84
                                                                value_140 = value_139 + 1.0
                                                                local_t2p_l1947_7d23d56ec0_84 = value_140
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        _forwarded = value_68()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_141():
                                            nonlocal local_t2p_l1941_e81d1b1fb1_17, local_t2p_l1942_30afcc0432_19, local_t2p_l1944_e286f8afbd_41
                                            with _roots.heap.statement_context:
                                                value_142 = local_t2p_l1940_2435d75da1_16.get()
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = _Cell(value_143)
                                                _stmt_stack[-1].append(value_144)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_145 = local_t2p_l1941_e81d1b1fb1_17
                                                        local_t2p_l1951_7cd0ef6037_145 = value_145
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_147 = local_t2p_l1951_7cd0ef6037_145
                                                    value_148 = value_147 == 0.0
                                                    if value_148:
                                                        value_149 = "0"
                                                    else:
                                                        value_150 = local_t2p_l1951_7cd0ef6037_145
                                                        value_151 = _roots.keep(_t2p_float_text(value_150, 64, "Decimal"))
                                                        value_149 = value_151
                                                    value_152 = _roots.keep(value_149)
                                                value_153 = "" + value_152
                                                value_154 = _Cell(value_153)
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_154)
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = local_t2p_l1943_6e28042bce_40.get()
                                                _stmt_stack[-1].append(value_157)
                                                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = _Cell(value_158)
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_144, value_156, value_159)
                                            try:
                                                value_161 = local_t2p_l1941_e81d1b1fb1_17
                                                value_162 = value_161 + 1.0
                                                local_t2p_l1941_e81d1b1fb1_17 = value_162
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_141()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_163 = local_t2p_l1942_30afcc0432_19
                                value_164 = value_163 + 1.0
                                local_t2p_l1942_30afcc0432_19 = value_164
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
                value_165 = local_t2p_l1940_2435d75da1_16.get()
                _stmt_stack[-1].append(value_165)
                value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell("length")
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l1941_e81d1b1fb1_17
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_167, value_168, value_172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_174 = local_t2p_l1940_2435d75da1_16.get()
                value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                _roots.operands[0].append(value_175)
                return value_175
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

_linked_fn_t2p_rt_core_ts_jsReflectGlobal_178193____cc69b3fda9 = False
def fn_t2p_rt_core_ts_jsReflectGlobal_178193____cc69b3fda9(state):
    "Generated function: fn_t2p_rt_core_ts_jsReflectGlobal_178193____cc69b3fda9"
    global _linked_fn_t2p_rt_core_ts_jsReflectGlobal_178193____cc69b3fda9, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsReflectGlobal_178193____cc69b3fda9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsReflectGlobal_178193____cc69b3fda9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_reflectGlobalCache_160827_3c2dcb7914.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l2180_de97ee5f90_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l2180_de97ee5f90_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l2180_de97ee5f90_4
                            value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                            value_8 = value_7 == 6
                            if value_8:
                                try:
                                    value_9 = None
                                    try:
                                        value_11 = local_t2p_l2180_de97ee5f90_4
                                        if value_11.tag != 6:
                                            raise PortableFault(1, None)
                                        value_12 = value_11._read(0)
                                        if value_12 is None:
                                            raise PortableFault(1, None)
                                        value_13 = value_12.get()
                                        value_10 = value_13
                                    except PortableFault as value_14:
                                        value_9 = value_14
                                        value_10 = None
                                    if value_9 is not None:
                                        raise value_9
                                    value_10._cell(7).value = "Reflect"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l2180_de97ee5f90_4
                                    if value_15.tag != 6:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell("Reflect")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(True)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_17, value_20, value_23, value_24, value_25, value_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l2180_de97ee5f90_4
                                    if value_28.tag != 6:
                                        raise PortableFault(1, None)
                                    value_29 = value_28._read(0)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("construct")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("construct")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_33)
                                    def value_34():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_34()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_reflectConstruct_160255___d330111cb6), (state, ))
                                    value_35 = _roots.keep(value_34())
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_32, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(False)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(True)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_30, value_31, value_38, value_39, value_40, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l2180_de97ee5f90_4
                                    if value_43.tag != 6:
                                        raise PortableFault(1, None)
                                    value_44 = value_43._read(0)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("get")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("get")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_48)
                                    def value_49():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_reflectGet_102937____94499936dd(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_49()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_reflectGet_102937____94499936dd, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_reflectGet_102937____94499936dd), (state, ))
                                    value_50 = _roots.keep(value_49())
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_47, value_48, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(False)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(True)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(True)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_45, value_46, value_53, value_54, value_55, value_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l2180_de97ee5f90_4
                                    if value_58.tag != 6:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("set")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("set")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_63)
                                    def value_64():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_64()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b), (state, ))
                                    value_65 = _roots.keep(value_64())
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_62, value_63, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(False)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(True)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_60, value_61, value_68, value_69, value_70, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l2180_de97ee5f90_4
                                    if value_73.tag != 6:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._read(0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("has")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("has")
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_reflectHas_166971____fda67664b9), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_77, value_78, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(False)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(True)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(True)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_75, value_76, value_83, value_84, value_85, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l2180_de97ee5f90_4
                                    if value_88.tag != 6:
                                        raise PortableFault(1, None)
                                    value_89 = value_88._read(0)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("apply")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("apply")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_93)
                                    def value_94():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_94()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectApply_167223____070d98f54f), (state, ))
                                    value_95 = _roots.keep(value_94())
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_92, value_93, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(False)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(True)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(True)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_90, value_91, value_98, value_99, value_100, value_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l2180_de97ee5f90_4
                                    if value_103.tag != 6:
                                        raise PortableFault(1, None)
                                    value_104 = value_103._read(0)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_108)
                                    def value_109():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_109()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectDescriptor_167759__a4e30e0fd2), (state, ))
                                    value_110 = _roots.keep(value_109())
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_107, value_108, value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(False)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(True)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(True)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_105, value_106, value_113, value_114, value_115, value_116)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l2180_de97ee5f90_4
                                    if value_118.tag != 6:
                                        raise PortableFault(1, None)
                                    value_119 = value_118._read(0)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_123)
                                    def value_124():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_124()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_reflectDefine_167997____e384bda52c), (state, ))
                                    value_125 = _roots.keep(value_124())
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_122, value_123, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(False)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(True)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(True)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_120, value_121, value_128, value_129, value_130, value_131)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l2180_de97ee5f90_4
                                    if value_133.tag != 6:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._read(0)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell("deleteProperty")
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell("deleteProperty")
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_138)
                                    def value_139():
                                        def invoke(argument0, argument1):
                                            return unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_139()
                                        return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectDelete_168313____2473da33e9), (state, ))
                                    value_140 = _roots.keep(value_139())
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_137, value_138, value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(False)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(True)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(True)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_135, value_136, value_143, value_144, value_145, value_146)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l2180_de97ee5f90_4
                                    if value_148.tag != 6:
                                        raise PortableFault(1, None)
                                    value_149 = value_148._read(0)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_153)
                                    def value_154():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_154()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_reflectPrototype_168589___cd4e2a150b), (state, ))
                                    value_155 = _roots.keep(value_154())
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_152, value_153, value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(False)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(True)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(True)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_150, value_151, value_158, value_159, value_160, value_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_163 = local_t2p_l2180_de97ee5f90_4
                                    if value_163.tag != 6:
                                        raise PortableFault(1, None)
                                    value_164 = value_163._read(0)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_168)
                                    def value_169():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_169()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe), (state, ))
                                    value_170 = _roots.keep(value_169())
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_167, value_168, value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(False)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(True)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell(True)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_165, value_166, value_173, value_174, value_175, value_176)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_178 = local_t2p_l2180_de97ee5f90_4
                                    if value_178.tag != 6:
                                        raise PortableFault(1, None)
                                    value_179 = value_178._read(0)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell("ownKeys")
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell("ownKeys")
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_183)
                                    def value_184():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_184()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_reflectOwnKeys_102697____3646ab9802), (state, ))
                                    value_185 = _roots.keep(value_184())
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_182, value_183, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(False)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(True)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(True)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_180, value_181, value_188, value_189, value_190, value_191)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_193 = local_t2p_l2180_de97ee5f90_4
                                    if value_193.tag != 6:
                                        raise PortableFault(1, None)
                                    value_194 = value_193._read(0)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_198)
                                    def value_199():
                                        def invoke(argument0, argument1):
                                            return unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_199()
                                        return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16), (state, ))
                                    value_200 = _roots.keep(value_199())
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_197, value_198, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(False)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(True)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(True)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_195, value_196, value_203, value_204, value_205, value_206)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l2180_de97ee5f90_4
                                    if value_208.tag != 6:
                                        raise PortableFault(1, None)
                                    value_209 = value_208._read(0)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_213)
                                    def value_214():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_214()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff), (state, ))
                                    value_215 = _roots.keep(value_214())
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_212, value_213, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(False)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(True)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(True)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_210, value_211, value_218, value_219, value_220, value_221)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_223 = local_t2p_l2180_de97ee5f90_4
                                    if value_223.tag != 6:
                                        raise PortableFault(1, None)
                                    value_224 = value_223._read(0)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell("Reflect")
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_225, value_226)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_228 = local_t2p_l2180_de97ee5f90_4
                            value_229 = _storage._copy_37f69ecb266d05(value_228, False)
                            state.global_t2p_rt_core_ts_reflectGlobalCache_160827_3c2dcb7914.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_reflectGlobalCache_160827_3c2dcb7914.value, value_229)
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
                value_230 = state.global_t2p_rt_core_ts_reflectGlobalCache_160827_3c2dcb7914.get()
                value_231 = _storage._copy_37f69ecb266d05(value_230, False)
                _roots.operands[0].append(value_231)
                return value_231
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

_linked_fn_t2p_rt_core_ts_t2p_top_185435____890563ad2b = False
def fn_t2p_rt_core_ts_t2p_top_185435____890563ad2b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185435____890563ad2b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185435____890563ad2b, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185435____890563ad2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185435____890563ad2b = True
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
                value_3 = _Cell("unshift")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_arrayUnshift_150407____a4b45b3b1d), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186399____67d3ce9784 = False
def fn_t2p_rt_core_ts_t2p_top_186399____67d3ce9784(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186399____67d3ce9784"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186399____67d3ce9784, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186399____67d3ce9784:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_186399____67d3ce9784 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("at")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringAt_114630____c8556c1156(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringAt_114630____c8556c1156, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringAt_114630____c8556c1156), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186815____a05b1b53f9 = False
def fn_t2p_rt_core_ts_t2p_top_186815____a05b1b53f9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186815____a05b1b53f9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186815____a05b1b53f9, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186815____a05b1b53f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186815____a05b1b53f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("substr")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstr_117396____0228a02051), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186864____95e0b7fedf = False
def fn_t2p_rt_core_ts_t2p_top_186864____95e0b7fedf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186864____95e0b7fedf"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186864____95e0b7fedf, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186864____95e0b7fedf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186864____95e0b7fedf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("trim")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187866____a9ffb77b85 = False
def fn_t2p_rt_core_ts_t2p_top_187866____a9ffb77b85(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187866____a9ffb77b85"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187866____a9ffb77b85, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187866____a9ffb77b85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_187866____a9ffb77b85 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toUpperCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringToUpperCase_134849__6c0ad76289), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_188126____a40270891b = False
def fn_t2p_rt_core_ts_t2p_top_188126____a40270891b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188126____a40270891b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188126____a40270891b, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188126____a40270891b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_188126____a40270891b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringToString_120826____97a1871636(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringToString_120826____97a1871636, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringToString_120826____97a1871636), (state, ))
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

_linked_fn_t2p_rt_core_ts_installSymbolProtocols_19_a25171d32a = False
def fn_t2p_rt_core_ts_installSymbolProtocols_19_a25171d32a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_installSymbolProtocols_19_a25171d32a"
    global _linked_fn_t2p_rt_core_ts_installSymbolProtocols_19_a25171d32a, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_installSymbolProtocols_19_a25171d32a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_installSymbolProtocols_19_a25171d32a = True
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
                value_3 = _Cell("propertyIsEnumerable")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("propertyIsEnumerable")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e), (state, ))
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
            _stmt_stack.append([])
            try:
                value_15 = _Cell("values")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_17()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayValues_190008____3cfe58190f), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2247_5465214602_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2247_5465214602_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("values")
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2247_5465214602_20
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_23, value_24, value_27, value_28, value_29, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("keys")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("keys")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                def value_37():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_37()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayKeys_190166____fcbf8f33b5), (state, ))
                value_38 = _roots.keep(value_37())
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_35, value_36, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_33, value_34, value_41, value_42, value_43, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("entries")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("entries")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(0.0)
                _stmt_stack[-1].append(value_50)
                def value_51():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayEntries_190320____9f1baf785c), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_49, value_50, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_47, value_48, value_55, value_56, value_57, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("iterator")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l2247_5465214602_20
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_61, value_64, value_67, value_68, value_69, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("iterator")
                _stmt_stack[-1].append(value_74)
                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(0.0)
                _stmt_stack[-1].append(value_78)
                def value_79():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringIterator_190480____18416b4037(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_79()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringIterator_190480____18416b4037, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringIterator_190480____18416b4037), (state, ))
                value_80 = _roots.keep(value_79())
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_77, value_78, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_73, value_76, value_83, value_84, value_85, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("iterator")
                _stmt_stack[-1].append(value_90)
                value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(0.0)
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_iteratorSelf_189204____6c554a4b4b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_95()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_iteratorSelf_189204____6c554a4b4b, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_iteratorSelf_189204____6c554a4b4b), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(False)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(True)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_89, value_92, value_99, value_100, value_101, value_102)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_104 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("hasInstance")
                _stmt_stack[-1].append(value_106)
                value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("[Symbol.hasInstance]")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(1.0)
                _stmt_stack[-1].append(value_110)
                def value_111():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_111()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionHasInstance_81080_5d348a88c8), (state, ))
                value_112 = _roots.keep(value_111())
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_109, value_110, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(False)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(False)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(False)
                _stmt_stack[-1].append(value_118)
                value_119 = fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_105, value_108, value_115, value_116, value_117, value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("next")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("next")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(0.0)
                _stmt_stack[-1].append(value_124)
                def value_125():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_125()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c), (state, ))
                value_126 = _roots.keep(value_125())
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_123, value_124, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(False)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(True)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(True)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_121, value_122, value_129, value_130, value_131, value_132)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = state.global_t2p_rt_core_ts_stringIteratorPrototype_1_dafb4d7d7c.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("next")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("next")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(0.0)
                _stmt_stack[-1].append(value_138)
                def value_139():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_139()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringIteratorNext_193612_bb9aa00f25), (state, ))
                value_140 = _roots.keep(value_139())
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_137, value_138, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(False)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(True)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_135, value_136, value_143, value_144, value_145, value_146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_148 = state.global_t2p_rt_core_ts_mapIteratorPrototype_1889_5ae236ec87.get()
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("next")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("next")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(0.0)
                _stmt_stack[-1].append(value_152)
                def value_153():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_153()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapIteratorNext_193720____0d7baf1f4f), (state, ))
                value_154 = _roots.keep(value_153())
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_151, value_152, value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(False)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(True)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(True)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_149, value_150, value_157, value_158, value_159, value_160)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_162 = state.global_t2p_rt_core_ts_setIteratorPrototype_1890_d18556eeac.get()
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell("next")
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("next")
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(0.0)
                _stmt_stack[-1].append(value_166)
                def value_167():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_167()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_setIteratorNext_193822____4e742771d0), (state, ))
                value_168 = _roots.keep(value_167())
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_165, value_166, value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(False)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(True)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(True)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_163, value_164, value_171, value_172, value_173, value_174)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_176 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_18_587e72686f.get()
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("ArrayIterator.prototype")
                _stmt_stack[-1].append(value_178)
                value_179 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_177, value_178)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_180 = state.global_t2p_rt_core_ts_stringIteratorPrototype_1_dafb4d7d7c.get()
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("StringIterator.prototype")
                _stmt_stack[-1].append(value_182)
                value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_181, value_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_184 = state.global_t2p_rt_core_ts_mapIteratorPrototype_1889_5ae236ec87.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("MapIterator.prototype")
                _stmt_stack[-1].append(value_186)
                value_187 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_185, value_186)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_188 = state.global_t2p_rt_core_ts_setIteratorPrototype_1890_d18556eeac.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("SetIterator.prototype")
                _stmt_stack[-1].append(value_190)
                value_191 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_189, value_190)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_192 = state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("Iterator.prototype")
                _stmt_stack[-1].append(value_194)
                value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_193, value_194)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_196 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_55_ac618a40c2.get()
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("AsyncFunction.prototype")
                _stmt_stack[-1].append(value_198)
                value_199 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_197, value_198)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c = False
def fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, local_t2p_l2248_74cce6a289_0):
    "Generated function: fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c"
    global _linked_fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c = True
    with state._heap.frame(state, (local_t2p_l2248_74cce6a289_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2248_74cce6a289_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_acquireIterator_196273____3307b37351(state, value_4, value_5, value_6)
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

def fn_t2p_rt_core_ts_weakSymbolEligible_203066_17be241f33(state, local_t2p_l2300_4d77deacbf_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_weakSymbolEligible_203066_17be241f33"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l2300_4d77deacbf_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
            value_5 = not (value_4)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2300_4d77deacbf_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d = False
def fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d(state, local_t2p_l2311_e24e86dba7_0, local_t2p_l2312_39f143f72d_1):
    "Generated function: fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d"
    global _linked_fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d = True
    with state._heap.frame(state, (local_t2p_l2311_e24e86dba7_0, local_t2p_l2312_39f143f72d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2311_e24e86dba7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("WeakMap")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("get")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakStorage_204511____28a8a3e68e(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2313_f76e56e56b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2313_f76e56e56b_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2312_39f143f72d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2314_7dab02c903_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2314_7dab02c903_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2314_7dab02c903_13
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 6
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2313_f76e56e56b_8
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2314_7dab02c903_13
                        if value_21.tag != 6:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_23)
                        if not isinstance(value_20, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_20.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
                        value_24 = _roots.keep(value_20.entries.get(id(value_22)))
                        if value_24 is None:
                            value_25 = value_23
                        else:
                            value_26 = _storage._copy_37f69ecb266d05(value_24[1], False)
                            _stmt_stack[-1].append(value_26)
                            value_25 = value_26
                        value_27 = _roots.keep(value_25)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l2314_7dab02c903_13
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 5
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l2314_7dab02c903_13
                    if value_32.tag != 5:
                        raise PortableFault(1, None)
                    value_33 = value_32._read(0)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = fn_t2p_rt_core_ts_weakSymbolEligible_203066_17be241f33(state, value_34)
                    value_31 = value_35
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2313_f76e56e56b_8
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2314_7dab02c903_13
                        if value_39.tag != 5:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_41)
                        if not isinstance(value_38, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_38.check(state._heap, value_40, 1, "t2p: invalid weak-table handle")
                        value_42 = _roots.keep(value_38.entries.get(id(value_40)))
                        if value_42 is None:
                            value_43 = value_41
                        else:
                            value_44 = _storage._copy_37f69ecb266d05(value_42[1], False)
                            _stmt_stack[-1].append(value_44)
                            value_43 = value_44
                        value_45 = _roots.keep(value_43)
                        _roots.operands[0].append(value_45)
                        return value_45
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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

_linked_fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b = False
def fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b(state, local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b"
    global _linked_fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _key_comparison.entry_index(local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l2393_83f2ec8e2a_0, local_t2p_l2394_09b31e8bbe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2395_24c24955ca_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l2395_24c24955ca_2
                            value_5 = local_t2p_l2393_83f2ec8e2a_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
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
                                value_14 = local_t2p_l2393_83f2ec8e2a_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2395_24c24955ca_2
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                value_22 = value_21
                                if value_21:
                                    value_23 = local_t2p_l2393_83f2ec8e2a_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l2395_24c24955ca_2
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
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2394_09b31e8bbe_1.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValueZero_107819____2582293955(state, value_32, value_35)
                                    value_22 = value_36
                                if value_22:
                                    try:
                                        value_37 = local_t2p_l2395_24c24955ca_2
                                        return value_37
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
                                value_38 = local_t2p_l2395_24c24955ca_2
                                value_39 = value_38 + 1.0
                                local_t2p_l2395_24c24955ca_2 = value_39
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
                value_40 = -(1.0)
                return value_40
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

_linked_fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f = False
def fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f(state, local_t2p_l2424_712b84b5cb_0, local_t2p_l2425_df8ff3e925_1):
    "Generated function: fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f"
    global _linked_fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapHas_216364____69605a3a9f = True
    with state._heap.frame(state, (local_t2p_l2424_712b84b5cb_0, local_t2p_l2425_df8ff3e925_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2424_712b84b5cb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("has")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2425_df8ff3e925_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b(state, value_8, value_13)
                value_15 = value_14 >= 0.0
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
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

_linked_fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896 = False
def fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, local_t2p_l2575_ec1aeecb31_0, local_t2p_l2576_19fa634d29_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896"
    global _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896 = True
    with state._heap.frame(state, (local_t2p_l2575_ec1aeecb31_0, local_t2p_l2576_19fa634d29_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2575_ec1aeecb31_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2576_19fa634d29_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c(state, value_5, value_9)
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

_linked_fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05 = False
def fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05(state, local_t2p_l2685_0a225134e0_0, local_t2p_l2686_8b4b91ee4f_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05"
    global _linked_fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_objectIsExtensible_247940_c4c64cec05 = True
    with state._heap.frame(state, (local_t2p_l2685_0a225134e0_0, local_t2p_l2686_8b4b91ee4f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2686_8b4b91ee4f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2687_833913b5b0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2687_833913b5b0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2687_833913b5b0_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2687_833913b5b0_6
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc(state, value_14)
                    value_11 = value_15
                value_16 = _Cell(value_11)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_16)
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

_linked_fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb = False
def fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb(state, local_t2p_l2742_38df97f94f_0, local_t2p_l2743_d8c6c99868_1):
    "Generated function: fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb"
    global _linked_fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectAssign_253583____9ded75e3cb = True
    with state._heap.frame(state, (local_t2p_l2742_38df97f94f_0, local_t2p_l2743_d8c6c99868_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2743_d8c6c99868_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2744_9172d369a0_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2744_9172d369a0_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2745_c3a590ed24_9 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l2745_c3a590ed24_9
                            value_12 = local_t2p_l2743_d8c6c99868_1.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = local_t2p_l2743_d8c6c99868_1.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l2745_c3a590ed24_9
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
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    local_t2p_l2746_7441c9b066_25 = value_25
                                    _roots.scopes[-1].append(local_t2p_l2746_7441c9b066_25)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l2744_9172d369a0_8
                                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l2746_7441c9b066_25
                                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_33 = _Vector([], 0)
                                            local_t2p_l2747_90802e0a88_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_35 = _roots.keep(local_t2p_l2747_90802e0a88_33)
                                        value_36 = value_35
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c(state, value_29, value_32, value_37, value_38)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_40 = local_t2p_l2745_c3a590ed24_9
                                value_41 = value_40 + 1.0
                                local_t2p_l2745_c3a590ed24_9 = value_41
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
                value_42 = local_t2p_l2744_9172d369a0_8
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[0].append(value_43)
                return value_43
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

_linked_fn_t2p_rt_core_ts_jsDeleteKey_255587____89279c603b = False
def fn_t2p_rt_core_ts_jsDeleteKey_255587____89279c603b(state, local_t2p_l2767_ae24c9406f_0, local_t2p_l2768_93acb6b521_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKey_255587____89279c603b"
    global _linked_fn_t2p_rt_core_ts_jsDeleteKey_255587____89279c603b, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKey_255587____89279c603b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsDeleteKey_255587____89279c603b = True
    with state._heap.frame(state, (local_t2p_l2767_ae24c9406f_0, local_t2p_l2768_93acb6b521_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2767_ae24c9406f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2768_93acb6b521_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190(state, value_5, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3 = False
def fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3(state, local_t2p_l2922_03dfb49f2b_0, local_t2p_l2923_ad271c2979_1):
    "Generated function: fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3"
    global _linked_fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_mathFloor_272388____df4514f0f3 = True
    with state._heap.frame(state, (local_t2p_l2922_03dfb49f2b_0, local_t2p_l2923_ad271c2979_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2923_ad271c2979_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberArg_272292____73249199c5(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_floorNumber_271750____8023a32e7f(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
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

_linked_fn_t2p_rt_core_ts_mathRandom_275103____d62c800619 = False
def fn_t2p_rt_core_ts_mathRandom_275103____d62c800619(state, local_t2p_l2958_1aef39de95_0, local_t2p_l2959_8b3942af24_1):
    "Generated function: fn_t2p_rt_core_ts_mathRandom_275103____d62c800619"
    global _linked_fn_t2p_rt_core_ts_mathRandom_275103____d62c800619, unit_232313f05355, unit_3c889f07539d
    if not _linked_fn_t2p_rt_core_ts_mathRandom_275103____d62c800619:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_entropy_c305c098f9 as unit_3c889f07539d
        _linked_fn_t2p_rt_core_ts_mathRandom_275103____d62c800619 = True
    with state._heap.frame(state, (local_t2p_l2958_1aef39de95_0, local_t2p_l2959_8b3942af24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3c889f07539d.fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34(state)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_4)
                _stmt_stack[-1].append(value_5)
                _roots.operands[0].append(value_5)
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

_linked_fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94 = False
def fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94(state, local_t2p_l3029_6d57fe5591_0):
    "Generated function: fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94"
    global _linked_fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94 = True
    with state._heap.frame(state, (local_t2p_l3029_6d57fe5591_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3029_6d57fe5591_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l3029_6d57fe5591_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l3030_d0d8ab9b7d_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l3030_d0d8ab9b7d_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3030_d0d8ab9b7d_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 29
                            if value_14:
                                try:
                                    value_15 = local_t2p_l3030_d0d8ab9b7d_9
                                    if value_15.tag != 29:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.cells[0].get()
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
                value_17 = _Cell("t2p: missing private destructuring record")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_17)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0(value_19, 0.0, 0.0, True)
                        local_t2p_l3031_e3ebc8b0f0_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l3031_e3ebc8b0f0_20)
                    value_23 = value_22
                _roots.operands[0].append(value_23)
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

_linked_fn_t2p_rt_core_ts_jsDestructureRest_286341__d93e50b9f9 = False
def fn_t2p_rt_core_ts_jsDestructureRest_286341__d93e50b9f9(state, local_t2p_l3037_3ccd2fb82a_0, local_t2p_l3038_c15ea71d55_1):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureRest_286341__d93e50b9f9"
    global _linked_fn_t2p_rt_core_ts_jsDestructureRest_286341__d93e50b9f9, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsDestructureRest_286341__d93e50b9f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsDestructureRest_286341__d93e50b9f9 = True
    with state._heap.frame(state, (local_t2p_l3037_3ccd2fb82a_0, local_t2p_l3038_c15ea71d55_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3037_3ccd2fb82a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3039_8ad486381d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3039_8ad486381d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    try:
                        value_8 = local_t2p_l3039_8ad486381d_6
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                        value_11 = not (value_10)
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l3039_8ad486381d_6
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                            value_16 = local_t2p_l3038_c15ea71d55_1.get()
                            value_17 = value_15 < value_16
                            value_12 = value_17
                        value_18 = value_12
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
                            value_19 = local_t2p_l3039_8ad486381d_6
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l3039_8ad486381d_6
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_23, value_27)
                            local_t2p_l3040_8d4f556b85_28 = value_28
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l3040_8d4f556b85_28
                            value_31 = value_30 < 0.0
                            if value_31:
                                try:
                                    value_32 = None
                                    try:
                                        value_34 = local_t2p_l3039_8ad486381d_6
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
                            else:
                                try:
                                    value_37 = None
                                    try:
                                        value_39 = local_t2p_l3039_8ad486381d_6
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_38 = value_40
                                    except PortableFault as value_41:
                                        value_37 = value_41
                                        value_38 = None
                                    value_42 = local_t2p_l3040_8d4f556b85_28
                                    value_43 = value_42 + 1.0
                                    if value_37 is not None:
                                        raise value_37
                                    value_38._cell(1).value = value_43
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_44 = None
                                    try:
                                        value_46 = local_t2p_l3039_8ad486381d_6
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    value_49 = local_t2p_l3039_8ad486381d_6
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                    value_52 = value_51 + 1.0
                                    if value_44 is not None:
                                        raise value_44
                                    value_45._cell(2).value = value_52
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
                with _roots.heap.scope_context:
                    try:
                        value_53 = _Vector([], 0)
                        local_t2p_l3041_22d1556d89_53 = _roots.bind(_Cell(value_53))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l3041_22d1556d89_53)
                    value_56 = value_55
                local_t2p_l3042_efd38612e3_56 = value_56
                _roots.scopes[-1].append(local_t2p_l3042_efd38612e3_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    try:
                        value_58 = local_t2p_l3039_8ad486381d_6
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                        value_61 = not (value_60)
                        value_62 = value_61
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_62:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l3037_3ccd2fb82a_0.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l3039_8ad486381d_6
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _stmt_stack[-1].append(value_67)
                                value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad(state, value_65, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l3043_9c24a53cc0_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l3043_9c24a53cc0_70)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l3039_8ad486381d_6
                                if value_72 is None:
                                    raise PortableFault(1, None)
                                value_73 = value_72.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
                                value_75 = not (value_74)
                                if value_75:
                                    _stmt_stack.append([])
                                    try:
                                        value_76 = local_t2p_l3042_efd38612e3_56
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = local_t2p_l3043_9c24a53cc0_70
                                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = value_77.capacity
                                        try:
                                            value_77.cells.append(_Cell(value_79))
                                            value_81 = len(value_77.cells)
                                            value_77.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                                            if value_77.capacity != value_80:
                                                value_77.owner = object()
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
                value_82 = local_t2p_l3042_efd38612e3_56
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_83)
                _stmt_stack[-1].append(value_84)
                _roots.operands[0].append(value_84)
                return value_84
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_292860____334d43f952 = False
def fn_t2p_rt_core_ts_t2p_top_292860____334d43f952(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292860____334d43f952"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292860____334d43f952, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292860____334d43f952:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_292860____334d43f952 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("String.prototype")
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

_linked_fn_t2p_rt_core_ts_executionScope_1518___ini_eabce7569b = False
def fn_t2p_rt_core_ts_executionScope_1518___ini_eabce7569b(state):
    "Generated function: fn_t2p_rt_core_ts_executionScope_1518___ini_eabce7569b"
    global _linked_fn_t2p_rt_core_ts_executionScope_1518___ini_eabce7569b, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_executionScope_1518___ini_eabce7569b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_executionScope_1518___ini_eabce7569b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke(argument0):
                                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_1563____a941080030(state, _Cell(argument0))
                            def clone():
                                return value_1()
                            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_1563____a941080030, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_1563____a941080030), (state, ))
                        value_2 = _roots.keep(value_1())
                        value_3 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(value_2))
                        local_t2p_l45791_93fd9732a2_3 = _roots.bind(_Cell(value_3))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l45791_93fd9732a2_3)
                    value_6 = value_5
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_mapClassCache_12178___ini_0a3fc24389 = False
def fn_t2p_rt_core_ts_mapClassCache_12178___ini_0a3fc24389(state):
    "Generated function: fn_t2p_rt_core_ts_mapClassCache_12178___ini_0a3fc24389"
    global _linked_fn_t2p_rt_core_ts_mapClassCache_12178___ini_0a3fc24389, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapClassCache_12178___ini_0a3fc24389:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapClassCache_12178___ini_0a3fc24389 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_55_c4693c4613 = False
def fn_t2p_rt_core_ts_asyncFunctionPrototype_55_c4693c4613(state):
    "Generated function: fn_t2p_rt_core_ts_asyncFunctionPrototype_55_c4693c4613"
    global _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_55_c4693c4613, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_55_c4693c4613:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_asyncFunctionPrototype_55_c4693c4613 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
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

_linked_fn_t2p_rt_core_ts_reflectGlobalCache_160827_361bec85cd = False
def fn_t2p_rt_core_ts_reflectGlobalCache_160827_361bec85cd(state):
    "Generated function: fn_t2p_rt_core_ts_reflectGlobalCache_160827_361bec85cd"
    global _linked_fn_t2p_rt_core_ts_reflectGlobalCache_160827_361bec85cd, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectGlobalCache_160827_361bec85cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectGlobalCache_160827_361bec85cd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_186048_done___ini_8e9c1f2a61 = False
def fn_t2p_rt_core_ts_t2p_top_186048_done___ini_8e9c1f2a61(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186048_done___ini_8e9c1f2a61"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186048_done___ini_8e9c1f2a61, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186048_done___ini_8e9c1f2a61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_186048_done___ini_8e9c1f2a61 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_186048____f7d7c0b277(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186283_done___ini_1a28589f6b = False
def fn_t2p_rt_core_ts_t2p_top_186283_done___ini_1a28589f6b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186283_done___ini_1a28589f6b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186283_done___ini_1a28589f6b, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186283_done___ini_1a28589f6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_186283_done___ini_1a28589f6b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_186283____2cabddb1ea(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186340_done___ini_d8f9125de0 = False
def fn_t2p_rt_core_ts_t2p_top_186340_done___ini_d8f9125de0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186340_done___ini_d8f9125de0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186340_done___ini_d8f9125de0, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186340_done___ini_d8f9125de0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_186340_done___ini_d8f9125de0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_186340____55efa112c6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186550_done___ini_ec22b57a4a = False
def fn_t2p_rt_core_ts_t2p_top_186550_done___ini_ec22b57a4a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186550_done___ini_ec22b57a4a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186550_done___ini_ec22b57a4a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186550_done___ini_ec22b57a4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_186550_done___ini_ec22b57a4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_186550____7b54e6c8a9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb6d85af97 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb6d85af97(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb6d85af97"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb6d85af97, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb6d85af97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cb6d85af97 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_referenceErrorClassCache__0b97eff116(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf7b6f127f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf7b6f127f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf7b6f127f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf7b6f127f, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf7b6f127f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bf7b6f127f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_numberGlobalCache_12442___93a3e32d4e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_67d9c89e6c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_67d9c89e6c(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_67d9c89e6c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_67d9c89e6c, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_67d9c89e6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_67d9c89e6c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_functionPrototype_55121___25006653a9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f072f367 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f072f367(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f072f367"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f072f367, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f072f367:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f072f367 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sourceDerivedClasses_6928_99f9e65b3e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ade13007 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ade13007(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ade13007"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ade13007, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ade13007:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3ade13007 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_184377_done___ini_286518c521(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a036f5dc25 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a036f5dc25(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a036f5dc25"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a036f5dc25, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a036f5dc25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a036f5dc25 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_186234_done___ini_d4e4667428(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3033338396 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3033338396(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3033338396"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3033338396, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3033338396:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3033338396 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_187069_done___ini_b5bc0aea42(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ab890ba748 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ab890ba748(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ab890ba748"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ab890ba748, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ab890ba748:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ab890ba748 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_187689_done___ini_c718b0482a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac29972cb3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac29972cb3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac29972cb3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac29972cb3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac29972cb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ac29972cb3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_187744_done___ini_2cd7ae79b0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ad79c2a7a2 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ad79c2a7a2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ad79c2a7a2"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ad79c2a7a2, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ad79c2a7a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ad79c2a7a2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_187805_done___ini_9cac9675cc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_367a770dcd = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_367a770dcd(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_367a770dcd"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_367a770dcd, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_367a770dcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_367a770dcd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayIteratorPrototype_18_089b35616a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7d72b6b167 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7d72b6b167(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7d72b6b167"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7d72b6b167, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7d72b6b167:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7d72b6b167 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_realmJobCursor_288851___i_6ee5b18b08(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a6f6b61bea = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a6f6b61bea(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a6f6b61bea"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a6f6b61bea, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a6f6b61bea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a6f6b61bea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_realmExitInstalled_289041_678d463c44(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7cbc07dfc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7cbc07dfc(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7cbc07dfc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7cbc07dfc, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7cbc07dfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7cbc07dfc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_realmHostInstalled_289192_3de90258c0(state)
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
