# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd = False
def fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, local_t2p_l695_c036deef79_0, local_t2p_l696_cdc11a75b6_1):
    "Generated function: fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd"
    global _linked_fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd = True
    with state._heap.frame(state, (local_t2p_l695_c036deef79_0, local_t2p_l696_cdc11a75b6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l695_c036deef79_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.invoke()
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l696_cdc11a75b6_1.get()
                        if value_8:
                            value_10 = local_t2p_l695_c036deef79_0.get()
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                            value_13 = "" + value_12
                            value_14 = value_13 + " is not defined"
                            value_9 = value_14
                        else:
                            value_15 = local_t2p_l695_c036deef79_0.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            value_18 = "Cannot access '" + value_17
                            value_19 = value_18 + "' before initialization"
                            value_9 = value_19
                        value_20 = _Cell(value_9)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, value_20)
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
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l695_c036deef79_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.invoke()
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

_linked_fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866 = False
def fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866"
    global _linked_fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866 = True
    with state._heap.frame(state, (local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l721_7cc20d5e03_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l721_7cc20d5e03_2
                            value_5 = local_t2p_l719_923b901014_0.get()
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
                                value_12 = local_t2p_l719_923b901014_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l721_7cc20d5e03_2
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
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l720_5eb1284116_1.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_19, value_22)
                                if value_23:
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
                                value_24 = local_t2p_l721_7cc20d5e03_2
                                value_25 = value_24 + 1.0
                                local_t2p_l721_7cc20d5e03_2 = value_25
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

_linked_fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16 = False
def fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16"
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16 = True
    with state._heap.frame(state, (local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_55_ac618a40c2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1061_5e89641294_0.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1063_0832bcb60b_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(7, [value_9, value_11])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = value_14
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_15,))
                _stmt_stack[-1].append(value_16)
                local_t2p_l1064_86bb99a3f7_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1064_86bb99a3f7_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1064_86bb99a3f7_16
                if value_18.tag != 6:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1061_5e89641294_0.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1062_6b4fc901c6_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_20, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l1064_86bb99a3f7_16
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

_linked_fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466 = False
def fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state):
    "Generated function: fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466"
    global _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466, unit_3d0c4d3b503e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466 = True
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
                        value_6 = value_5.invoke("RangeError")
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
                value_7 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("RangeError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded.get()
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b = False
def fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b(state):
    "Generated function: fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b"
    global _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b, unit_3d0c4d3b503e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_86298__22fdd1548b = True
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
                        value_6 = value_5.invoke("SyntaxError")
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
                value_7 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("SyntaxError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_nativeErrorClass_85303____e244e4eaad(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be.get()
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038 = False
def fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, local_t2p_l1235_32a929953e_0, local_t2p_l1236_b2972e2f1a_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038"
    global _linked_fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.has_property(local_t2p_l1235_32a929953e_0, local_t2p_l1236_b2972e2f1a_1)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1235_32a929953e_0, local_t2p_l1236_b2972e2f1a_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1235_32a929953e_0, local_t2p_l1236_b2972e2f1a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1235_32a929953e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1236_b2972e2f1a_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_5, value_9)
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

_linked_fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7 = False
def fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7(state, local_t2p_l1259_a8d27df13c_0, local_t2p_l1260_54ede439a7_1):
    "Generated function: fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7"
    global _linked_fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7, unit_73e301235121, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_symbolCall_92139____2c7b97edc7 = True
    with state._heap.frame(state, (local_t2p_l1259_a8d27df13c_0, local_t2p_l1260_54ede439a7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1260_54ede439a7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1261_b8de300dd3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1261_b8de300dd3_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1261_b8de300dd3_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 0
                if value_10:
                    value_12 = _Cell(False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("")
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(False)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_73e301235121.fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61(state, value_12, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_11 = value_15
                else:
                    value_16 = _Cell(True)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l1261_b8de300dd3_6
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_19)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_73e301235121.fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61(state, value_16, value_21, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_11 = value_23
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

_linked_fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3 = False
def fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3(state, local_t2p_l1287_6c91ae2312_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3"
    global _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3 = True
    with state._heap.frame(state, (local_t2p_l1287_6c91ae2312_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1287_6c91ae2312_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_4)
                local_t2p_l1288_bb17b16ab2_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1287_6c91ae2312_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 3
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l1287_6c91ae2312_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                    value_13 = value_12 == 2
                    value_10 = value_13
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1288_bb17b16ab2_5
                        value_15 = local_t2p_l1287_6c91ae2312_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
                        value_19 = " " + value_18
                        value_20 = value_14 + value_19
                        local_t2p_l1288_bb17b16ab2_5 = value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l1287_6c91ae2312_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 4
                if value_23:
                    try:
                        value_24 = local_t2p_l1288_bb17b16ab2_5
                        value_25 = local_t2p_l1287_6c91ae2312_0.get()
                        if value_25.tag != 4:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        value_27 = " \"" + value_26
                        value_28 = value_27 + "\""
                        value_29 = value_24 + value_28
                        local_t2p_l1288_bb17b16ab2_5 = value_29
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
                value_30 = local_t2p_l1288_bb17b16ab2_5
                value_31 = value_30 + " is not a function"
                return value_31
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

_linked_fn_t2p_rt_core_ts_methodNotCallable_96311___7497b93454 = False
def fn_t2p_rt_core_ts_methodNotCallable_96311___7497b93454(state, local_t2p_l1289_4acf7b4858_0):
    "Generated function: fn_t2p_rt_core_ts_methodNotCallable_96311___7497b93454"
    global _linked_fn_t2p_rt_core_ts_methodNotCallable_96311___7497b93454, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_methodNotCallable_96311___7497b93454:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_methodNotCallable_96311___7497b93454 = True
    with state._heap.frame(state, (local_t2p_l1289_4acf7b4858_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1289_4acf7b4858_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_core_ts_noncallableMethodMessage__2a8a9e37d3(state, value_4)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_6)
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

_linked_fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb = False
def fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb(state, local_t2p_l1342_ce08cb95c6_0, local_t2p_l1343_5f626a2bcc_1):
    "Generated function: fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb"
    global _linked_fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectOwnSymbols_102077___a24b1fdebb = True
    with state._heap.frame(state, (local_t2p_l1342_ce08cb95c6_0, local_t2p_l1343_5f626a2bcc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1343_5f626a2bcc_1.get()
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
                local_t2p_l1344_a1f778db97_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l1345_5857ac74f1_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1345_5857ac74f1_10)
                    value_13 = value_12
                local_t2p_l1346_ad29a86e6d_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l1344_a1f778db97_8
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 6
                if value_17:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l1344_a1f778db97_8
                            value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_73e301235121.fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l1347_9a48aa4f2f_21 = _roots.bind(_Cell(value_21))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l1348_742556e8e3_22 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_24 = local_t2p_l1348_742556e8e3_22
                                        value_25 = local_t2p_l1347_9a48aa4f2f_21.get()
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = len(value_26.cells)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        value_29 = float(value_28)
                                        value_30 = value_24 < value_29
                                        value_31 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_31:
                                        break
                                    try:
                                        def value_32():
                                            nonlocal local_t2p_l1348_742556e8e3_22
                                            with _roots.heap.statement_context:
                                                value_33 = local_t2p_l1347_9a48aa4f2f_21.get()
                                                _stmt_stack[-1].append(value_33)
                                                if value_33 is None:
                                                    raise PortableFault(1, None)
                                                value_34 = value_33.get()
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = local_t2p_l1348_742556e8e3_22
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
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _storage._read_tag_37f69ecb266d05(value_38, _roots.operands[-1])
                                                value_40 = value_39 == 5
                                                if value_40:
                                                    with _roots.heap.statement_context:
                                                        value_41 = local_t2p_l1346_ad29a86e6d_13.get()
                                                        _stmt_stack[-1].append(value_41)
                                                        if value_41 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_41.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = local_t2p_l1347_9a48aa4f2f_21.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        if value_43 is None:
                                                            raise PortableFault(1, None)
                                                        value_44 = value_43.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = local_t2p_l1348_742556e8e3_22
                                                        value_46 = value_45
                                                        if math.isnan(value_46):
                                                            value_46 = 0
                                                        elif math.isinf(value_46):
                                                            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                                        else:
                                                            value_46 = int(value_46)
                                                        value_47 = int(value_46) & ((1 << 64) - 1)
                                                        if value_47 < 0 or value_47 >= len(value_44.cells):
                                                            raise PortableFault(1, None)
                                                        value_48 = value_44.cells[value_47].get()
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = value_42.capacity
                                                        try:
                                                            value_42.cells.append(_Cell(value_49))
                                                            value_51 = len(value_42.cells)
                                                            value_42.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                                            if value_42.capacity != value_50:
                                                                value_42.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_32()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_52():
                                            nonlocal local_t2p_l1348_742556e8e3_22
                                            try:
                                                value_53 = local_t2p_l1348_742556e8e3_22
                                                value_54 = value_53 + 1.0
                                                local_t2p_l1348_742556e8e3_22 = value_54
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_52()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1346_ad29a86e6d_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_56)
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea = False
def fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea(state, local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1):
    "Generated function: fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea"
    global _linked_fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanConstruct_104877___0c0161b5ea = True
    with state._heap.frame(state, (local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1371_3aa010e72e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Boolean construction needs an allocated receiver")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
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
                value_8 = None
                try:
                    value_10 = local_t2p_l1371_3aa010e72e_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 6:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_9 = value_12
                except PortableFault as value_13:
                    value_8 = value_13
                    value_9 = None
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1372_b4130465be_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(21, [value_19])
                _stmt_stack[-1].append(value_20)
                if value_8 is not None:
                    raise value_8
                value_9._cell(5).value = _storage._store_798546d244897c(value_9._cell(5).value, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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

_linked_fn_t2p_rt_core_ts_stringMember_108522____7a5edf888a = False
def fn_t2p_rt_core_ts_stringMember_108522____7a5edf888a(state, local_t2p_l1391_81777cf70c_0, local_t2p_l1392_2607ed0ebc_1):
    "Generated function: fn_t2p_rt_core_ts_stringMember_108522____7a5edf888a"
    global _linked_fn_t2p_rt_core_ts_stringMember_108522____7a5edf888a, unit_3d0c4d3b503e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringMember_108522____7a5edf888a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringMember_108522____7a5edf888a = True
    with state._heap.frame(state, (local_t2p_l1391_81777cf70c_0, local_t2p_l1392_2607ed0ebc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1392_2607ed0ebc_1.get()
                value_4 = value_3 == "length"
                if value_4:
                    try:
                        value_5 = local_t2p_l1391_81777cf70c_0.get()
                        value_6 = len(value_5.encode('utf-16-le')) // 2
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = value_8
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l1392_2607ed0ebc_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayIndex_44924____dce1e35333(state, value_12)
                local_t2p_l1393_f40d76a80a_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1393_f40d76a80a_13
                value_16 = value_15 >= 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l1393_f40d76a80a_13
                    value_19 = local_t2p_l1391_81777cf70c_0.get()
                    value_20 = _roots.keep(len(value_19.encode('utf-16-le')) // 2)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_18 < value_22
                    value_17 = value_23
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1391_81777cf70c_0.get()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1393_f40d76a80a_13
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringIndex_110006____2ab509761c(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_29)
                value_30 = value_29
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1392_2607ed0ebc_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1391_81777cf70c_0.get()
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetFrom_32494____360378c411(state, value_32, value_34, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d = False
def fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, local_t2p_l1405_b7bec9590d_0, local_t2p_l1406_76b3f97177_1):
    "Generated function: fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d"
    global _linked_fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d = True
    with state._heap.frame(state, (local_t2p_l1405_b7bec9590d_0, local_t2p_l1406_76b3f97177_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1405_b7bec9590d_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l1406_76b3f97177_1.get()
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_5, value_7)
                        value_9 = value_8.encode('utf-16-le')
                        def value_10(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_11 = _roots.keep(value_10(value_9))
                        local_t2p_l1407_8ae3dcc2cb_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1407_8ae3dcc2cb_11)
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

_linked_fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e = False
def fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e(state, local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1):
    "Generated function: fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e"
    global _linked_fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e = True
    with state._heap.frame(state, (local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1445_e3624a5e63_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("charCodeAt")
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1447_d40dc0db3a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1447_d40dc0db3a_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1446_00fdbe6111_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_13)
                local_t2p_l1448_57f6fbc394_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1448_57f6fbc394_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l1448_57f6fbc394_14
                    value_20 = local_t2p_l1447_d40dc0db3a_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 >= value_24
                    value_18 = value_25
                if value_18:
                    _stmt_stack.append([])
                    try:
                        if 0.0 == 0.0:
                            value_26 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_26 = 0.0 / 0.0
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l1447_d40dc0db3a_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1448_57f6fbc394_14
                value_32 = value_31
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                if value_33 < 0 or value_33 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_34 = value_30.cells[value_33].get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_35)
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

_linked_fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f = False
def fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f(state, local_t2p_l1513_dfad8940a9_0, local_t2p_l1514_fb6db232c5_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f"
    global _linked_fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_stringTrim_118519____9c2a16be5f = True
    with state._heap.frame(state, (local_t2p_l1513_dfad8940a9_0, local_t2p_l1514_fb6db232c5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1513_dfad8940a9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("trim")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_trimUnits_118170____58182d8be4(state, value_5, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe = False
def fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe(state, local_t2p_l1617_f1611a09e7_0, local_t2p_l1618_0b7ee226e5_1):
    "Generated function: fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe"
    global _linked_fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringReplace_124873____e1a0c511fe = True
    with state._heap.frame(state, (local_t2p_l1617_f1611a09e7_0, local_t2p_l1618_0b7ee226e5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1617_f1611a09e7_0.get()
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
                value_7 = local_t2p_l1618_0b7ee226e5_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1619_815cffc3c1_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1619_815cffc3c1_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1619_815cffc3c1_10
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("replace")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1620_77574b5ffb_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1620_77574b5ffb_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1620_77574b5ffb_16
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1620_77574b5ffb_16
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1619_815cffc3c1_10
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l1617_f1611a09e7_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l1618_0b7ee226e5_1.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(1.0)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _roots.keep(_Vector([value_29, value_34], 2))
                                local_t2p_l1621_5eca5aa561_35 = _roots.bind(_Cell(value_35))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = _roots.keep(local_t2p_l1621_5eca5aa561_35)
                            value_38 = value_37
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_23, value_26, value_39)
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
                value_41 = local_t2p_l1617_f1611a09e7_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1618_0b7ee226e5_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("replace")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48(state, value_43, value_45, value_46, value_47)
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

def fn_t2p_rt_core_ts_codePoints_133528____5391fa3a64(state, local_t2p_l1680_abe991f14e_0):
    "Generated function: fn_t2p_rt_core_ts_codePoints_133528____5391fa3a64"
    with state._heap.frame(state, (local_t2p_l1680_abe991f14e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l1681_d4ba3146b3_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l1681_d4ba3146b3_2)
                    value_5 = value_4
                local_t2p_l1682_9317f877b3_5 = value_5
                _roots.scopes[-1].append(local_t2p_l1682_9317f877b3_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1683_417405a233_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l1683_417405a233_6
                            value_9 = local_t2p_l1680_abe991f14e_0.get()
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
                            try:
                                value_16 = local_t2p_l1680_abe991f14e_0.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                value_18 = local_t2p_l1683_417405a233_6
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
                                local_t2p_l1684_164d789558_21 = value_21
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1684_164d789558_21
                                value_24 = value_23 >= 55296.0
                                value_25 = value_24
                                if value_24:
                                    value_26 = local_t2p_l1684_164d789558_21
                                    value_27 = value_26 <= 56319.0
                                    value_25 = value_27
                                value_28 = value_25
                                if value_25:
                                    value_29 = local_t2p_l1683_417405a233_6
                                    value_30 = value_29 + 1.0
                                    value_31 = local_t2p_l1680_abe991f14e_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = len(value_32.cells)
                                    value_34 = int(value_33) & ((1 << 64) - 1)
                                    value_35 = float(value_34)
                                    value_36 = value_30 < value_35
                                    value_28 = value_36
                                value_37 = value_28
                                if value_28:
                                    value_38 = local_t2p_l1680_abe991f14e_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l1683_417405a233_6
                                    value_41 = value_40 + 1.0
                                    value_42 = value_41
                                    if math.isnan(value_42):
                                        value_42 = 0
                                    elif math.isinf(value_42):
                                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                    else:
                                        value_42 = int(value_42)
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    if value_43 < 0 or value_43 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_44 = value_39.cells[value_43].get()
                                    value_45 = value_44 >= 56320.0
                                    value_37 = value_45
                                value_46 = value_37
                                if value_37:
                                    value_47 = local_t2p_l1680_abe991f14e_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l1683_417405a233_6
                                    value_50 = value_49 + 1.0
                                    value_51 = value_50
                                    if math.isnan(value_51):
                                        value_51 = 0
                                    elif math.isinf(value_51):
                                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                    else:
                                        value_51 = int(value_51)
                                    value_52 = int(value_51) & ((1 << 64) - 1)
                                    if value_52 < 0 or value_52 >= len(value_48.cells):
                                        raise PortableFault(1, None)
                                    value_53 = value_48.cells[value_52].get()
                                    value_54 = value_53 <= 57343.0
                                    value_46 = value_54
                                if value_46:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l1682_9317f877b3_5
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l1684_164d789558_21
                                        value_58 = value_57 - 55296.0
                                        value_59 = value_58 * 1024.0
                                        value_60 = local_t2p_l1680_abe991f14e_0.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l1683_417405a233_6
                                        value_63 = value_62 + 1.0
                                        value_64 = value_63
                                        if math.isnan(value_64):
                                            value_64 = 0
                                        elif math.isinf(value_64):
                                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                        else:
                                            value_64 = int(value_64)
                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                        if value_65 < 0 or value_65 >= len(value_61.cells):
                                            raise PortableFault(1, None)
                                        value_66 = value_61.cells[value_65].get()
                                        value_67 = value_66 - 56320.0
                                        value_68 = value_59 + value_67
                                        value_69 = value_68 + 65536.0
                                        value_70 = value_56.capacity
                                        try:
                                            value_56.cells.append(_Cell(value_69))
                                            value_71 = len(value_56.cells)
                                            value_56.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                                            if value_56.capacity != value_70:
                                                value_56.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_72 = local_t2p_l1683_417405a233_6
                                        value_73 = value_72 + 1.0
                                        local_t2p_l1683_417405a233_6 = value_73
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l1682_9317f877b3_5
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l1684_164d789558_21
                                        value_77 = value_75.capacity
                                        try:
                                            value_75.cells.append(_Cell(value_76))
                                            value_78 = len(value_75.cells)
                                            value_75.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                            if value_75.capacity != value_77:
                                                value_75.owner = object()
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
                                value_79 = local_t2p_l1683_417405a233_6
                                value_80 = value_79 + 1.0
                                local_t2p_l1683_417405a233_6 = value_80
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
                value_81 = local_t2p_l1682_9317f877b3_5
                _roots.operands[0].append(value_81)
                return value_81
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

_linked_fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f = False
def fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f(state, local_t2p_l1875_b917b22da8_0, local_t2p_l1876_600a8ef9d1_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f"
    global _linked_fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayIndexOf_147448____c3301beb7f = True
    with state._heap.frame(state, (local_t2p_l1875_b917b22da8_0, local_t2p_l1876_600a8ef9d1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1875_b917b22da8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1877_7db9bedb31_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1877_7db9bedb31_6
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = -(1.0)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_11)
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
                value_13 = local_t2p_l1876_600a8ef9d1_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1878_8fe7fe1461_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1878_8fe7fe1461_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1876_600a8ef9d1_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1877_7db9bedb31_6
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_22, value_24, value_25)
                local_t2p_l1879_d1454baf46_26 = value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_28 = local_t2p_l1879_d1454baf46_26
                    local_t2p_l1880_657ac10569_28 = value_28
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l1880_657ac10569_28
                            value_31 = local_t2p_l1877_7db9bedb31_6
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
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l1875_b917b22da8_0.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    try:
                                        value_37 = local_t2p_l1880_657ac10569_28
                                        local_t2p_l1881_7b0c7ba553_37 = value_37
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_39 = local_t2p_l1881_7b0c7ba553_37
                                    value_40 = value_39 == 0.0
                                    if value_40:
                                        value_41 = "0"
                                    else:
                                        value_42 = local_t2p_l1881_7b0c7ba553_37
                                        value_43 = _roots.keep(_t2p_float_text(value_42, 64, "Decimal"))
                                        value_41 = value_43
                                    value_44 = _roots.keep(value_41)
                                value_45 = "" + value_44
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_36, value_46)
                                value_48 = value_47
                                if value_47:
                                    value_49 = local_t2p_l1875_b917b22da8_0.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l1880_657ac10569_28
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_51, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l1878_8fe7fe1461_16
                                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsPrimitiveEqual_89150____3f83554c32(state, value_55, value_58)
                                    value_48 = value_59
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_60 = local_t2p_l1880_657ac10569_28
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        _roots.operands[0].append(value_62)
                                        return value_62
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
                                value_63 = local_t2p_l1880_657ac10569_28
                                value_64 = value_63 + 1.0
                                local_t2p_l1880_657ac10569_28 = value_64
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
                value_65 = -(1.0)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_66)
                _stmt_stack[-1].append(value_67)
                _roots.operands[0].append(value_67)
                return value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxyPrototype_175540____db836f6984 = False
def fn_t2p_rt_core_ts_proxyPrototype_175540____db836f6984(state, local_t2p_l2155_4d58ccb075_0):
    "Generated function: fn_t2p_rt_core_ts_proxyPrototype_175540____db836f6984"
    global _linked_fn_t2p_rt_core_ts_proxyPrototype_175540____db836f6984, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxyPrototype_175540____db836f6984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxyPrototype_175540____db836f6984 = True
    with state._heap.frame(state, (local_t2p_l2155_4d58ccb075_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2155_4d58ccb075_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("getPrototypeOf")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2156_3417de69d5_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2156_3417de69d5_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2156_3417de69d5_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2156_3417de69d5_6
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_13)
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
            _stmt_stack.append([])
            try:
                value_15 = _Cell("t2p: Proxy prototype target is not an object")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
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

_linked_fn_t2p_rt_core_ts_proxySetPrototype_175914__d5183b1a6e = False
def fn_t2p_rt_core_ts_proxySetPrototype_175914__d5183b1a6e(state, local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetPrototype_175914__d5183b1a6e"
    global _linked_fn_t2p_rt_core_ts_proxySetPrototype_175914__d5183b1a6e, unit_8bbb157562b1, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_proxySetPrototype_175914__d5183b1a6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_proxySetPrototype_175914__d5183b1a6e = True
    with state._heap.frame(state, (local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2158_8e8c6bef3e_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("setPrototypeOf")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l2159_dafe2c5c42_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_10, value_13], 2))
                        local_t2p_l2160_492c193f66_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l2160_492c193f66_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_reflectSetPrototypeOf_236_3f3b9a5f16(state, value_4, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_20)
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

_linked_fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38 = False
def fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38(state, local_t2p_l2163_6d3055cabd_0):
    "Generated function: fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38"
    global _linked_fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_createProxy_176237____10f51ecc38 = True
    with state._heap.frame(state, (local_t2p_l2163_6d3055cabd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2163_6d3055cabd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2164_d42d538b08_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2164_d42d538b08_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2163_6d3055cabd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2165_2db45e4e8b_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2165_2db45e4e8b_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2164_d42d538b08_5
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 != 6
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l2165_2db45e4e8b_10
                    value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                    value_18 = value_17 != 6
                    value_15 = value_18
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Cannot create proxy with a non-object as target or handler")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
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
                value_21 = local_t2p_l2164_d42d538b08_5
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ordinaryPropertyTarget_16_c53f4528d7(state, value_23)
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("t2p: Proxy over this exotic target needs its native object profile")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2164_d42d538b08_5
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l2165_2db45e4e8b_10
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l2164_d42d538b08_5
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_34)
                        value_36 = local_t2p_l2164_d42d538b08_5
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_38)
                        value_40 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a(value_29, value_31, True, value_35, value_39))
                        local_t2p_l2166_d0676de4a1_40 = _roots.bind(_Cell(value_40))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l2166_d0676de4a1_40)
                    value_43 = value_42
                local_t2p_l2167_87c3888e67_43 = value_43
                _roots.scopes[-1].append(local_t2p_l2167_87c3888e67_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l2167_87c3888e67_43
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(1, [value_48])
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_46, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_52)
                _stmt_stack[-1].append(value_53)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsProxyGlobal_177757____bd4c3a3dc5 = False
def fn_t2p_rt_core_ts_jsProxyGlobal_177757____bd4c3a3dc5(state):
    "Generated function: fn_t2p_rt_core_ts_jsProxyGlobal_177757____bd4c3a3dc5"
    global _linked_fn_t2p_rt_core_ts_jsProxyGlobal_177757____bd4c3a3dc5, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsProxyGlobal_177757____bd4c3a3dc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsProxyGlobal_177757____bd4c3a3dc5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_proxyGlobalCache_177696___59198cb96a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_core_ts_proxyGlobalCache_177696___59198cb96a.get()
                        value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                        _roots.operands[0].append(value_5)
                        return value_5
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
                value_6 = _Cell("Proxy")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyCallWithoutNew_17746_3215b49a78), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_177_53ecb207ea), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_70e01436c7(state, value_6, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2179_f924bfa8a1_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2179_f924bfa8a1_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2179_f924bfa8a1_14
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 6
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2179_f924bfa8a1_14
                        if value_19.tag != 6:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("revocable")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("revocable")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(2.0)
                        _stmt_stack[-1].append(value_24)
                        def value_25():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_25()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_proxyRevocable_176835____3fb92e7e63), (state, ))
                        value_26 = _roots.keep(value_25())
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_23, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_21, value_22, value_29, value_30, value_31, value_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2179_f924bfa8a1_14
                        if value_34.tag != 6:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("Proxy")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_36, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l2179_f924bfa8a1_14
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                state.global_t2p_rt_core_ts_proxyGlobalCache_177696___59198cb96a.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_proxyGlobalCache_177696___59198cb96a.value, value_40)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l2179_f924bfa8a1_14
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[0].append(value_42)
                return value_42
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

_linked_fn_t2p_rt_core_ts_installRestrictedFunction_9a9a24b72e = False
def fn_t2p_rt_core_ts_installRestrictedFunction_9a9a24b72e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_installRestrictedFunction_9a9a24b72e"
    global _linked_fn_t2p_rt_core_ts_installRestrictedFunction_9a9a24b72e, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_installRestrictedFunction_9a9a24b72e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_installRestrictedFunction_9a9a24b72e = True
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
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_bb6628a318), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, [value_5, value_8])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = value_11
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_12,))
                _stmt_stack[-1].append(value_13)
                local_t2p_l2186_5ac137252b_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2186_5ac137252b_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2186_5ac137252b_13
                if value_15.tag != 6:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = 0.0
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_17, value_18, value_21, value_22, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2186_5ac137252b_13
                if value_26.tag != 6:
                    raise PortableFault(1, None)
                value_27 = value_26._read(0)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("name")
                _stmt_stack[-1].append(value_29)
                value_30 = ""
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_28, value_29, value_32, value_33, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = None
                try:
                    value_39 = local_t2p_l2186_5ac137252b_13
                    if value_39.tag != 6:
                        raise PortableFault(1, None)
                    value_40 = value_39._read(0)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_38 = value_41
                except PortableFault as value_42:
                    value_37 = value_42
                    value_38 = None
                if value_37 is not None:
                    raise value_37
                value_38._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_43 = local_t2p_l2186_5ac137252b_13
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                state.global_t2p_rt_core_ts_restrictedFunctionThrower_d6b38e07e1.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_restrictedFunctionThrower_d6b38e07e1.value, value_44)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("caller")
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l2186_5ac137252b_13
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2186_5ac137252b_13
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_46, value_47, value_50, value_53, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("arguments")
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l2186_5ac137252b_13
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l2186_5ac137252b_13
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(False)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_57, value_58, value_61, value_64, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_185300____fce3c6e7f8 = False
def fn_t2p_rt_core_ts_t2p_top_185300____fce3c6e7f8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185300____fce3c6e7f8"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185300____fce3c6e7f8, unit_73e301235121, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185300____fce3c6e7f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185300____fce3c6e7f8 = True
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
                value_3 = _Cell("pop")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187015____29b42194d7 = False
def fn_t2p_rt_core_ts_t2p_top_187015____29b42194d7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187015____29b42194d7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187015____29b42194d7, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187015____29b42194d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187015____29b42194d7 = True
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
                value_3 = _Cell("trimLeft")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_stringTrimStart_118630____533dbc69dd), (state, ))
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

def fn_t2p_rt_core_ts_iteratorSelf_189204____6c554a4b4b(state, local_t2p_l2198_0cc618c779_0, local_t2p_l2199_cf8cf7ed6a_1):
    "Generated function: fn_t2p_rt_core_ts_iteratorSelf_189204____6c554a4b4b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l2198_0cc618c779_0.get()
            value_4 = _storage._copy_37f69ecb266d05(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2198_0cc618c779_0, local_t2p_l2199_cf8cf7ed6a_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_setData_200307____ae306008d6 = False
def fn_t2p_rt_core_ts_setData_200307____ae306008d6(state, local_t2p_l2282_669bd9c4bd_0):
    "Generated function: fn_t2p_rt_core_ts_setData_200307____ae306008d6"
    global _linked_fn_t2p_rt_core_ts_setData_200307____ae306008d6, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_setData_200307____ae306008d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_setData_200307____ae306008d6 = True
    with state._heap.frame(state, (local_t2p_l2282_669bd9c4bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2282_669bd9c4bd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2282_669bd9c4bd_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l2283_2dbf54724d_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2283_2dbf54724d_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2283_2dbf54724d_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 18
                            if value_14:
                                try:
                                    value_15 = local_t2p_l2283_2dbf54724d_9
                                    if value_15.tag != 18:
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
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l2283_2dbf54724d_9
                            value_19 = _storage._read_tag_798546d244897c(value_17, _stmt_stack[-1])
                            value_20 = value_19 == 17
                            if value_20:
                                try:
                                    value_21 = local_t2p_l2283_2dbf54724d_9
                                    if value_21.tag != 17:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.cells[0].get()
                                    _roots.operands[0].append(value_22)
                                    return value_22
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
                value_23 = _Cell("not a Map or Set")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_23)
                _stmt_stack[-1].append(value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_newEntries_213671____3b9fe190a4(state)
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

_linked_fn_t2p_rt_core_ts_collectionIteration_20755_2de1452fe4 = False
def fn_t2p_rt_core_ts_collectionIteration_20755_2de1452fe4(state, local_t2p_l2340_8fa05b7b78_0):
    "Generated function: fn_t2p_rt_core_ts_collectionIteration_20755_2de1452fe4"
    global _linked_fn_t2p_rt_core_ts_collectionIteration_20755_2de1452fe4, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionIteration_20755_2de1452fe4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionIteration_20755_2de1452fe4 = True
    with state._heap.frame(state, (local_t2p_l2340_8fa05b7b78_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2340_8fa05b7b78_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("iterator")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2341_083491e715_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2341_083491e715_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2341_083491e715_8
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2340_8fa05b7b78_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                        value_17 = value_16 == 3
                        value_18 = value_17
                        if not value_17:
                            value_19 = local_t2p_l2340_8fa05b7b78_0.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                            value_21 = value_20 == 2
                            value_18 = value_21
                        if value_18:
                            value_23 = local_t2p_l2340_8fa05b7b78_0.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_25)
                            value_27 = value_26 + " "
                            value_28 = local_t2p_l2340_8fa05b7b78_0.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_73e301235121.fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, value_30)
                            value_32 = value_27 + value_31
                            value_22 = value_32
                        else:
                            value_33 = local_t2p_l2340_8fa05b7b78_0.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_35)
                            value_22 = value_36
                        local_t2p_l2342_2f737e7ace_36 = value_22
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l2342_2f737e7ace_36
                        value_39 = "" + value_38
                        value_40 = value_39 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_41)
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
                value_43 = local_t2p_l2340_8fa05b7b78_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2341_083491e715_8
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_iterationFromMethod_19685_c5e4cdfaee(state, value_45, value_48)
                _stmt_stack[-1].append(value_49)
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

_linked_fn_t2p_rt_core_ts_jsWeakSetClass_213498____f5afdf4ddf = False
def fn_t2p_rt_core_ts_jsWeakSetClass_213498____f5afdf4ddf(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakSetClass_213498____f5afdf4ddf"
    global _linked_fn_t2p_rt_core_ts_jsWeakSetClass_213498____f5afdf4ddf, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakSetClass_213498____f5afdf4ddf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakSetClass_213498____f5afdf4ddf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakSetClassCache_202713__e30552df37.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakClass_211936____2c3c5113df(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        state.global_t2p_rt_core_ts_weakSetClassCache_202713__e30552df37.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_weakSetClassCache_202713__e30552df37.value, value_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_6 = state.global_t2p_rt_core_ts_weakSetClassCache_202713__e30552df37.get()
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[0].append(value_7)
                return value_7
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

_linked_fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e = False
def fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, local_t2p_l2400_f66aabf3ee_0, local_t2p_l2401_867febf691_1):
    "Generated function: fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e"
    global _linked_fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e = True
    with state._heap.frame(state, (local_t2p_l2400_f66aabf3ee_0, local_t2p_l2401_867febf691_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2400_f66aabf3ee_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l2400_f66aabf3ee_0.get()
                            if value_6.tag != 6:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_798546d244897c(value_9, False)
                            local_t2p_l2402_533fd0da7e_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2402_533fd0da7e_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2402_533fd0da7e_10
                            value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                            value_15 = value_14 == 18
                            if value_15:
                                try:
                                    value_16 = local_t2p_l2402_533fd0da7e_10
                                    if value_16.tag != 18:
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
                value_18 = local_t2p_l2401_867febf691_1.get()
                value_19 = "Method Set.prototype." + value_18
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

_linked_fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41 = False
def fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41(state, local_t2p_l2563_945700f8cb_0, local_t2p_l2564_b16b5e73f4_1, local_t2p_l2565_90f0dea003_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41"
    global _linked_fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41 = True
    with state._heap.frame(state, (local_t2p_l2563_945700f8cb_0, local_t2p_l2564_b16b5e73f4_1, local_t2p_l2565_90f0dea003_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2563_945700f8cb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2564_b16b5e73f4_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2565_90f0dea003_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e(state, value_6, value_10, value_12)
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

_linked_fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122 = False
def fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122(state, local_t2p_l2598_5110a52ad7_0, local_t2p_l2599_945dfb595f_1):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122"
    global _linked_fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectPrototypeSet_233659_07491a7122 = True
    with state._heap.frame(state, (local_t2p_l2598_5110a52ad7_0, local_t2p_l2599_945dfb595f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2598_5110a52ad7_0.get()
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
                value_7 = local_t2p_l2599_945dfb595f_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2600_2d595c7e9d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2600_2d595c7e9d_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2600_2d595c7e9d_10
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 == 6
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l2600_2d595c7e9d_10
                    value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                    value_18 = value_17 == 1
                    value_15 = value_18
                value_19 = value_15
                if value_15:
                    value_20 = local_t2p_l2598_5110a52ad7_0.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                    value_22 = value_21 == 6
                    value_19 = value_22
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = local_t2p_l2598_5110a52ad7_0.get()
                                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                value_27 = _Cell(value_26)
                                value_28 = local_t2p_l2600_2d595c7e9d_10
                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                value_30 = _Cell(value_29)
                                value_31 = _Vector([value_27, value_30], 2)
                                local_t2p_l2601_3d6a60b0eb_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l2601_3d6a60b0eb_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b(state, value_24, value_35)
                        _stmt_stack[-1].append(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c = False
def fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c(state, local_t2p_l2715_8533fecfc4_0, local_t2p_l2716_054f26c0c1_1):
    "Generated function: fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c"
    global _linked_fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c, unit_7b3fe7ddb961, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_objectFreeze_251896____b6a8a8fc8c = True
    with state._heap.frame(state, (local_t2p_l2715_8533fecfc4_0, local_t2p_l2716_054f26c0c1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2716_054f26c0c1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54(state, value_7)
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

_linked_fn_t2p_rt_core_ts_jsDivide_264589____319dc28975 = False
def fn_t2p_rt_core_ts_jsDivide_264589____319dc28975(state, local_t2p_l2838_670635f262_0, local_t2p_l2839_c79ffa820d_1):
    "Generated function: fn_t2p_rt_core_ts_jsDivide_264589____319dc28975"
    global _linked_fn_t2p_rt_core_ts_jsDivide_264589____319dc28975, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsDivide_264589____319dc28975:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsDivide_264589____319dc28975 = True
    with state._heap.frame(state, (local_t2p_l2838_670635f262_0, local_t2p_l2839_c79ffa820d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2838_670635f262_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_5)
                value_7 = local_t2p_l2839_c79ffa820d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_9)
                if value_10 == 0.0:
                    value_11 = float('nan') if value_6 == 0.0 or math.isnan(value_6) else math.copysign(float('inf'), value_6 * math.copysign(1.0, value_10))
                else:
                    value_11 = value_6 / value_10
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_12,))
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

_linked_fn_t2p_rt_core_ts_isDecimalLiteral_266521___fb9592abb8 = False
def fn_t2p_rt_core_ts_isDecimalLiteral_266521___fb9592abb8(state, local_t2p_l2858_a5ea0523f1_0, local_t2p_l2859_3c82ec4b61_1, local_t2p_l2860_cccc1bde53_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isDecimalLiteral_266521___fb9592abb8"
    global _linked_fn_t2p_rt_core_ts_isDecimalLiteral_266521___fb9592abb8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_isDecimalLiteral_266521___fb9592abb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_isDecimalLiteral_266521___fb9592abb8 = True
    with state._heap.frame(state, (local_t2p_l2858_a5ea0523f1_0, local_t2p_l2859_3c82ec4b61_1, local_t2p_l2860_cccc1bde53_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l2859_3c82ec4b61_1.get()
                local_t2p_l2861_b70f6fbd49_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2861_b70f6fbd49_4
                value_7 = local_t2p_l2860_cccc1bde53_2.get()
                value_8 = value_6 < value_7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l2858_a5ea0523f1_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l2861_b70f6fbd49_4
                    value_13 = value_12
                    if math.isnan(value_13):
                        value_13 = 0
                    elif math.isinf(value_13):
                        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                    else:
                        value_13 = int(value_13)
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    if value_14 < 0 or value_14 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_15 = value_11.cells[value_14].get()
                    value_16 = value_15 == 43.0
                    value_17 = value_16
                    if not value_16:
                        value_18 = local_t2p_l2858_a5ea0523f1_0.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2861_b70f6fbd49_4
                        value_21 = value_20
                        if math.isnan(value_21):
                            value_21 = 0
                        elif math.isinf(value_21):
                            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                        else:
                            value_21 = int(value_21)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        if value_22 < 0 or value_22 >= len(value_19.cells):
                            raise PortableFault(1, None)
                        value_23 = value_19.cells[value_22].get()
                        value_24 = value_23 == 45.0
                        value_17 = value_24
                    value_9 = value_17
                if value_9:
                    try:
                        value_25 = local_t2p_l2861_b70f6fbd49_4
                        value_26 = value_25 + 1.0
                        local_t2p_l2861_b70f6fbd49_4 = value_26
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
                value_27 = local_t2p_l2861_b70f6fbd49_4
                local_t2p_l2862_12b3516db0_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2861_b70f6fbd49_4
                        value_30 = local_t2p_l2860_cccc1bde53_2.get()
                        value_31 = value_29 < value_30
                        value_32 = value_31
                        if value_31:
                            value_33 = local_t2p_l2858_a5ea0523f1_0.get()
                            _stmt_stack[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l2861_b70f6fbd49_4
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
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452(state, value_39)
                            value_32 = value_40
                        value_41 = value_32
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_41:
                        break
                    try:
                        try:
                            value_42 = local_t2p_l2861_b70f6fbd49_4
                            value_43 = value_42 + 1.0
                            local_t2p_l2861_b70f6fbd49_4 = value_43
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
            try:
                value_44 = local_t2p_l2861_b70f6fbd49_4
                value_45 = local_t2p_l2862_12b3516db0_27
                value_46 = value_44 > value_45
                local_t2p_l2863_f6417a77c1_46 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2864_eb82e885b4_47 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l2861_b70f6fbd49_4
                value_50 = local_t2p_l2860_cccc1bde53_2.get()
                value_51 = value_49 < value_50
                value_52 = value_51
                if value_51:
                    value_53 = local_t2p_l2858_a5ea0523f1_0.get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l2861_b70f6fbd49_4
                    value_56 = value_55
                    if math.isnan(value_56):
                        value_56 = 0
                    elif math.isinf(value_56):
                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                    else:
                        value_56 = int(value_56)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    if value_57 < 0 or value_57 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_58 = value_54.cells[value_57].get()
                    value_59 = value_58 == 46.0
                    value_52 = value_59
                if value_52:
                    try:
                        value_60 = local_t2p_l2861_b70f6fbd49_4
                        value_61 = value_60 + 1.0
                        local_t2p_l2861_b70f6fbd49_4 = value_61
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_62 = local_t2p_l2861_b70f6fbd49_4
                        local_t2p_l2865_2f44a2d4a9_62 = value_62
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l2861_b70f6fbd49_4
                                value_65 = local_t2p_l2860_cccc1bde53_2.get()
                                value_66 = value_64 < value_65
                                value_67 = value_66
                                if value_66:
                                    value_68 = local_t2p_l2858_a5ea0523f1_0.get()
                                    _stmt_stack[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l2861_b70f6fbd49_4
                                    value_71 = value_70
                                    if math.isnan(value_71):
                                        value_71 = 0
                                    elif math.isinf(value_71):
                                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                    else:
                                        value_71 = int(value_71)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    if value_72 < 0 or value_72 >= len(value_69.cells):
                                        raise PortableFault(1, None)
                                    value_73 = value_69.cells[value_72].get()
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452(state, value_74)
                                    value_67 = value_75
                                value_76 = value_67
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_76:
                                break
                            try:
                                try:
                                    value_77 = local_t2p_l2861_b70f6fbd49_4
                                    value_78 = value_77 + 1.0
                                    local_t2p_l2861_b70f6fbd49_4 = value_78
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
                    try:
                        value_79 = local_t2p_l2861_b70f6fbd49_4
                        value_80 = local_t2p_l2865_2f44a2d4a9_62
                        value_81 = value_79 > value_80
                        local_t2p_l2864_eb82e885b4_47 = value_81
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
                value_82 = local_t2p_l2863_f6417a77c1_46
                value_83 = not (value_82)
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l2864_eb82e885b4_47
                    value_86 = not (value_85)
                    value_84 = value_86
                if value_84:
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
                value_87 = local_t2p_l2861_b70f6fbd49_4
                value_88 = local_t2p_l2860_cccc1bde53_2.get()
                value_89 = value_87 < value_88
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l2858_a5ea0523f1_0.get()
                    _stmt_stack[-1].append(value_91)
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l2861_b70f6fbd49_4
                    value_94 = value_93
                    if math.isnan(value_94):
                        value_94 = 0
                    elif math.isinf(value_94):
                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                    else:
                        value_94 = int(value_94)
                    value_95 = int(value_94) & ((1 << 64) - 1)
                    if value_95 < 0 or value_95 >= len(value_92.cells):
                        raise PortableFault(1, None)
                    value_96 = value_92.cells[value_95].get()
                    value_97 = value_96 == 101.0
                    value_98 = value_97
                    if not value_97:
                        value_99 = local_t2p_l2858_a5ea0523f1_0.get()
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l2861_b70f6fbd49_4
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
                        value_105 = value_104 == 69.0
                        value_98 = value_105
                    value_90 = value_98
                if value_90:
                    try:
                        value_106 = local_t2p_l2861_b70f6fbd49_4
                        value_107 = value_106 + 1.0
                        local_t2p_l2861_b70f6fbd49_4 = value_107
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l2861_b70f6fbd49_4
                        value_109 = local_t2p_l2860_cccc1bde53_2.get()
                        value_110 = value_108 < value_109
                        value_111 = value_110
                        if value_110:
                            value_112 = local_t2p_l2858_a5ea0523f1_0.get()
                            _stmt_stack[-1].append(value_112)
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l2861_b70f6fbd49_4
                            value_115 = value_114
                            if math.isnan(value_115):
                                value_115 = 0
                            elif math.isinf(value_115):
                                value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                            else:
                                value_115 = int(value_115)
                            value_116 = int(value_115) & ((1 << 64) - 1)
                            if value_116 < 0 or value_116 >= len(value_113.cells):
                                raise PortableFault(1, None)
                            value_117 = value_113.cells[value_116].get()
                            value_118 = value_117 == 43.0
                            value_119 = value_118
                            if not value_118:
                                value_120 = local_t2p_l2858_a5ea0523f1_0.get()
                                _stmt_stack[-1].append(value_120)
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l2861_b70f6fbd49_4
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
                                value_126 = value_125 == 45.0
                                value_119 = value_126
                            value_111 = value_119
                        if value_111:
                            try:
                                value_127 = local_t2p_l2861_b70f6fbd49_4
                                value_128 = value_127 + 1.0
                                local_t2p_l2861_b70f6fbd49_4 = value_128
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
                        value_129 = local_t2p_l2861_b70f6fbd49_4
                        local_t2p_l2866_fc3f3a72d8_129 = value_129
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l2861_b70f6fbd49_4
                                value_132 = local_t2p_l2860_cccc1bde53_2.get()
                                value_133 = value_131 < value_132
                                value_134 = value_133
                                if value_133:
                                    value_135 = local_t2p_l2858_a5ea0523f1_0.get()
                                    _stmt_stack[-1].append(value_135)
                                    if value_135 is None:
                                        raise PortableFault(1, None)
                                    value_136 = value_135.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l2861_b70f6fbd49_4
                                    value_138 = value_137
                                    if math.isnan(value_138):
                                        value_138 = 0
                                    elif math.isinf(value_138):
                                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                    else:
                                        value_138 = int(value_138)
                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                    if value_139 < 0 or value_139 >= len(value_136.cells):
                                        raise PortableFault(1, None)
                                    value_140 = value_136.cells[value_139].get()
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452(state, value_141)
                                    value_134 = value_142
                                value_143 = value_134
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_143:
                                break
                            try:
                                try:
                                    value_144 = local_t2p_l2861_b70f6fbd49_4
                                    value_145 = value_144 + 1.0
                                    local_t2p_l2861_b70f6fbd49_4 = value_145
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
                        value_146 = local_t2p_l2861_b70f6fbd49_4
                        value_147 = local_t2p_l2866_fc3f3a72d8_129
                        value_148 = value_146 == value_147
                        if value_148:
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
                value_149 = local_t2p_l2861_b70f6fbd49_4
                value_150 = local_t2p_l2860_cccc1bde53_2.get()
                value_151 = value_149 == value_150
                return value_151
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

def fn_t2p_rt_core_ts_digitValue_267313____355028ecdf(state, local_t2p_l2868_b317765c19_0, local_t2p_l2869_ddd0305f97_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_digitValue_267313____355028ecdf"
    with state._heap.frame(state, (local_t2p_l2868_b317765c19_0, local_t2p_l2869_ddd0305f97_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = -(1.0)
                local_t2p_l2870_2aee5315ee_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2868_b317765c19_0.get()
                value_6 = value_5 >= 48.0
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l2868_b317765c19_0.get()
                    value_9 = value_8 <= 57.0
                    value_7 = value_9
                if value_7:
                    try:
                        value_10 = local_t2p_l2868_b317765c19_0.get()
                        value_11 = value_10 - 48.0
                        local_t2p_l2870_2aee5315ee_3 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2868_b317765c19_0.get()
                        value_13 = value_12 >= 97.0
                        value_14 = value_13
                        if value_13:
                            value_15 = local_t2p_l2868_b317765c19_0.get()
                            value_16 = value_15 <= 122.0
                            value_14 = value_16
                        if value_14:
                            try:
                                value_17 = local_t2p_l2868_b317765c19_0.get()
                                value_18 = value_17 - 97.0
                                value_19 = value_18 + 10.0
                                local_t2p_l2870_2aee5315ee_3 = value_19
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l2868_b317765c19_0.get()
                                value_21 = value_20 >= 65.0
                                value_22 = value_21
                                if value_21:
                                    value_23 = local_t2p_l2868_b317765c19_0.get()
                                    value_24 = value_23 <= 90.0
                                    value_22 = value_24
                                if value_22:
                                    try:
                                        value_25 = local_t2p_l2868_b317765c19_0.get()
                                        value_26 = value_25 - 65.0
                                        value_27 = value_26 + 10.0
                                        local_t2p_l2870_2aee5315ee_3 = value_27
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2870_2aee5315ee_3
                value_29 = value_28 >= 0.0
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l2870_2aee5315ee_3
                    value_32 = local_t2p_l2869_ddd0305f97_1.get()
                    value_33 = value_31 < value_32
                    value_30 = value_33
                if value_30:
                    value_35 = local_t2p_l2870_2aee5315ee_3
                    value_34 = value_35
                else:
                    value_36 = -(1.0)
                    value_34 = value_36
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

_linked_fn_t2p_rt_core_ts_truncNumber_271668____71fc490592 = False
def fn_t2p_rt_core_ts_truncNumber_271668____71fc490592(state, local_t2p_l2914_77a2e458a7_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_truncNumber_271668____71fc490592"
    global _linked_fn_t2p_rt_core_ts_truncNumber_271668____71fc490592, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_truncNumber_271668____71fc490592:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_truncNumber_271668____71fc490592 = True
    with state._heap.frame(state, (local_t2p_l2914_77a2e458a7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2914_77a2e458a7_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_3)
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

_linked_fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc = False
def fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc(state, local_t2p_l2977_4caf908b11_0, local_t2p_l2978_0c2ec2ebfe_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc"
    global _linked_fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsFinite_277731____15fcd1e2fc = True
    with state._heap.frame(state, (local_t2p_l2977_4caf908b11_0, local_t2p_l2978_0c2ec2ebfe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2978_0c2ec2ebfe_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2979_e598ed5474_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2979_e598ed5474_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2979_e598ed5474_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2979_e598ed5474_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_232313f05355.fn_t2p_rt_core_ts_isFiniteNumber_271502____db499e2b9d(state, value_14)
                    value_11 = value_15
                value_16 = value_11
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

_linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_279696_368104655b = False
def fn_t2p_rt_core_ts_jsIsFiniteFunction_279696_368104655b(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsFiniteFunction_279696_368104655b"
    global _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_279696_368104655b, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_279696_368104655b:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_279696_368104655b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_isFiniteCache_12760____49ec4e566d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("isFinite")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_f3e69b8f1871.fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_isFiniteCall_278773____49a5376b04), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_isFiniteCache_12760____49ec4e566d.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_isFiniteCache_12760____49ec4e566d.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_core_ts_isFiniteCache_12760____49ec4e566d.get()
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[0].append(value_11)
                return value_11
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

def fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512 = False
def fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512(state, local_t2p_l3080_6973538dc5_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512"
    global _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512 = True
    with state._heap.frame(state, (local_t2p_l3080_6973538dc5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3081_1a27c7a923_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l3081_1a27c7a923_1
                            value_4 = state.global_t2p_rt_core_ts_realmEntryChecks_288944___9aa341e7b8.get()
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
                                value_11 = state.global_t2p_rt_core_ts_realmEntryChecks_288944___9aa341e7b8.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l3081_1a27c7a923_1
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
                                value_17 = local_t2p_l3080_6973538dc5_0.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_16.invoke(value_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l3081_1a27c7a923_1
                                value_20 = value_19 + 1.0
                                local_t2p_l3081_1a27c7a923_1 = value_20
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_292669____8ad7f70abf = False
def fn_t2p_rt_core_ts_t2p_top_292669____8ad7f70abf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292669____8ad7f70abf"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292669____8ad7f70abf, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292669____8ad7f70abf:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_292669____8ad7f70abf = True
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
                value_3 = _Cell("Object.prototype")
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

def fn_t2p_rt_core_ts_t2p_static_fn_66171____1afac1e49c(state, local_t2p_l3090_17efc0000e_0, local_t2p_l3091_0ba2c82943_1, local_t2p_l3092_494ca6ec88_2, local_t2p_l3093_cf4d473430_3, local_t2p_l3094_66de9611a2_4):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_66171____1afac1e49c"
    with state._heap.frame(state, (local_t2p_l3090_17efc0000e_0, local_t2p_l3091_0ba2c82943_1, local_t2p_l3092_494ca6ec88_2, local_t2p_l3093_cf4d473430_3, local_t2p_l3094_66de9611a2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3090_17efc0000e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3091_0ba2c82943_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3093_cf4d473430_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3094_66de9611a2_4.get()
                _stmt_stack[-1].append(value_11)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_12 = value_6.invoke(value_8, value_10, value_11)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_booleanGlobalCache_12552__92c0b7a718 = False
def fn_t2p_rt_core_ts_booleanGlobalCache_12552__92c0b7a718(state):
    "Generated function: fn_t2p_rt_core_ts_booleanGlobalCache_12552__92c0b7a718"
    global _linked_fn_t2p_rt_core_ts_booleanGlobalCache_12552__92c0b7a718, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanGlobalCache_12552__92c0b7a718:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanGlobalCache_12552__92c0b7a718 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_18_1542e7ca66 = False
def fn_t2p_rt_core_ts_jsObjectToStringMethod_18_1542e7ca66(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectToStringMethod_18_1542e7ca66"
    global _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_18_1542e7ca66, unit_8bbb157562b1, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_18_1542e7ca66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_18_1542e7ca66 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("toString")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(0.0)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_3()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectToStringBuiltin_154_666546986f), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_1, value_2, value_5)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_184556_done___ini_b62af8682a = False
def fn_t2p_rt_core_ts_t2p_top_184556_done___ini_b62af8682a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184556_done___ini_b62af8682a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184556_done___ini_b62af8682a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184556_done___ini_b62af8682a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_184556_done___ini_b62af8682a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_184556____b2a8755898(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184868_done___ini_9ce1f63576 = False
def fn_t2p_rt_core_ts_t2p_top_184868_done___ini_9ce1f63576(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184868_done___ini_9ce1f63576"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184868_done___ini_9ce1f63576, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184868_done___ini_9ce1f63576:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_184868_done___ini_9ce1f63576 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_184868____891e5d01a9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187369_done___ini_7a56a57d40 = False
def fn_t2p_rt_core_ts_t2p_top_187369_done___ini_7a56a57d40(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187369_done___ini_7a56a57d40"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187369_done___ini_7a56a57d40, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187369_done___ini_7a56a57d40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_187369_done___ini_7a56a57d40 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_187369____97b1120ea2(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187866_done___ini_f9f2ad9621 = False
def fn_t2p_rt_core_ts_t2p_top_187866_done___ini_f9f2ad9621(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187866_done___ini_f9f2ad9621"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187866_done___ini_f9f2ad9621, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187866_done___ini_f9f2ad9621:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_187866_done___ini_f9f2ad9621 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_187866____a9ffb77b85(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bcc4d4028e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bcc4d4028e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bcc4d4028e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bcc4d4028e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bcc4d4028e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bcc4d4028e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_errorClassCache_11889___i_809abc5e6e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_42ec2c6bf0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_42ec2c6bf0(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_42ec2c6bf0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_42ec2c6bf0, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_42ec2c6bf0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_42ec2c6bf0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nextSymbolHash_13654___in_8e6fc1e872(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ba41b6752 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ba41b6752(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ba41b6752"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ba41b6752, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ba41b6752:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ba41b6752 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_184765_done___ini_2a4a663568(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c319f31a28 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c319f31a28(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c319f31a28"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c319f31a28, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c319f31a28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c319f31a28 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_185666_done___ini_1a511bf6bc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd9b5239f3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd9b5239f3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd9b5239f3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd9b5239f3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd9b5239f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fd9b5239f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_186964_done___ini_db9cd94ac0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9899fa3cb2 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9899fa3cb2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9899fa3cb2"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9899fa3cb2, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9899fa3cb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9899fa3cb2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_187015_done___ini_0b17543a8b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d96517c30 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d96517c30(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d96517c30"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d96517c30, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d96517c30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d96517c30 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_187577_done___ini_a406f9a7d3(state)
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
