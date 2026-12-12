# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d = False
def fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d(state, local_t2p_l634_a026369f9e_0):
    "Generated function: fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d"
    global _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_2060___7d80eb4c0d = True
    with state._heap.frame(state, (local_t2p_l634_a026369f9e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.get()
                value_3 = _storage._copy_477cc2338fb90c(value_2, False)
                local_t2p_l635_82f0ee5a18_3 = value_3
                _roots.scopes[-1].append(local_t2p_l635_82f0ee5a18_3)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l634_a026369f9e_0.get()
                value_6 = _storage._copy_477cc2338fb90c(value_5, False)
                state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.value = _storage._store_477cc2338fb90c(state.global_t2p_rt_core_ts_activeErrorFactory_1987___b09b03e8f9.value, value_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l635_82f0ee5a18_3
                value_8 = _storage._copy_477cc2338fb90c(value_7, False)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_fccd93e365 = False
def fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_fccd93e365(state, local_t2p_l677_94601467aa_0, local_t2p_l678_6c87c6a3ff_1):
    "Generated function: fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_fccd93e365"
    global _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_fccd93e365, unit_51fda80c043a, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_fccd93e365:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_fccd93e365 = True
    with state._heap.frame(state, (local_t2p_l677_94601467aa_0, local_t2p_l678_6c87c6a3ff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l678_6c87c6a3ff_1.get()
                value_4 = value_3 == ""
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: an unproved prototype needs its provider identity")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsFaultObject_14982____c71e0f7096(state, value_5)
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
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l677_94601467aa_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_798546d244897c(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l679_59386d15de_12 = value_12
                _roots.scopes[-1].append(local_t2p_l679_59386d15de_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    value_16 = local_t2p_l679_59386d15de_12
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l678_6c87c6a3ff_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(1).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l679_59386d15de_12
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82 = False
def fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82(state, local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1, local_t2p_l712_bf83713cf2_2):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82"
    global _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82, unit_73e301235121, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_26dc58ae82 = True
    with state._heap.frame(state, (local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1, local_t2p_l712_bf83713cf2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l710_4392852b6a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l710_4392852b6a_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                    value_12 = not (value_11)
                    value_7 = value_12
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: native callable property boundary needs a function")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _stmt_stack[-1].append(value_14)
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
                value_15 = None
                try:
                    value_17 = local_t2p_l710_4392852b6a_0.get()
                    if value_17.tag != 6:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_16 = value_19
                except PortableFault as value_20:
                    value_15 = value_20
                    value_16 = None
                value_21 = local_t2p_l711_e6ca9a797e_1.get()
                if value_15 is not None:
                    raise value_15
                value_16._cell(10).value = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l710_4392852b6a_0.get()
                    if value_24.tag != 6:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_23 = value_26
                except PortableFault as value_27:
                    value_22 = value_27
                    value_23 = None
                value_28 = local_t2p_l712_bf83713cf2_2.get()
                if value_22 is not None:
                    raise value_22
                value_23._cell(11).value = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_29 = local_t2p_l710_4392852b6a_0.get()
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020 = False
def fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, local_t2p_l889_49782b2e23_0, local_t2p_l890_81eec5714b_1, local_t2p_l891_d1382abcb2_2, local_t2p_l892_9fa616feda_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020"
    global _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020 = True
    with state._heap.frame(state, (local_t2p_l889_49782b2e23_0, local_t2p_l890_81eec5714b_1, local_t2p_l891_d1382abcb2_2, local_t2p_l892_9fa616feda_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l889_49782b2e23_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 != 6
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l892_9fa616feda_3.get()
                        value_9 = not (value_8)
                        value_10 = value_9
                        if value_9:
                            value_11 = local_t2p_l889_49782b2e23_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                            value_13 = value_12 != 0
                            value_10 = value_13
                        value_14 = value_10
                        if value_10:
                            value_15 = local_t2p_l889_49782b2e23_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                            value_17 = value_16 != 1
                            value_14 = value_17
                        if value_14:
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
                        value_18 = local_t2p_l889_49782b2e23_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_20)
                        value_22 = "Cannot set properties of " + value_21
                        value_23 = value_22 + " (setting '"
                        value_24 = local_t2p_l890_81eec5714b_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_26)
                        value_28 = value_23 + value_27
                        value_29 = value_28 + "')"
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_30)
                        _stmt_stack[-1].append(value_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l889_49782b2e23_0.get()
                if value_32.tag != 6:
                    raise PortableFault(1, None)
                value_33 = value_32._read(0)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = (value_34._fields[5].get() if value_34._addressed & (1 << 5) else value_34._fields[5])
                value_36 = _storage._copy_798546d244897c(value_35, False)
                local_t2p_l893_e4f1de5e53_36 = _roots.bind(_Cell(value_36))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l893_e4f1de5e53_36.get()
                _stmt_stack[-1].append(value_38)
                value_40 = _storage._read_tag_798546d244897c(value_38, _stmt_stack[-1])
                value_41 = value_40 == 1
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l889_49782b2e23_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l890_81eec5714b_1.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l891_d1382abcb2_2.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l889_49782b2e23_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l892_9fa616feda_3.get()
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e(state, value_44, value_47, value_50, value_53, value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l893_e4f1de5e53_36.get()
                _stmt_stack[-1].append(value_57)
                value_59 = _storage._read_tag_798546d244897c(value_57, _stmt_stack[-1])
                value_60 = value_59 == 34
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l890_81eec5714b_1.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = _storage._read_tag_37f69ecb266d05(value_62, _roots.operands[-1])
                    value_64 = value_63 == 4
                    value_61 = value_64
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l890_81eec5714b_1.get()
                        _stmt_stack[-1].append(value_65)
                        if value_65.tag != 4:
                            raise PortableFault(1, None)
                        value_66 = value_65._read(0)
                        value_67 = "Failed to set a named property '" + value_66
                        value_68 = value_67 + "' on 'WindowProperties': Named property setter is not supported."
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_69)
                        _stmt_stack[-1].append(value_70)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l893_e4f1de5e53_36.get()
                _stmt_stack[-1].append(value_71)
                value_73 = _storage._read_tag_798546d244897c(value_71, _stmt_stack[-1])
                value_74 = value_73 == 16
                if value_74:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l893_e4f1de5e53_36.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75.tag != 16:
                            raise PortableFault(1, None)
                        value_76 = value_75.cells[1].get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l890_81eec5714b_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l891_d1382abcb2_2.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_81 = value_76.invoke(value_78, value_80)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l893_e4f1de5e53_36.get()
                _stmt_stack[-1].append(value_82)
                value_84 = _storage._read_tag_798546d244897c(value_82, _stmt_stack[-1])
                value_85 = value_84 == 30
                value_86 = value_85
                if value_85:
                    value_87 = local_t2p_l890_81eec5714b_1.get()
                    _stmt_stack[-1].append(value_87)
                    value_88 = _storage._read_tag_37f69ecb266d05(value_87, _roots.operands[-1])
                    value_89 = value_88 == 4
                    value_86 = value_89
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l892_9fa616feda_3.get()
                        value_91 = not (value_90)
                        if value_91:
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
                        value_92 = local_t2p_l893_e4f1de5e53_36.get()
                        _stmt_stack[-1].append(value_92)
                        if value_92.tag != 30:
                            raise PortableFault(1, None)
                        value_93 = value_92.cells[0].get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l890_81eec5714b_1.get()
                        _stmt_stack[-1].append(value_95)
                        if value_95.tag != 4:
                            raise PortableFault(1, None)
                        value_96 = value_95._read(0)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_94, value_97)
                        value_99 = value_98 < 0.0
                        if value_99:
                            _stmt_stack.append([])
                            try:
                                value_100 = local_t2p_l890_81eec5714b_1.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_102)
                                value_104 = "Cannot add property " + value_103
                                value_105 = value_104 + ", object is not extensible"
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_106)
                                _stmt_stack[-1].append(value_107)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_108 = local_t2p_l890_81eec5714b_1.get()
                                _stmt_stack[-1].append(value_108)
                                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_110)
                                value_112 = "Cannot assign to read only property '" + value_111
                                value_113 = value_112 + "' of object '[object Module]'"
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_114)
                                _stmt_stack[-1].append(value_115)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l893_e4f1de5e53_36.get()
                _stmt_stack[-1].append(value_116)
                value_118 = _storage._read_tag_798546d244897c(value_116, _stmt_stack[-1])
                value_119 = value_118 == 3
                value_120 = value_119
                if value_119:
                    value_121 = local_t2p_l890_81eec5714b_1.get()
                    _stmt_stack[-1].append(value_121)
                    value_122 = _storage._read_tag_37f69ecb266d05(value_121, _roots.operands[-1])
                    value_123 = value_122 == 4
                    value_120 = value_123
                if value_120:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l890_81eec5714b_1.get()
                        _stmt_stack[-1].append(value_124)
                        if value_124.tag != 4:
                            raise PortableFault(1, None)
                        value_125 = value_124._read(0)
                        value_126 = value_125 == "length"
                        if value_126:
                            _stmt_stack.append([])
                            try:
                                value_127 = local_t2p_l893_e4f1de5e53_36.get()
                                _stmt_stack[-1].append(value_127)
                                if value_127.tag != 3:
                                    raise PortableFault(1, None)
                                value_128 = value_127.cells[2].get()
                                _stmt_stack[-1].append(value_128)
                                if value_128 is None:
                                    raise PortableFault(1, None)
                                value_129 = value_128.get()
                                _stmt_stack[-1].append(value_129)
                                value_130 = (value_129._fields[4].get() if value_129._addressed & (1 << 4) else value_129._fields[4])
                                value_131 = not (value_130)
                                if value_131:
                                    with _roots.heap.statement_context:
                                        value_132 = local_t2p_l892_9fa616feda_3.get()
                                        if value_132:
                                            def value_133():
                                                with _roots.heap.statement_context:
                                                    value_134 = _Cell("Cannot assign to read only property 'length' of object '[object Array]'")
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_134)
                                                    _stmt_stack[-1].append(value_135)
                                            value_133()
                                        else:
                                            pass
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
                                value_136 = local_t2p_l889_49782b2e23_0.get()
                                _stmt_stack[-1].append(value_136)
                                value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l891_d1382abcb2_2.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l892_9fa616feda_3.get()
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsArraySetLengthMode_4893_e5ddc978eb(state, value_138, value_141, value_143)
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_145 = local_t2p_l889_49782b2e23_0.get()
                if value_145.tag != 6:
                    raise PortableFault(1, None)
                value_146 = value_145._read(0)
                local_t2p_l894_2801a66eb1_146 = _roots.bind(_Cell(value_146))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_148 = local_t2p_l893_e4f1de5e53_36.get()
                value_150 = _storage._read_tag_798546d244897c(value_148, None)
                value_151 = value_150 == 0
                local_t2p_l895_a5e669fba9_151 = value_151
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_153 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_153:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_154 = local_t2p_l894_2801a66eb1_146.get()
                                    if value_154 is None:
                                        raise PortableFault(1, None)
                                    value_155 = value_154.get()
                                    value_156 = (value_155._fields[5].get() if value_155._addressed & (1 << 5) else value_155._fields[5])
                                    value_157 = _storage._copy_798546d244897c(value_156, False)
                                    local_t2p_l896_cb333022e9_157 = _roots.bind(_Cell(value_157))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l896_cb333022e9_157.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_161 = _storage._read_tag_798546d244897c(value_159, _stmt_stack[-1])
                                    value_162 = value_161 != 0
                                    if value_162:
                                        def value_163():
                                            nonlocal local_t2p_l895_a5e669fba9_151
                                            try:
                                                local_t2p_l895_a5e669fba9_151 = False
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_163()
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
                                    value_164 = local_t2p_l896_cb333022e9_157.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_166 = _storage._read_tag_798546d244897c(value_164, _stmt_stack[-1])
                                    value_167 = value_166 == 1
                                    if value_167:
                                        def value_168():
                                            nonlocal local_t2p_l895_a5e669fba9_151
                                            _stmt_stack.append([])
                                            try:
                                                value_169 = local_t2p_l894_2801a66eb1_146.get()
                                                _stmt_stack[-1].append(value_169)
                                                value_170 = _Cell(value_169)
                                                _stmt_stack[-1].append(value_170)
                                                value_171 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_170)
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = _Cell(value_171)
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = local_t2p_l890_81eec5714b_1.get()
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = local_t2p_l891_d1382abcb2_2.get()
                                                _stmt_stack[-1].append(value_176)
                                                value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = _Cell(value_177)
                                                _stmt_stack[-1].append(value_178)
                                                value_179 = local_t2p_l889_49782b2e23_0.get()
                                                _stmt_stack[-1].append(value_179)
                                                value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = _Cell(value_180)
                                                _stmt_stack[-1].append(value_181)
                                                value_182 = local_t2p_l892_9fa616feda_3.get()
                                                value_183 = _Cell(value_182)
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = unit_de618a50001c.fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e(state, value_172, value_175, value_178, value_181, value_183)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(None)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_168()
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
                                    value_185 = local_t2p_l896_cb333022e9_157.get()
                                    _stmt_stack[-1].append(value_185)
                                    value_187 = _storage._read_tag_798546d244897c(value_185, _stmt_stack[-1])
                                    value_188 = value_187 == 3
                                    value_189 = value_188
                                    if value_188:
                                        value_190 = local_t2p_l890_81eec5714b_1.get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = _storage._read_tag_37f69ecb266d05(value_190, _roots.operands[-1])
                                        value_192 = value_191 == 4
                                        value_189 = value_192
                                    if value_189:
                                        def value_193():
                                            nonlocal local_t2p_l895_a5e669fba9_151
                                            _stmt_stack.append([])
                                            try:
                                                value_194 = local_t2p_l890_81eec5714b_1.get()
                                                _stmt_stack[-1].append(value_194)
                                                if value_194.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_195 = value_194._read(0)
                                                value_196 = _Cell(value_195)
                                                _stmt_stack[-1].append(value_196)
                                                value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_196)
                                                local_t2p_l897_3dd52b6d85_197 = value_197
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_199 = local_t2p_l890_81eec5714b_1.get()
                                                _stmt_stack[-1].append(value_199)
                                                if value_199.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_200 = value_199._read(0)
                                                value_201 = value_200 == "length"
                                                value_202 = value_201
                                                if not value_201:
                                                    value_203 = local_t2p_l897_3dd52b6d85_197
                                                    value_204 = value_203 >= 0.0
                                                    value_205 = value_204
                                                    if value_204:
                                                        value_206 = local_t2p_l897_3dd52b6d85_197
                                                        value_207 = local_t2p_l896_cb333022e9_157.get()
                                                        _stmt_stack[-1].append(value_207)
                                                        if value_207.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_208 = value_207.cells[0].get()
                                                        _stmt_stack[-1].append(value_208)
                                                        if value_208 is None:
                                                            raise PortableFault(1, None)
                                                        value_209 = value_208.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = len(value_209.cells)
                                                        value_211 = int(value_210) & ((1 << 64) - 1)
                                                        value_212 = float(value_211)
                                                        value_213 = value_206 < value_212
                                                        value_205 = value_213
                                                    value_214 = value_205
                                                    if value_205:
                                                        value_215 = local_t2p_l896_cb333022e9_157.get()
                                                        _stmt_stack[-1].append(value_215)
                                                        if value_215.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_216 = value_215.cells[1].get()
                                                        _stmt_stack[-1].append(value_216)
                                                        if value_216 is None:
                                                            raise PortableFault(1, None)
                                                        value_217 = value_216.get()
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = local_t2p_l897_3dd52b6d85_197
                                                        value_219 = value_218
                                                        if math.isnan(value_219):
                                                            value_219 = 0
                                                        elif math.isinf(value_219):
                                                            value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                                                        else:
                                                            value_219 = int(value_219)
                                                        value_220 = int(value_219) & ((1 << 64) - 1)
                                                        if value_220 < 0 or value_220 >= len(value_217.cells):
                                                            raise PortableFault(1, None)
                                                        value_221 = value_217.cells[value_220].get()
                                                        value_214 = value_221
                                                    value_202 = value_214
                                                if value_202:
                                                    with _roots.heap.statement_context:
                                                        value_222 = local_t2p_l890_81eec5714b_1.get()
                                                        _stmt_stack[-1].append(value_222)
                                                        if value_222.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_223 = value_222._read(0)
                                                        value_224 = value_223 == "length"
                                                        if value_224:
                                                            value_226 = local_t2p_l896_cb333022e9_157.get()
                                                            _stmt_stack[-1].append(value_226)
                                                            if value_226.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_227 = value_226.cells[2].get()
                                                            _stmt_stack[-1].append(value_227)
                                                            if value_227 is None:
                                                                raise PortableFault(1, None)
                                                            value_228 = value_227.get()
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = (value_228._fields[4].get() if value_228._addressed & (1 << 4) else value_228._fields[4])
                                                            value_230 = not (value_229)
                                                            value_225 = value_230
                                                        else:
                                                            value_231 = local_t2p_l896_cb333022e9_157.get()
                                                            _stmt_stack[-1].append(value_231)
                                                            if value_231.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_232 = value_231.cells[2].get()
                                                            _stmt_stack[-1].append(value_232)
                                                            if value_232 is None:
                                                                raise PortableFault(1, None)
                                                            value_233 = value_232.get()
                                                            _stmt_stack[-1].append(value_233)
                                                            value_234 = (value_233._fields[2].get() if value_233._addressed & (1 << 2) else value_233._fields[2])
                                                            value_225 = value_234
                                                        local_t2p_l898_3a443874b5_234 = value_225
                                                    with _roots.heap.statement_context:
                                                        value_236 = local_t2p_l898_3a443874b5_234
                                                        if value_236:
                                                            with _roots.heap.statement_context:
                                                                value_237 = local_t2p_l892_9fa616feda_3.get()
                                                                if value_237:
                                                                    with _roots.heap.statement_context:
                                                                        value_238 = local_t2p_l889_49782b2e23_0.get()
                                                                        _stmt_stack[-1].append(value_238)
                                                                        value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                                                                        _stmt_stack[-1].append(value_239)
                                                                        value_240 = _Cell(value_239)
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = local_t2p_l890_81eec5714b_1.get()
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = _storage._copy_37f69ecb266d05(value_241, False)
                                                                        _stmt_stack[-1].append(value_242)
                                                                        value_243 = _Cell(value_242)
                                                                        _stmt_stack[-1].append(value_243)
                                                                        value_244 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_240, value_243)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_245 = local_t2p_l894_2801a66eb1_146.get()
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = local_t2p_l889_49782b2e23_0.get()
                                                        _stmt_stack[-1].append(value_246)
                                                        if value_246.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_247 = value_246._read(0)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = _reference_identity(value_245) == _reference_identity(value_247)
                                                        value_249 = value_248
                                                        if value_248:
                                                            value_250 = local_t2p_l897_3dd52b6d85_197
                                                            value_251 = value_250 >= 0.0
                                                            value_249 = value_251
                                                        if value_249:
                                                            try:
                                                                value_252 = None
                                                                try:
                                                                    value_254 = local_t2p_l896_cb333022e9_157.get()
                                                                    if value_254.tag != 3:
                                                                        raise PortableFault(1, None)
                                                                    value_255 = value_254.cells[0].get()
                                                                    if value_255 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_256 = value_255.get()
                                                                    value_253 = value_256
                                                                except PortableFault as value_257:
                                                                    value_252 = value_257
                                                                    value_253 = None
                                                                value_258 = local_t2p_l897_3dd52b6d85_197
                                                                value_259 = value_258
                                                                if math.isnan(value_259):
                                                                    value_259 = 0
                                                                elif math.isinf(value_259):
                                                                    value_259 = ((1 << 64) - 1) if value_259 > 0 else 0
                                                                else:
                                                                    value_259 = int(value_259)
                                                                value_260 = int(value_259) & ((1 << 64) - 1)
                                                                value_261 = local_t2p_l891_d1382abcb2_2.get()
                                                                value_262 = _storage._copy_37f69ecb266d05(value_261, False)
                                                                if value_252 is not None:
                                                                    raise value_252
                                                                if value_260 < 0 or value_260 >= len(value_253.cells):
                                                                    raise PortableFault(1, None)
                                                                value_253.cells[value_260].value = _storage._store_37f69ecb266d05(value_253.cells[value_260].value, value_262)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_263 = local_t2p_l889_49782b2e23_0.get()
                                                        _stmt_stack[-1].append(value_263)
                                                        if value_263.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_264 = value_263._read(0)
                                                        _stmt_stack[-1].append(value_264)
                                                        if value_264 is None:
                                                            raise PortableFault(1, None)
                                                        value_265 = value_264.get()
                                                        _stmt_stack[-1].append(value_265)
                                                        value_266 = (value_265._fields[8].get() if value_265._addressed & (1 << 8) else value_265._fields[8])
                                                        value_267 = not (value_266)
                                                        value_268 = value_267
                                                        if value_267:
                                                            value_269 = local_t2p_l894_2801a66eb1_146.get()
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = local_t2p_l889_49782b2e23_0.get()
                                                            _stmt_stack[-1].append(value_270)
                                                            if value_270.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_271 = value_270._read(0)
                                                            _stmt_stack[-1].append(value_271)
                                                            value_272 = _reference_identity(value_269) != _reference_identity(value_271)
                                                            value_268 = value_272
                                                        if value_268:
                                                            with _roots.heap.statement_context:
                                                                value_273 = local_t2p_l892_9fa616feda_3.get()
                                                                if value_273:
                                                                    with _roots.heap.statement_context:
                                                                        value_274 = local_t2p_l890_81eec5714b_1.get()
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = _storage._copy_37f69ecb266d05(value_274, False)
                                                                        _stmt_stack[-1].append(value_275)
                                                                        value_276 = _Cell(value_275)
                                                                        _stmt_stack[-1].append(value_276)
                                                                        value_277 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_276)
                                                                        value_278 = "Cannot add property " + value_277
                                                                        value_279 = value_278 + ", object is not extensible"
                                                                        value_280 = _Cell(value_279)
                                                                        _stmt_stack[-1].append(value_280)
                                                                        value_281 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_280)
                                                                        _stmt_stack[-1].append(value_281)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_282 = local_t2p_l893_e4f1de5e53_36.get()
                                                        _stmt_stack[-1].append(value_282)
                                                        value_284 = _storage._read_tag_798546d244897c(value_282, _stmt_stack[-1])
                                                        value_285 = value_284 == 3
                                                        value_286 = value_285
                                                        if value_285:
                                                            value_287 = local_t2p_l897_3dd52b6d85_197
                                                            value_288 = local_t2p_l893_e4f1de5e53_36.get()
                                                            _stmt_stack[-1].append(value_288)
                                                            if value_288.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_289 = value_288.cells[2].get()
                                                            _stmt_stack[-1].append(value_289)
                                                            if value_289 is None:
                                                                raise PortableFault(1, None)
                                                            value_290 = value_289.get()
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = (value_290._fields[0].get() if value_290._addressed & (1 << 0) else value_290._fields[0])
                                                            value_292 = value_287 >= value_291
                                                            value_286 = value_292
                                                        value_293 = value_286
                                                        if value_286:
                                                            value_294 = local_t2p_l893_e4f1de5e53_36.get()
                                                            _stmt_stack[-1].append(value_294)
                                                            if value_294.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_295 = value_294.cells[2].get()
                                                            _stmt_stack[-1].append(value_295)
                                                            if value_295 is None:
                                                                raise PortableFault(1, None)
                                                            value_296 = value_295.get()
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = (value_296._fields[4].get() if value_296._addressed & (1 << 4) else value_296._fields[4])
                                                            value_298 = not (value_297)
                                                            value_293 = value_298
                                                        if value_293:
                                                            with _roots.heap.statement_context:
                                                                value_299 = local_t2p_l892_9fa616feda_3.get()
                                                                if value_299:
                                                                    with _roots.heap.statement_context:
                                                                        value_300 = local_t2p_l889_49782b2e23_0.get()
                                                                        _stmt_stack[-1].append(value_300)
                                                                        value_301 = _storage._copy_37f69ecb266d05(value_300, False)
                                                                        _stmt_stack[-1].append(value_301)
                                                                        value_302 = _Cell(value_301)
                                                                        _stmt_stack[-1].append(value_302)
                                                                        value_303 = _Cell("length")
                                                                        _stmt_stack[-1].append(value_303)
                                                                        value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_303)
                                                                        _stmt_stack[-1].append(value_304)
                                                                        value_305 = _Cell(value_304)
                                                                        _stmt_stack[-1].append(value_305)
                                                                        value_306 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_302, value_305)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_307 = local_t2p_l889_49782b2e23_0.get()
                                                        _stmt_stack[-1].append(value_307)
                                                        if value_307.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_308 = value_307._read(0)
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = _Cell(value_308)
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = local_t2p_l890_81eec5714b_1.get()
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = _storage._copy_37f69ecb266d05(value_310, False)
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = _Cell(value_311)
                                                        _stmt_stack[-1].append(value_312)
                                                        value_313 = local_t2p_l891_d1382abcb2_2.get()
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = _storage._copy_37f69ecb266d05(value_313, False)
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = _Cell(value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = _Cell(True)
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell(True)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = _Cell(True)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_309, value_312, value_315, value_316, value_317, value_318)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                        value_193()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_320 = local_t2p_l894_2801a66eb1_146.get()
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = local_t2p_l890_81eec5714b_1.get()
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = _storage._copy_37f69ecb266d05(value_322, False)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_321, value_324)
                                    local_t2p_l899_4fde799f57_325 = value_325
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_327 = local_t2p_l899_4fde799f57_325
                                    value_328 = value_327 >= 0.0
                                    if value_328:
                                        def value_329():
                                            nonlocal local_t2p_l895_a5e669fba9_151, local_t2p_l899_4fde799f57_325
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_330 = local_t2p_l894_2801a66eb1_146.get()
                                                    if value_330 is None:
                                                        raise PortableFault(1, None)
                                                    value_331 = value_330.get()
                                                    value_332 = (value_331._fields[3].get() if value_331._addressed & (1 << 3) else value_331._fields[3])
                                                    if value_332 is None:
                                                        raise PortableFault(1, None)
                                                    value_333 = value_332.get()
                                                    value_334 = local_t2p_l899_4fde799f57_325
                                                    value_335 = value_334
                                                    if math.isnan(value_335):
                                                        value_335 = 0
                                                    elif math.isinf(value_335):
                                                        value_335 = ((1 << 64) - 1) if value_335 > 0 else 0
                                                    else:
                                                        value_335 = int(value_335)
                                                    value_336 = int(value_335) & ((1 << 64) - 1)
                                                    if value_336 < 0 or value_336 >= len(value_333.cells):
                                                        raise PortableFault(1, None)
                                                    value_337 = value_333.cells[value_336].get()
                                                    local_t2p_l900_89fe1ccc52_337 = value_337
                                                    _roots.scopes[-1].append(local_t2p_l900_89fe1ccc52_337)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_339 = local_t2p_l900_89fe1ccc52_337
                                                    if value_339 is None:
                                                        raise PortableFault(1, None)
                                                    value_340 = value_339.get()
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = (value_340._fields[4].get() if value_340._addressed & (1 << 4) else value_340._fields[4])
                                                    if value_341:
                                                        with _roots.heap.statement_context:
                                                            value_342 = local_t2p_l894_2801a66eb1_146.get()
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = _Cell(value_342)
                                                            _stmt_stack[-1].append(value_343)
                                                            value_344 = local_t2p_l900_89fe1ccc52_337
                                                            value_345 = _Cell(value_344)
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_materializeGlobalProperty_23eee0fea1(state, value_343, value_345)
                                                        with _roots.heap.statement_context:
                                                            value_347 = local_t2p_l900_89fe1ccc52_337
                                                            if value_347 is None:
                                                                raise PortableFault(1, None)
                                                            value_348 = value_347.get()
                                                            _stmt_stack[-1].append(value_348)
                                                            value_349 = (value_348._fields[8].get() if value_348._addressed & (1 << 8) else value_348._fields[8])
                                                            value_350 = value_349 != ""
                                                            if value_350:
                                                                with _roots.heap.statement_context:
                                                                    value_351 = local_t2p_l900_89fe1ccc52_337
                                                                    if value_351 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_352 = value_351.get()
                                                                    _stmt_stack[-1].append(value_352)
                                                                    value_353 = (value_352._fields[8].get() if value_352._addressed & (1 << 8) else value_352._fields[8])
                                                                    value_354 = "t2p: " + value_353
                                                                    value_355 = value_354 + " needs its original builtin setter protocol"
                                                                    value_356 = _Cell(value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    value_357 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_356)
                                                                    _stmt_stack[-1].append(value_357)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_358 = local_t2p_l900_89fe1ccc52_337
                                                            if value_358 is None:
                                                                raise PortableFault(1, None)
                                                            value_359 = value_358.get()
                                                            _stmt_stack[-1].append(value_359)
                                                            value_360 = (value_359._fields[3].get() if value_359._addressed & (1 << 3) else value_359._fields[3])
                                                            _stmt_stack[-1].append(value_360)
                                                            value_361 = _storage._read_tag_37f69ecb266d05(value_360, _roots.operands[-1])
                                                            value_362 = value_361 == 0
                                                            if value_362:
                                                                with _roots.heap.statement_context:
                                                                    value_363 = local_t2p_l892_9fa616feda_3.get()
                                                                    value_364 = not (value_363)
                                                                    if value_364:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_365 = local_t2p_l893_e4f1de5e53_36.get()
                                                                    _stmt_stack[-1].append(value_365)
                                                                    value_367 = _storage._read_tag_798546d244897c(value_365, _stmt_stack[-1])
                                                                    value_368 = value_367 == 3
                                                                    if value_368:
                                                                        with _roots.heap.statement_context:
                                                                            value_369 = local_t2p_l890_81eec5714b_1.get()
                                                                            _stmt_stack[-1].append(value_369)
                                                                            value_370 = _storage._copy_37f69ecb266d05(value_369, False)
                                                                            _stmt_stack[-1].append(value_370)
                                                                            value_371 = _Cell(value_370)
                                                                            _stmt_stack[-1].append(value_371)
                                                                            value_372 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_371)
                                                                            value_373 = "Cannot set property " + value_372
                                                                            value_374 = value_373 + " of [object Array] which has only a getter"
                                                                            value_375 = _Cell(value_374)
                                                                            _stmt_stack[-1].append(value_375)
                                                                            value_376 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_375)
                                                                            _stmt_stack[-1].append(value_376)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_377 = local_t2p_l893_e4f1de5e53_36.get()
                                                                    _stmt_stack[-1].append(value_377)
                                                                    value_379 = _storage._read_tag_798546d244897c(value_377, _stmt_stack[-1])
                                                                    value_380 = value_379 == 31
                                                                    if value_380:
                                                                        with _roots.heap.statement_context:
                                                                            value_381 = local_t2p_l890_81eec5714b_1.get()
                                                                            _stmt_stack[-1].append(value_381)
                                                                            value_382 = _storage._copy_37f69ecb266d05(value_381, False)
                                                                            _stmt_stack[-1].append(value_382)
                                                                            value_383 = _Cell(value_382)
                                                                            _stmt_stack[-1].append(value_383)
                                                                            value_384 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_383)
                                                                            value_385 = "Cannot set property " + value_384
                                                                            value_386 = value_385 + " of #<Object> which has only a getter"
                                                                            value_387 = _Cell(value_386)
                                                                            _stmt_stack[-1].append(value_387)
                                                                            value_388 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_387)
                                                                            _stmt_stack[-1].append(value_388)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_389 = local_t2p_l893_e4f1de5e53_36.get()
                                                                    _stmt_stack[-1].append(value_389)
                                                                    value_391 = _storage._read_tag_798546d244897c(value_389, _stmt_stack[-1])
                                                                    value_392 = value_391 == 14
                                                                    if value_392:
                                                                        with _roots.heap.statement_context:
                                                                            value_393 = local_t2p_l890_81eec5714b_1.get()
                                                                            _stmt_stack[-1].append(value_393)
                                                                            value_394 = _storage._copy_37f69ecb266d05(value_393, False)
                                                                            _stmt_stack[-1].append(value_394)
                                                                            value_395 = _Cell(value_394)
                                                                            _stmt_stack[-1].append(value_395)
                                                                            value_396 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_395)
                                                                            value_397 = "Cannot set property " + value_396
                                                                            value_398 = value_397 + " of #<Object> which has only a getter"
                                                                            value_399 = _Cell(value_398)
                                                                            _stmt_stack[-1].append(value_399)
                                                                            value_400 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_399)
                                                                            _stmt_stack[-1].append(value_400)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_401 = local_t2p_l890_81eec5714b_1.get()
                                                                    _stmt_stack[-1].append(value_401)
                                                                    value_402 = _storage._copy_37f69ecb266d05(value_401, False)
                                                                    _stmt_stack[-1].append(value_402)
                                                                    value_403 = _Cell(value_402)
                                                                    _stmt_stack[-1].append(value_403)
                                                                    value_404 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_403)
                                                                    value_405 = "Cannot set property " + value_404
                                                                    value_406 = value_405 + " of "
                                                                    value_407 = local_t2p_l889_49782b2e23_0.get()
                                                                    _stmt_stack[-1].append(value_407)
                                                                    value_408 = _storage._copy_37f69ecb266d05(value_407, False)
                                                                    _stmt_stack[-1].append(value_408)
                                                                    value_409 = _Cell(value_408)
                                                                    _stmt_stack[-1].append(value_409)
                                                                    value_410 = unit_73e301235121.fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30(state, value_409)
                                                                    value_411 = value_406 + value_410
                                                                    value_412 = value_411 + " which has only a getter"
                                                                    value_413 = _Cell(value_412)
                                                                    _stmt_stack[-1].append(value_413)
                                                                    value_414 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_413)
                                                                    _stmt_stack[-1].append(value_414)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_415 = local_t2p_l900_89fe1ccc52_337
                                                            if value_415 is None:
                                                                raise PortableFault(1, None)
                                                            value_416 = value_415.get()
                                                            _stmt_stack[-1].append(value_416)
                                                            value_417 = (value_416._fields[3].get() if value_416._addressed & (1 << 3) else value_416._fields[3])
                                                            _stmt_stack[-1].append(value_417)
                                                            value_418 = _storage._copy_37f69ecb266d05(value_417, False)
                                                            _stmt_stack[-1].append(value_418)
                                                            value_419 = _Cell(value_418)
                                                            _stmt_stack[-1].append(value_419)
                                                            value_420 = local_t2p_l889_49782b2e23_0.get()
                                                            _stmt_stack[-1].append(value_420)
                                                            value_421 = _storage._copy_37f69ecb266d05(value_420, False)
                                                            _stmt_stack[-1].append(value_421)
                                                            value_422 = _Cell(value_421)
                                                            _stmt_stack[-1].append(value_422)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_423 = local_t2p_l891_d1382abcb2_2.get()
                                                                    value_424 = _storage._copy_37f69ecb266d05(value_423, False)
                                                                    value_425 = _Cell(value_424)
                                                                    value_426 = _Vector([value_425], 1)
                                                                    local_t2p_l901_5009d65922_426 = _roots.bind(_Cell(value_426))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_428 = _roots.keep(local_t2p_l901_5009d65922_426)
                                                                value_429 = value_428
                                                            value_430 = _Cell(value_429)
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_419, value_422, value_430)
                                                            _stmt_stack[-1].append(value_431)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_432 = local_t2p_l900_89fe1ccc52_337
                                                    if value_432 is None:
                                                        raise PortableFault(1, None)
                                                    value_433 = value_432.get()
                                                    _stmt_stack[-1].append(value_433)
                                                    value_434 = (value_433._fields[6].get() if value_433._addressed & (1 << 6) else value_433._fields[6])
                                                    value_435 = not (value_434)
                                                    if value_435:
                                                        with _roots.heap.statement_context:
                                                            value_436 = local_t2p_l892_9fa616feda_3.get()
                                                            if value_436:
                                                                with _roots.heap.statement_context:
                                                                    value_437 = local_t2p_l889_49782b2e23_0.get()
                                                                    _stmt_stack[-1].append(value_437)
                                                                    value_438 = _storage._copy_37f69ecb266d05(value_437, False)
                                                                    _stmt_stack[-1].append(value_438)
                                                                    value_439 = _Cell(value_438)
                                                                    _stmt_stack[-1].append(value_439)
                                                                    value_440 = local_t2p_l890_81eec5714b_1.get()
                                                                    _stmt_stack[-1].append(value_440)
                                                                    value_441 = _storage._copy_37f69ecb266d05(value_440, False)
                                                                    _stmt_stack[-1].append(value_441)
                                                                    value_442 = _Cell(value_441)
                                                                    _stmt_stack[-1].append(value_442)
                                                                    value_443 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_439, value_442)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_444 = local_t2p_l894_2801a66eb1_146.get()
                                                    _stmt_stack[-1].append(value_444)
                                                    value_445 = local_t2p_l889_49782b2e23_0.get()
                                                    _stmt_stack[-1].append(value_445)
                                                    if value_445.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_446 = value_445._read(0)
                                                    _stmt_stack[-1].append(value_446)
                                                    value_447 = _reference_identity(value_444) == _reference_identity(value_446)
                                                    if value_447:
                                                        with _roots.heap.statement_context:
                                                            value_448 = local_t2p_l896_cb333022e9_157.get()
                                                            _stmt_stack[-1].append(value_448)
                                                            value_450 = _storage._read_tag_798546d244897c(value_448, _stmt_stack[-1])
                                                            value_451 = value_450 == 31
                                                            value_452 = value_451
                                                            if value_451:
                                                                value_453 = local_t2p_l890_81eec5714b_1.get()
                                                                _stmt_stack[-1].append(value_453)
                                                                value_454 = _storage._read_tag_37f69ecb266d05(value_453, _roots.operands[-1])
                                                                value_455 = value_454 == 4
                                                                value_452 = value_455
                                                            if value_452:
                                                                with _roots.heap.statement_context:
                                                                    value_456 = local_t2p_l894_2801a66eb1_146.get()
                                                                    _stmt_stack[-1].append(value_456)
                                                                    value_457 = _Cell(value_456)
                                                                    _stmt_stack[-1].append(value_457)
                                                                    value_458 = local_t2p_l890_81eec5714b_1.get()
                                                                    _stmt_stack[-1].append(value_458)
                                                                    if value_458.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_459 = value_458._read(0)
                                                                    value_460 = _Cell(value_459)
                                                                    _stmt_stack[-1].append(value_460)
                                                                    value_461 = local_t2p_l891_d1382abcb2_2.get()
                                                                    _stmt_stack[-1].append(value_461)
                                                                    value_462 = _storage._copy_37f69ecb266d05(value_461, False)
                                                                    _stmt_stack[-1].append(value_462)
                                                                    value_463 = _Cell(value_462)
                                                                    _stmt_stack[-1].append(value_463)
                                                                    value_464 = unit_8bbb157562b1.fn_t2p_rt_core_ts_writeArgumentAlias_26349__b545442277(state, value_457, value_460, value_463)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_465 = None
                                                            try:
                                                                value_467 = local_t2p_l894_2801a66eb1_146.get()
                                                                _stmt_stack[-1].append(value_467)
                                                                if value_467 is None:
                                                                    raise PortableFault(1, None)
                                                                value_468 = value_467.get()
                                                                _stmt_stack[-1].append(value_468)
                                                                value_469 = (value_468._fields[3].get() if value_468._addressed & (1 << 3) else value_468._fields[3])
                                                                _stmt_stack[-1].append(value_469)
                                                                if value_469 is None:
                                                                    raise PortableFault(1, None)
                                                                value_470 = value_469.get()
                                                                _stmt_stack[-1].append(value_470)
                                                                value_466 = value_470
                                                            except PortableFault as value_471:
                                                                value_465 = value_471
                                                                value_466 = None
                                                            value_472 = local_t2p_l899_4fde799f57_325
                                                            value_473 = value_472
                                                            if math.isnan(value_473):
                                                                value_473 = 0
                                                            elif math.isinf(value_473):
                                                                value_473 = ((1 << 64) - 1) if value_473 > 0 else 0
                                                            else:
                                                                value_473 = int(value_473)
                                                            value_474 = int(value_473) & ((1 << 64) - 1)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_475 = local_t2p_l890_81eec5714b_1.get()
                                                                    value_476 = _storage._copy_37f69ecb266d05(value_475, False)
                                                                    value_477 = local_t2p_l891_d1382abcb2_2.get()
                                                                    value_478 = _storage._copy_37f69ecb266d05(value_477, False)
                                                                    value_479 = local_t2p_l900_89fe1ccc52_337
                                                                    if value_479 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_480 = value_479.get()
                                                                    value_481 = (value_480._fields[2].get() if value_480._addressed & (1 << 2) else value_480._fields[2])
                                                                    value_482 = _storage._copy_37f69ecb266d05(value_481, False)
                                                                    value_483 = local_t2p_l900_89fe1ccc52_337
                                                                    if value_483 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_484 = value_483.get()
                                                                    value_485 = (value_484._fields[3].get() if value_484._addressed & (1 << 3) else value_484._fields[3])
                                                                    value_486 = _storage._copy_37f69ecb266d05(value_485, False)
                                                                    value_487 = local_t2p_l900_89fe1ccc52_337
                                                                    if value_487 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_488 = value_487.get()
                                                                    value_489 = (value_488._fields[5].get() if value_488._addressed & (1 << 5) else value_488._fields[5])
                                                                    value_490 = local_t2p_l900_89fe1ccc52_337
                                                                    if value_490 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_491 = value_490.get()
                                                                    value_492 = (value_491._fields[7].get() if value_491._addressed & (1 << 7) else value_491._fields[7])
                                                                    value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_476, value_478, value_482, value_486, False, value_489, True, value_492, "")
                                                                    local_t2p_l902_a41dcfb6d4_493 = _roots.bind(_Cell(value_493))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_495 = _roots.keep(local_t2p_l902_a41dcfb6d4_493)
                                                                value_496 = value_495
                                                            if value_465 is not None:
                                                                raise value_465
                                                            if value_474 < 0 or value_474 >= len(value_466.cells):
                                                                raise PortableFault(1, None)
                                                            value_466.cells[value_474].value = value_496
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_497 = local_t2p_l889_49782b2e23_0.get()
                                                    _stmt_stack[-1].append(value_497)
                                                    if value_497.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_498 = value_497._read(0)
                                                    _stmt_stack[-1].append(value_498)
                                                    if value_498 is None:
                                                        raise PortableFault(1, None)
                                                    value_499 = value_498.get()
                                                    _stmt_stack[-1].append(value_499)
                                                    value_500 = (value_499._fields[8].get() if value_499._addressed & (1 << 8) else value_499._fields[8])
                                                    value_501 = not (value_500)
                                                    if value_501:
                                                        with _roots.heap.statement_context:
                                                            value_502 = local_t2p_l892_9fa616feda_3.get()
                                                            if value_502:
                                                                with _roots.heap.statement_context:
                                                                    value_503 = local_t2p_l890_81eec5714b_1.get()
                                                                    _stmt_stack[-1].append(value_503)
                                                                    value_504 = _storage._copy_37f69ecb266d05(value_503, False)
                                                                    _stmt_stack[-1].append(value_504)
                                                                    value_505 = _Cell(value_504)
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_505)
                                                                    value_507 = "Cannot add property " + value_506
                                                                    value_508 = value_507 + ", object is not extensible"
                                                                    value_509 = _Cell(value_508)
                                                                    _stmt_stack[-1].append(value_509)
                                                                    value_510 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_509)
                                                                    _stmt_stack[-1].append(value_510)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_511 = local_t2p_l893_e4f1de5e53_36.get()
                                                    _stmt_stack[-1].append(value_511)
                                                    value_513 = _storage._read_tag_798546d244897c(value_511, _stmt_stack[-1])
                                                    value_514 = value_513 == 3
                                                    value_515 = value_514
                                                    if value_514:
                                                        value_516 = local_t2p_l890_81eec5714b_1.get()
                                                        _stmt_stack[-1].append(value_516)
                                                        value_517 = _storage._read_tag_37f69ecb266d05(value_516, _roots.operands[-1])
                                                        value_518 = value_517 == 4
                                                        value_515 = value_518
                                                    value_519 = value_515
                                                    if value_515:
                                                        value_520 = local_t2p_l890_81eec5714b_1.get()
                                                        _stmt_stack[-1].append(value_520)
                                                        if value_520.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_521 = value_520._read(0)
                                                        value_522 = _Cell(value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        value_523 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_522)
                                                        value_524 = local_t2p_l893_e4f1de5e53_36.get()
                                                        _stmt_stack[-1].append(value_524)
                                                        if value_524.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_525 = value_524.cells[2].get()
                                                        _stmt_stack[-1].append(value_525)
                                                        if value_525 is None:
                                                            raise PortableFault(1, None)
                                                        value_526 = value_525.get()
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = (value_526._fields[0].get() if value_526._addressed & (1 << 0) else value_526._fields[0])
                                                        value_528 = value_523 >= value_527
                                                        value_519 = value_528
                                                    value_529 = value_519
                                                    if value_519:
                                                        value_530 = local_t2p_l893_e4f1de5e53_36.get()
                                                        _stmt_stack[-1].append(value_530)
                                                        if value_530.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_531 = value_530.cells[2].get()
                                                        _stmt_stack[-1].append(value_531)
                                                        if value_531 is None:
                                                            raise PortableFault(1, None)
                                                        value_532 = value_531.get()
                                                        _stmt_stack[-1].append(value_532)
                                                        value_533 = (value_532._fields[4].get() if value_532._addressed & (1 << 4) else value_532._fields[4])
                                                        value_534 = not (value_533)
                                                        value_529 = value_534
                                                    if value_529:
                                                        with _roots.heap.statement_context:
                                                            value_535 = local_t2p_l892_9fa616feda_3.get()
                                                            if value_535:
                                                                with _roots.heap.statement_context:
                                                                    value_536 = local_t2p_l889_49782b2e23_0.get()
                                                                    _stmt_stack[-1].append(value_536)
                                                                    value_537 = _storage._copy_37f69ecb266d05(value_536, False)
                                                                    _stmt_stack[-1].append(value_537)
                                                                    value_538 = _Cell(value_537)
                                                                    _stmt_stack[-1].append(value_538)
                                                                    value_539 = _Cell("length")
                                                                    _stmt_stack[-1].append(value_539)
                                                                    value_540 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_539)
                                                                    _stmt_stack[-1].append(value_540)
                                                                    value_541 = _Cell(value_540)
                                                                    _stmt_stack[-1].append(value_541)
                                                                    value_542 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_538, value_541)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_543 = local_t2p_l889_49782b2e23_0.get()
                                                    _stmt_stack[-1].append(value_543)
                                                    if value_543.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_544 = value_543._read(0)
                                                    _stmt_stack[-1].append(value_544)
                                                    value_545 = _Cell(value_544)
                                                    _stmt_stack[-1].append(value_545)
                                                    value_546 = local_t2p_l890_81eec5714b_1.get()
                                                    _stmt_stack[-1].append(value_546)
                                                    value_547 = _storage._copy_37f69ecb266d05(value_546, False)
                                                    _stmt_stack[-1].append(value_547)
                                                    value_548 = _Cell(value_547)
                                                    _stmt_stack[-1].append(value_548)
                                                    value_549 = local_t2p_l891_d1382abcb2_2.get()
                                                    _stmt_stack[-1].append(value_549)
                                                    value_550 = _storage._copy_37f69ecb266d05(value_549, False)
                                                    _stmt_stack[-1].append(value_550)
                                                    value_551 = _Cell(value_550)
                                                    _stmt_stack[-1].append(value_551)
                                                    value_552 = _Cell(True)
                                                    _stmt_stack[-1].append(value_552)
                                                    value_553 = _Cell(True)
                                                    _stmt_stack[-1].append(value_553)
                                                    value_554 = _Cell(True)
                                                    _stmt_stack[-1].append(value_554)
                                                    value_555 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_545, value_548, value_551, value_552, value_553, value_554)
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Return(None)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_329()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_556 = local_t2p_l894_2801a66eb1_146.get()
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = _Cell(value_556)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_557)
                                    _stmt_stack[-1].append(value_558)
                                    local_t2p_l903_d57d2019b6_558 = value_558
                                    _roots.scopes[-1].append(local_t2p_l903_d57d2019b6_558)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_560 = local_t2p_l903_d57d2019b6_558
                                    value_561 = _storage._read_tag_37f69ecb266d05(value_560, _roots.operands[-1])
                                    value_562 = value_561 != 6
                                    if value_562:
                                        def value_563():
                                            nonlocal local_t2p_l895_a5e669fba9_151, local_t2p_l899_4fde799f57_325
                                            with _roots.heap.statement_context:
                                                value_564 = local_t2p_l889_49782b2e23_0.get()
                                                _stmt_stack[-1].append(value_564)
                                                if value_564.tag != 6:
                                                    raise PortableFault(1, None)
                                                value_565 = value_564._read(0)
                                                _stmt_stack[-1].append(value_565)
                                                if value_565 is None:
                                                    raise PortableFault(1, None)
                                                value_566 = value_565.get()
                                                _stmt_stack[-1].append(value_566)
                                                value_567 = (value_566._fields[8].get() if value_566._addressed & (1 << 8) else value_566._fields[8])
                                                value_568 = not (value_567)
                                                if value_568:
                                                    with _roots.heap.statement_context:
                                                        value_569 = local_t2p_l892_9fa616feda_3.get()
                                                        if value_569:
                                                            with _roots.heap.statement_context:
                                                                value_570 = local_t2p_l890_81eec5714b_1.get()
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = _storage._copy_37f69ecb266d05(value_570, False)
                                                                _stmt_stack[-1].append(value_571)
                                                                value_572 = _Cell(value_571)
                                                                _stmt_stack[-1].append(value_572)
                                                                value_573 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_572)
                                                                value_574 = "Cannot add property " + value_573
                                                                value_575 = value_574 + ", object is not extensible"
                                                                value_576 = _Cell(value_575)
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_576)
                                                                _stmt_stack[-1].append(value_577)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_578 = local_t2p_l893_e4f1de5e53_36.get()
                                                _stmt_stack[-1].append(value_578)
                                                value_580 = _storage._read_tag_798546d244897c(value_578, _stmt_stack[-1])
                                                value_581 = value_580 == 3
                                                value_582 = value_581
                                                if value_581:
                                                    value_583 = local_t2p_l890_81eec5714b_1.get()
                                                    _stmt_stack[-1].append(value_583)
                                                    value_584 = _storage._read_tag_37f69ecb266d05(value_583, _roots.operands[-1])
                                                    value_585 = value_584 == 4
                                                    value_582 = value_585
                                                value_586 = value_582
                                                if value_582:
                                                    value_587 = local_t2p_l890_81eec5714b_1.get()
                                                    _stmt_stack[-1].append(value_587)
                                                    if value_587.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_588 = value_587._read(0)
                                                    value_589 = _Cell(value_588)
                                                    _stmt_stack[-1].append(value_589)
                                                    value_590 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_589)
                                                    value_591 = local_t2p_l893_e4f1de5e53_36.get()
                                                    _stmt_stack[-1].append(value_591)
                                                    if value_591.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_592 = value_591.cells[2].get()
                                                    _stmt_stack[-1].append(value_592)
                                                    if value_592 is None:
                                                        raise PortableFault(1, None)
                                                    value_593 = value_592.get()
                                                    _stmt_stack[-1].append(value_593)
                                                    value_594 = (value_593._fields[0].get() if value_593._addressed & (1 << 0) else value_593._fields[0])
                                                    value_595 = value_590 >= value_594
                                                    value_586 = value_595
                                                value_596 = value_586
                                                if value_586:
                                                    value_597 = local_t2p_l893_e4f1de5e53_36.get()
                                                    _stmt_stack[-1].append(value_597)
                                                    if value_597.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_598 = value_597.cells[2].get()
                                                    _stmt_stack[-1].append(value_598)
                                                    if value_598 is None:
                                                        raise PortableFault(1, None)
                                                    value_599 = value_598.get()
                                                    _stmt_stack[-1].append(value_599)
                                                    value_600 = (value_599._fields[4].get() if value_599._addressed & (1 << 4) else value_599._fields[4])
                                                    value_601 = not (value_600)
                                                    value_596 = value_601
                                                if value_596:
                                                    with _roots.heap.statement_context:
                                                        value_602 = local_t2p_l892_9fa616feda_3.get()
                                                        if value_602:
                                                            with _roots.heap.statement_context:
                                                                value_603 = local_t2p_l889_49782b2e23_0.get()
                                                                _stmt_stack[-1].append(value_603)
                                                                value_604 = _storage._copy_37f69ecb266d05(value_603, False)
                                                                _stmt_stack[-1].append(value_604)
                                                                value_605 = _Cell(value_604)
                                                                _stmt_stack[-1].append(value_605)
                                                                value_606 = _Cell("length")
                                                                _stmt_stack[-1].append(value_606)
                                                                value_607 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_606)
                                                                _stmt_stack[-1].append(value_607)
                                                                value_608 = _Cell(value_607)
                                                                _stmt_stack[-1].append(value_608)
                                                                value_609 = unit_eb829ee37b31.fn_t2p_rt_core_ts_readonlyProperty_38602____723fca31b0(state, value_605, value_608)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_610 = local_t2p_l895_a5e669fba9_151
                                                if value_610:
                                                    with _roots.heap.statement_context:
                                                        value_611 = local_t2p_l889_49782b2e23_0.get()
                                                        _stmt_stack[-1].append(value_611)
                                                        if value_611.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_612 = value_611._read(0)
                                                        _stmt_stack[-1].append(value_612)
                                                        value_613 = _Cell(value_612)
                                                        _stmt_stack[-1].append(value_613)
                                                        value_614 = local_t2p_l890_81eec5714b_1.get()
                                                        _stmt_stack[-1].append(value_614)
                                                        value_615 = _storage._copy_37f69ecb266d05(value_614, False)
                                                        _stmt_stack[-1].append(value_615)
                                                        value_616 = _Cell(value_615)
                                                        _stmt_stack[-1].append(value_616)
                                                        value_617 = local_t2p_l891_d1382abcb2_2.get()
                                                        _stmt_stack[-1].append(value_617)
                                                        value_618 = _storage._copy_37f69ecb266d05(value_617, False)
                                                        _stmt_stack[-1].append(value_618)
                                                        value_619 = _Cell(value_618)
                                                        _stmt_stack[-1].append(value_619)
                                                        value_620 = _Cell(True)
                                                        _stmt_stack[-1].append(value_620)
                                                        value_621 = unit_51fda80c043a.fn_t2p_rt_core_ts_appendWritableProperty_27_477d140f2a(state, value_613, value_616, value_619, value_620)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_622 = local_t2p_l889_49782b2e23_0.get()
                                                        _stmt_stack[-1].append(value_622)
                                                        if value_622.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_623 = value_622._read(0)
                                                        _stmt_stack[-1].append(value_623)
                                                        value_624 = _Cell(value_623)
                                                        _stmt_stack[-1].append(value_624)
                                                        value_625 = local_t2p_l890_81eec5714b_1.get()
                                                        _stmt_stack[-1].append(value_625)
                                                        value_626 = _storage._copy_37f69ecb266d05(value_625, False)
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = _Cell(value_626)
                                                        _stmt_stack[-1].append(value_627)
                                                        value_628 = local_t2p_l891_d1382abcb2_2.get()
                                                        _stmt_stack[-1].append(value_628)
                                                        value_629 = _storage._copy_37f69ecb266d05(value_628, False)
                                                        _stmt_stack[-1].append(value_629)
                                                        value_630 = _Cell(value_629)
                                                        _stmt_stack[-1].append(value_630)
                                                        value_631 = _Cell(True)
                                                        _stmt_stack[-1].append(value_631)
                                                        value_632 = _Cell(True)
                                                        _stmt_stack[-1].append(value_632)
                                                        value_633 = _Cell(True)
                                                        _stmt_stack[-1].append(value_633)
                                                        value_634 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_624, value_627, value_630, value_631, value_632, value_633)
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(None)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_563()
                                    else:
                                        pass
                                try:
                                    value_635 = local_t2p_l903_d57d2019b6_558
                                    if value_635.tag != 6:
                                        raise PortableFault(1, None)
                                    value_636 = value_635._read(0)
                                    local_t2p_l894_2801a66eb1_146.value = value_636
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_isIntegral_45426____b4bb1d0623(state, local_t2p_l911_219720eed0_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isIntegral_45426____b4bb1d0623"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l911_219720eed0_0.get()
            if 1.0 == 0.0:
                value_3 = float('nan')
            else:
                try:
                    value_3 = math.fmod(value_2, 1.0)
                except ValueError:
                    value_3 = float('nan')
            value_4 = value_3 == 0.0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l911_219720eed0_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__d07de36e6a = False
def fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__d07de36e6a(state, local_t2p_l1020_1030a3f7bd_0, local_t2p_l1021_4bcb4f8976_1, local_t2p_l1022_a0269abee9_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__d07de36e6a"
    global _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__d07de36e6a, unit_232313f05355, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__d07de36e6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__d07de36e6a = True
    with state._heap.frame(state, (local_t2p_l1020_1030a3f7bd_0, local_t2p_l1021_4bcb4f8976_1, local_t2p_l1022_a0269abee9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1020_1030a3f7bd_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1021_4bcb4f8976_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionPrototypeCall_571_eb797f6c01(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionPrototypeCall_571_eb797f6c01, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionPrototypeCall_571_eb797f6c01), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceFunction_57700____58a79fd548(state, value_5, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1023_c295018892_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1023_c295018892_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1023_c295018892_11
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 == 6
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = None
                        try:
                            value_18 = local_t2p_l1023_c295018892_11
                            if value_18.tag != 6:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_17 = value_20
                        except PortableFault as value_21:
                            value_16 = value_21
                            value_17 = None
                        value_22 = local_t2p_l1020_1030a3f7bd_0.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1022_a0269abee9_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1023_c295018892_11
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_core_ts_t2p_static_fn_58417____818d4ee949(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = value_30.clone() if value_30 is not None else None
                                value_32 = _Cell(value_31)
                                value_33 = capture1.get()
                                value_34 = _storage._copy_37f69ecb266d05(value_33, True)
                                value_35 = _Cell(value_34)
                                return value_29(value_32, value_35)
                            return _Function(fn_t2p_rt_core_ts_t2p_static_fn_58417____818d4ee949, invoke, clone, state._function_code(fn_t2p_rt_core_ts_t2p_static_fn_58417____818d4ee949), (state, capture0, capture1,))
                        value_36 = _roots.keep(value_29(value_25, value_28))
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(4, [value_23, value_37])
                        _stmt_stack[-1].append(value_38)
                        if value_16 is not None:
                            raise value_16
                        value_17._cell(5).value = _storage._store_798546d244897c(value_17._cell(5).value, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l1023_c295018892_11
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[0].append(value_40)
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

_linked_fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6 = False
def fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6(state, local_t2p_l1112_37cf3d75dc_0, local_t2p_l1113_b2a2107126_1, local_t2p_l1114_b0fac9944d_2):
    "Generated function: fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6"
    global _linked_fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsClassNew_68879____d207b520c6 = True
    with state._heap.frame(state, (local_t2p_l1112_37cf3d75dc_0, local_t2p_l1113_b2a2107126_1, local_t2p_l1114_b0fac9944d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                value_5 = value_4
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_5,))
                local_t2p_l1115_dbd1b89ee8_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1114_b0fac9944d_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1114_b0fac9944d_2.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("prototype")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1115_dbd1b89ee8_6.value = _storage._store_37f69ecb266d05(local_t2p_l1115_dbd1b89ee8_6.value, value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l1114_b0fac9944d_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                        value_18 = value_17 == 1
                        if value_18:
                            try:
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                local_t2p_l1115_dbd1b89ee8_6.value = _storage._store_37f69ecb266d05(local_t2p_l1115_dbd1b89ee8_6.value, value_19)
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1112_37cf3d75dc_0.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1113_b2a2107126_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1114_b0fac9944d_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1115_dbd1b89ee8_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_29, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090(state, value_21, value_23, value_26, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, local_t2p_l1228_8a8582b8d4_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f"
    with state._heap.frame(state, (local_t2p_l1228_8a8582b8d4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1228_8a8582b8d4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                raise _Thrown("_exception_37f69ecb266d05", value_3, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505 = False
def fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, local_t2p_l1255_7c2e749da2_0):
    "Generated function: fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505"
    global _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505, unit_73e301235121, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505 = True
    with state._heap.frame(state, (local_t2p_l1255_7c2e749da2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1256_db7b8302ba_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l1256_db7b8302ba_1
                            value_4 = state.global_t2p_rt_core_ts_wellKnownSymbols_88500____fe986a2214.get()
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
                            _stmt_stack.append([])
                            try:
                                value_11 = state.global_t2p_rt_core_ts_wellKnownSymbols_88500____fe986a2214.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l1256_db7b8302ba_1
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
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                value_19 = local_t2p_l1255_7c2e749da2_0.get()
                                value_20 = value_18 == value_19
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_core_ts_wellKnownSymbols_88500____fe986a2214.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l1256_db7b8302ba_1
                                        value_24 = value_23
                                        if math.isnan(value_24):
                                            value_24 = 0
                                        elif math.isinf(value_24):
                                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                        else:
                                            value_24 = int(value_24)
                                        value_25 = int(value_24) & ((1 << 64) - 1)
                                        if value_25 < 0 or value_25 >= len(value_22.cells):
                                            raise PortableFault(1, None)
                                        value_26 = value_22.cells[value_25].get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                        _roots.operands[0].append(value_29)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_30 = local_t2p_l1256_db7b8302ba_1
                                value_31 = value_30 + 1.0
                                local_t2p_l1256_db7b8302ba_1 = value_31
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
                value_32 = local_t2p_l1255_7c2e749da2_0.get()
                value_33 = value_32 == "dispose"
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l1255_7c2e749da2_0.get()
                    value_36 = value_35 == "asyncDispose"
                    value_34 = value_36
                if value_34:
                    value_38 = local_t2p_l1255_7c2e749da2_0.get()
                    value_39 = "nodejs." + value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_symbolForKey_91413____bdaf7970e9(state, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_37 = value_41
                else:
                    value_42 = _Cell(True)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l1255_7c2e749da2_0.get()
                    value_44 = "Symbol." + value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(False)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61(state, value_42, value_45, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_37 = value_47
                local_t2p_l1257_e4bec27cc2_47 = value_37
                _roots.scopes[-1].append(local_t2p_l1257_e4bec27cc2_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = state.global_t2p_rt_core_ts_wellKnownSymbols_88500____fe986a2214.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = local_t2p_l1255_7c2e749da2_0.get()
                        value_52 = local_t2p_l1257_e4bec27cc2_47
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_88393_3d957ebd2b(value_51, value_53)
                        local_t2p_l1258_ee2b8dadb8_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l1258_ee2b8dadb8_54)
                    value_57 = value_56
                value_58 = value_50.capacity
                try:
                    value_50.cells.append(_Cell(value_57))
                    value_59 = len(value_50.cells)
                    value_50.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                    if value_50.capacity != value_58:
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
            try:
                value_60 = local_t2p_l1257_e4bec27cc2_47
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[0].append(value_61)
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

_linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_969_92dcde4e08 = False
def fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_969_92dcde4e08(state, local_t2p_l1295_bfe53dcffb_0, local_t2p_l1296_9c730cf0af_1):
    "Generated function: fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_969_92dcde4e08"
    global _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_969_92dcde4e08, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_969_92dcde4e08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_969_92dcde4e08 = True
    with state._heap.frame(state, (local_t2p_l1295_bfe53dcffb_0, local_t2p_l1296_9c730cf0af_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1295_bfe53dcffb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1296_9c730cf0af_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_reflectGet_102937____94499936dd = False
def fn_t2p_rt_core_ts_reflectGet_102937____94499936dd(state, local_t2p_l1358_38189c236d_0, local_t2p_l1359_dba9e304f4_1):
    "Generated function: fn_t2p_rt_core_ts_reflectGet_102937____94499936dd"
    global _linked_fn_t2p_rt_core_ts_reflectGet_102937____94499936dd, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectGet_102937____94499936dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectGet_102937____94499936dd = True
    with state._heap.frame(state, (local_t2p_l1358_38189c236d_0, local_t2p_l1359_dba9e304f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1359_dba9e304f4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1360_d60e91241d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1360_d60e91241d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1360_d60e91241d_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.get called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                value_13 = local_t2p_l1359_dba9e304f4_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1361_81e2d0bbaa_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1361_81e2d0bbaa_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1360_d60e91241d_6
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1361_81e2d0bbaa_18
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1359_dba9e304f4_1.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = len(value_27.cells)
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = value_30 < 3.0
                if value_31:
                    value_33 = local_t2p_l1360_d60e91241d_6
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_32 = value_34
                else:
                    value_35 = local_t2p_l1359_dba9e304f4_1.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = 2.0
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_39 = value_36.cells[value_38].get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_32 = value_40
                value_41 = _Cell(value_32)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetPropertyFrom_32643___df00471994(state, value_22, value_25, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsToBooleanChecked_104216_dfc5003ff5 = False
def fn_t2p_rt_core_ts_jsToBooleanChecked_104216_dfc5003ff5(state, local_t2p_l1366_2ccc6e7158_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsToBooleanChecked_104216_dfc5003ff5"
    global _linked_fn_t2p_rt_core_ts_jsToBooleanChecked_104216_dfc5003ff5, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsToBooleanChecked_104216_dfc5003ff5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsToBooleanChecked_104216_dfc5003ff5 = True
    with state._heap.frame(state, (local_t2p_l1366_2ccc6e7158_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1366_2ccc6e7158_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 2
                if value_4:
                    try:
                        value_5 = local_t2p_l1366_2ccc6e7158_0.get()
                        if value_5.tag != 2:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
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
                value_7 = _Cell("t2p: a value the compiler types as boolean is not a boolean")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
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

_linked_fn_t2p_rt_core_ts_jsBooleanGlobal_106084____cd385ab6ea = False
def fn_t2p_rt_core_ts_jsBooleanGlobal_106084____cd385ab6ea(state):
    "Generated function: fn_t2p_rt_core_ts_jsBooleanGlobal_106084____cd385ab6ea"
    global _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_106084____cd385ab6ea, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_106084____cd385ab6ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_106084____cd385ab6ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_booleanGlobalCache_12552__1c99f06ec6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                            _stmt_stack[-1].append(value_4)
                            value_5 = value_4
                            _stmt_stack[-1].append(value_5)
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_5,))
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_978244ecfe9e.fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            def value_12():
                                def invoke(argument0, argument1):
                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_12()
                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea), (state, ))
                            value_13 = _roots.keep(value_12())
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_8, value_11, value_14, value_15])
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_19,))
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l1381_01a430b33d_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l1381_01a430b33d_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l1381_01a430b33d_20
                            if value_22.tag != 6:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l1381_01a430b33d_20
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            state.global_t2p_rt_core_ts_booleanGlobalCache_12552__1c99f06ec6.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_booleanGlobalCache_12552__1c99f06ec6.value, value_29)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l1381_01a430b33d_20
                            value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                            value_32 = value_31 == 6
                            if value_32:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l1381_01a430b33d_20
                                    if value_33.tag != 6:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(False)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_35, value_36, value_40, value_41, value_42, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_45 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("constructor")
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l1381_01a430b33d_20
                            value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(False)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(True)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_46, value_47, value_50, value_51, value_52, value_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("toString")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("toString")
                            _stmt_stack[-1].append(value_58)
                            def value_59():
                                def invoke(argument0, argument1):
                                    return unit_232313f05355.fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_59()
                                return _Function(unit_232313f05355.fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_booleanToString_105785____7d9ab59bb6), (state, ))
                            value_60 = _roots.keep(value_59())
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_58, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(False)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(True)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(True)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_56, value_57, value_63, value_64, value_65, value_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_68 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_71)
                            def value_72():
                                def invoke(argument0, argument1):
                                    return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanValueOf_105679____bccb606b85(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_72()
                                return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanValueOf_105679____bccb606b85, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_booleanValueOf_105679____bccb606b85), (state, ))
                            value_73 = _roots.keep(value_72())
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_71, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(False)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(True)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_69, value_70, value_76, value_77, value_78, value_79)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_81 = state.global_t2p_rt_core_ts_booleanGlobalCache_12552__1c99f06ec6.get()
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[0].append(value_82)
                return value_82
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

_linked_fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a = False
def fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, local_t2p_l1403_a9d081a42f_0, local_t2p_l1404_188807efad_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a"
    global _linked_fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a = True
    with state._heap.frame(state, (local_t2p_l1403_a9d081a42f_0, local_t2p_l1404_188807efad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1403_a9d081a42f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1403_a9d081a42f_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1404_188807efad_1.get()
                        value_11 = "String.prototype." + value_10
                        value_12 = value_11 + " called on null or undefined"
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l1403_a9d081a42f_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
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

def fn_t2p_rt_core_ts_unitsMatchAt_112626____90ed18f2fb(state, local_t2p_l1426_ff7fc8d328_0, local_t2p_l1427_6d872f23b1_1, local_t2p_l1428_22cf8ad1d7_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_unitsMatchAt_112626____90ed18f2fb"
    with state._heap.frame(state, (local_t2p_l1426_ff7fc8d328_0, local_t2p_l1427_6d872f23b1_1, local_t2p_l1428_22cf8ad1d7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1428_22cf8ad1d7_2.get()
                value_5 = value_4 < 0.0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1428_22cf8ad1d7_2.get()
                    value_8 = local_t2p_l1427_6d872f23b1_1.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = len(value_9.cells)
                    value_11 = int(value_10) & ((1 << 64) - 1)
                    value_12 = float(value_11)
                    value_13 = value_7 + value_12
                    value_14 = local_t2p_l1426_ff7fc8d328_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = len(value_15.cells)
                    value_17 = int(value_16) & ((1 << 64) - 1)
                    value_18 = float(value_17)
                    value_19 = value_13 > value_18
                    value_6 = value_19
                if value_6:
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
                try:
                    local_t2p_l1429_2adeb15a29_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l1429_2adeb15a29_19
                            value_22 = local_t2p_l1427_6d872f23b1_1.get()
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
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l1426_ff7fc8d328_0.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l1428_22cf8ad1d7_2.get()
                                value_32 = local_t2p_l1429_2adeb15a29_19
                                value_33 = value_31 + value_32
                                value_34 = value_33
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_30.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_30.cells[value_35].get()
                                value_37 = local_t2p_l1427_6d872f23b1_1.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l1429_2adeb15a29_19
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
                                value_43 = value_36 != value_42
                                if value_43:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_44 = local_t2p_l1429_2adeb15a29_19
                                value_45 = value_44 + 1.0
                                local_t2p_l1429_2adeb15a29_19 = value_45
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

def fn_t2p_rt_core_ts_unitsLastIndexOf_113038___e88c29bb0f(state, local_t2p_l1434_1598aff987_0, local_t2p_l1435_bc94475ec9_1, local_t2p_l1436_130cf73c22_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_unitsLastIndexOf_113038___e88c29bb0f"
    with state._heap.frame(state, (local_t2p_l1434_1598aff987_0, local_t2p_l1435_bc94475ec9_1, local_t2p_l1436_130cf73c22_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1434_1598aff987_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = local_t2p_l1435_bc94475ec9_1.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_8 - value_13
                local_t2p_l1437_9a268fad33_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1436_130cf73c22_2.get()
                value_17 = local_t2p_l1437_9a268fad33_14
                value_18 = value_16 < value_17
                if value_18:
                    try:
                        value_19 = local_t2p_l1436_130cf73c22_2.get()
                        local_t2p_l1437_9a268fad33_14 = value_19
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l1437_9a268fad33_14
                            value_21 = value_20 >= 0.0
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1434_1598aff987_0.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l1435_bc94475ec9_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1437_9a268fad33_14
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = fn_t2p_rt_core_ts_unitsMatchAt_112626____90ed18f2fb(state, value_24, value_26, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l1437_9a268fad33_14
                                        return value_30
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
                                value_31 = local_t2p_l1437_9a268fad33_14
                                value_32 = value_31 - 1.0
                                local_t2p_l1437_9a268fad33_14 = value_32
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
                value_33 = -(1.0)
                return value_33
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

_linked_fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7 = False
def fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7(state, local_t2p_l1716_01c8f5e0f8_0, local_t2p_l1717_aa343da678_1):
    "Generated function: fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7"
    global _linked_fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7, unit_3d0c4d3b503e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_stringFromCharCode_136028_40086743c7 = True
    with state._heap.frame(state, (local_t2p_l1716_01c8f5e0f8_0, local_t2p_l1717_aa343da678_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1718_b778939fb9_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1718_b778939fb9_3)
                    value_6 = value_5
                local_t2p_l1719_f3dbdfe22f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1719_f3dbdfe22f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1720_a205effc23_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l1720_a205effc23_7
                            value_10 = local_t2p_l1717_aa343da678_1.get()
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
                                value_17 = local_t2p_l1719_f3dbdfe22f_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l1717_aa343da678_1.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l1720_a205effc23_7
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
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, value_26)
                                if 65536.0 == 0.0:
                                    value_28 = float('nan')
                                else:
                                    try:
                                        value_28 = math.fmod(value_27, 65536.0)
                                    except ValueError:
                                        value_28 = float('nan')
                                value_29 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_28))
                                    value_30 = len(value_18.cells)
                                    value_18.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                                    if value_18.capacity != value_29:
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
                                value_31 = local_t2p_l1720_a205effc23_7
                                value_32 = value_31 + 1.0
                                local_t2p_l1720_a205effc23_7 = value_32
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
                value_33 = local_t2p_l1719_f3dbdfe22f_6
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1719_f3dbdfe22f_6
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_34, value_35, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a = False
def fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a(state, local_t2p_l1773_d2f56b3abe_0, local_t2p_l1774_3bfeff7585_1):
    "Generated function: fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a"
    global _linked_fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a, unit_8bbb157562b1, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayToString_141155____d6e66d000a = True
    with state._heap.frame(state, (local_t2p_l1773_d2f56b3abe_0, local_t2p_l1774_3bfeff7585_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1773_d2f56b3abe_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("join")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1775_97ccce7152_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1775_97ccce7152_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1775_97ccce7152_7
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_11)
                if value_12:
                    value_14 = local_t2p_l1775_97ccce7152_7
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l1773_d2f56b3abe_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    with _roots.heap.scope_context:
                        try:
                            value_20 = _Vector([], 0)
                            local_t2p_l1776_f2ca7f733e_20 = _roots.bind(_Cell(value_20))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = _roots.keep(local_t2p_l1776_f2ca7f733e_20)
                        value_23 = value_22
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_16, value_19, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_13 = value_25
                else:
                    value_26 = local_t2p_l1773_d2f56b3abe_0.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = _Vector([], 0)
                            local_t2p_l1777_47f7a2cd25_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l1777_47f7a2cd25_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f(state, value_28, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_13 = value_34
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

def fn_t2p_rt_core_ts_boundArguments_156059____fc434b73dd(state, local_t2p_l1973_2f094d1985_0, local_t2p_l1974_d7cbbe605a_1):
    "Generated function: fn_t2p_rt_core_ts_boundArguments_156059____fc434b73dd"
    with state._heap.frame(state, (local_t2p_l1973_2f094d1985_0, local_t2p_l1974_d7cbbe605a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1975_bfdb10d27a_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1975_bfdb10d27a_3)
                    value_6 = value_5
                local_t2p_l1976_c970d5e38d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1976_c970d5e38d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1977_65456ad143_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l1977_65456ad143_7
                            value_10 = local_t2p_l1973_2f094d1985_0.get()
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
                                value_17 = local_t2p_l1976_c970d5e38d_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l1973_2f094d1985_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l1977_65456ad143_7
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
                                value_28 = local_t2p_l1977_65456ad143_7
                                value_29 = value_28 + 1.0
                                local_t2p_l1977_65456ad143_7 = value_29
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
                    local_t2p_l1978_833417d2ba_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l1978_833417d2ba_29
                            value_32 = local_t2p_l1974_d7cbbe605a_1.get()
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
                                value_39 = local_t2p_l1976_c970d5e38d_6
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l1974_d7cbbe605a_1.get()
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l1978_833417d2ba_29
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_42.cells[value_45].get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                _stmt_stack[-1].append(value_47)
                                value_48 = value_40.capacity
                                try:
                                    value_40.cells.append(_Cell(value_47))
                                    value_49 = len(value_40.cells)
                                    value_40.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                                    if value_40.capacity != value_48:
                                        value_40.owner = object()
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
                                value_50 = local_t2p_l1978_833417d2ba_29
                                value_51 = value_50 + 1.0
                                local_t2p_l1978_833417d2ba_29 = value_51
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
                value_52 = local_t2p_l1976_c970d5e38d_6
                _roots.operands[0].append(value_52)
                return value_52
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

_linked_fn_t2p_rt_core_ts_t2p_top_185341____c7bc79ef29 = False
def fn_t2p_rt_core_ts_t2p_top_185341____c7bc79ef29(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185341____c7bc79ef29"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185341____c7bc79ef29, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185341____c7bc79ef29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185341____c7bc79ef29 = True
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
                value_3 = _Cell("reverse")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayReverse_138985____14944439df(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayReverse_138985____14944439df, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayReverse_138985____14944439df), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186340____55efa112c6 = False
def fn_t2p_rt_core_ts_t2p_top_186340____55efa112c6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186340____55efa112c6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186340____55efa112c6, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186340____55efa112c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186340____55efa112c6 = True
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
                value_3 = _Cell("codePointAt")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringCodePointAt_114123__aa99eaf51d), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186964____9951315175 = False
def fn_t2p_rt_core_ts_t2p_top_186964____9951315175(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186964____9951315175"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186964____9951315175, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186964____9951315175:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_186964____9951315175 = True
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
                value_3 = _Cell("trimEnd")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrimEnd_118752____bc6e52fa9f), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_188282____a36881effa = False
def fn_t2p_rt_core_ts_t2p_top_188282____a36881effa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188282____a36881effa"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188282____a36881effa, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188282____a36881effa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_188282____a36881effa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("name")
                _stmt_stack[-1].append(value_3)
                value_4 = "Error"
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188571____a4ce0611ef = False
def fn_t2p_rt_core_ts_t2p_top_188571____a4ce0611ef(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188571____a4ce0611ef"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188571____a4ce0611ef, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188571____a4ce0611ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_188571____a4ce0611ef = True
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
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c = False
def fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c(state, local_t2p_l2239_37526dad64_0, local_t2p_l2240_ef94eb23d6_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_arrayIteratorNext_193506__93be4d326c = True
    with state._heap.frame(state, (local_t2p_l2239_37526dad64_0, local_t2p_l2240_ef94eb23d6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2239_37526dad64_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Array")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122 = False
def fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122(state):
    "Generated function: fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122"
    global _linked_fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _roots.keep(_WeakMap(state._heap))
                        value_2 = _roots.keep(_WeakMap(state._heap))
                        value_3 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10(value_1, value_2))
                        local_t2p_l2299_4284c996c6_3 = _roots.bind(_Cell(value_3))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2299_4284c996c6_3)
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

_linked_fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627 = False
def fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627(state, local_t2p_l2332_e339670bfa_0, local_t2p_l2333_92c1e304d8_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627"
    global _linked_fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627 = True
    with state._heap.frame(state, (local_t2p_l2332_e339670bfa_0, local_t2p_l2333_92c1e304d8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2332_e339670bfa_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2333_92c1e304d8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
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

_linked_fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df = False
def fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df(state, local_t2p_l2385_29702a686e_0):
    "Generated function: fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df"
    global _linked_fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df = True
    with state._heap.frame(state, (local_t2p_l2385_29702a686e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2385_29702a686e_0.get()
                if value_2:
                    value_3 = "WeakSet"
                else:
                    value_3 = "WeakMap"
                local_t2p_l2386_da0dc383be_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2386_da0dc383be_3
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2385_29702a686e_0.get()
                if value_8:
                    def value_10():
                        def invoke(argument0, argument1):
                            return unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_10()
                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetCall_211807____3ac0bd88ac), (state, ))
                    value_11 = _roots.keep(value_10())
                    value_9 = value_11
                else:
                    def value_12():
                        def invoke(argument0, argument1):
                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_211679____9b4edd25ca(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_12()
                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_211679____9b4edd25ca, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_211679____9b4edd25ca), (state, ))
                    value_13 = _roots.keep(value_12())
                    value_9 = value_13
                value_14 = _Cell(value_9)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2385_29702a686e_0.get()
                if value_15:
                    def value_17():
                        def invoke(argument0, argument1):
                            return unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_17()
                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetConstruct_211568___9701dbed8d), (state, ))
                    value_18 = _roots.keep(value_17())
                    value_16 = value_18
                else:
                    def value_19():
                        def invoke(argument0, argument1):
                            return unit_73e301235121.fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_19()
                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21), (state, ))
                    value_20 = _roots.keep(value_19())
                    value_16 = value_20
                value_21 = _Cell(value_16)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_6, value_7, value_14, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2387_6edb331aa4_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2387_6edb331aa4_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l2388_ad22449c8c_30 = value_30
                _roots.scopes[-1].append(local_t2p_l2388_ad22449c8c_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = None
                try:
                    value_34 = local_t2p_l2388_ad22449c8c_30
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = local_t2p_l2386_da0dc383be_3
                if value_32 is not None:
                    raise value_32
                value_33._cell(7).value = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l2387_6edb331aa4_22
                value_39 = _storage._read_tag_37f69ecb266d05(value_38, _roots.operands[-1])
                value_40 = value_39 == 6
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2387_6edb331aa4_22
                        if value_41.tag != 6:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("prototype")
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l2388_ad22449c8c_30
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_43, value_44, value_48, value_49, value_50, value_51)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l2388_ad22449c8c_30
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("constructor")
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l2387_6edb331aa4_22
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_54, value_55, value_58, value_59, value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l2385_29702a686e_0.get()
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l2388_ad22449c8c_30
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("add")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("add")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(1.0)
                        _stmt_stack[-1].append(value_68)
                        def value_69():
                            def invoke(argument0, argument1):
                                return unit_73e301235121.fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_69()
                            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3), (state, ))
                        value_70 = _roots.keep(value_69())
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_67, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(False)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(True)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(True)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_65, value_66, value_73, value_74, value_75, value_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l2388_ad22449c8c_30
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("delete")
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("delete")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(1.0)
                        _stmt_stack[-1].append(value_82)
                        def value_83():
                            def invoke(argument0, argument1):
                                return unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_83()
                            return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9), (state, ))
                        value_84 = _roots.keep(value_83())
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_81, value_82, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(False)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(True)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_79, value_80, value_87, value_88, value_89, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l2388_ad22449c8c_30
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("has")
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("has")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(1.0)
                        _stmt_stack[-1].append(value_96)
                        def value_97():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_97()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_weakSetHas_207336____e106711d37), (state, ))
                        value_98 = _roots.keep(value_97())
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_95, value_96, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(True)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_93, value_94, value_101, value_102, value_103, value_104)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_106 = local_t2p_l2388_ad22449c8c_30
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("delete")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("delete")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(1.0)
                        _stmt_stack[-1].append(value_110)
                        def value_111():
                            def invoke(argument0, argument1):
                                return unit_8bbb157562b1.fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_111()
                            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_weakMapDelete_207223____f2e91d34c0), (state, ))
                        value_112 = _roots.keep(value_111())
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_109, value_110, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(True)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(True)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_107, value_108, value_115, value_116, value_117, value_118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l2388_ad22449c8c_30
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("get")
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("get")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(1.0)
                        _stmt_stack[-1].append(value_124)
                        def value_125():
                            def invoke(argument0, argument1):
                                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_125()
                            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_205379____6f8ce2161d), (state, ))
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
                        value_134 = local_t2p_l2388_ad22449c8c_30
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("set")
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("set")
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(2.0)
                        _stmt_stack[-1].append(value_138)
                        def value_139():
                            def invoke(argument0, argument1):
                                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_139()
                            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_weakSet_206335____c1b199ba5f), (state, ))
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
                        value_148 = local_t2p_l2388_ad22449c8c_30
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("has")
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("has")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(1.0)
                        _stmt_stack[-1].append(value_152)
                        def value_153():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_153()
                            return _Function(fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627, invoke, clone, state._function_code(fn_t2p_rt_core_ts_weakMapHas_207112____2078eae627), (state, ))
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_162 = local_t2p_l2388_ad22449c8c_30
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l2386_da0dc383be_3
                value_165 = value_164 + ".prototype"
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_163, value_166)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l2387_6edb331aa4_22
                value_169 = _storage._read_tag_37f69ecb266d05(value_168, _roots.operands[-1])
                value_170 = value_169 == 6
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_171 = local_t2p_l2387_6edb331aa4_22
                        if value_171.tag != 6:
                            raise PortableFault(1, None)
                        value_172 = value_171._read(0)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l2386_da0dc383be_3
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_173, value_175)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_177 = local_t2p_l2387_6edb331aa4_22
                value_178 = _storage._copy_37f69ecb266d05(value_177, False)
                _roots.operands[0].append(value_178)
                return value_178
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

_linked_fn_t2p_rt_core_ts_mapData_214148____46e846afd2 = False
def fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, local_t2p_l2397_41e4c50039_0, local_t2p_l2398_8fbc045fe4_1):
    "Generated function: fn_t2p_rt_core_ts_mapData_214148____46e846afd2"
    global _linked_fn_t2p_rt_core_ts_mapData_214148____46e846afd2, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_mapData_214148____46e846afd2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_mapData_214148____46e846afd2 = True
    with state._heap.frame(state, (local_t2p_l2397_41e4c50039_0, local_t2p_l2398_8fbc045fe4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2397_41e4c50039_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l2397_41e4c50039_0.get()
                            if value_6.tag != 6:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_798546d244897c(value_9, False)
                            local_t2p_l2399_59d403042f_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2399_59d403042f_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2399_59d403042f_10
                            value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                            value_15 = value_14 == 17
                            if value_15:
                                try:
                                    value_16 = local_t2p_l2399_59d403042f_10
                                    if value_16.tag != 17:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.cells[0].get()
                                    _roots.operands[0].append(value_17)
                                    return value_17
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
                value_18 = local_t2p_l2398_8fbc045fe4_1.get()
                value_19 = "Method Map.prototype." + value_18
                value_20 = value_19 + " called on incompatible receiver"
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
            _stmt_stack.append([])
            try:
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4(state)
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

_linked_fn_t2p_rt_core_ts_setDelete_218242____25274dbecd = False
def fn_t2p_rt_core_ts_setDelete_218242____25274dbecd(state, local_t2p_l2450_94a4688321_0, local_t2p_l2451_e67bed8ef2_1):
    "Generated function: fn_t2p_rt_core_ts_setDelete_218242____25274dbecd"
    global _linked_fn_t2p_rt_core_ts_setDelete_218242____25274dbecd, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setDelete_218242____25274dbecd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setDelete_218242____25274dbecd = True
    with state._heap.frame(state, (local_t2p_l2450_94a4688321_0, local_t2p_l2451_e67bed8ef2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2450_94a4688321_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("delete")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2451_e67bed8ef2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_entriesDelete_215017____8880107580(state, value_8, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_15,))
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

_linked_fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c = False
def fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c(state, local_t2p_l2591_aaceddaff7_0, local_t2p_l2592_7f88551ed6_1):
    "Generated function: fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c"
    global _linked_fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectHasOwn_233170____584f9ccc8c = True
    with state._heap.frame(state, (local_t2p_l2591_aaceddaff7_0, local_t2p_l2592_7f88551ed6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2592_7f88551ed6_1.get()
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
                local_t2p_l2593_ab8eb839e7_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2593_ab8eb839e7_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2592_7f88551ed6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2594_ea5c1a321f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2594_ea5c1a321f_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2593_ab8eb839e7_8
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2594_ea5c1a321f_15
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_23172_29c82bd76c(state, value_19, value_22)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_24)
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

_linked_fn_t2p_rt_core_ts_numberToString_276927____0cc6560054 = False
def fn_t2p_rt_core_ts_numberToString_276927____0cc6560054(state, local_t2p_l2969_b7268b6272_0, local_t2p_l2970_da61af7284_1):
    "Generated function: fn_t2p_rt_core_ts_numberToString_276927____0cc6560054"
    global _linked_fn_t2p_rt_core_ts_numberToString_276927____0cc6560054, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_4f29d38dbbfe, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberToString_276927____0cc6560054:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import number_radix_df7785892e as unit_4f29d38dbbfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberToString_276927____0cc6560054 = True
    with state._heap.frame(state, (local_t2p_l2969_b7268b6272_0, local_t2p_l2970_da61af7284_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2969_b7268b6272_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toString")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_numberReceiver_276419____94a0fe1b8b(state, value_5, value_6)
                local_t2p_l2971_c8a9e9d2c3_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2970_da61af7284_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2972_0f3ca9c1b4_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2972_0f3ca9c1b4_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2972_0f3ca9c1b4_12
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 0
                if value_16:
                    value_17 = 10.0
                else:
                    value_18 = local_t2p_l2972_0f3ca9c1b4_12
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_20)
                    value_17 = value_21
                local_t2p_l2973_800e7dcfd4_21 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2973_800e7dcfd4_21
                value_24 = value_23 < 2.0
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l2973_800e7dcfd4_21
                    value_27 = value_26 > 36.0
                    value_25 = value_27
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("toString() radix argument must be between 2 and 36")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_32)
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
                value_34 = local_t2p_l2973_800e7dcfd4_21
                value_35 = value_34 == 10.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l2971_c8a9e9d2c3_7
                    value_38 = local_t2p_l2971_c8a9e9d2c3_7
                    value_39 = value_37 != value_38
                    value_36 = value_39
                value_40 = value_36
                if not value_36:
                    value_41 = local_t2p_l2971_c8a9e9d2c3_7
                    if 0.0 == 0.0:
                        value_42 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_42 = 1.0 / 0.0
                    value_43 = value_41 == value_42
                    value_40 = value_43
                value_44 = value_40
                if not value_40:
                    value_45 = local_t2p_l2971_c8a9e9d2c3_7
                    value_46 = -(1.0)
                    if 0.0 == 0.0:
                        value_47 = float('nan') if value_46 == 0.0 or math.isnan(value_46) else math.copysign(float('inf'), value_46 * math.copysign(1.0, 0.0))
                    else:
                        value_47 = value_46 / 0.0
                    value_48 = value_45 == value_47
                    value_44 = value_48
                value_49 = value_44
                if not value_44:
                    value_50 = local_t2p_l2971_c8a9e9d2c3_7
                    value_51 = value_50 == 0.0
                    value_49 = value_51
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l2971_c8a9e9d2c3_7
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_55)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_57)
                        _stmt_stack[-1].append(value_58)
                        _roots.operands[0].append(value_58)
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
                value_59 = local_t2p_l2971_c8a9e9d2c3_7
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l2973_800e7dcfd4_21
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3(state, value_60, value_62)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_64)
                _stmt_stack[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_292732____4e463fc4a0 = False
def fn_t2p_rt_core_ts_t2p_top_292732____4e463fc4a0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292732____4e463fc4a0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292732____4e463fc4a0, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292732____4e463fc4a0:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_292732____4e463fc4a0 = True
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
                value_3 = _Cell("Function.prototype")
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

def fn_t2p_rt_core_ts_t2p_static_fn_58417____818d4ee949(state, local_t2p_l3086_892418af40_0, local_t2p_l3087_7b0a48139a_1, local_t2p_l3088_7b8e00f3dc_2, local_t2p_l3089_6c67b09c7d_3):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_58417____818d4ee949"
    with state._heap.frame(state, (local_t2p_l3086_892418af40_0, local_t2p_l3087_7b0a48139a_1, local_t2p_l3088_7b8e00f3dc_2, local_t2p_l3089_6c67b09c7d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3086_892418af40_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3087_7b0a48139a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3088_7b8e00f3dc_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3089_6c67b09c7d_3.get()
                _stmt_stack[-1].append(value_10)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_11 = value_5.invoke(value_7, value_9, value_10)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_errorClassCache_11889___i_809abc5e6e = False
def fn_t2p_rt_core_ts_errorClassCache_11889___i_809abc5e6e(state):
    "Generated function: fn_t2p_rt_core_ts_errorClassCache_11889___i_809abc5e6e"
    global _linked_fn_t2p_rt_core_ts_errorClassCache_11889___i_809abc5e6e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorClassCache_11889___i_809abc5e6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorClassCache_11889___i_809abc5e6e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_08b298df9d = False
def fn_t2p_rt_core_ts_asyncFunctionConstructorC_08b298df9d(state):
    "Generated function: fn_t2p_rt_core_ts_asyncFunctionConstructorC_08b298df9d"
    global _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_08b298df9d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_08b298df9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncFunctionConstructorC_08b298df9d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_sourceDerivedClasses_6928_99f9e65b3e(state):
    "Generated function: fn_t2p_rt_core_ts_sourceDerivedClasses_6928_99f9e65b3e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

_linked_fn_t2p_rt_core_ts_t2p_top_185578_done___ini_a12d92524d = False
def fn_t2p_rt_core_ts_t2p_top_185578_done___ini_a12d92524d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185578_done___ini_a12d92524d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185578_done___ini_a12d92524d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185578_done___ini_a12d92524d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_185578_done___ini_a12d92524d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_185578____21d0a09222(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185764_done___ini_3c65829223 = False
def fn_t2p_rt_core_ts_t2p_top_185764_done___ini_3c65829223(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185764_done___ini_3c65829223"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185764_done___ini_3c65829223, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185764_done___ini_3c65829223:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_185764_done___ini_3c65829223 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_185764____bd80f9eaf5(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186140_done___ini_6867bb903d = False
def fn_t2p_rt_core_ts_t2p_top_186140_done___ini_6867bb903d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186140_done___ini_6867bb903d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186140_done___ini_6867bb903d, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186140_done___ini_6867bb903d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_186140_done___ini_6867bb903d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_186140____4bf832cd22(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187322_done___ini_401d4a9054 = False
def fn_t2p_rt_core_ts_t2p_top_187322_done___ini_401d4a9054(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187322_done___ini_401d4a9054"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187322_done___ini_401d4a9054, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187322_done___ini_401d4a9054:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_187322_done___ini_401d4a9054 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_187322____e5f7a89e55(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187524_done___ini_f828ac54ec = False
def fn_t2p_rt_core_ts_t2p_top_187524_done___ini_f828ac54ec(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187524_done___ini_f828ac54ec"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187524_done___ini_f828ac54ec, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187524_done___ini_f828ac54ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_187524_done___ini_f828ac54ec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_187524____95c2ab4198(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187626_done___ini_8f50b8ea8f = False
def fn_t2p_rt_core_ts_t2p_top_187626_done___ini_8f50b8ea8f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187626_done___ini_8f50b8ea8f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187626_done___ini_8f50b8ea8f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187626_done___ini_8f50b8ea8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_187626_done___ini_8f50b8ea8f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_187626____803618f5f2(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188649_done___ini_a362c04aee = False
def fn_t2p_rt_core_ts_t2p_top_188649_done___ini_a362c04aee(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188649_done___ini_a362c04aee"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188649_done___ini_a362c04aee, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188649_done___ini_a362c04aee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_188649_done___ini_a362c04aee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_188649____6af5611380(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ded5236540 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ded5236540(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ded5236540"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ded5236540, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ded5236540:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ded5236540 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_reflectGlobalCache_160827_361bec85cd(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_78a5e4e6a6 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_78a5e4e6a6(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_78a5e4e6a6"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_78a5e4e6a6, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_78a5e4e6a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_78a5e4e6a6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_restrictedFunctionThrower_aec3569b94(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05967f48a9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05967f48a9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05967f48a9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05967f48a9, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05967f48a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05967f48a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_185390_done___ini_1d112bac5e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7f42e95925 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7f42e95925(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7f42e95925"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7f42e95925, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7f42e95925:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7f42e95925 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_185484_done___ini_4b557f926e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_481f205b62 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_481f205b62(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_481f205b62"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_481f205b62, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_481f205b62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_481f205b62 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_186603_done___ini_90312def8c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0930d136e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0930d136e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0930d136e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0930d136e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0930d136e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0930d136e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_187175_done___ini_212f74111d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ce08345cbc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ce08345cbc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ce08345cbc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ce08345cbc, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ce08345cbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ce08345cbc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_188179_done___ini_21923d874b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fe0208ff5d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fe0208ff5d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fe0208ff5d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fe0208ff5d, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fe0208ff5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fe0208ff5d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_292860_done___ini_e61b82c3c6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03f91640b5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03f91640b5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03f91640b5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03f91640b5, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03f91640b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_03f91640b5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_293300_done___ini_54756cff9d(state)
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
