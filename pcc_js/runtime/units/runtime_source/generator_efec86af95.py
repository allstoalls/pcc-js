# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663637363536653635373236313734366637323566373437335f73343736353665363537323631373436663732353337343631373436353566333733363332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11]
        self._addressed = 0

    @property
    def _slot_frames_594cfd2607(self):
        return self._cell(0)

    @property
    def _slot_started_03494afd42(self):
        return self._cell(1)

    @property
    def _slot_running_c071cf5f5e(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

    @property
    def _slot_thrown_3c259ed3de(self):
        return self._cell(4)

    @property
    def _slot_result_f6a214f7a5(self):
        return self._cell(5)

    @property
    def _slot_delegating_a45a704128(self):
        return self._cell(6)

    @property
    def _slot_delegateIterator_c362bda7a6(self):
        return self._cell(7)

    @property
    def _slot_delegateNext_583787be53(self):
        return self._cell(8)

    @property
    def _slot_delegateContinue_d1797dbf1c(self):
        return self._cell(9)

    @property
    def _slot_delegated_cb04073e57(self):
        return self._cell(10)

    @property
    def _slot_delegateResult_bd32566b07(self):
        return self._cell(11)

_linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52 = False
def fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52(state, local_t2p_l29703_a55dfd28a9_0) -> None:
    "Generated function: fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52"
    global _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52 = True
    with state._heap.frame(state, (local_t2p_l29703_a55dfd28a9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: a generator delegation has no continuation")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6 = False
def fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state):
    "Generated function: fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6"
    global _linked_fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = _Vector([], 0)
                                local_t2p_l29704_30cf206254_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l29704_30cf206254_1)
                            value_4 = value_3
                        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_5)
                        state._heap.poll()
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_6)
                        state._heap.poll()
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_7)
                        state._heap.poll()
                        def value_8():
                            def invoke(argument0):
                                return fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52(state, _Cell(argument0))
                            def clone():
                                return value_8()
                            return _Function(fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52), (state, ))
                        value_9 = _roots.keep(value_8())
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_10)
                        state._heap.poll()
                        value_11 = _roots.keep(Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(value_4, False, False, False, False, value_5, False, value_6, value_7, value_9, False, value_10))
                        local_t2p_l29705_be927f2aa6_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l29705_be927f2aa6_11)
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

_linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a = False
def fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, local_t2p_l29706_3023b63bc7_0, local_t2p_l29707_6352b85df1_1):
    "Generated function: fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a"
    global _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a = True
    with state._heap.frame(state, (local_t2p_l29706_3023b63bc7_0, local_t2p_l29707_6352b85df1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l29708_09bf0081ec_3 = value_3
                _roots.scopes[-1].append(local_t2p_l29708_09bf0081ec_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l29708_09bf0081ec_3
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("value")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l29706_3023b63bc7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l29708_09bf0081ec_3
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("done")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l29707_6352b85df1_1.get()
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                state._heap.poll()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l29708_09bf0081ec_3
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4 = False
def fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, local_t2p_l29709_655883aea7_0, local_t2p_l29710_1f45519171_1, local_t2p_l29711_764f17bd06_2):
    "Generated function: fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4"
    global _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4 = True
    with state._heap.frame(state, (local_t2p_l29709_655883aea7_0, local_t2p_l29710_1f45519171_1, local_t2p_l29711_764f17bd06_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l29711_764f17bd06_2.get()
                value_5 = value_4 == 0.0
                if value_5:
                    value_6 = "next"
                else:
                    value_7 = local_t2p_l29711_764f17bd06_2.get()
                    value_8 = value_7 == 1.0
                    if value_8:
                        value_9 = "return"
                    else:
                        value_9 = "throw"
                    value_6 = value_9
                local_t2p_l29712_f379bbc922_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l29709_655883aea7_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 != 7
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("[Generator]")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l29712_f379bbc922_9
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l29709_655883aea7_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, value_14, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        raise _Return(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l29709_655883aea7_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22.tag != 7:
                    raise PortableFault(1, None)
                value_23 = value_22._read(0)
                _stmt_stack[-1].append(value_23)
                if not isinstance(value_21, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_21.check(state._heap, value_23, 1, "t2p: invalid weak-table handle")
                value_24 = id(value_23) in value_21.entries
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("[Generator]")
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l29712_f379bbc922_9
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l29709_655883aea7_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, value_26, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        raise _Return(value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_33 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca.get()
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l29709_655883aea7_0.get()
                _stmt_stack[-1].append(value_34)
                if value_34.tag != 7:
                    raise PortableFault(1, None)
                value_35 = value_34._read(0)
                _stmt_stack[-1].append(value_35)
                value_36 = state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10.get()
                _stmt_stack[-1].append(value_36)
                if not isinstance(value_33, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_33.check(state._heap, value_35, 1, "t2p: invalid weak-table handle")
                value_37 = _roots.keep(value_33.entries.get(id(value_35)))
                if value_37 is None:
                    value_38 = value_36
                else:
                    value_38 = value_37[1]
                value_39 = _roots.keep(value_38)
                local_t2p_l29713_28f7e89a4b_39 = value_39
                _roots.scopes[-1].append(local_t2p_l29713_28f7e89a4b_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l29713_28f7e89a4b_39
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("Generator is already running")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44)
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
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l29713_28f7e89a4b_39
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l29711_764f17bd06_2.get()
                        value_50 = value_49 == 2.0
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l29710_1f45519171_1.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_53)
                                _stmt_stack[-1].append(value_54)
                                raise _Return(value_54)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l29711_764f17bd06_2.get()
                        value_56 = value_55 == 1.0
                        if value_56:
                            value_58 = local_t2p_l29710_1f45519171_1.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _storage._copy_722c8d56560652(value_58, False)
                            _stmt_stack[-1].append(value_59)
                            value_57 = value_59
                        else:
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_60)
                            state._heap.poll()
                            value_57 = value_60
                        value_61 = _Cell(value_57)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(True)
                        _stmt_stack[-1].append(value_62)
                        value_63 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        raise _Return(value_63)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l29713_28f7e89a4b_39
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                value_68 = 0.0
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_69 < 0 or value_69 >= len(value_67.cells):
                    raise PortableFault(1, None)
                value_70 = value_67.cells[value_69].get()
                local_t2p_l29714_78c8babd74_70 = value_70
                _roots.scopes[-1].append(local_t2p_l29714_78c8babd74_70)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_72 = None
                try:
                    value_74 = local_t2p_l29713_28f7e89a4b_39
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    value_73 = value_75
                except PortableFault as value_76:
                    value_72 = value_76
                    value_73 = None
                if value_72 is not None:
                    raise value_72
                value_73._cell(2).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l29713_28f7e89a4b_39
                value_80 = value_78.capacity
                try:
                    value_78.cells.append(_Cell(value_79))
                    value_81 = len(value_78.cells)
                    value_78.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                    if value_78.capacity != value_80:
                        value_78.owner = object()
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
                value_82 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_84 = local_t2p_l29714_78c8babd74_70
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                            _stmt_stack[-1].append(value_86)
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l29710_1f45519171_1.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _storage._copy_722c8d56560652(value_89, False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l29711_764f17bd06_2.get()
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l29713_28f7e89a4b_39
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l29714_78c8babd74_70
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            def value_98(capture0, capture1, capture2, capture3):
                                def invoke():
                                    return fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3(state, capture0, capture1, capture2, capture3)
                                def clone():
                                    value_99 = capture0.get()
                                    value_100 = _storage._copy_722c8d56560652(value_99, True)
                                    value_101 = _Cell(value_100)
                                    value_102 = capture1.get()
                                    value_103 = _Cell(value_102)
                                    value_104 = capture2.get()
                                    value_105 = _Cell(value_104)
                                    value_106 = capture3.get()
                                    value_107 = _Cell(value_106)
                                    return value_98(value_101, value_103, value_105, value_107)
                                return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3), (state, capture0, capture1, capture2, capture3,))
                            value_108 = _roots.keep(value_98(value_91, value_93, value_95, value_97))
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_109 = value_88.invoke(value_108)
                            _stmt_stack[-1].append(value_109)
                            raise _Return(value_109)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_83:
                        raise
                except BaseException as value_83:
                    value_82 = value_83
                if not isinstance(value_82, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_82):
                            try:
                                value_110 = None
                                try:
                                    value_112 = local_t2p_l29713_28f7e89a4b_39
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    value_111 = value_113
                                except PortableFault as value_114:
                                    value_110 = value_114
                                    value_111 = None
                                if value_110 is not None:
                                    raise value_110
                                value_111._cell(2).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_115 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                                _stmt_stack[-1].append(value_115)
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = len(value_116.cells)
                                value_118 = int(value_117) & ((1 << 64) - 1)
                                value_119 = value_118 > 0
                                if value_119:
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                                        _stmt_stack[-1].append(value_121)
                                        if value_121 is None:
                                            raise PortableFault(1, None)
                                        value_122 = value_121.get()
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = len(value_122.cells)
                                        value_124 = int(value_123) & ((1 << 64) - 1)
                                        value_125 = value_124 - 1
                                        value_126 = int(value_125) & ((1 << 64) - 1)
                                        if value_120 is None:
                                            raise PortableFault(1, None)
                                        value_127 = value_120.get()
                                        _stmt_stack[-1].append(value_127)
                                        if value_126 < 0 or value_126 > len(value_127.cells):
                                            raise PortableFault(1, None)
                                        for value_128 in value_127.cells[value_126:]:
                                            value_128.clear()
                                        del value_127.cells[value_126:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_83:
                        value_82 = value_83
                if value_82 is not None:
                    raise value_82
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932 = False
def fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932(state, local_t2p_l29715_7e7a09f8cf_0, local_t2p_l29716_792c2d9f77_1, local_t2p_l29717_5a47fd655c_2, local_t2p_l29718_3483522874_3):
    "Generated function: fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932"
    global _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932 = True
    with state._heap.frame(state, (local_t2p_l29715_7e7a09f8cf_0, local_t2p_l29716_792c2d9f77_1, local_t2p_l29717_5a47fd655c_2, local_t2p_l29718_3483522874_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l29716_792c2d9f77_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("Generator is already running")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        raise _Return(value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l29715_7e7a09f8cf_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = not (value_12)
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l29718_3483522874_3.get()
                    value_16 = value_15 != 0.0
                    value_14 = value_16
                if value_14:
                    try:
                        value_17 = None
                        try:
                            value_19 = local_t2p_l29715_7e7a09f8cf_0.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_18 = value_20
                        except PortableFault as value_21:
                            value_17 = value_21
                            value_18 = None
                        if value_17 is not None:
                            raise value_17
                        value_18._cell(3).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = None
                        try:
                            value_24 = local_t2p_l29715_7e7a09f8cf_0.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_23 = value_25
                        except PortableFault as value_26:
                            value_22 = value_26
                            value_23 = None
                        with _roots.heap.scope_context:
                            try:
                                value_27 = _Vector([], 0)
                                local_t2p_l29719_6b8bef2292_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l29719_6b8bef2292_27)
                            value_30 = value_29
                        if value_22 is not None:
                            raise value_22
                        value_23._cell(0).value = value_30
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l29718_3483522874_3.get()
                        value_32 = value_31 == 2.0
                        if value_32:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l29717_5a47fd655c_2.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_35)
                                _stmt_stack[-1].append(value_36)
                                raise _Return(value_36)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l29717_5a47fd655c_2.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        raise _Return(value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l29715_7e7a09f8cf_0.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                if value_44:
                    try:
                        value_45 = None
                        try:
                            value_47 = local_t2p_l29715_7e7a09f8cf_0.get()
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            value_46 = value_48
                        except PortableFault as value_49:
                            value_45 = value_49
                            value_46 = None
                        if value_45 is not None:
                            raise value_45
                        value_46._cell(6).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_50 = None
                        try:
                            value_52 = local_t2p_l29716_792c2d9f77_1.get()
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            value_51 = value_53
                        except PortableFault as value_54:
                            value_50 = value_54
                            value_51 = None
                        if value_50 is not None:
                            raise value_50
                        value_51._cell(7).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l29715_7e7a09f8cf_0.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l29716_792c2d9f77_1.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l29717_5a47fd655c_2.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _storage._copy_722c8d56560652(value_61, False)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l29718_3483522874_3.get()
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, value_58, value_60, value_63, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_56:
                                if value_56.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l29720_c9380d927d_66 = _roots.bind(_Cell(value_56.value))
                                        _stmt_stack.append([])
                                        try:
                                            value_68 = local_t2p_l29716_792c2d9f77_1.get()
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = local_t2p_l29720_c9380d927d_66.get()
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _storage._copy_722c8d56560652(value_70, False)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_69, value_72)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                    raise
                        except BaseException as value_56:
                            value_55 = value_56
                        if not isinstance(value_55, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_55):
                                    pass
                            except BaseException as value_56:
                                value_55 = value_56
                        if value_55 is not None:
                            raise value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_74 = local_t2p_l29718_3483522874_3.get()
                        value_75 = value_74 == 1.0
                        if value_75:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l29716_792c2d9f77_1.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l29717_5a47fd655c_2.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = _storage._copy_722c8d56560652(value_78, False)
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_77, value_80)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_82 = local_t2p_l29718_3483522874_3.get()
                                value_83 = value_82 == 2.0
                                if value_83:
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l29716_792c2d9f77_1.get()
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = local_t2p_l29717_5a47fd655c_2.get()
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _storage._copy_722c8d56560652(value_86, False)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_85, value_88)
                                else:
                                    with _roots.heap.statement_context:
                                        value_90 = None
                                        try:
                                            value_92 = local_t2p_l29716_792c2d9f77_1.get()
                                            _stmt_stack[-1].append(value_92)
                                            if value_92 is None:
                                                raise PortableFault(1, None)
                                            value_93 = value_92.get()
                                            _stmt_stack[-1].append(value_93)
                                            value_91 = value_93
                                        except PortableFault as value_94:
                                            value_90 = value_94
                                            value_91 = None
                                        value_95 = local_t2p_l29715_7e7a09f8cf_0.get()
                                        _stmt_stack[-1].append(value_95)
                                        if value_95 is None:
                                            raise PortableFault(1, None)
                                        value_96 = value_95.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                                        if value_97:
                                            value_99 = local_t2p_l29717_5a47fd655c_2.get()
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _storage._copy_722c8d56560652(value_99, False)
                                            _stmt_stack[-1].append(value_100)
                                            value_98 = value_100
                                        else:
                                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_101)
                                            state._heap.poll()
                                            value_98 = value_101
                                        if value_90 is not None:
                                            raise value_90
                                        value_91._cell(5).value = _storage._store_722c8d56560652(value_91._cell(5).value, value_98)
                                    try:
                                        value_102 = None
                                        try:
                                            value_104 = local_t2p_l29716_792c2d9f77_1.get()
                                            if value_104 is None:
                                                raise PortableFault(1, None)
                                            value_105 = value_104.get()
                                            value_103 = value_105
                                        except PortableFault as value_106:
                                            value_102 = value_106
                                            value_103 = None
                                        if value_102 is not None:
                                            raise value_102
                                        value_103._cell(7).value = False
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_107 = None
                try:
                    value_109 = local_t2p_l29715_7e7a09f8cf_0.get()
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    value_108 = value_110
                except PortableFault as value_111:
                    value_107 = value_111
                    value_108 = None
                if value_107 is not None:
                    raise value_107
                value_108._cell(1).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l29716_792c2d9f77_1.get()
                _stmt_stack[-1].append(value_112)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _stmt_stack[-1].append(value_113)
                value_114 = (value_113._fields[7].get() if value_113._addressed & (1 << 7) else value_113._fields[7])
                value_115 = not (value_114)
                if value_115:
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l29716_792c2d9f77_1.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_117)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l29715_7e7a09f8cf_0.get()
                _stmt_stack[-1].append(value_119)
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                value_122 = not (value_121)
                if value_122:
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l29715_7e7a09f8cf_0.get()
                        _stmt_stack[-1].append(value_123)
                        if value_123 is None:
                            raise PortableFault(1, None)
                        value_124 = value_123.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = (value_124._fields[10].get() if value_124._addressed & (1 << 10) else value_124._fields[10])
                        if value_125:
                            with _roots.heap.scope_context:
                                try:
                                    value_126 = None
                                    try:
                                        value_128 = local_t2p_l29715_7e7a09f8cf_0.get()
                                        if value_128 is None:
                                            raise PortableFault(1, None)
                                        value_129 = value_128.get()
                                        value_127 = value_129
                                    except PortableFault as value_130:
                                        value_126 = value_130
                                        value_127 = None
                                    if value_126 is not None:
                                        raise value_126
                                    value_127._cell(10).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_131 = local_t2p_l29715_7e7a09f8cf_0.get()
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131.get()
                                    value_133 = (value_132._fields[11].get() if value_132._addressed & (1 << 11) else value_132._fields[11])
                                    value_134 = _storage._copy_722c8d56560652(value_133, False)
                                    local_t2p_l29721_6585ed0664_134 = value_134
                                    _roots.scopes[-1].append(local_t2p_l29721_6585ed0664_134)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_136 = None
                                    try:
                                        value_138 = local_t2p_l29715_7e7a09f8cf_0.get()
                                        _stmt_stack[-1].append(value_138)
                                        if value_138 is None:
                                            raise PortableFault(1, None)
                                        value_139 = value_138.get()
                                        _stmt_stack[-1].append(value_139)
                                        value_137 = value_139
                                    except PortableFault as value_140:
                                        value_136 = value_140
                                        value_137 = None
                                    value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_141)
                                    state._heap.poll()
                                    if value_136 is not None:
                                        raise value_136
                                    value_137._cell(11).value = _storage._store_722c8d56560652(value_137._cell(11).value, value_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l29721_6585ed0664_134
                                    value_143 = _storage._copy_722c8d56560652(value_142, False)
                                    _stmt_stack[-1].append(value_143)
                                    raise _Return(value_143)
                                except (_Return, _Thrown) as _stmt_error:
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
                        value_144 = local_t2p_l29716_792c2d9f77_1.get()
                        _stmt_stack[-1].append(value_144)
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = (value_145._fields[5].get() if value_145._addressed & (1 << 5) else value_145._fields[5])
                        _stmt_stack[-1].append(value_146)
                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(False)
                        _stmt_stack[-1].append(value_149)
                        value_150 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_148, value_149)
                        _stmt_stack[-1].append(value_150)
                        raise _Return(value_150)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l29715_7e7a09f8cf_0.get()
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                value_153 = (value_152._fields[5].get() if value_152._addressed & (1 << 5) else value_152._fields[5])
                value_154 = _storage._copy_722c8d56560652(value_153, False)
                local_t2p_l29722_905edb66a2_154 = value_154
                _roots.scopes[-1].append(local_t2p_l29722_905edb66a2_154)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = None
                try:
                    value_158 = local_t2p_l29715_7e7a09f8cf_0.get()
                    _stmt_stack[-1].append(value_158)
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158.get()
                    _stmt_stack[-1].append(value_159)
                    value_157 = value_159
                except PortableFault as value_160:
                    value_156 = value_160
                    value_157 = None
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_161)
                state._heap.poll()
                if value_156 is not None:
                    raise value_156
                value_157._cell(5).value = _storage._store_722c8d56560652(value_157._cell(5).value, value_161)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_162 = local_t2p_l29715_7e7a09f8cf_0.get()
                _stmt_stack[-1].append(value_162)
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = (value_163._fields[4].get() if value_163._addressed & (1 << 4) else value_163._fields[4])
                if value_164:
                    _stmt_stack.append([])
                    try:
                        value_165 = local_t2p_l29722_905edb66a2_154
                        value_166 = _storage._copy_722c8d56560652(value_165, False)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_167)
                        _stmt_stack[-1].append(value_168)
                        raise _Return(value_168)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_169 = local_t2p_l29722_905edb66a2_154
                value_170 = _storage._copy_722c8d56560652(value_169, False)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(True)
                _stmt_stack[-1].append(value_172)
                value_173 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_171, value_172)
                _stmt_stack[-1].append(value_173)
                raise _Return(value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_generator_ts_next_4800____49211cea50 = False
def fn_t2p_rt_generator_ts_next_4800____49211cea50(state, local_t2p_l29723_0c44db6947_0, local_t2p_l29724_73a8ecb472_1):
    "Generated function: fn_t2p_rt_generator_ts_next_4800____49211cea50"
    global _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50, unit_51fda80c043a
    if not _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50 = True
    with state._heap.frame(state, (local_t2p_l29723_0c44db6947_0, local_t2p_l29724_73a8ecb472_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29723_0c44db6947_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l29724_73a8ecb472_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_5, value_10, value_11)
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

_linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509 = False
def fn_t2p_rt_generator_ts_finish_4898____30bbfaa509(state, local_t2p_l29725_cbfa3c12e1_0, local_t2p_l29726_bf0362b0f3_1):
    "Generated function: fn_t2p_rt_generator_ts_finish_4898____30bbfaa509"
    global _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509, unit_51fda80c043a
    if not _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509 = True
    with state._heap.frame(state, (local_t2p_l29725_cbfa3c12e1_0, local_t2p_l29726_bf0362b0f3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29725_cbfa3c12e1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l29726_bf0362b0f3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_5, value_10, value_11)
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

_linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340 = False
def fn_t2p_rt_generator_ts_fail_4998____efa92da340(state, local_t2p_l29727_75790bbea0_0, local_t2p_l29728_2123bf1d4c_1):
    "Generated function: fn_t2p_rt_generator_ts_fail_4998____efa92da340"
    global _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340, unit_51fda80c043a
    if not _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340 = True
    with state._heap.frame(state, (local_t2p_l29727_75790bbea0_0, local_t2p_l29728_2123bf1d4c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29727_75790bbea0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l29728_2123bf1d4c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(2.0)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_5, value_10, value_11)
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

_linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5 = False
def fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state):
    "Generated function: fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5"
    global _linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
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
                value_6 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l29729_0fa22179f6_12 = value_12
                _roots.scopes[-1].append(local_t2p_l29729_0fa22179f6_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l29729_0fa22179f6_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l29730_8d2a7b8a09_16 = value_16
                _roots.scopes[-1].append(local_t2p_l29730_8d2a7b8a09_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l29730_8d2a7b8a09_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.value = _storage._store_722c8d56560652(state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.value, value_19)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l29729_0fa22179f6_12
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("constructor")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_21, value_22, value_25, value_26, value_27, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l29729_0fa22179f6_12
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("next")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("next")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(1.0)
                _stmt_stack[-1].append(value_34)
                def value_35():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_generator_ts_next_4800____49211cea50(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_35()
                    return _Function(fn_t2p_rt_generator_ts_next_4800____49211cea50, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_next_4800____49211cea50), (state, ))
                value_36 = _roots.keep(value_35())
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_33, value_34, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_31, value_32, value_39, value_40, value_41, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l29729_0fa22179f6_12
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("return")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("return")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(1.0)
                _stmt_stack[-1].append(value_48)
                def value_49():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_generator_ts_finish_4898____30bbfaa509(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_49()
                    return _Function(fn_t2p_rt_generator_ts_finish_4898____30bbfaa509, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_finish_4898____30bbfaa509), (state, ))
                value_50 = _roots.keep(value_49())
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_47, value_48, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_45, value_46, value_53, value_54, value_55, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l29729_0fa22179f6_12
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("throw")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("throw")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(1.0)
                _stmt_stack[-1].append(value_62)
                def value_63():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_generator_ts_fail_4998____efa92da340(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_63()
                    return _Function(fn_t2p_rt_generator_ts_fail_4998____efa92da340, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_fail_4998____efa92da340), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_61, value_62, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_59, value_60, value_67, value_68, value_69, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l29729_0fa22179f6_12
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("Generator.prototype")
                _stmt_stack[-1].append(value_74)
                value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_73, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l29730_8d2a7b8a09_16
                value_77 = _storage._copy_722c8d56560652(value_76, False)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_de618a50001c.fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0(state, value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l29730_8d2a7b8a09_16
                value_81 = _storage._copy_722c8d56560652(value_80, False)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59 = False
def fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, local_t2p_l29731_75f035fbc2_0, local_t2p_l29732_43efb1c372_1, local_t2p_l29733_33868a4189_2):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59 = True
    with state._heap.frame(state, (local_t2p_l29731_75f035fbc2_0, local_t2p_l29732_43efb1c372_1, local_t2p_l29733_33868a4189_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l29734_e47f9f8e53_10 = value_10
                _roots.scopes[-1].append(local_t2p_l29734_e47f9f8e53_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l29731_75f035fbc2_0.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l29732_43efb1c372_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l29733_33868a4189_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l29734_e47f9f8e53_10
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22(state, value_13, value_15, value_17, value_20)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e = False
def fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e(state, local_t2p_l29735_3afb792f34_0, local_t2p_l29736_a2a05fcdca_1, local_t2p_l29737_e4f5c1e27c_2, local_t2p_l29738_1537c2148e_3):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e = True
    with state._heap.frame(state, (local_t2p_l29735_3afb792f34_0, local_t2p_l29736_a2a05fcdca_1, local_t2p_l29737_e4f5c1e27c_2, local_t2p_l29738_1537c2148e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l29739_f94d017c18_11 = value_11
                _roots.scopes[-1].append(local_t2p_l29739_f94d017c18_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l29735_3afb792f34_0.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l29736_a2a05fcdca_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l29737_e4f5c1e27c_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l29738_1537c2148e_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l29739_f94d017c18_11
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8(state, value_14, value_16, value_18, value_20, value_23)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450 = False
def fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, local_t2p_l29740_74617c3d5e_0, local_t2p_l29741_1cf5a99227_1, local_t2p_l29742_5edb658941_2, local_t2p_l29743_4db6e3e72b_3):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450, unit_a28d0c353178
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450 = True
    with state._heap.frame(state, (local_t2p_l29740_74617c3d5e_0, local_t2p_l29741_1cf5a99227_1, local_t2p_l29742_5edb658941_2, local_t2p_l29743_4db6e3e72b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
                _stmt_stack[-1].append(value_5)
                local_t2p_l29744_8c8ba9367d_5 = value_5
                _roots.scopes[-1].append(local_t2p_l29744_8c8ba9367d_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l29741_1cf5a99227_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l29742_5edb658941_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l29744_8c8ba9367d_5
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a(state, value_9, value_11, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l29745_5d7a7e1eff_19 = value_19
                _roots.scopes[-1].append(local_t2p_l29745_5d7a7e1eff_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = None
                try:
                    value_23 = local_t2p_l29745_5d7a7e1eff_19
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                value_26 = local_t2p_l29743_4db6e3e72b_3.get()
                if value_21 is not None:
                    raise value_21
                value_22._cell(4).value = value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l29744_8c8ba9367d_5
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l29745_5d7a7e1eff_19
                value_32 = value_30.capacity
                try:
                    value_30.cells.append(_Cell(value_31))
                    value_33 = len(value_30.cells)
                    value_30.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_30.capacity != value_32:
                        value_30.owner = object()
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
                value_34 = local_t2p_l29740_74617c3d5e_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l29744_8c8ba9367d_5
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, value_36, value_38)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4 = False
def fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4(state, local_t2p_l29746_717d8ff10a_0, local_t2p_l29747_9f7e5a0329_1, local_t2p_l29748_3f7bc08cac_2):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4 = True
    with state._heap.frame(state, (local_t2p_l29746_717d8ff10a_0, local_t2p_l29747_9f7e5a0329_1, local_t2p_l29748_3f7bc08cac_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l29749_8966edd20d_4 = value_4
                _roots.scopes[-1].append(local_t2p_l29749_8966edd20d_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l29747_9f7e5a0329_1.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[12].get() if value_7._addressed & (1 << 12) else value_7._fields[12])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l29749_8966edd20d_4
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                value_16 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_15))
                    value_17 = len(value_9.cells)
                    value_9.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                    if value_9.capacity != value_16:
                        value_9.owner = object()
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
                value_18 = None
                try:
                    value_20 = local_t2p_l29747_9f7e5a0329_1.get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                value_23 = local_t2p_l29748_3f7bc08cac_2.get()
                if value_18 is not None:
                    raise value_18
                value_19._cell(4).value = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l29749_8966edd20d_4
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l29747_9f7e5a0329_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = value_27.capacity
                try:
                    value_27.cells.append(_Cell(value_28))
                    value_30 = len(value_27.cells)
                    value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                    if value_27.capacity != value_29:
                        value_27.owner = object()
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
                value_31 = None
                try:
                    value_33 = local_t2p_l29749_8966edd20d_4
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                if value_31 is not None:
                    raise value_31
                value_32._cell(2).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l29747_9f7e5a0329_1.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_37:
                        raise
                except BaseException as value_37:
                    value_36 = value_37
                if not isinstance(value_36, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_36):
                            try:
                                value_41 = None
                                try:
                                    value_43 = local_t2p_l29749_8966edd20d_4
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_42 = value_44
                                except PortableFault as value_45:
                                    value_41 = value_45
                                    value_42 = None
                                if value_41 is not None:
                                    raise value_41
                                value_42._cell(2).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_37:
                        value_36 = value_37
                if value_36 is not None:
                    raise value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l29749_8966edd20d_4
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l29749_8966edd20d_4
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                        if value_51:
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l29749_8966edd20d_4
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = (value_53._fields[5].get() if value_53._addressed & (1 << 5) else value_53._fields[5])
                                _stmt_stack[-1].append(value_54)
                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_56)
                                _stmt_stack[-1].append(value_57)
                                raise _Return(value_57)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = _Cell("t2p: a generator completed during parameter initialization")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_58)
                        _stmt_stack[-1].append(value_59)
                        raise _Return(value_59)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l29746_717d8ff10a_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l29749_8966edd20d_4
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, value_62, value_64)
                _stmt_stack[-1].append(value_65)
                raise _Return(value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771 = False
def fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771(state, local_t2p_l29750_a4a5abcbe8_0, local_t2p_l29751_9ddfb45e12_1, local_t2p_l29752_d02e226569_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771 = True
    with state._heap.frame(state, (local_t2p_l29750_a4a5abcbe8_0, local_t2p_l29751_9ddfb45e12_1, local_t2p_l29752_d02e226569_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: yield* outside a running generator")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 - 1.0
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_22 = value_13.cells[value_21].get()
                local_t2p_l29753_9b20aea9ce_22 = value_22
                _roots.scopes[-1].append(local_t2p_l29753_9b20aea9ce_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_24 = local_t2p_l29751_9ddfb45e12_1.get()
                value_25 = _storage._read_tag_722c8d56560652(value_24, None)
                value_26 = value_25 == 0
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l29751_9ddfb45e12_1.get()
                    value_29 = _storage._read_tag_722c8d56560652(value_28, None)
                    value_30 = value_29 == 1
                    value_27 = value_30
                local_t2p_l29754_a6297a2824_30 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l29754_a6297a2824_30
                if value_32:
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_34)
                    state._heap.poll()
                    value_33 = value_34
                else:
                    value_35 = local_t2p_l29751_9ddfb45e12_1.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell("iterator")
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_33 = value_41
                local_t2p_l29755_da531d6f45_41 = value_33
                _roots.scopes[-1].append(local_t2p_l29755_da531d6f45_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l29755_da531d6f45_41
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_45)
                value_47 = not (value_46)
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l29754_a6297a2824_30
                        if value_48:
                            value_50 = local_t2p_l29751_9ddfb45e12_1.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _storage._copy_722c8d56560652(value_50, False)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_52)
                            value_49 = value_53
                        else:
                            value_54 = local_t2p_l29751_9ddfb45e12_1.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _storage._copy_722c8d56560652(value_54, False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_56)
                            value_49 = value_57
                        value_58 = value_49 + " is not iterable"
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_59)
                        _stmt_stack[-1].append(value_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l29755_da531d6f45_41
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l29751_9ddfb45e12_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _storage._copy_722c8d56560652(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = _Vector([], 0)
                        local_t2p_l29756_00dec4885a_67 = _roots.bind(_Cell(value_67))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l29756_00dec4885a_67)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_63, value_66, value_71)
                _stmt_stack[-1].append(value_72)
                local_t2p_l29757_c6e7550d51_72 = value_72
                _roots.scopes[-1].append(local_t2p_l29757_c6e7550d51_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l29757_c6e7550d51_72
                value_75 = _storage._read_tag_722c8d56560652(value_74, _roots.operands[-1])
                value_76 = value_75 != 7
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = _Cell("Result of the Symbol.iterator method is not an object")
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_77)
                        _stmt_stack[-1].append(value_78)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_79 = None
                try:
                    value_81 = local_t2p_l29753_9b20aea9ce_22
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81.get()
                    value_80 = value_82
                except PortableFault as value_83:
                    value_79 = value_83
                    value_80 = None
                value_84 = local_t2p_l29757_c6e7550d51_72
                value_85 = _storage._copy_722c8d56560652(value_84, False)
                if value_79 is not None:
                    raise value_79
                value_80._cell(7).value = _storage._store_722c8d56560652(value_80._cell(7).value, value_85)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = None
                try:
                    value_88 = local_t2p_l29753_9b20aea9ce_22
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88.get()
                    _stmt_stack[-1].append(value_89)
                    value_87 = value_89
                except PortableFault as value_90:
                    value_86 = value_90
                    value_87 = None
                value_91 = local_t2p_l29757_c6e7550d51_72
                value_92 = _storage._copy_722c8d56560652(value_91, False)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("next")
                _stmt_stack[-1].append(value_94)
                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, value_94)
                _stmt_stack[-1].append(value_95)
                if value_86 is not None:
                    raise value_86
                value_87._cell(8).value = _storage._store_722c8d56560652(value_87._cell(8).value, value_95)
            except (_Return, _Thrown) as _stmt_error:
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
                value_96 = None
                try:
                    value_98 = local_t2p_l29753_9b20aea9ce_22
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98.get()
                    value_97 = value_99
                except PortableFault as value_100:
                    value_96 = value_100
                    value_97 = None
                value_101 = local_t2p_l29752_d02e226569_2.get()
                if value_96 is not None:
                    raise value_96
                value_97._cell(9).value = value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l29753_9b20aea9ce_22
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l29750_a4a5abcbe8_0.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_106)
                state._heap.poll()
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(0.0)
                _stmt_stack[-1].append(value_108)
                value_109 = fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, value_103, value_105, value_107, value_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e = False
def fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, local_t2p_l29758_51e09306e2_0, local_t2p_l29759_97aa91016a_1, local_t2p_l29760_1fad8d7ae3_2, local_t2p_l29761_fe9bb5a0b9_3) -> None:
    "Generated function: fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e"
    global _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e, unit_51fda80c043a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e = True
    with state._heap.frame(state, (local_t2p_l29758_51e09306e2_0, local_t2p_l29759_97aa91016a_1, local_t2p_l29760_1fad8d7ae3_2, local_t2p_l29761_fe9bb5a0b9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l29758_51e09306e2_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                local_t2p_l29762_cf394ac397_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                state._heap.poll()
                local_t2p_l29763_d7ef889b54_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l29761_fe9bb5a0b9_3.get()
                value_13 = value_12 == 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l29758_51e09306e2_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[8].get() if value_15._addressed & (1 << 8) else value_15._fields[8])
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l29762_cf394ac397_8.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        with _roots.heap.scope_context:
                            try:
                                value_22 = local_t2p_l29760_1fad8d7ae3_2.get()
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                value_24 = _Cell(value_23)
                                value_25 = _Vector([value_24], 1)
                                local_t2p_l29764_d667caf37d_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l29764_d667caf37d_25)
                            value_28 = value_27
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_18, value_21, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l29763_d7ef889b54_10.value = _storage._store_722c8d56560652(local_t2p_l29763_d7ef889b54_10.value, value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = local_t2p_l29761_fe9bb5a0b9_3.get()
                        value_32 = value_31 == 2.0
                        if value_32:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l29762_cf394ac397_8.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("throw")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l29765_02a94eb669_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l29765_02a94eb669_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l29765_02a94eb669_37
                                    value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                                    value_41 = value_40 == 0
                                    value_42 = value_41
                                    if not value_41:
                                        value_43 = local_t2p_l29765_02a94eb669_37
                                        value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                                        value_45 = value_44 == 1
                                        value_42 = value_45
                                    if value_42:
                                        def value_46():
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l29762_cf394ac397_8.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990(state, value_49)
                                            with _roots.heap.statement_context:
                                                value_51 = _Cell("The iterator does not provide a 'throw' method")
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_51)
                                                _stmt_stack[-1].append(value_52)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_46()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l29765_02a94eb669_37
                                    value_54 = _storage._copy_722c8d56560652(value_53, False)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l29762_cf394ac397_8.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _storage._copy_722c8d56560652(value_56, False)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_59 = local_t2p_l29760_1fad8d7ae3_2.get()
                                            value_60 = _storage._copy_722c8d56560652(value_59, False)
                                            value_61 = _Cell(value_60)
                                            value_62 = _Vector([value_61], 1)
                                            local_t2p_l29766_ca78d87c8a_62 = _roots.bind(_Cell(value_62))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_64 = _roots.keep(local_t2p_l29766_ca78d87c8a_62)
                                        value_65 = value_64
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_55, value_58, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l29763_d7ef889b54_10.value = _storage._store_722c8d56560652(local_t2p_l29763_d7ef889b54_10.value, value_67)
                                except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l29762_cf394ac397_8.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _storage._copy_722c8d56560652(value_68, False)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("return")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    local_t2p_l29767_3f2c4f9f84_72 = value_72
                                    _roots.scopes[-1].append(local_t2p_l29767_3f2c4f9f84_72)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l29767_3f2c4f9f84_72
                                    value_75 = _storage._read_tag_722c8d56560652(value_74, _roots.operands[-1])
                                    value_76 = value_75 == 0
                                    value_77 = value_76
                                    if not value_76:
                                        value_78 = local_t2p_l29767_3f2c4f9f84_72
                                        value_79 = _storage._read_tag_722c8d56560652(value_78, _roots.operands[-1])
                                        value_80 = value_79 == 1
                                        value_77 = value_80
                                    if value_77:
                                        def value_81():
                                            with _roots.heap.statement_context:
                                                value_82 = local_t2p_l29759_97aa91016a_1.get()
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = local_t2p_l29760_1fad8d7ae3_2.get()
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = _storage._copy_722c8d56560652(value_84, False)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell(value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_83, value_86)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_81()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l29767_3f2c4f9f84_72
                                    value_89 = _storage._copy_722c8d56560652(value_88, False)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l29762_cf394ac397_8.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _storage._copy_722c8d56560652(value_91, False)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_94 = local_t2p_l29760_1fad8d7ae3_2.get()
                                            value_95 = _storage._copy_722c8d56560652(value_94, False)
                                            value_96 = _Cell(value_95)
                                            value_97 = _Vector([value_96], 1)
                                            local_t2p_l29768_b2b54ff736_97 = _roots.bind(_Cell(value_97))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_99 = _roots.keep(local_t2p_l29768_b2b54ff736_97)
                                        value_100 = value_99
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_90, value_93, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    local_t2p_l29763_d7ef889b54_10.value = _storage._store_722c8d56560652(local_t2p_l29763_d7ef889b54_10.value, value_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l29763_d7ef889b54_10.get()
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _storage._read_tag_722c8d56560652(value_103, _roots.operands[-1])
                                    value_105 = value_104 != 7
                                    if value_105:
                                        def value_106():
                                            with _roots.heap.statement_context:
                                                value_107 = local_t2p_l29763_d7ef889b54_10.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _storage._copy_722c8d56560652(value_107, False)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = _Cell(value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_109)
                                                value_111 = "Iterator result " + value_110
                                                value_112 = value_111 + " is not an object"
                                                value_113 = _Cell(value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_113)
                                                _stmt_stack[-1].append(value_114)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_106()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l29763_d7ef889b54_10.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _storage._copy_722c8d56560652(value_115, False)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("done")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_120)
                                    if value_121:
                                        def value_122():
                                            with _roots.heap.statement_context:
                                                value_123 = local_t2p_l29759_97aa91016a_1.get()
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = local_t2p_l29763_d7ef889b54_10.get()
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = _storage._copy_722c8d56560652(value_125, False)
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = _Cell(value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = _Cell("value")
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_124, value_130)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_122()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_132 = local_t2p_l29758_51e09306e2_0.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = local_t2p_l29759_97aa91016a_1.get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l29763_d7ef889b54_10.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _storage._copy_722c8d56560652(value_136, False)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, value_133, value_135, value_138)
                                except (_Return, _Thrown) as _stmt_error:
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_140 = local_t2p_l29763_d7ef889b54_10.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _storage._read_tag_722c8d56560652(value_140, _roots.operands[-1])
                value_142 = value_141 != 7
                if value_142:
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l29763_d7ef889b54_10.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = _storage._copy_722c8d56560652(value_143, False)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_145)
                        value_147 = "Iterator result " + value_146
                        value_148 = value_147 + " is not an object"
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_149)
                        _stmt_stack[-1].append(value_150)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l29763_d7ef889b54_10.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _storage._copy_722c8d56560652(value_151, False)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("done")
                _stmt_stack[-1].append(value_154)
                value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_156)
                if value_157:
                    _stmt_stack.append([])
                    try:
                        value_158 = None
                        try:
                            value_160 = local_t2p_l29759_97aa91016a_1.get()
                            _stmt_stack[-1].append(value_160)
                            if value_160 is None:
                                raise PortableFault(1, None)
                            value_161 = value_160.get()
                            _stmt_stack[-1].append(value_161)
                            value_159 = value_161
                        except PortableFault as value_162:
                            value_158 = value_162
                            value_159 = None
                        value_163 = local_t2p_l29763_d7ef889b54_10.get()
                        _stmt_stack[-1].append(value_163)
                        value_164 = _storage._copy_722c8d56560652(value_163, False)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("value")
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, value_166)
                        _stmt_stack[-1].append(value_167)
                        if value_158 is not None:
                            raise value_158
                        value_159._cell(5).value = _storage._store_722c8d56560652(value_159._cell(5).value, value_167)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_168 = None
                        try:
                            value_170 = local_t2p_l29759_97aa91016a_1.get()
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170.get()
                            value_169 = value_171
                        except PortableFault as value_172:
                            value_168 = value_172
                            value_169 = None
                        value_173 = local_t2p_l29758_51e09306e2_0.get()
                        if value_173 is None:
                            raise PortableFault(1, None)
                        value_174 = value_173.get()
                        value_175 = (value_174._fields[9].get() if value_174._addressed & (1 << 9) else value_174._fields[9])
                        if value_168 is not None:
                            raise value_168
                        value_169._cell(4).value = value_175
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_176 = None
                        try:
                            value_178 = local_t2p_l29759_97aa91016a_1.get()
                            if value_178 is None:
                                raise PortableFault(1, None)
                            value_179 = value_178.get()
                            value_177 = value_179
                        except PortableFault as value_180:
                            value_176 = value_180
                            value_177 = None
                        if value_176 is not None:
                            raise value_176
                        value_177._cell(7).value = False
                    finally:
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
                value_181 = local_t2p_l29758_51e09306e2_0.get()
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l29759_97aa91016a_1.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l29763_d7ef889b54_10.get()
                _stmt_stack[-1].append(value_185)
                value_186 = _storage._copy_722c8d56560652(value_185, False)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, value_182, value_184, value_187)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, local_t2p_l29769_8162461250_0, local_t2p_l29770_c09dc6ec15_1, local_t2p_l29771_31f3a35c76_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126"
    with state._heap.frame(state, (local_t2p_l29769_8162461250_0, local_t2p_l29770_c09dc6ec15_1, local_t2p_l29771_31f3a35c76_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l29769_8162461250_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                if value_4 is not None:
                    raise value_4
                value_5._cell(6).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l29769_8162461250_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                if value_9 is not None:
                    raise value_9
                value_10._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_14 = None
                try:
                    value_16 = local_t2p_l29769_8162461250_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l29771_31f3a35c76_2.get()
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                if value_14 is not None:
                    raise value_14
                value_15._cell(11).value = _storage._store_722c8d56560652(value_15._cell(11).value, value_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l29770_c09dc6ec15_1.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                if value_21 is not None:
                    raise value_21
                value_22._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990 = False
def fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990(state, local_t2p_l29772_f415167dfc_0) -> None:
    "Generated function: fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990"
    global _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990 = True
    with state._heap.frame(state, (local_t2p_l29772_f415167dfc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l29772_f415167dfc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("return")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l29773_01636d55c5_6 = value_6
                _roots.scopes[-1].append(local_t2p_l29773_01636d55c5_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l29773_01636d55c5_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l29773_01636d55c5_6
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 == 1
                    value_11 = value_14
                if value_11:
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
                value_15 = local_t2p_l29773_01636d55c5_6
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l29772_f415167dfc_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l29774_66fc0f971c_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l29774_66fc0f971c_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_17, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l29775_67f914840a_26 = value_26
                _roots.scopes[-1].append(local_t2p_l29775_67f914840a_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l29775_67f914840a_26
                value_29 = _storage._read_tag_722c8d56560652(value_28, _roots.operands[-1])
                value_30 = value_29 != 7
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l29775_67f914840a_26
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_33)
                        value_35 = "Iterator result " + value_34
                        value_36 = value_35 + " is not an object"
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_37)
                        _stmt_stack[-1].append(value_38)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5 = False
def fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, local_t2p_l29776_7a8b549bce_0, local_t2p_l29777_28a6d4c945_1):
    "Generated function: fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5"
    global _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5 = True
    with state._heap.frame(state, (local_t2p_l29776_7a8b549bce_0, local_t2p_l29777_28a6d4c945_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29776_7a8b549bce_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("prototype")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l29778_050cd20449_7 = value_7
                _roots.scopes[-1].append(local_t2p_l29778_050cd20449_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l29778_050cd20449_7
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 7
                if value_11:
                    value_13 = local_t2p_l29778_050cd20449_7
                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_12 = value_14
                else:
                    value_15 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
                    _stmt_stack[-1].append(value_15)
                    value_12 = value_15
                local_t2p_l29779_583b29c5e5_15 = value_12
                _roots.scopes[-1].append(local_t2p_l29779_583b29c5e5_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l29779_583b29c5e5_15
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(25, ())
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l29780_49f75ff0cc_22 = value_22
                _roots.scopes[-1].append(local_t2p_l29780_49f75ff0cc_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca.get()
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l29780_49f75ff0cc_22
                value_26 = local_t2p_l29777_28a6d4c945_1.get()
                _stmt_stack[-1].append(value_26)
                if not isinstance(value_24, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_24.check(state._heap, value_25, 1, "t2p: invalid weak-table handle")
                value_24.set_entry(value_25, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l29780_49f75ff0cc_22
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_28)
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

def fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3(state, local_t2p_l29781_47a5ea71ea_0, local_t2p_l29782_5a2ea7001f_1, local_t2p_l29783_b7f5ca39cd_2, local_t2p_l29784_fe55ddfc52_3):
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3"
    with state._heap.frame(state, (local_t2p_l29781_47a5ea71ea_0, local_t2p_l29782_5a2ea7001f_1, local_t2p_l29783_b7f5ca39cd_2, local_t2p_l29784_fe55ddfc52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l29783_b7f5ca39cd_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l29784_fe55ddfc52_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l29781_47a5ea71ea_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l29782_5a2ea7001f_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932(state, value_6, value_8, value_11, value_13)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba(state, local_t2p_l29785_817e64089f_0, local_t2p_l29786_b165d4f8c4_1, local_t2p_l29787_8f74500d0d_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba"
    with state._heap.frame(state, (local_t2p_l29785_817e64089f_0, local_t2p_l29786_b165d4f8c4_1, local_t2p_l29787_8f74500d0d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l29785_817e64089f_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                if value_4 is not None:
                    raise value_4
                value_5._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l29785_817e64089f_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l29786_b165d4f8c4_1.get()
                if value_9 is not None:
                    raise value_9
                value_10._cell(4).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l29785_817e64089f_0.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l29787_8f74500d0d_2.get()
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                if value_15 is not None:
                    raise value_15
                value_16._cell(5).value = _storage._store_722c8d56560652(value_16._cell(5).value, value_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l29785_817e64089f_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                with _roots.heap.scope_context:
                    try:
                        value_27 = _Vector([], 0)
                        local_t2p_l29788_46d0b4f8a6_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l29788_46d0b4f8a6_27)
                    value_30 = value_29
                if value_22 is not None:
                    raise value_22
                value_23._cell(0).value = value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f(state, local_t2p_l29789_8283c416f4_0, local_t2p_l29790_a8501e3bf6_1, local_t2p_l29791_cbc1c5baa1_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f"
    with state._heap.frame(state, (local_t2p_l29789_8283c416f4_0, local_t2p_l29790_a8501e3bf6_1, local_t2p_l29791_cbc1c5baa1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l29789_8283c416f4_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                if value_4 is not None:
                    raise value_4
                value_5._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l29789_8283c416f4_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l29790_a8501e3bf6_1.get()
                if value_9 is not None:
                    raise value_9
                value_10._cell(4).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l29789_8283c416f4_0.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l29791_cbc1c5baa1_2.get()
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                if value_15 is not None:
                    raise value_15
                value_16._cell(5).value = _storage._store_722c8d56560652(value_16._cell(5).value, value_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l29789_8283c416f4_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                with _roots.heap.scope_context:
                    try:
                        value_27 = _Vector([], 0)
                        local_t2p_l29792_28ef81c043_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l29792_28ef81c043_27)
                    value_30 = value_29
                if value_22 is not None:
                    raise value_22
                value_23._cell(0).value = value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_generator_ts_running_1776___initi_82935e23da(state):
    "Generated function: fn_t2p_rt_generator_ts_running_1776___initi_82935e23da"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72751_3c88109384_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72751_3c88109384_1)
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

def fn_t2p_rt_generator_ts_states_2169___initia_5592357fe3(state):
    "Generated function: fn_t2p_rt_generator_ts_states_2169___initia_5592357fe3"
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

def fn_t2p_rt_generator_ts_missingState_2241____71807e0499(state):
    "Generated function: fn_t2p_rt_generator_ts_missingState_2241____71807e0499"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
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

_linked_fn_t2p_rt_generator_ts_prototypeCache_2287__d761993bf2 = False
def fn_t2p_rt_generator_ts_prototypeCache_2287__d761993bf2(state):
    "Generated function: fn_t2p_rt_generator_ts_prototypeCache_2287__d761993bf2"
    global _linked_fn_t2p_rt_generator_ts_prototypeCache_2287__d761993bf2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_prototypeCache_2287__d761993bf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_prototypeCache_2287__d761993bf2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_5a436cb760(state):
    "Generated function: fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_5a436cb760"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_generator_ts_running_1776___initi_82935e23da(state)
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

def fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_062a52b5cb(state):
    "Generated function: fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_062a52b5cb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_generator_ts_states_2169___initia_5592357fe3(state)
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

def fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_2c2b3c695f(state):
    "Generated function: fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_2c2b3c695f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_generator_ts_missingState_2241____71807e0499(state)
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

_linked_fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_52a13617e5 = False
def fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_52a13617e5(state):
    "Generated function: fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_52a13617e5"
    global _linked_fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_52a13617e5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_52a13617e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_t2p_u7432705f72745f6_52a13617e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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
