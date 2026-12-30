# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3 = False
def fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3"
    if not _by_value:
        local_t2p_l87_b8501ed3b0_0 = local_t2p_l87_b8501ed3b0_0._value if not local_t2p_l87_b8501ed3b0_0._state else local_t2p_l87_b8501ed3b0_0.get()
        local_t2p_l88_53a4f681e3_1 = local_t2p_l88_53a4f681e3_1._value if not local_t2p_l88_53a4f681e3_1._state else local_t2p_l88_53a4f681e3_1.get()
        local_t2p_l89_8ab40717a2_2 = local_t2p_l89_8ab40717a2_2._value if not local_t2p_l89_8ab40717a2_2._state else local_t2p_l89_8ab40717a2_2.get()
        local_t2p_l90_7eadb0def4_3 = local_t2p_l90_7eadb0def4_3._value if not local_t2p_l90_7eadb0def4_3._state else local_t2p_l90_7eadb0def4_3.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3, unit_10a897eda7c4, unit_4d89f1d7a209, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3 = True
    try:
        value_5 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
        value_6 = local_t2p_l87_b8501ed3b0_0
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l91_73f9084c56_8 = _Cell(value_8)
        value_10 = local_t2p_l91_73f9084c56_8
        value_11 = value_10
        value_12 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_5, value_11, True)
        local_t2p_l92_887e886a3b_12 = value_12
        value_14 = local_t2p_l90_7eadb0def4_3
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_14, True)
        local_t2p_l93_bae8f70828_15 = value_15
        value_17 = None
        try:
            try:
                value_19 = local_t2p_l92_887e886a3b_12
                value_20 = local_t2p_l88_53a4f681e3_1
                value_21 = local_t2p_l89_8ab40717a2_2
                value_22 = fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_19, value_20, value_21, True)
            except _Thrown as value_18:
                raise
        except BaseException as value_18:
            value_17 = value_18
        if not isinstance(value_17, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_17):
                    value_23 = local_t2p_l93_bae8f70828_15
                    value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_23, True)
            except BaseException as value_18:
                value_17 = value_18
        if value_17 is not None:
            raise value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9 = False
def fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
        local_t2p_l96_15cb31a92e_2 = local_t2p_l96_15cb31a92e_2._value if not local_t2p_l96_15cb31a92e_2._state else local_t2p_l96_15cb31a92e_2.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9, unit_276a81d31fb4, unit_4f0fc2f83cfb, unit_912eeadc70ed, unit_ac73ed8aef22, unit_b8709d0b44bc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9 = True
    try:
        value_4 = local_t2p_l94_457d2acd90_0
        value_5 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_4, True)
        local_t2p_l97_710aa6b62f_5 = value_5
        value_7 = local_t2p_l95_83189293b8_1
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l97_710aa6b62f_5
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke():
                return unit_912eeadc70ed.fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd(state, capture0, capture1)
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                return value_11(value_14, value_16)
            return _Function(unit_912eeadc70ed.fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd, invoke, clone, state._function_code(unit_912eeadc70ed.fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_17, True)
        local_t2p_l98_fb80d8a83a_18 = value_18
        value_20 = local_t2p_l96_15cb31a92e_2
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l97_710aa6b62f_5
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1):
            def invoke():
                return unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_12238____7742e160ca(state, capture0, capture1)
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                value_27 = _Cell(value_26)
                value_28 = capture1._value if not capture1._state else capture1.get()
                value_29 = _Cell(value_28)
                return value_24(value_27, value_29)
            return _Function(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_12238____7742e160ca, invoke, clone, state._function_code(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_12238____7742e160ca), (state, capture0, capture1,))
        value_30 = value_24(value_21, value_23)
        value_31 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_30, True)
        local_t2p_l99_92f082e013_31 = value_31
        value_33 = None
        try:
            value_35 = local_t2p_l97_710aa6b62f_5
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_34 = value_36
        except PortableFault as value_37:
            value_33 = value_37
            value_34 = None
        if value_33 is not None:
            raise value_33
        value_34._cell(4).value = True
        value_38 = local_t2p_l97_710aa6b62f_5
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
        value_41 = value_40 >= 0.0
        if value_41:
            value_42 = None
            try:
                value_44 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b
                value_44 = value_44._value if not value_44._state else value_44.get()
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_43 = value_45
            except PortableFault as value_46:
                value_42 = value_46
                value_43 = None
            value_47 = local_t2p_l97_710aa6b62f_5
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[5].get() if value_48._addressed & (1 << 5) else value_48._fields[5])
            value_50 = value_49
            if math.isnan(value_50):
                value_50 = 0
            elif math.isinf(value_50):
                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
            else:
                value_50 = int(value_50)
            value_51 = int(value_50) & ((1 << 64) - 1)
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            if value_42 is not None:
                raise value_42
            if value_51 < 0 or value_51 >= len(value_43.cells):
                raise PortableFault(1, None)
            value_43.cells[value_51].value = value_52
            value_53 = None
            try:
                value_55 = local_t2p_l97_710aa6b62f_5
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_54 = value_56
            except PortableFault as value_57:
                value_53 = value_57
                value_54 = None
            value_58 = -(1.0)
            if value_53 is not None:
                raise value_53
            value_54._cell(5).value = value_58
        else:
            pass
        value_59 = local_t2p_l97_710aa6b62f_5
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
        value_62 = value_61 == 0.0
        if value_62:
            value_63 = local_t2p_l97_710aa6b62f_5
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = local_t2p_l98_fb80d8a83a_18
            value_68 = value_66.capacity
            try:
                value_66.cells.append(_Cell(value_67))
                value_69 = len(value_66.cells)
                value_66.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                if value_66.capacity != value_68:
                    value_66.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_70 = local_t2p_l97_710aa6b62f_5
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[3].get() if value_71._addressed & (1 << 3) else value_71._fields[3])
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = local_t2p_l99_92f082e013_31
            value_75 = value_73.capacity
            try:
                value_73.cells.append(_Cell(value_74))
                value_76 = len(value_73.cells)
                value_73.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                if value_73.capacity != value_75:
                    value_73.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_77 = local_t2p_l97_710aa6b62f_5
            if value_77 is None:
                raise PortableFault(1, None)
            value_78 = value_77._value if not value_77._state else value_77.get()
            value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
            value_80 = value_79 == 1.0
            if value_80:
                value_82 = local_t2p_l98_fb80d8a83a_18
                value_81 = value_82
            else:
                value_83 = local_t2p_l99_92f082e013_31
                value_81 = value_83
            value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_81, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945 = False
def fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
    global _linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945 = True
    try:
        value_3 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
        value_4 = local_t2p_l140_e536a2cffc_0
        value_5 = local_t2p_l141_870182163f_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 1.0, True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l141_870182163f_1
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 2.0, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_7, value_10], 2)
        local_t2p_l142_7614050236_11 = _Cell(value_11)
        value_13 = local_t2p_l142_7614050236_11
        value_14 = value_13
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da(state, value_3, value_4, value_14, True)
        value_16 = local_t2p_l141_870182163f_1
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_17, True)
        local_t2p_l143_6d81c35155_18 = value_18
        value_20 = _Vector([], 0)
        local_t2p_l144_afba9a0f90_20 = _Cell(value_20)
        value_22 = local_t2p_l144_afba9a0f90_20
        value_23 = value_22
        local_t2p_l145_0cd52f4c23_23 = value_23
        value_25 = local_t2p_l143_6d81c35155_18
        value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_25, 0.0, True)
        local_t2p_l146_e0c98ecf34_26 = value_26
        while True:
            value_28 = local_t2p_l146_e0c98ecf34_26
            value_29 = value_28 >= 0.0
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l145_0cd52f4c23_23
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l143_6d81c35155_18
                value_34 = local_t2p_l146_e0c98ecf34_26
                value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_33, value_34, True)
                value_36 = value_32.capacity
                try:
                    value_32.cells.append(_Cell(value_35))
                    value_37 = len(value_32.cells)
                    value_32.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
                    if value_32.capacity != value_36:
                        value_32.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_38 = local_t2p_l143_6d81c35155_18
                value_39 = local_t2p_l146_e0c98ecf34_26
                value_40 = value_39 + 1.0
                value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_38, value_40, True)
                local_t2p_l146_e0c98ecf34_26 = value_41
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
        value_42 = local_t2p_l140_e536a2cffc_0
        value_43 = value_42.tag
        value_44 = value_43 == 7
        if value_44:
            value_45 = local_t2p_l140_e536a2cffc_0
            if value_45.tag != 7:
                raise PortableFault(1, None)
            value_46 = (value_45._payload[0] if type(value_45._payload) is tuple else value_45._payload[0].get())
            value_47 = local_t2p_l145_0cd52f4c23_23
            value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_47, True)
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_46, "errors", value_48, False, True, True, True)
        else:
            pass
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e = False
def fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e(state):
    "Generated function: fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e"
    global _linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result
