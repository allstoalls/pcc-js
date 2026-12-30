# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(_RecordFields):
    "Source record: t2p_u7432705f72745f67656e657261746f725f7473_s47656e657261746f7253746174655f373632"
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
def fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52(state, local_t2p_l1_135d58562b_0) -> None:
    "Generated function: fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52"
    global _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: a generator delegation has no continuation")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_2)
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
                                local_t2p_l2_2f5406a576_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l2_2f5406a576_1)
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
                        local_t2p_l3_4724bf89c3_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l3_4724bf89c3_11)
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
def fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a"
    global _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l6_67104717c4_3 = value_3
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6_67104717c4_3
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("value")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6_67104717c4_3
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("done")
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5_b0cb50bf84_1.get()
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                state._heap.poll()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_12, value_13, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l6_67104717c4_3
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

_linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4 = False
def fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2):
    "Generated function: fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4"
    global _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9_48b1474cb7_2.get()
                value_5 = value_4 == 0.0
                if value_5:
                    value_6 = "next"
                else:
                    value_7 = local_t2p_l9_48b1474cb7_2.get()
                    value_8 = value_7 == 1.0
                    if value_8:
                        value_9 = "return"
                    else:
                        value_9 = "throw"
                    value_6 = value_9
                local_t2p_l10_bfb1783f2d_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 != 7
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("[Generator]")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l10_bfb1783f2d_9
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772(state, value_14, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        raise _Return(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca.get()
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_21)
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = value_21._read(0)
                _stmt_stack[-1].append(value_22)
                if not isinstance(value_20, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_20.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
                value_23 = id(value_22) in value_20.entries
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("[Generator]")
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l10_bfb1783f2d_9
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772(state, value_25, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        raise _Return(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca.get()
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32.tag != 7:
                    raise PortableFault(1, None)
                value_33 = value_32._read(0)
                _stmt_stack[-1].append(value_33)
                value_34 = state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10.get()
                _stmt_stack[-1].append(value_34)
                if not isinstance(value_31, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_31.check(state._heap, value_33, 1, "t2p: invalid weak-table handle")
                value_35 = _roots.keep(value_31.entries.get(id(value_33)))
                if value_35 is None:
                    value_36 = value_34
                else:
                    value_36 = value_35[1]
                value_37 = _roots.keep(value_36)
                local_t2p_l11_3de17e38ad_37 = value_37
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l11_3de17e38ad_37
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = _Cell("Generator is already running")
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        raise _Return(value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l11_3de17e38ad_37
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l9_48b1474cb7_2.get()
                        value_48 = value_47 == 2.0
                        if value_48:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l8_73d7c64049_1.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_50)
                                _stmt_stack[-1].append(value_51)
                                raise _Return(value_51)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = local_t2p_l9_48b1474cb7_2.get()
                        value_53 = value_52 == 1.0
                        if value_53:
                            value_55 = local_t2p_l8_73d7c64049_1.get()
                            _stmt_stack[-1].append(value_55)
                            value_54 = value_55
                        else:
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_56)
                            state._heap.poll()
                            value_54 = value_56
                        value_57 = _Cell(value_54)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(True)
                        _stmt_stack[-1].append(value_58)
                        value_59 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_57, value_58)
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
            try:
                value_60 = local_t2p_l11_3de17e38ad_37
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                value_64 = 0.0
                if math.isnan(value_64):
                    value_64 = 0
                elif math.isinf(value_64):
                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                else:
                    value_64 = int(value_64)
                value_65 = int(value_64) & ((1 << 64) - 1)
                if value_65 < 0 or value_65 >= len(value_63.cells):
                    raise PortableFault(1, None)
                value_66 = value_63.cells[value_65].get()
                local_t2p_l12_ce5cecb714_66 = value_66
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_66)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_68 = None
                try:
                    value_70 = local_t2p_l11_3de17e38ad_37
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                if value_68 is not None:
                    raise value_68
                value_69._cell(2).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l11_3de17e38ad_37
                value_76 = value_74.capacity
                try:
                    value_74.cells.append(_Cell(value_75))
                    value_77 = len(value_74.cells)
                    value_74.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
                    if value_74.capacity != value_76:
                        value_74.owner = object()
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
                value_78 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l12_ce5cecb714_66
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                            _stmt_stack[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l8_73d7c64049_1.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l9_48b1474cb7_2.get()
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l11_3de17e38ad_37
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l12_ce5cecb714_66
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            def value_93(capture0, capture1, capture2, capture3):
                                def invoke():
                                    return fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3(state, capture0, capture1, capture2, capture3)
                                def clone():
                                    value_94 = capture0.get()
                                    value_95 = _storage._copy_e18b50ad06c684(value_94, True)
                                    value_96 = _Cell(value_95)
                                    value_97 = capture1.get()
                                    value_98 = _Cell(value_97)
                                    value_99 = capture2.get()
                                    value_100 = _Cell(value_99)
                                    value_101 = capture3.get()
                                    value_102 = _Cell(value_101)
                                    return value_93(value_96, value_98, value_100, value_102)
                                return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3), (state, capture0, capture1, capture2, capture3,))
                            value_103 = _roots.keep(value_93(value_86, value_88, value_90, value_92))
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_104 = value_84.invoke(value_103)
                            _stmt_stack[-1].append(value_104)
                            raise _Return(value_104)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_79:
                        raise
                except BaseException as value_79:
                    value_78 = value_79
                if not isinstance(value_78, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_78):
                            try:
                                value_105 = None
                                try:
                                    value_107 = local_t2p_l11_3de17e38ad_37
                                    if value_107 is None:
                                        raise PortableFault(1, None)
                                    value_108 = value_107.get()
                                    value_106 = value_108
                                except PortableFault as value_109:
                                    value_105 = value_109
                                    value_106 = None
                                if value_105 is not None:
                                    raise value_105
                                value_106._cell(2).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_110 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                                _stmt_stack[-1].append(value_110)
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = len(value_111.cells)
                                value_113 = int(value_112) & ((1 << 64) - 1)
                                value_114 = value_113 > 0
                                if value_114:
                                    _stmt_stack.append([])
                                    try:
                                        value_115 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2.get()
                                        _stmt_stack[-1].append(value_116)
                                        if value_116 is None:
                                            raise PortableFault(1, None)
                                        value_117 = value_116.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = len(value_117.cells)
                                        value_119 = int(value_118) & ((1 << 64) - 1)
                                        value_120 = value_119 - 1
                                        value_121 = int(value_120) & ((1 << 64) - 1)
                                        if value_115 is None:
                                            raise PortableFault(1, None)
                                        value_122 = value_115.get()
                                        _stmt_stack[-1].append(value_122)
                                        if value_121 < 0 or value_121 > len(value_122.cells):
                                            raise PortableFault(1, None)
                                        for value_123 in value_122.cells[value_121:]:
                                            value_123.clear()
                                        del value_122.cells[value_121:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_79:
                        value_78 = value_79
                if value_78 is not None:
                    raise value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l16_0ee134e0ea_3):
    "Generated function: fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932"
    global _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932 = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l16_0ee134e0ea_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14_1e0578a88a_1.get()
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
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_8)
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
                value_10 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = not (value_12)
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l16_0ee134e0ea_3.get()
                    value_16 = value_15 != 0.0
                    value_14 = value_16
                if value_14:
                    try:
                        value_17 = None
                        try:
                            value_19 = local_t2p_l13_7c5e0b83ce_0.get()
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
                            value_24 = local_t2p_l13_7c5e0b83ce_0.get()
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
                                local_t2p_l17_abcbcd630c_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l17_abcbcd630c_27)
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
                        value_31 = local_t2p_l16_0ee134e0ea_3.get()
                        value_32 = value_31 == 2.0
                        if value_32:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l15_c11a0aeb31_2.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_34)
                                _stmt_stack[-1].append(value_35)
                                raise _Return(value_35)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l15_c11a0aeb31_2.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        raise _Return(value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
                if value_42:
                    try:
                        value_43 = None
                        try:
                            value_45 = local_t2p_l13_7c5e0b83ce_0.get()
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            value_44 = value_46
                        except PortableFault as value_47:
                            value_43 = value_47
                            value_44 = None
                        if value_43 is not None:
                            raise value_43
                        value_44._cell(6).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_48 = None
                        try:
                            value_50 = local_t2p_l14_1e0578a88a_1.get()
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_49 = value_51
                        except PortableFault as value_52:
                            value_48 = value_52
                            value_49 = None
                        if value_48 is not None:
                            raise value_48
                        value_49._cell(7).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l13_7c5e0b83ce_0.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l14_1e0578a88a_1.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l15_c11a0aeb31_2.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l16_0ee134e0ea_3.get()
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, value_56, value_58, value_60, value_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_54:
                                if value_54.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l18_8601e4b9fd_63 = _roots.bind(_Cell(value_54.value))
                                        _stmt_stack.append([])
                                        try:
                                            value_65 = local_t2p_l14_1e0578a88a_1.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = local_t2p_l18_8601e4b9fd_63.get()
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_66, value_68)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_54:
                            value_53 = value_54
                        if not isinstance(value_53, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_53):
                                    pass
                            except BaseException as value_54:
                                value_53 = value_54
                        if value_53 is not None:
                            raise value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l16_0ee134e0ea_3.get()
                        value_71 = value_70 == 1.0
                        if value_71:
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l14_1e0578a88a_1.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l15_c11a0aeb31_2.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_73, value_75)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_77 = local_t2p_l16_0ee134e0ea_3.get()
                                value_78 = value_77 == 2.0
                                if value_78:
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l14_1e0578a88a_1.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l15_c11a0aeb31_2.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_80, value_82)
                                else:
                                    with _roots.heap.statement_context:
                                        value_84 = None
                                        try:
                                            value_86 = local_t2p_l14_1e0578a88a_1.get()
                                            _stmt_stack[-1].append(value_86)
                                            if value_86 is None:
                                                raise PortableFault(1, None)
                                            value_87 = value_86.get()
                                            _stmt_stack[-1].append(value_87)
                                            value_85 = value_87
                                        except PortableFault as value_88:
                                            value_84 = value_88
                                            value_85 = None
                                        value_89 = local_t2p_l13_7c5e0b83ce_0.get()
                                        _stmt_stack[-1].append(value_89)
                                        if value_89 is None:
                                            raise PortableFault(1, None)
                                        value_90 = value_89.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                                        if value_91:
                                            value_93 = local_t2p_l15_c11a0aeb31_2.get()
                                            _stmt_stack[-1].append(value_93)
                                            value_92 = value_93
                                        else:
                                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_94)
                                            state._heap.poll()
                                            value_92 = value_94
                                        if value_84 is not None:
                                            raise value_84
                                        value_85._cell(5).value = value_92
                                    try:
                                        value_95 = None
                                        try:
                                            value_97 = local_t2p_l14_1e0578a88a_1.get()
                                            if value_97 is None:
                                                raise PortableFault(1, None)
                                            value_98 = value_97.get()
                                            value_96 = value_98
                                        except PortableFault as value_99:
                                            value_95 = value_99
                                            value_96 = None
                                        if value_95 is not None:
                                            raise value_95
                                        value_96._cell(7).value = False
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
                value_100 = None
                try:
                    value_102 = local_t2p_l13_7c5e0b83ce_0.get()
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102.get()
                    value_101 = value_103
                except PortableFault as value_104:
                    value_100 = value_104
                    value_101 = None
                if value_100 is not None:
                    raise value_100
                value_101._cell(1).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l14_1e0578a88a_1.get()
                _stmt_stack[-1].append(value_105)
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = (value_106._fields[7].get() if value_106._addressed & (1 << 7) else value_106._fields[7])
                value_108 = not (value_107)
                if value_108:
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l14_1e0578a88a_1.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_110)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_112)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _stmt_stack[-1].append(value_113)
                value_114 = (value_113._fields[3].get() if value_113._addressed & (1 << 3) else value_113._fields[3])
                value_115 = not (value_114)
                if value_115:
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l13_7c5e0b83ce_0.get()
                        _stmt_stack[-1].append(value_116)
                        if value_116 is None:
                            raise PortableFault(1, None)
                        value_117 = value_116.get()
                        _stmt_stack[-1].append(value_117)
                        value_118 = (value_117._fields[10].get() if value_117._addressed & (1 << 10) else value_117._fields[10])
                        if value_118:
                            with _roots.heap.scope_context:
                                try:
                                    value_119 = None
                                    try:
                                        value_121 = local_t2p_l13_7c5e0b83ce_0.get()
                                        if value_121 is None:
                                            raise PortableFault(1, None)
                                        value_122 = value_121.get()
                                        value_120 = value_122
                                    except PortableFault as value_123:
                                        value_119 = value_123
                                        value_120 = None
                                    if value_119 is not None:
                                        raise value_119
                                    value_120._cell(10).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_124 = local_t2p_l13_7c5e0b83ce_0.get()
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    value_126 = (value_125._fields[11].get() if value_125._addressed & (1 << 11) else value_125._fields[11])
                                    local_t2p_l19_4c1a73dcb3_126 = value_126
                                    _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_126)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_128 = None
                                    try:
                                        value_130 = local_t2p_l13_7c5e0b83ce_0.get()
                                        _stmt_stack[-1].append(value_130)
                                        if value_130 is None:
                                            raise PortableFault(1, None)
                                        value_131 = value_130.get()
                                        _stmt_stack[-1].append(value_131)
                                        value_129 = value_131
                                    except PortableFault as value_132:
                                        value_128 = value_132
                                        value_129 = None
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_133)
                                    state._heap.poll()
                                    if value_128 is not None:
                                        raise value_128
                                    value_129._cell(11).value = value_133
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l19_4c1a73dcb3_126
                                    raise _Return(value_134)
                                except (_Return, _Thrown) as _stmt_error:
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
                        value_135 = local_t2p_l14_1e0578a88a_1.get()
                        _stmt_stack[-1].append(value_135)
                        if value_135 is None:
                            raise PortableFault(1, None)
                        value_136 = value_135.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = (value_136._fields[5].get() if value_136._addressed & (1 << 5) else value_136._fields[5])
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(False)
                        _stmt_stack[-1].append(value_139)
                        value_140 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        raise _Return(value_140)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_141 = local_t2p_l13_7c5e0b83ce_0.get()
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141.get()
                value_143 = (value_142._fields[5].get() if value_142._addressed & (1 << 5) else value_142._fields[5])
                local_t2p_l20_414de710bd_143 = value_143
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_143)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = None
                try:
                    value_147 = local_t2p_l13_7c5e0b83ce_0.get()
                    _stmt_stack[-1].append(value_147)
                    if value_147 is None:
                        raise PortableFault(1, None)
                    value_148 = value_147.get()
                    _stmt_stack[-1].append(value_148)
                    value_146 = value_148
                except PortableFault as value_149:
                    value_145 = value_149
                    value_146 = None
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_150)
                state._heap.poll()
                if value_145 is not None:
                    raise value_145
                value_146._cell(5).value = value_150
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_151)
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                _stmt_stack[-1].append(value_152)
                value_153 = (value_152._fields[4].get() if value_152._addressed & (1 << 4) else value_152._fields[4])
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l20_414de710bd_143
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_155)
                        _stmt_stack[-1].append(value_156)
                        raise _Return(value_156)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_157 = local_t2p_l20_414de710bd_143
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(True)
                _stmt_stack[-1].append(value_159)
                value_160 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_158, value_159)
                _stmt_stack[-1].append(value_160)
                raise _Return(value_160)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_generator_ts_next_4800____49211cea50(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1):
    "Generated function: fn_t2p_rt_generator_ts_next_4800____49211cea50"
    global _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21_5df930dc86_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l22_ac72df1520_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_4, value_9, value_10)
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

_linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509 = False
def fn_t2p_rt_generator_ts_finish_4898____30bbfaa509(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1):
    "Generated function: fn_t2p_rt_generator_ts_finish_4898____30bbfaa509"
    global _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24_80c640f929_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_4, value_9, value_10)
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

_linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340 = False
def fn_t2p_rt_generator_ts_fail_4998____efa92da340(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1):
    "Generated function: fn_t2p_rt_generator_ts_fail_4998____efa92da340"
    global _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340 = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l26_3953cfda15_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(2.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_4, value_9, value_10)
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

_linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5 = False
def fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state):
    "Generated function: fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5"
    global _linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.get()
                        _roots.operands[0].append(value_4)
                        return value_4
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
                value_5 = state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l27_bbe1d21ecf_11 = value_11
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l27_bbe1d21ecf_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l28_fa5f01525c_15 = value_15
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l28_fa5f01525c_15
                state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.value = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l27_bbe1d21ecf_11
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("constructor")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_19, value_20, value_23, value_24, value_25, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l27_bbe1d21ecf_11
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("next")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("next")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                def value_33():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_generator_ts_next_4800____49211cea50(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_33()
                    return _Function(fn_t2p_rt_generator_ts_next_4800____49211cea50, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_next_4800____49211cea50), (state, ))
                value_34 = _roots.keep(value_33())
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_31, value_32, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_29, value_30, value_37, value_38, value_39, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l27_bbe1d21ecf_11
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("return")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("return")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(1.0)
                _stmt_stack[-1].append(value_46)
                def value_47():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_generator_ts_finish_4898____30bbfaa509(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_47()
                    return _Function(fn_t2p_rt_generator_ts_finish_4898____30bbfaa509, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_finish_4898____30bbfaa509), (state, ))
                value_48 = _roots.keep(value_47())
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_45, value_46, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_43, value_44, value_51, value_52, value_53, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l27_bbe1d21ecf_11
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("throw")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("throw")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(1.0)
                _stmt_stack[-1].append(value_60)
                def value_61():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_generator_ts_fail_4998____efa92da340(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_61()
                    return _Function(fn_t2p_rt_generator_ts_fail_4998____efa92da340, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_fail_4998____efa92da340), (state, ))
                value_62 = _roots.keep(value_61())
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_59, value_60, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_57, value_58, value_65, value_66, value_67, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l27_bbe1d21ecf_11
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("Generator.prototype")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_71, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l28_fa5f01525c_15
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsInstallGeneratorIterato_ca44c81780(state, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l28_fa5f01525c_15
                _roots.operands[0].append(value_77)
                return value_77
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
def fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59 = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l32_adacdc6612_10 = value_10
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l29_4c5d1997b2_0.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l30_f4b3324412_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l31_c45a39a612_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l32_adacdc6612_10
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_342a45aff7(state, value_13, value_15, value_17, value_19)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e = False
def fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e, unit_232313f05355, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l37_91a9f6584d_11 = value_11
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l33_2273933e52_0.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l34_ff37ecc8ca_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l35_b2aa569bbd_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l37_91a9f6584d_11
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd(state, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450 = False
def fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450, unit_a28d0c353178
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450 = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
                _stmt_stack[-1].append(value_5)
                local_t2p_l42_cf6373f4d7_5 = value_5
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l39_f5e4bdac94_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l40_8779ef86a9_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l42_cf6373f4d7_5
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a(state, value_8, value_10, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l43_afdf41e8b9_18 = value_18
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = None
                try:
                    value_22 = local_t2p_l43_afdf41e8b9_18
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l41_2e65edf862_3.get()
                if value_20 is not None:
                    raise value_20
                value_21._cell(4).value = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l42_cf6373f4d7_5
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l43_afdf41e8b9_18
                value_31 = value_29.capacity
                try:
                    value_29.cells.append(_Cell(value_30))
                    value_32 = len(value_29.cells)
                    value_29.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                    if value_29.capacity != value_31:
                        value_29.owner = object()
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
                value_33 = local_t2p_l38_1ba6fabe56_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l42_cf6373f4d7_5
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, value_34, value_36)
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

_linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4 = False
def fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4 = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l47_e24738c294_4 = value_4
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l45_43479e4ff3_1.get()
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
                value_10 = local_t2p_l47_e24738c294_4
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
                    value_20 = local_t2p_l45_43479e4ff3_1.get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                value_23 = local_t2p_l46_1d7e83e9bb_2.get()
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
                value_24 = local_t2p_l47_e24738c294_4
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
                value_28 = local_t2p_l45_43479e4ff3_1.get()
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
                    value_33 = local_t2p_l47_e24738c294_4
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
                            value_38 = local_t2p_l45_43479e4ff3_1.get()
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
                                    value_43 = local_t2p_l47_e24738c294_4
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
                value_46 = local_t2p_l47_e24738c294_4
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l47_e24738c294_4
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                        if value_51:
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l47_e24738c294_4
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = (value_53._fields[5].get() if value_53._addressed & (1 << 5) else value_53._fields[5])
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_55)
                                _stmt_stack[-1].append(value_56)
                                raise _Return(value_56)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_57 = _Cell("t2p: a generator completed during parameter initialization")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_57)
                        _stmt_stack[-1].append(value_58)
                        raise _Return(value_58)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l47_e24738c294_4
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, value_60, value_62)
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
def fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771"
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771 = True
    with state._heap.frame(state, (local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2,)) as _roots:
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
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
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
                local_t2p_l51_495981ac44_22 = value_22
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_24 = local_t2p_l49_dfa465f779_1.get()
                value_25 = value_24.tag
                value_26 = value_25 == 0
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l49_dfa465f779_1.get()
                    value_29 = value_28.tag
                    value_30 = value_29 == 1
                    value_27 = value_30
                local_t2p_l52_4223434bf1_30 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l52_4223434bf1_30
                if value_32:
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_34)
                    state._heap.poll()
                    value_33 = value_34
                else:
                    value_35 = local_t2p_l49_dfa465f779_1.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell("iterator")
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_33 = value_40
                local_t2p_l53_5fc9cb59f5_40 = value_33
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l53_5fc9cb59f5_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_43)
                value_45 = not (value_44)
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l52_4223434bf1_30
                        if value_46:
                            value_48 = local_t2p_l49_dfa465f779_1.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_49)
                            value_47 = value_50
                        else:
                            value_51 = local_t2p_l49_dfa465f779_1.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_52)
                            value_47 = value_53
                        value_54 = value_47 + " is not iterable"
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_55)
                        _stmt_stack[-1].append(value_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l53_5fc9cb59f5_40
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l49_dfa465f779_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    try:
                        value_61 = _Vector([], 0)
                        local_t2p_l54_0591951947_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l54_0591951947_61)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_58, value_60, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l55_88de113ff7_66 = value_66
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l55_88de113ff7_66
                value_69 = value_68.tag
                value_70 = value_69 != 7
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_71 = _Cell("Result of the Symbol.iterator method is not an object")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_71)
                        _stmt_stack[-1].append(value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_73 = None
                try:
                    value_75 = local_t2p_l51_495981ac44_22
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                value_78 = local_t2p_l55_88de113ff7_66
                if value_73 is not None:
                    raise value_73
                value_74._cell(7).value = value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = None
                try:
                    value_81 = local_t2p_l51_495981ac44_22
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81.get()
                    _stmt_stack[-1].append(value_82)
                    value_80 = value_82
                except PortableFault as value_83:
                    value_79 = value_83
                    value_80 = None
                value_84 = local_t2p_l55_88de113ff7_66
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("next")
                _stmt_stack[-1].append(value_86)
                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                _stmt_stack[-1].append(value_87)
                if value_79 is not None:
                    raise value_79
                value_80._cell(8).value = value_87
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = None
                try:
                    value_90 = local_t2p_l51_495981ac44_22
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90.get()
                    value_89 = value_91
                except PortableFault as value_92:
                    value_88 = value_92
                    value_89 = None
                value_93 = local_t2p_l50_a93244f920_2.get()
                if value_88 is not None:
                    raise value_88
                value_89._cell(9).value = value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l51_495981ac44_22
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_98)
                state._heap.poll()
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(0.0)
                _stmt_stack[-1].append(value_100)
                value_101 = fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, value_95, value_97, value_99, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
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
def fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3) -> None:
    "Generated function: fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e"
    global _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l56_3eec12e389_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                local_t2p_l60_9f8a8b22eb_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                local_t2p_l61_2f58a2b6a6_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l59_1390630493_3.get()
                value_12 = value_11 == 0.0
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l56_3eec12e389_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[8].get() if value_14._addressed & (1 << 8) else value_14._fields[8])
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l60_9f8a8b22eb_7.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l58_6c79e4146d_2.get()
                                value_20 = _Cell(value_19)
                                value_21 = _Vector([value_20], 1)
                                local_t2p_l62_b3013a9588_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l62_b3013a9588_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_16, value_18, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l61_2f58a2b6a6_9.value = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l59_1390630493_3.get()
                        value_28 = value_27 == 2.0
                        if value_28:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l60_9f8a8b22eb_7.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("throw")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l63_db453540ac_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l63_db453540ac_32)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l63_db453540ac_32
                                    value_35 = value_34.tag
                                    value_36 = value_35 == 0
                                    value_37 = value_36
                                    if not value_36:
                                        value_38 = local_t2p_l63_db453540ac_32
                                        value_39 = value_38.tag
                                        value_40 = value_39 == 1
                                        value_37 = value_40
                                    if value_37:
                                        def value_41():
                                            with _roots.heap.statement_context:
                                                value_42 = local_t2p_l60_9f8a8b22eb_7.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990(state, value_43)
                                            with _roots.heap.statement_context:
                                                value_45 = _Cell("The iterator does not provide a 'throw' method")
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_45)
                                                _stmt_stack[-1].append(value_46)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_41()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l63_db453540ac_32
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l60_9f8a8b22eb_7.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_51 = local_t2p_l58_6c79e4146d_2.get()
                                            value_52 = _Cell(value_51)
                                            value_53 = _Vector([value_52], 1)
                                            local_t2p_l64_adcd6ff785_53 = _roots.bind(_Cell(value_53))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_55 = _roots.keep(local_t2p_l64_adcd6ff785_53)
                                        value_56 = value_55
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_48, value_50, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l61_2f58a2b6a6_9.value = value_58
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_59 = local_t2p_l60_9f8a8b22eb_7.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("return")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    local_t2p_l65_f9c133897b_62 = value_62
                                    _roots.scopes[-1].append(local_t2p_l65_f9c133897b_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l65_f9c133897b_62
                                    value_65 = value_64.tag
                                    value_66 = value_65 == 0
                                    value_67 = value_66
                                    if not value_66:
                                        value_68 = local_t2p_l65_f9c133897b_62
                                        value_69 = value_68.tag
                                        value_70 = value_69 == 1
                                        value_67 = value_70
                                    if value_67:
                                        def value_71():
                                            with _roots.heap.statement_context:
                                                value_72 = local_t2p_l57_b6d032597d_1.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = local_t2p_l58_6c79e4146d_2.get()
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_73, value_75)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_71()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l65_f9c133897b_62
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l60_9f8a8b22eb_7.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_81 = local_t2p_l58_6c79e4146d_2.get()
                                            value_82 = _Cell(value_81)
                                            value_83 = _Vector([value_82], 1)
                                            local_t2p_l66_5e235f308e_83 = _roots.bind(_Cell(value_83))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_85 = _roots.keep(local_t2p_l66_5e235f308e_83)
                                        value_86 = value_85
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_78, value_80, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l61_2f58a2b6a6_9.value = value_88
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l61_2f58a2b6a6_9.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = value_89.tag
                                    value_91 = value_90 != 7
                                    if value_91:
                                        def value_92():
                                            with _roots.heap.statement_context:
                                                value_93 = local_t2p_l61_2f58a2b6a6_9.get()
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_94)
                                                value_96 = "Iterator result " + value_95
                                                value_97 = value_96 + " is not an object"
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_98)
                                                _stmt_stack[-1].append(value_99)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_92()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_100 = local_t2p_l61_2f58a2b6a6_9.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("done")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_104)
                                    if value_105:
                                        def value_106():
                                            with _roots.heap.statement_context:
                                                value_107 = local_t2p_l57_b6d032597d_1.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = local_t2p_l61_2f58a2b6a6_9.get()
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell("value")
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_110, value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = _Cell(value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_108, value_113)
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
                                    value_115 = local_t2p_l56_3eec12e389_0.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l57_b6d032597d_1.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l61_2f58a2b6a6_9.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, value_116, value_118, value_120)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l61_2f58a2b6a6_9.get()
                _stmt_stack[-1].append(value_122)
                value_123 = value_122.tag
                value_124 = value_123 != 7
                if value_124:
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l61_2f58a2b6a6_9.get()
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_126)
                        value_128 = "Iterator result " + value_127
                        value_129 = value_128 + " is not an object"
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_130)
                        _stmt_stack[-1].append(value_131)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_132 = local_t2p_l61_2f58a2b6a6_9.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("done")
                _stmt_stack[-1].append(value_134)
                value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_136)
                if value_137:
                    _stmt_stack.append([])
                    try:
                        value_138 = None
                        try:
                            value_140 = local_t2p_l57_b6d032597d_1.get()
                            _stmt_stack[-1].append(value_140)
                            if value_140 is None:
                                raise PortableFault(1, None)
                            value_141 = value_140.get()
                            _stmt_stack[-1].append(value_141)
                            value_139 = value_141
                        except PortableFault as value_142:
                            value_138 = value_142
                            value_139 = None
                        value_143 = local_t2p_l61_2f58a2b6a6_9.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell("value")
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                        _stmt_stack[-1].append(value_146)
                        if value_138 is not None:
                            raise value_138
                        value_139._cell(5).value = value_146
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_147 = None
                        try:
                            value_149 = local_t2p_l57_b6d032597d_1.get()
                            if value_149 is None:
                                raise PortableFault(1, None)
                            value_150 = value_149.get()
                            value_148 = value_150
                        except PortableFault as value_151:
                            value_147 = value_151
                            value_148 = None
                        value_152 = local_t2p_l56_3eec12e389_0.get()
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152.get()
                        value_154 = (value_153._fields[9].get() if value_153._addressed & (1 << 9) else value_153._fields[9])
                        if value_147 is not None:
                            raise value_147
                        value_148._cell(4).value = value_154
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_155 = None
                        try:
                            value_157 = local_t2p_l57_b6d032597d_1.get()
                            if value_157 is None:
                                raise PortableFault(1, None)
                            value_158 = value_157.get()
                            value_156 = value_158
                        except PortableFault as value_159:
                            value_155 = value_159
                            value_156 = None
                        if value_155 is not None:
                            raise value_155
                        value_156._cell(7).value = False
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
                value_160 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l57_b6d032597d_1.get()
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l61_2f58a2b6a6_9.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, value_161, value_163, value_165)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126"
    with state._heap.frame(state, (local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l67_c324e1f797_0.get()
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
                    value_11 = local_t2p_l67_c324e1f797_0.get()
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
                    value_16 = local_t2p_l67_c324e1f797_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l69_b7c6e616fa_2.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(11).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l68_7c1e8a52bd_1.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                if value_20 is not None:
                    raise value_20
                value_21._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990 = False
def fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990(state, local_t2p_l70_df915044d4_0) -> None:
    "Generated function: fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990"
    global _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990, unit_232313f05355, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990 = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("return")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l71_410ee583b3_5 = value_5
                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l71_410ee583b3_5
                value_8 = value_7.tag
                value_9 = value_8 == 0
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l71_410ee583b3_5
                    value_12 = value_11.tag
                    value_13 = value_12 == 1
                    value_10 = value_13
                if value_10:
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
                value_14 = local_t2p_l71_410ee583b3_5
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l72_8a8b358134_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l72_8a8b358134_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_15, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l73_0c46b7f83c_23 = value_23
                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l73_0c46b7f83c_23
                value_26 = value_25.tag
                value_27 = value_26 != 7
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l73_0c46b7f83c_23
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_29)
                        value_31 = "Iterator result " + value_30
                        value_32 = value_31 + " is not an object"
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_33)
                        _stmt_stack[-1].append(value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1):
    "Generated function: fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5"
    global _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5, unit_232313f05355, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5 = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l74_dfd2936577_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("prototype")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l76_7abea40ec6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l76_7abea40ec6_6
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l76_7abea40ec6_6
                    value_11 = value_12
                else:
                    value_13 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
                    _stmt_stack[-1].append(value_13)
                    value_11 = value_13
                local_t2p_l77_93acd82ba8_13 = value_11
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l77_93acd82ba8_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(25, [])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_16, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l78_74f2c69a00_19 = value_19
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_22 = local_t2p_l78_74f2c69a00_19
                value_23 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_23)
                if not isinstance(value_21, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_21.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
                value_21.set_entry(value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l78_74f2c69a00_19
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_25)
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

def fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3):
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3"
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l81_ac80d6242e_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l82_620cd159b2_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l80_57d75c6e32_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932(state, value_6, value_8, value_10, value_12)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba"
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l83_8862fa430a_0.get()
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
                    value_11 = local_t2p_l83_8862fa430a_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l84_b80febd6a6_1.get()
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
                    value_17 = local_t2p_l83_8862fa430a_0.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l85_d19e62c43f_2.get()
                if value_15 is not None:
                    raise value_15
                value_16._cell(5).value = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l83_8862fa430a_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Vector([], 0)
                        local_t2p_l86_e42fdd540d_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l86_e42fdd540d_26)
                    value_29 = value_28
                if value_21 is not None:
                    raise value_21
                value_22._cell(0).value = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2) -> None:
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f"
    with state._heap.frame(state, (local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l87_b8501ed3b0_0.get()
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
                    value_11 = local_t2p_l87_b8501ed3b0_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l88_53a4f681e3_1.get()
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
                    value_17 = local_t2p_l87_b8501ed3b0_0.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l89_8ab40717a2_2.get()
                if value_15 is not None:
                    raise value_15
                value_16._cell(5).value = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l87_b8501ed3b0_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Vector([], 0)
                        local_t2p_l90_7eadb0def4_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l90_7eadb0def4_26)
                    value_29 = value_28
                if value_21 is not None:
                    raise value_21
                value_22._cell(0).value = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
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
