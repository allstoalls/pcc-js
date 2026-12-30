# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356637333734363136653634363137323634356636373663366636323631366337333566373437335f733439366537343635363736353732353636393635373735663333333333373336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_buffer_d0ca8c2ac0(self):
        return self._cell(0)

    @property
    def _slot_bytes_277089d91c(self):
        return self._cell(1)

    @property
    def _slot_start_cced28c6dc(self):
        return self._cell(2)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(3)

_linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898 = False
def fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, local_t2p_l15036_1c89f53efa_0):
    "Generated function: fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898"
    global _linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898, unit_10a897eda7c4, unit_276a81d31fb4, unit_2b275afe69b9, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5229676a188f, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9740c4ec9700, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_be57b8cdc201, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e5eebd9d5d41, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_f957848ece40
    if not _linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_4 as unit_2b275afe69b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import uri_component_4e42414345 as unit_9740c4ec9700
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_be0a698d8c as unit_e5eebd9d5d41
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import dynamic_scope_5ca393ba81 as unit_f957848ece40
        _linked_fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898 = True
    with state._heap.frame(state, (local_t2p_l15036_1c89f53efa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l15036_1c89f53efa_0.get()
                value_3 = value_2 == "encodeURIComponent"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l15036_1c89f53efa_0.get()
                value_6 = value_5 == "decodeURIComponent"
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_9740c4ec9700.fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab(state)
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
                value_8 = local_t2p_l15036_1c89f53efa_0.get()
                value_9 = value_8 == "URIError"
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l15036_1c89f53efa_0.get()
                value_12 = value_11 == "WeakMap"
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state)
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
                value_14 = local_t2p_l15036_1c89f53efa_0.get()
                value_15 = value_14 == "WeakSet"
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11(state)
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
                value_17 = local_t2p_l15036_1c89f53efa_0.get()
                value_18 = value_17 == "Symbol"
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66(state)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l15036_1c89f53efa_0.get()
                value_21 = value_20 == "Reflect"
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641(state)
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
                value_23 = local_t2p_l15036_1c89f53efa_0.get()
                value_24 = value_23 == "eval"
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = unit_f957848ece40.fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054(state)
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
                value_26 = local_t2p_l15036_1c89f53efa_0.get()
                value_27 = value_26 == "Function"
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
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
                value_29 = local_t2p_l15036_1c89f53efa_0.get()
                value_30 = value_29 == "ReferenceError"
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3(state)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l15036_1c89f53efa_0.get()
                value_33 = value_32 == "SuppressedError"
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l15036_1c89f53efa_0.get()
                value_36 = value_35 == "Error"
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l15036_1c89f53efa_0.get()
                value_39 = value_38 == "TypeError"
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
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
                value_41 = local_t2p_l15036_1c89f53efa_0.get()
                value_42 = value_41 == "RangeError"
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_43)
                        _roots.operands[0].append(value_43)
                        return value_43
                    except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l15036_1c89f53efa_0.get()
                value_45 = value_44 == "SyntaxError"
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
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
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l15036_1c89f53efa_0.get()
                value_48 = value_47 == "Map"
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l15036_1c89f53efa_0.get()
                value_51 = value_50 == "Set"
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetClass_314148____202b591e49(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l15036_1c89f53efa_0.get()
                value_54 = value_53 == "Object"
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                        _stmt_stack[-1].append(value_55)
                        _roots.operands[0].append(value_55)
                        return value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l15036_1c89f53efa_0.get()
                value_57 = value_56 == "Array"
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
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
                value_59 = local_t2p_l15036_1c89f53efa_0.get()
                value_60 = value_59 == "Math"
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b(state)
                        _stmt_stack[-1].append(value_61)
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l15036_1c89f53efa_0.get()
                value_63 = value_62 == "Number"
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4(state)
                        _stmt_stack[-1].append(value_64)
                        _roots.operands[0].append(value_64)
                        return value_64
                    except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l15036_1c89f53efa_0.get()
                value_66 = value_65 == "String"
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l15036_1c89f53efa_0.get()
                value_69 = value_68 == "Boolean"
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsBooleanGlobal_136293____016c8ccad6(state)
                        _stmt_stack[-1].append(value_70)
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
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l15036_1c89f53efa_0.get()
                value_72 = value_71 == "Date"
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = unit_e5eebd9d5d41.fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070(state)
                        _stmt_stack[-1].append(value_73)
                        _roots.operands[0].append(value_73)
                        return value_73
                    except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l15036_1c89f53efa_0.get()
                value_75 = value_74 == "Intl"
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_76 = unit_2b275afe69b9.fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28(state)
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
                value_77 = local_t2p_l15036_1c89f53efa_0.get()
                value_78 = value_77 == "Proxy"
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0(state)
                        _stmt_stack[-1].append(value_79)
                        _roots.operands[0].append(value_79)
                        return value_79
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l15036_1c89f53efa_0.get()
                value_81 = value_80 == "JSON"
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d(state)
                        _stmt_stack[-1].append(value_82)
                        _roots.operands[0].append(value_82)
                        return value_82
                    except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l15036_1c89f53efa_0.get()
                value_84 = value_83 == "RegExp"
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_85 = unit_5229676a188f.fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe(state)
                        _stmt_stack[-1].append(value_85)
                        _roots.operands[0].append(value_85)
                        return value_85
                    except (_Return, _Thrown) as _stmt_error:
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
                value_86 = local_t2p_l15036_1c89f53efa_0.get()
                value_87 = value_86 == "Promise"
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
                        _stmt_stack[-1].append(value_88)
                        _roots.operands[0].append(value_88)
                        return value_88
                    except (_Return, _Thrown) as _stmt_error:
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
                value_89 = local_t2p_l15036_1c89f53efa_0.get()
                value_90 = value_89 == "AggregateError"
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551(state)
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
                value_92 = local_t2p_l15036_1c89f53efa_0.get()
                value_93 = value_92 == "BigInt"
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565(state)
                        _stmt_stack[-1].append(value_94)
                        _roots.operands[0].append(value_94)
                        return value_94
                    except (_Return, _Thrown) as _stmt_error:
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
                value_95 = local_t2p_l15036_1c89f53efa_0.get()
                value_96 = value_95 == "WeakRef"
                if value_96:
                    _stmt_stack.append([])
                    try:
                        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887(state)
                        _stmt_stack[-1].append(value_97)
                        _roots.operands[0].append(value_97)
                        return value_97
                    except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l15036_1c89f53efa_0.get()
                value_99 = value_98 == "parseInt"
                if value_99:
                    _stmt_stack.append([])
                    try:
                        value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85(state)
                        _stmt_stack[-1].append(value_100)
                        _roots.operands[0].append(value_100)
                        return value_100
                    except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l15036_1c89f53efa_0.get()
                value_102 = value_101 == "parseFloat"
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b(state)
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
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l15036_1c89f53efa_0.get()
                value_105 = value_104 == "isNaN"
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212(state)
                        _stmt_stack[-1].append(value_106)
                        _roots.operands[0].append(value_106)
                        return value_106
                    except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l15036_1c89f53efa_0.get()
                value_108 = value_107 == "isFinite"
                if value_108:
                    _stmt_stack.append([])
                    try:
                        value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387(state)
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
            _stmt_stack.append([])
            try:
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_110)
                state._heap.poll()
                _roots.operands[0].append(value_110)
                return value_110
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f = False
def fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f(state):
    "Generated function: fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f"
    global _linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_standard_globals_ts_jsIntegerData_e1c76db02f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l15037_a00842c908_1 = value_1
                _roots.scopes[-1].append(local_t2p_l15037_a00842c908_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("DataView.prototype")
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = [_Cell(item) for item in ("getBigInt64", "getBigUint64", "getFloat16", "getFloat32", "getFloat64", "setBigInt64", "setBigUint64", "setFloat16", "setFloat32", "setFloat64",)]
                        value_9 = _Vector(value_8, 10)
                        local_t2p_l15038_1dfe5a8811_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l15038_1dfe5a8811_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_6, value_7, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l15039_7d4944f08f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l15039_7d4944f08f_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                def value_16():
                    def invoke(argument0):
                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785), (state, ))
                value_17 = _roots.keep(value_16())
                local_t2p_l15040_5ec7f8cd3d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l15040_5ec7f8cd3d_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("DataView")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_21()
                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l15037_a00842c908_1
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l15040_5ec7f8cd3d_17
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = value_31.clone() if value_31 is not None else None
                        value_33 = _Cell(value_32)
                        return value_28(value_30, value_33)
                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca), (state, capture0, capture1,))
                value_34 = _roots.keep(value_28(value_25, value_27))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("function DataView() { [native code] }")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_19, value_20, value_23, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l15041_f854bd6d76_37 = value_37
                _roots.scopes[-1].append(local_t2p_l15041_f854bd6d76_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l15041_f854bd6d76_37
                value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                value_41 = value_40 != 7
                value_42 = value_41
                if not value_41:
                    value_43 = local_t2p_l15039_7d4944f08f_14
                    value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                    value_45 = value_44 != 7
                    value_42 = value_45
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_46 = _Cell("t2p: missing DataView prototype")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l15041_f854bd6d76_37
                if value_48.tag != 7:
                    raise PortableFault(1, None)
                value_49 = value_48._read(0)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("prototype")
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l15039_7d4944f08f_14
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(False)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_50, value_51, value_54, value_55, value_56, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l15039_7d4944f08f_14
                if value_59.tag != 7:
                    raise PortableFault(1, None)
                value_60 = value_59._read(0)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("constructor")
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l15041_f854bd6d76_37
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_61, value_62, value_65, value_66, value_67, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l15039_7d4944f08f_14
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell("toStringTag")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("toPrimitive")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _roots.keep(_Vector([value_75, value_78], 2))
                        local_t2p_l15042_a05c1e3ce1_79 = _roots.bind(_Cell(value_79))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l15042_a05c1e3ce1_79)
                    value_82 = value_81
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_72, value_83)
                _stmt_stack[-1].append(value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l15039_7d4944f08f_14
                if value_85.tag != 7:
                    raise PortableFault(1, None)
                value_86 = value_85._read(0)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_88)
                value_89 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = "DataView"
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                _stmt_stack[-1].append(value_92)
                state._heap.poll()
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(False)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(False)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_87, value_90, value_93, value_94, value_95, value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l15037_a00842c908_1
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                def value_100(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_101 = capture0.get()
                        value_102 = _Cell(value_101)
                        return value_100(value_102)
                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17), (state, capture0,))
                value_103 = _roots.keep(value_100(value_99))
                local_t2p_l15043_a1dddcf916_103 = value_103
                _roots.scopes[-1].append(local_t2p_l15043_a1dddcf916_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_105 = _Cell("buffer")
                        value_106 = _Cell("byteOffset")
                        value_107 = _Cell("byteLength")
                        value_108 = _Vector([value_105, value_106, value_107], 3)
                        local_t2p_l15044_cfd8ceb4f3_108 = _roots.bind(_Cell(value_108))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = _roots.keep(local_t2p_l15044_cfd8ceb4f3_108)
                    value_111 = value_110
                local_t2p_l15045_b6af5b3bc6_111 = value_111
                _roots.scopes[-1].append(local_t2p_l15045_b6af5b3bc6_111)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l15046_622b54ba41_112 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_114 = local_t2p_l15046_622b54ba41_112
                            value_115 = local_t2p_l15045_b6af5b3bc6_111
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_117 = len(value_116.cells)
                            value_118 = int(value_117) & ((1 << 64) - 1)
                            value_119 = float(value_118)
                            value_120 = value_114 < value_119
                            value_121 = value_120
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_121:
                            break
                        try:
                            try:
                                value_122 = local_t2p_l15045_b6af5b3bc6_111
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122.get()
                                value_124 = local_t2p_l15046_622b54ba41_112
                                value_125 = value_124
                                if math.isnan(value_125):
                                    value_125 = 0
                                elif math.isinf(value_125):
                                    value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                                else:
                                    value_125 = int(value_125)
                                value_126 = int(value_125) & ((1 << 64) - 1)
                                if value_126 < 0 or value_126 >= len(value_123.cells):
                                    raise PortableFault(1, None)
                                value_127 = value_123.cells[value_126].get()
                                local_t2p_l15047_f6cf393d02_127 = value_127
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_129 = local_t2p_l15039_7d4944f08f_14
                                if value_129.tag != 7:
                                    raise PortableFault(1, None)
                                value_130 = value_129._read(0)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = local_t2p_l15047_f6cf393d02_127
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = local_t2p_l15047_f6cf393d02_127
                                value_135 = "get " + value_134
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(0.0)
                                _stmt_stack[-1].append(value_137)
                                value_138 = local_t2p_l15043_a1dddcf916_103
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l15047_f6cf393d02_127
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                def value_142(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_143 = capture0.get()
                                        value_144 = value_143.clone() if value_143 is not None else None
                                        value_145 = _Cell(value_144)
                                        value_146 = capture1.get()
                                        value_147 = _Cell(value_146)
                                        return value_142(value_145, value_147)
                                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e), (state, capture0, capture1,))
                                value_148 = _roots.keep(value_142(value_139, value_141))
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_136, value_137, value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_152)
                                state._heap.poll()
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(False)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_131, value_133, value_151, value_153, value_154)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_156 = local_t2p_l15046_622b54ba41_112
                                value_157 = value_156 + 1.0
                                local_t2p_l15046_622b54ba41_112 = value_157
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
                    local_t2p_l15048_3c0a300b8f_157 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_159 = local_t2p_l15048_3c0a300b8f_157
                            value_160 = value_159 < 12.0
                            value_161 = value_160
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_161:
                            break
                        try:
                            try:
                                value_162 = local_t2p_l15048_3c0a300b8f_157
                                value_163 = value_162 >= 6.0
                                local_t2p_l15049_c72098aa8a_163 = value_163
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_165 = local_t2p_l15048_3c0a300b8f_157
                                if 6.0 == 0.0:
                                    value_166 = float('nan')
                                else:
                                    try:
                                        value_166 = math.fmod(value_165, 6.0)
                                    except ValueError:
                                        value_166 = float('nan')
                                value_167 = value_166 >= 3.0
                                local_t2p_l15050_75782d92c6_167 = value_167
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_169 = local_t2p_l15048_3c0a300b8f_157
                                if 3.0 == 0.0:
                                    value_170 = float('nan')
                                else:
                                    try:
                                        value_170 = math.fmod(value_169, 3.0)
                                    except ValueError:
                                        value_170 = float('nan')
                                value_171 = value_170 == 0.0
                                if value_171:
                                    value_172 = 1.0
                                else:
                                    value_173 = local_t2p_l15048_3c0a300b8f_157
                                    if 3.0 == 0.0:
                                        value_174 = float('nan')
                                    else:
                                        try:
                                            value_174 = math.fmod(value_173, 3.0)
                                        except ValueError:
                                            value_174 = float('nan')
                                    value_175 = value_174 == 1.0
                                    if value_175:
                                        value_176 = 2.0
                                    else:
                                        value_176 = 4.0
                                    value_172 = value_176
                                local_t2p_l15051_b429dd3de5_176 = value_172
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_178 = local_t2p_l15049_c72098aa8a_163
                                if value_178:
                                    value_179 = "set"
                                else:
                                    value_179 = "get"
                                value_180 = local_t2p_l15050_75782d92c6_167
                                if value_180:
                                    value_181 = "Int"
                                else:
                                    value_181 = "Uint"
                                value_182 = value_179 + value_181
                                value_183 = local_t2p_l15051_b429dd3de5_176
                                value_184 = value_183 == 1.0
                                if value_184:
                                    value_185 = "8"
                                else:
                                    value_186 = local_t2p_l15051_b429dd3de5_176
                                    value_187 = value_186 == 2.0
                                    if value_187:
                                        value_188 = "16"
                                    else:
                                        value_188 = "32"
                                    value_185 = value_188
                                value_189 = value_182 + value_185
                                local_t2p_l15052_f1464aa710_189 = value_189
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_191 = local_t2p_l15039_7d4944f08f_14
                                if value_191.tag != 7:
                                    raise PortableFault(1, None)
                                value_192 = value_191._read(0)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = local_t2p_l15052_f1464aa710_189
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = local_t2p_l15052_f1464aa710_189
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = local_t2p_l15049_c72098aa8a_163
                                if value_198:
                                    value_199 = 2.0
                                else:
                                    value_199 = 1.0
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = local_t2p_l15040_5ec7f8cd3d_17
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = local_t2p_l15043_a1dddcf916_103
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l15049_c72098aa8a_163
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = local_t2p_l15050_75782d92c6_167
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = local_t2p_l15051_b429dd3de5_176
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = local_t2p_l15052_f1464aa710_189
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                def value_213(capture0, capture1, capture2, capture3, capture4, capture5):
                                    def invoke(argument6, argument7):
                                        return fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                    def clone():
                                        value_214 = capture0.get()
                                        value_215 = value_214.clone() if value_214 is not None else None
                                        value_216 = _Cell(value_215)
                                        value_217 = capture1.get()
                                        value_218 = value_217.clone() if value_217 is not None else None
                                        value_219 = _Cell(value_218)
                                        value_220 = capture2.get()
                                        value_221 = _Cell(value_220)
                                        value_222 = capture3.get()
                                        value_223 = _Cell(value_222)
                                        value_224 = capture4.get()
                                        value_225 = _Cell(value_224)
                                        value_226 = capture5.get()
                                        value_227 = _Cell(value_226)
                                        return value_213(value_216, value_219, value_221, value_223, value_225, value_227)
                                    return _Function(fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c, invoke, clone, state._function_code(fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                value_228 = _roots.keep(value_213(value_202, value_204, value_206, value_208, value_210, value_212))
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_197, value_200, value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell(False)
                                _stmt_stack[-1].append(value_232)
                                value_233 = _Cell(True)
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(True)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_193, value_195, value_231, value_232, value_233, value_234)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_236 = local_t2p_l15048_3c0a300b8f_157
                                value_237 = value_236 + 1.0
                                local_t2p_l15048_3c0a300b8f_157 = value_237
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
                value_238 = local_t2p_l15041_f854bd6d76_37
                value_239 = _storage._copy_722c8d56560652(value_238, False)
                _roots.operands[0].append(value_239)
                return value_239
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

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785 = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785(state, local_t2p_l15053_62746d5034_0):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785"
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_37c942c785 = True
    with state._heap.frame(state, (local_t2p_l15053_62746d5034_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l15053_62746d5034_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_7)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7 = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7(state, local_t2p_l15054_495a3f553e_0, local_t2p_l15055_e6b93365fd_1):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7"
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_018e926cb7 = True
    with state._heap.frame(state, (local_t2p_l15054_495a3f553e_0, local_t2p_l15055_e6b93365fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor DataView requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca(state, local_t2p_l15056_6491653779_0, local_t2p_l15057_8b05455928_1, local_t2p_l15058_c4ab44895f_2, local_t2p_l15059_70705d8d49_3):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca"
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_553cdc99ca = True
    with state._heap.frame(state, (local_t2p_l15056_6491653779_0, local_t2p_l15057_8b05455928_1, local_t2p_l15058_c4ab44895f_2, local_t2p_l15059_70705d8d49_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l15058_c4ab44895f_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: missing DataView receiver")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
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
                value_10 = local_t2p_l15059_70705d8d49_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l15060_c443c56b37_13 = value_13
                _roots.scopes[-1].append(local_t2p_l15060_c443c56b37_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l15060_c443c56b37_13
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 != 7
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l15060_c443c56b37_13
                    if value_19.tag != 7:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(0)
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._read_tag_bd2038ed2e069f(value_22, _roots.operands[-1])
                    value_24 = value_23 != 34
                    value_18 = value_24
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("First argument to DataView constructor must be an ArrayBuffer")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l15060_c443c56b37_13
                if value_27.tag != 7:
                    raise PortableFault(1, None)
                value_28 = value_27._read(0)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[6].get() if value_29._addressed & (1 << 6) else value_29._fields[6])
                if value_30.tag != 34:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                local_t2p_l15061_ed45bc9cec_33 = value_33
                _roots.scopes[-1].append(local_t2p_l15061_ed45bc9cec_33)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l15059_70705d8d49_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(1.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_39)
                local_t2p_l15062_7240d6b5ad_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l15062_7240d6b5ad_40
                value_43 = value_42 < 0.0
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l15062_7240d6b5ad_40
                    value_46 = local_t2p_l15061_ed45bc9cec_33
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = len(value_47.cells)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = float(value_49)
                    value_51 = value_45 > value_50
                    value_44 = value_51
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l15057_8b05455928_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l15062_7240d6b5ad_40
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        state._heap.poll()
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_56)
                        value_58 = "Start offset " + value_57
                        value_59 = value_58 + " is outside the bounds of the buffer"
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_60 = value_52.invoke(value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l15059_70705d8d49_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(2.0)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l15063_a85d582079_64 = value_64
                _roots.scopes[-1].append(local_t2p_l15063_a85d582079_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l15063_a85d582079_64
                value_67 = _storage._read_tag_722c8d56560652(value_66, _roots.operands[-1])
                value_68 = value_67 == 0
                if value_68:
                    value_70 = local_t2p_l15061_ed45bc9cec_33
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = len(value_71.cells)
                    value_73 = int(value_72) & ((1 << 64) - 1)
                    value_74 = float(value_73)
                    value_75 = local_t2p_l15062_7240d6b5ad_40
                    value_76 = value_74 - value_75
                    value_69 = value_76
                else:
                    value_77 = local_t2p_l15063_a85d582079_64
                    value_78 = _storage._copy_722c8d56560652(value_77, False)
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_79)
                    value_69 = value_80
                local_t2p_l15064_f2a3058ee5_80 = value_69
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l15064_f2a3058ee5_80
                value_83 = value_82 < 0.0
                value_84 = value_83
                if not value_83:
                    value_85 = local_t2p_l15064_f2a3058ee5_80
                    value_86 = local_t2p_l15061_ed45bc9cec_33
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    _stmt_stack[-1].append(value_87)
                    value_88 = len(value_87.cells)
                    value_89 = int(value_88) & ((1 << 64) - 1)
                    value_90 = float(value_89)
                    value_91 = local_t2p_l15062_7240d6b5ad_40
                    value_92 = value_90 - value_91
                    value_93 = value_85 > value_92
                    value_84 = value_93
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l15057_8b05455928_1.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l15064_f2a3058ee5_80
                        value_96 = value_95
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        state._heap.poll()
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_98)
                        value_100 = "Invalid DataView length " + value_99
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_101 = value_94.invoke(value_100)
                        _stmt_stack[-1].append(value_101)
                        _roots.operands[0].append(value_101)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_102 = local_t2p_l15060_c443c56b37_13
                                value_103 = _storage._copy_722c8d56560652(value_102, False)
                                value_104 = local_t2p_l15061_ed45bc9cec_33
                                value_105 = local_t2p_l15062_7240d6b5ad_40
                                value_106 = local_t2p_l15064_f2a3058ee5_80
                                value_107 = Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(value_103, value_104, value_105, value_106)
                                local_t2p_l15065_01b5c58930_107 = _roots.bind(_Cell(value_107))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_109 = _roots.keep(local_t2p_l15065_01b5c58930_107)
                            value_110 = value_109
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _roots.keep(_Vector([value_111], 1))
                        local_t2p_l15066_54fdac42e5_112 = _roots.bind(_Cell(value_112))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = _roots.keep(local_t2p_l15066_54fdac42e5_112)
                    value_115 = value_114
                local_t2p_l15067_c38fef5de7_115 = value_115
                _roots.scopes[-1].append(local_t2p_l15067_c38fef5de7_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_117 = local_t2p_l15056_6491653779_0.get()
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l15058_c4ab44895f_2.get()
                _stmt_stack[-1].append(value_118)
                if value_118.tag != 7:
                    raise PortableFault(1, None)
                value_119 = value_118._read(0)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l15067_c38fef5de7_115
                if not isinstance(value_117, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_117.check(state._heap, value_119, 1, "t2p: invalid weak-table handle")
                value_117.set_entry(value_119, value_120)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_121)
                state._heap.poll()
                _roots.operands[0].append(value_121)
                return value_121
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17 = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17(state, local_t2p_l15068_75e6879e50_0, local_t2p_l15069_760d4b9264_1, local_t2p_l15070_ea0a71810d_2):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17"
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_66591e3c17 = True
    with state._heap.frame(state, (local_t2p_l15068_75e6879e50_0, local_t2p_l15069_760d4b9264_1, local_t2p_l15070_ea0a71810d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l15071_44cbb2dd0e_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l15071_44cbb2dd0e_4)
                    value_7 = value_6
                local_t2p_l15072_59d47c5724_7 = value_7
                _roots.scopes[-1].append(local_t2p_l15072_59d47c5724_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l15069_760d4b9264_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 7
                if value_11:
                    value_13 = local_t2p_l15068_75e6879e50_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l15069_760d4b9264_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14.tag != 7:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l15072_59d47c5724_7
                    if not isinstance(value_13, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
                    value_17 = _roots.keep(value_13.entries.get(id(value_15)))
                    if value_17 is None:
                        value_18 = value_16
                    else:
                        value_18 = value_17[1]
                    value_19 = _roots.keep(value_18)
                    value_12 = value_19
                else:
                    value_20 = local_t2p_l15072_59d47c5724_7
                    value_12 = value_20
                local_t2p_l15073_e5b50cca11_20 = value_12
                _roots.scopes[-1].append(local_t2p_l15073_e5b50cca11_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l15073_e5b50cca11_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_26 == 0.0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l15070_ea0a71810d_2.get()
                        value_29 = "Method DataView.prototype." + value_28
                        value_30 = value_29 + " called on incompatible receiver "
                        value_31 = local_t2p_l15069_760d4b9264_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                        value_33 = value_32 == 7
                        if value_33:
                            value_34 = "#<Object>"
                        else:
                            value_35 = local_t2p_l15069_760d4b9264_1.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_37)
                            value_34 = value_38
                        value_39 = value_30 + value_34
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_40)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l15073_e5b50cca11_20
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = 0.0
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_46 = value_43.cells[value_45].get()
                _roots.operands[0].append(value_46)
                return value_46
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

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e(state, local_t2p_l15074_bb3694e0b4_0, local_t2p_l15075_2da0ee1415_1, local_t2p_l15076_426ed3be5c_2, local_t2p_l15077_6283c4f2c3_3):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e"
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_3589969e2e = True
    with state._heap.frame(state, (local_t2p_l15074_bb3694e0b4_0, local_t2p_l15075_2da0ee1415_1, local_t2p_l15076_426ed3be5c_2, local_t2p_l15077_6283c4f2c3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l15074_bb3694e0b4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l15076_426ed3be5c_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l15075_2da0ee1415_1.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_9 = value_5.invoke(value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l15078_4bad728f23_9 = value_9
                _roots.scopes[-1].append(local_t2p_l15078_4bad728f23_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l15075_2da0ee1415_1.get()
                value_12 = value_11 == "buffer"
                if value_12:
                    value_14 = local_t2p_l15078_4bad728f23_9
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_13 = value_17
                else:
                    value_18 = local_t2p_l15075_2da0ee1415_1.get()
                    value_19 = value_18 == "byteOffset"
                    if value_19:
                        value_21 = local_t2p_l15078_4bad728f23_9
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                        value_20 = value_23
                    else:
                        value_24 = local_t2p_l15078_4bad728f23_9
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[3].get() if value_25._addressed & (1 << 3) else value_25._fields[3])
                        value_20 = value_26
                    value_27 = value_20
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                    _stmt_stack[-1].append(value_28)
                    state._heap.poll()
                    value_13 = value_28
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

_linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c = False
def fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c(state, local_t2p_l15079_75a6cdaf71_0, local_t2p_l15080_4ba1778f36_1, local_t2p_l15081_949dbd6ece_2, local_t2p_l15082_1e8816fb10_3, local_t2p_l15083_4477312fc4_4, local_t2p_l15084_b43a32394f_5, local_t2p_l15085_2178d7b8a1_6, local_t2p_l15086_ab416436d1_7):
    "Generated function: fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c"
    global _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_standard_globals_ts_t2p_static_fn_f1f1e4189c = True
    with state._heap.frame(state, (local_t2p_l15079_75a6cdaf71_0, local_t2p_l15080_4ba1778f36_1, local_t2p_l15081_949dbd6ece_2, local_t2p_l15082_1e8816fb10_3, local_t2p_l15083_4477312fc4_4, local_t2p_l15084_b43a32394f_5, local_t2p_l15085_2178d7b8a1_6, local_t2p_l15086_ab416436d1_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l15080_4ba1778f36_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l15085_2178d7b8a1_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l15084_b43a32394f_5.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_13 = value_9.invoke(value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l15087_ec7ac0aba0_13 = value_13
                _roots.scopes[-1].append(local_t2p_l15087_ec7ac0aba0_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l15086_ab416436d1_7.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_19)
                local_t2p_l15088_f6bf496a88_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l15089_0af2b1347b_21 = "Offset is outside the bounds of the DataView"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l15088_f6bf496a88_20
                value_24 = value_23 < 0.0
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l15088_f6bf496a88_20
                    value_27 = value_26 > 9007199254740991.0
                    value_25 = value_27
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l15079_75a6cdaf71_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l15089_0af2b1347b_21
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_30 = value_28.invoke(value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l15081_949dbd6ece_2.get()
                if value_31:
                    value_33 = local_t2p_l15086_ab416436d1_7.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(1.0)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_34, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_37)
                    value_32 = value_38
                else:
                    value_32 = 0.0
                local_t2p_l15090_3ec0563839_38 = value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l15086_ab416436d1_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l15081_949dbd6ece_2.get()
                if value_42:
                    value_43 = 2.0
                else:
                    value_43 = 1.0
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46)
                local_t2p_l15091_606351b221_47 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l15088_f6bf496a88_20
                value_50 = local_t2p_l15087_ec7ac0aba0_13
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                value_53 = local_t2p_l15083_4477312fc4_4.get()
                value_54 = value_52 - value_53
                value_55 = value_49 > value_54
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l15079_75a6cdaf71_0.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l15089_0af2b1347b_21
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_58 = value_56.invoke(value_57)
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
            try:
                local_t2p_l15092_944aea3923_58 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l15093_a40e8b73d3_59 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_61 = local_t2p_l15093_a40e8b73d3_59
                            value_62 = local_t2p_l15083_4477312fc4_4.get()
                            value_63 = value_61 < value_62
                            value_64 = value_63
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_64:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l15087_ec7ac0aba0_13
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                                value_68 = local_t2p_l15088_f6bf496a88_20
                                value_69 = value_67 + value_68
                                value_70 = local_t2p_l15091_606351b221_47
                                if value_70:
                                    value_72 = local_t2p_l15093_a40e8b73d3_59
                                    value_71 = value_72
                                else:
                                    value_73 = local_t2p_l15083_4477312fc4_4.get()
                                    value_74 = value_73 - 1.0
                                    value_75 = local_t2p_l15093_a40e8b73d3_59
                                    value_76 = value_74 - value_75
                                    value_71 = value_76
                                value_77 = value_69 + value_71
                                local_t2p_l15094_522c634b4d_77 = value_77
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_79 = local_t2p_l15081_949dbd6ece_2.get()
                                if value_79:
                                    try:
                                        value_80 = local_t2p_l15090_3ec0563839_38
                                        if 256.0 == 0.0:
                                            value_81 = float('nan')
                                        else:
                                            try:
                                                value_81 = math.fmod(value_80, 256.0)
                                            except ValueError:
                                                value_81 = float('nan')
                                        local_t2p_l15095_c538a5ae3e_81 = value_81
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_83 = None
                                        try:
                                            value_85 = local_t2p_l15087_ec7ac0aba0_13
                                            if value_85 is None:
                                                raise PortableFault(1, None)
                                            value_86 = value_85.get()
                                            value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                                            if value_87 is None:
                                                raise PortableFault(1, None)
                                            value_88 = value_87.get()
                                            value_84 = value_88
                                        except PortableFault as value_89:
                                            value_83 = value_89
                                            value_84 = None
                                        value_90 = local_t2p_l15094_522c634b4d_77
                                        value_91 = value_90
                                        if math.isnan(value_91):
                                            value_91 = 0
                                        elif math.isinf(value_91):
                                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                        else:
                                            value_91 = int(value_91)
                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                        value_93 = local_t2p_l15095_c538a5ae3e_81
                                        if value_83 is not None:
                                            raise value_83
                                        if value_92 < 0 or value_92 >= len(value_84.cells):
                                            raise PortableFault(1, None)
                                        value_84.cells[value_92].value = value_93
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_94 = local_t2p_l15090_3ec0563839_38
                                        value_95 = local_t2p_l15095_c538a5ae3e_81
                                        value_96 = value_94 - value_95
                                        if 256.0 == 0.0:
                                            value_97 = float('nan') if value_96 == 0.0 or math.isnan(value_96) else math.copysign(float('inf'), value_96 * math.copysign(1.0, 256.0))
                                        else:
                                            value_97 = value_96 / 256.0
                                        local_t2p_l15090_3ec0563839_38 = value_97
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    try:
                                        value_98 = local_t2p_l15090_3ec0563839_38
                                        value_99 = local_t2p_l15087_ec7ac0aba0_13
                                        if value_99 is None:
                                            raise PortableFault(1, None)
                                        value_100 = value_99.get()
                                        value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        value_103 = local_t2p_l15094_522c634b4d_77
                                        value_104 = value_103
                                        if math.isnan(value_104):
                                            value_104 = 0
                                        elif math.isinf(value_104):
                                            value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                        else:
                                            value_104 = int(value_104)
                                        value_105 = int(value_104) & ((1 << 64) - 1)
                                        if value_105 < 0 or value_105 >= len(value_102.cells):
                                            raise PortableFault(1, None)
                                        value_106 = value_102.cells[value_105].get()
                                        value_107 = local_t2p_l15092_944aea3923_58
                                        value_108 = value_106 * value_107
                                        value_109 = value_98 + value_108
                                        local_t2p_l15090_3ec0563839_38 = value_109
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
                            try:
                                value_110 = local_t2p_l15092_944aea3923_58
                                value_111 = value_110 * 256.0
                                local_t2p_l15092_944aea3923_58 = value_111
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
                                value_112 = local_t2p_l15093_a40e8b73d3_59
                                value_113 = value_112 + 1.0
                                local_t2p_l15093_a40e8b73d3_59 = value_113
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
                value_114 = local_t2p_l15081_949dbd6ece_2.get()
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_115)
                        state._heap.poll()
                        _roots.operands[0].append(value_115)
                        return value_115
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l15082_1e8816fb10_3.get()
                value_117 = value_116
                if value_116:
                    value_118 = local_t2p_l15090_3ec0563839_38
                    value_119 = local_t2p_l15092_944aea3923_58
                    if 2.0 == 0.0:
                        value_120 = float('nan') if value_119 == 0.0 or math.isnan(value_119) else math.copysign(float('inf'), value_119 * math.copysign(1.0, 2.0))
                    else:
                        value_120 = value_119 / 2.0
                    value_121 = value_118 >= value_120
                    value_117 = value_121
                if value_117:
                    value_123 = local_t2p_l15090_3ec0563839_38
                    value_124 = local_t2p_l15092_944aea3923_58
                    value_125 = value_123 - value_124
                    value_122 = value_125
                else:
                    value_126 = local_t2p_l15090_3ec0563839_38
                    value_122 = value_126
                value_127 = value_122
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_127,))
                _stmt_stack[-1].append(value_128)
                state._heap.poll()
                _roots.operands[0].append(value_128)
                return value_128
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
