# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
    global _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a generator delegation has no continuation", True)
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
    try:
        value_1 = _Vector([], 0)
        local_t2p_l2_2f5406a576_1 = _Cell(value_1)
        value_3 = local_t2p_l2_2f5406a576_1
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_8():
            def invoke(argument0):
                return fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_noContinuation_1274__fca32fba52), (state, ))
        value_9 = value_8()
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(value_4, False, False, False, False, value_5, False, value_6, value_7, value_9, False, value_10)
        local_t2p_l3_4724bf89c3_11 = _Cell(value_11)
        value_13 = local_t2p_l3_4724bf89c3_11
        value_14 = value_13
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a = False
def fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    global _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l6_67104717c4_3 = value_3
        value_5 = local_t2p_l6_67104717c4_3
        value_6 = local_t2p_l4_683efe3e44_0
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, "value", value_6, True)
        value_8 = local_t2p_l6_67104717c4_3
        value_9 = local_t2p_l5_b0cb50bf84_1
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "done", value_11, True)
        value_13 = local_t2p_l6_67104717c4_3
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4 = False
def fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
    global _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4 = True
    try:
        value_4 = local_t2p_l9_48b1474cb7_2
        value_5 = value_4 == 0.0
        if value_5:
            value_6 = "next"
        else:
            value_7 = local_t2p_l9_48b1474cb7_2
            value_8 = value_7 == 1.0
            if value_8:
                value_9 = "return"
            else:
                value_9 = "throw"
            value_6 = value_9
        local_t2p_l10_bfb1783f2d_9 = value_6
        value_11 = local_t2p_l7_cf2c831fd4_0
        value_12 = value_11.tag
        value_13 = value_12 != 7
        if value_13:
            value_14 = local_t2p_l10_bfb1783f2d_9
            value_15 = local_t2p_l7_cf2c831fd4_0
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, "[Generator]", value_14, value_15, True)
            raise _Return(value_16)
        else:
            pass
        value_17 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = local_t2p_l7_cf2c831fd4_0
        if value_18.tag != 7:
            raise PortableFault(1, None)
        value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
        if not isinstance(value_17, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
        value_20 = id(value_19) in value_17.entries
        value_21 = not (value_20)
        if value_21:
            value_22 = local_t2p_l10_bfb1783f2d_9
            value_23 = local_t2p_l7_cf2c831fd4_0
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, "[Generator]", value_22, value_23, True)
            raise _Return(value_24)
        else:
            pass
        value_25 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = local_t2p_l7_cf2c831fd4_0
        if value_26.tag != 7:
            raise PortableFault(1, None)
        value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
        value_28 = state.global_t2p_rt_generator_ts_missingState_2241____a4f5444e10
        value_28 = value_28._value if not value_28._state else value_28.get()
        if not isinstance(value_25, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
        value_29 = value_25.entries.get(id(value_27))
        if value_29 is None:
            value_30 = value_28
        else:
            value_30 = value_29[1]
        value_31 = value_30
        local_t2p_l11_3de17e38ad_31 = value_31
        value_33 = local_t2p_l11_3de17e38ad_31
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
        if value_35:
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Generator is already running", True)
            raise _Return(value_36)
        else:
            pass
        value_37 = local_t2p_l11_3de17e38ad_31
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
        if value_39:
            value_40 = local_t2p_l9_48b1474cb7_2
            value_41 = value_40 == 2.0
            if value_41:
                value_42 = local_t2p_l8_73d7c64049_1
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_42, True)
                raise _Return(value_43)
            else:
                pass
            value_44 = local_t2p_l9_48b1474cb7_2
            value_45 = value_44 == 1.0
            if value_45:
                value_47 = local_t2p_l8_73d7c64049_1
                value_46 = value_47
            else:
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_46 = value_48
            value_49 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_46, True, True)
            raise _Return(value_49)
        else:
            pass
        value_50 = local_t2p_l11_3de17e38ad_31
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = 0.0
        if math.isnan(value_54):
            value_54 = 0
        elif math.isinf(value_54):
            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
        else:
            value_54 = int(value_54)
        value_55 = int(value_54) & ((1 << 64) - 1)
        if value_55 < 0 or value_55 >= len(value_53.cells):
            raise PortableFault(1, None)
        value_56 = value_53.cells[value_55]
        value_56 = value_56._value if not value_56._state else value_56.get()
        local_t2p_l12_ce5cecb714_56 = value_56
        value_58 = None
        try:
            value_60 = local_t2p_l11_3de17e38ad_31
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_59 = value_61
        except PortableFault as value_62:
            value_58 = value_62
            value_59 = None
        if value_58 is not None:
            raise value_58
        value_59._cell(2).value = True
        value_63 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2
        value_63 = value_63._value if not value_63._state else value_63.get()
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = local_t2p_l11_3de17e38ad_31
        value_66 = value_64.capacity
        try:
            value_64.cells.append(_Cell(value_65))
            value_67 = len(value_64.cells)
            value_64.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
            if value_64.capacity != value_66:
                value_64.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_68 = None
        try:
            try:
                value_70 = local_t2p_l12_ce5cecb714_56
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                value_75 = local_t2p_l8_73d7c64049_1
                value_76 = _Cell(value_75)
                value_77 = local_t2p_l9_48b1474cb7_2
                value_78 = _Cell(value_77)
                value_79 = local_t2p_l11_3de17e38ad_31
                value_80 = _Cell(value_79)
                value_81 = local_t2p_l12_ce5cecb714_56
                value_82 = _Cell(value_81)
                def value_83(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_84 = capture0._value if not capture0._state else capture0.get()
                        value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                        value_86 = _Cell(value_85)
                        value_87 = capture1._value if not capture1._state else capture1.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture2._value if not capture2._state else capture2.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture3._value if not capture3._state else capture3.get()
                        value_92 = _Cell(value_91)
                        return value_83(value_86, value_88, value_90, value_92)
                    return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3), (state, capture0, capture1, capture2, capture3,))
                value_93 = value_83(value_76, value_78, value_80, value_82)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_94 = value_74.invoke(value_93)
                raise _Return(value_94)
            except _Thrown as value_69:
                raise
        except BaseException as value_69:
            value_68 = value_69
        if not isinstance(value_68, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_68):
                    value_95 = None
                    try:
                        value_97 = local_t2p_l11_3de17e38ad_31
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97._value if not value_97._state else value_97.get()
                        value_96 = value_98
                    except PortableFault as value_99:
                        value_95 = value_99
                        value_96 = None
                    if value_95 is not None:
                        raise value_95
                    value_96._cell(2).value = False
                    value_100 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2
                    value_100 = value_100._value if not value_100._state else value_100.get()
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100._value if not value_100._state else value_100.get()
                    value_102 = len(value_101.cells)
                    value_103 = int(value_102) & ((1 << 64) - 1)
                    value_104 = value_103 > 0
                    if value_104:
                        value_105 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2
                        value_105 = value_105._value if not value_105._state else value_105.get()
                        value_106 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2
                        value_106 = value_106._value if not value_106._state else value_106.get()
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106._value if not value_106._state else value_106.get()
                        value_108 = len(value_107.cells)
                        value_109 = int(value_108) & ((1 << 64) - 1)
                        value_110 = value_109 - 1
                        value_111 = int(value_110) & ((1 << 64) - 1)
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_112 = value_105._value if not value_105._state else value_105.get()
                        if value_111 < 0 or value_111 > len(value_112.cells):
                            raise PortableFault(1, None)
                        for value_113 in value_112.cells[value_111:]:
                            value_113.clear()
                        del value_112.cells[value_111:]
                    else:
                        pass
            except BaseException as value_69:
                value_68 = value_69
        if value_68 is not None:
            raise value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932 = False
def fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l16_0ee134e0ea_3, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
        local_t2p_l15_c11a0aeb31_2 = local_t2p_l15_c11a0aeb31_2._value if not local_t2p_l15_c11a0aeb31_2._state else local_t2p_l15_c11a0aeb31_2.get()
        local_t2p_l16_0ee134e0ea_3 = local_t2p_l16_0ee134e0ea_3._value if not local_t2p_l16_0ee134e0ea_3._state else local_t2p_l16_0ee134e0ea_3.get()
    global _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932 = True
    try:
        value_5 = local_t2p_l14_1e0578a88a_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
        if value_7:
            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Generator is already running", True)
            raise _Return(value_8)
        else:
            pass
        value_9 = local_t2p_l13_7c5e0b83ce_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = not (value_11)
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l16_0ee134e0ea_3
            value_15 = value_14 != 0.0
            value_13 = value_15
        if value_13:
            value_16 = None
            try:
                value_18 = local_t2p_l13_7c5e0b83ce_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_17 = value_19
            except PortableFault as value_20:
                value_16 = value_20
                value_17 = None
            if value_16 is not None:
                raise value_16
            value_17._cell(3).value = True
            value_21 = None
            try:
                value_23 = local_t2p_l13_7c5e0b83ce_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_22 = value_24
            except PortableFault as value_25:
                value_21 = value_25
                value_22 = None
            value_26 = _Vector([], 0)
            local_t2p_l17_abcbcd630c_26 = _Cell(value_26)
            value_28 = local_t2p_l17_abcbcd630c_26
            value_29 = value_28
            if value_21 is not None:
                raise value_21
            value_22._cell(0).value = value_29
            value_30 = local_t2p_l16_0ee134e0ea_3
            value_31 = value_30 == 2.0
            if value_31:
                value_32 = local_t2p_l15_c11a0aeb31_2
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_32, True)
                raise _Return(value_33)
            else:
                pass
            value_34 = local_t2p_l15_c11a0aeb31_2
            value_35 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_34, True, True)
            raise _Return(value_35)
        else:
            pass
        value_36 = local_t2p_l13_7c5e0b83ce_0
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
        if value_38:
            value_39 = None
            try:
                value_41 = local_t2p_l13_7c5e0b83ce_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_40 = value_42
            except PortableFault as value_43:
                value_39 = value_43
                value_40 = None
            if value_39 is not None:
                raise value_39
            value_40._cell(6).value = False
            value_44 = None
            try:
                value_46 = local_t2p_l14_1e0578a88a_1
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_45 = value_47
            except PortableFault as value_48:
                value_44 = value_48
                value_45 = None
            if value_44 is not None:
                raise value_44
            value_45._cell(7).value = False
            value_49 = None
            try:
                try:
                    value_51 = local_t2p_l13_7c5e0b83ce_0
                    value_52 = local_t2p_l14_1e0578a88a_1
                    value_53 = local_t2p_l15_c11a0aeb31_2
                    value_54 = local_t2p_l16_0ee134e0ea_3
                    value_55 = fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, value_51, value_52, value_53, value_54, True)
                except _Thrown as value_50:
                    if value_50.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l18_8601e4b9fd_55 = _Cell(value_50.value)
                        value_57 = local_t2p_l14_1e0578a88a_1
                        value_58 = local_t2p_l18_8601e4b9fd_55._value if not local_t2p_l18_8601e4b9fd_55._state else local_t2p_l18_8601e4b9fd_55.get()
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_57, value_58, True)
                    else:
                        raise
            except BaseException as value_50:
                value_49 = value_50
            if not isinstance(value_49, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_49):
                        pass
                except BaseException as value_50:
                    value_49 = value_50
            if value_49 is not None:
                raise value_49
        else:
            value_60 = local_t2p_l16_0ee134e0ea_3
            value_61 = value_60 == 1.0
            if value_61:
                value_62 = local_t2p_l14_1e0578a88a_1
                value_63 = local_t2p_l15_c11a0aeb31_2
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_62, value_63, True)
            else:
                value_65 = local_t2p_l16_0ee134e0ea_3
                value_66 = value_65 == 2.0
                if value_66:
                    value_67 = local_t2p_l14_1e0578a88a_1
                    value_68 = local_t2p_l15_c11a0aeb31_2
                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_67, value_68, True)
                else:
                    value_70 = None
                    try:
                        value_72 = local_t2p_l14_1e0578a88a_1
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72._value if not value_72._state else value_72.get()
                        value_71 = value_73
                    except PortableFault as value_74:
                        value_70 = value_74
                        value_71 = None
                    value_75 = local_t2p_l13_7c5e0b83ce_0
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                    if value_77:
                        value_79 = local_t2p_l15_c11a0aeb31_2
                        value_78 = value_79
                    else:
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_78 = value_80
                    if value_70 is not None:
                        raise value_70
                    value_71._cell(5).value = value_78
                    value_81 = None
                    try:
                        value_83 = local_t2p_l14_1e0578a88a_1
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_82 = value_84
                    except PortableFault as value_85:
                        value_81 = value_85
                        value_82 = None
                    if value_81 is not None:
                        raise value_81
                    value_82._cell(7).value = False
        value_86 = None
        try:
            value_88 = local_t2p_l13_7c5e0b83ce_0
            if value_88 is None:
                raise PortableFault(1, None)
            value_89 = value_88._value if not value_88._state else value_88.get()
            value_87 = value_89
        except PortableFault as value_90:
            value_86 = value_90
            value_87 = None
        if value_86 is not None:
            raise value_86
        value_87._cell(1).value = True
        value_91 = local_t2p_l14_1e0578a88a_1
        if value_91 is None:
            raise PortableFault(1, None)
        value_92 = value_91._value if not value_91._state else value_91.get()
        value_93 = (value_92._fields[7].get() if value_92._addressed & (1 << 7) else value_92._fields[7])
        value_94 = not (value_93)
        if value_94:
            value_95 = local_t2p_l14_1e0578a88a_1
            value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_95, True)
        else:
            pass
        value_97 = local_t2p_l13_7c5e0b83ce_0
        if value_97 is None:
            raise PortableFault(1, None)
        value_98 = value_97._value if not value_97._state else value_97.get()
        value_99 = (value_98._fields[3].get() if value_98._addressed & (1 << 3) else value_98._fields[3])
        value_100 = not (value_99)
        if value_100:
            value_101 = local_t2p_l13_7c5e0b83ce_0
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_103 = (value_102._fields[10].get() if value_102._addressed & (1 << 10) else value_102._fields[10])
            if value_103:
                value_104 = None
                try:
                    value_106 = local_t2p_l13_7c5e0b83ce_0
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106._value if not value_106._state else value_106.get()
                    value_105 = value_107
                except PortableFault as value_108:
                    value_104 = value_108
                    value_105 = None
                if value_104 is not None:
                    raise value_104
                value_105._cell(10).value = False
                value_109 = local_t2p_l13_7c5e0b83ce_0
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = (value_110._fields[11].get() if value_110._addressed & (1 << 11) else value_110._fields[11])
                local_t2p_l19_4c1a73dcb3_111 = value_111
                value_113 = None
                try:
                    value_115 = local_t2p_l13_7c5e0b83ce_0
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115._value if not value_115._state else value_115.get()
                    value_114 = value_116
                except PortableFault as value_117:
                    value_113 = value_117
                    value_114 = None
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_113 is not None:
                    raise value_113
                value_114._cell(11).value = value_118
                value_119 = local_t2p_l19_4c1a73dcb3_111
                raise _Return(value_119)
            else:
                pass
            value_120 = local_t2p_l14_1e0578a88a_1
            if value_120 is None:
                raise PortableFault(1, None)
            value_121 = value_120._value if not value_120._state else value_120.get()
            value_122 = (value_121._fields[5].get() if value_121._addressed & (1 << 5) else value_121._fields[5])
            value_123 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_122, False, True)
            raise _Return(value_123)
        else:
            pass
        value_124 = local_t2p_l13_7c5e0b83ce_0
        if value_124 is None:
            raise PortableFault(1, None)
        value_125 = value_124._value if not value_124._state else value_124.get()
        value_126 = (value_125._fields[5].get() if value_125._addressed & (1 << 5) else value_125._fields[5])
        local_t2p_l20_414de710bd_126 = value_126
        value_128 = None
        try:
            value_130 = local_t2p_l13_7c5e0b83ce_0
            if value_130 is None:
                raise PortableFault(1, None)
            value_131 = value_130._value if not value_130._state else value_130.get()
            value_129 = value_131
        except PortableFault as value_132:
            value_128 = value_132
            value_129 = None
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_128 is not None:
            raise value_128
        value_129._cell(5).value = value_133
        value_134 = local_t2p_l13_7c5e0b83ce_0
        if value_134 is None:
            raise PortableFault(1, None)
        value_135 = value_134._value if not value_134._state else value_134.get()
        value_136 = (value_135._fields[4].get() if value_135._addressed & (1 << 4) else value_135._fields[4])
        if value_136:
            value_137 = local_t2p_l20_414de710bd_126
            value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_137, True)
            raise _Return(value_138)
        else:
            pass
        value_139 = local_t2p_l20_414de710bd_126
        value_140 = fn_t2p_rt_generator_ts_iteratorResult_2345__a2bddb015a(state, value_139, True, True)
        raise _Return(value_140)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_next_4800____49211cea50 = False
def fn_t2p_rt_generator_ts_next_4800____49211cea50(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_next_4800____49211cea50"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
    global _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50, unit_51fda80c043a
    if not _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_generator_ts_next_4800____49211cea50 = True
    try:
        value_3 = local_t2p_l21_5df930dc86_0
        value_4 = local_t2p_l22_ac72df1520_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_3, value_5, 0.0, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509 = False
def fn_t2p_rt_generator_ts_finish_4898____30bbfaa509(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_finish_4898____30bbfaa509"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509, unit_51fda80c043a
    if not _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_generator_ts_finish_4898____30bbfaa509 = True
    try:
        value_3 = local_t2p_l23_70c7383ef8_0
        value_4 = local_t2p_l24_80c640f929_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_3, value_5, 1.0, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340 = False
def fn_t2p_rt_generator_ts_fail_4998____efa92da340(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_fail_4998____efa92da340"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
    global _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340, unit_51fda80c043a
    if not _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_generator_ts_fail_4998____efa92da340 = True
    try:
        value_3 = local_t2p_l25_e68f9c066f_0
        value_4 = local_t2p_l26_3953cfda15_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = fn_t2p_rt_generator_ts_resume_2540____ddbd4573e4(state, value_3, value_5, 2.0, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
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
    try:
        value_1 = state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        value_5 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_5, True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_7, True)
        local_t2p_l27_bbe1d21ecf_8 = value_8
        value_10 = local_t2p_l27_bbe1d21ecf_8
        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_10, True)
        local_t2p_l28_fa5f01525c_11 = value_11
        value_13 = local_t2p_l28_fa5f01525c_11
        state.global_t2p_rt_generator_ts_prototypeCache_2287__0aa420212c.value = value_13
        value_14 = local_t2p_l27_bbe1d21ecf_8
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, False, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_14, "constructor", value_15, False, False, True, True)
        value_17 = local_t2p_l27_bbe1d21ecf_8
        def value_18():
            def invoke(argument0, argument1):
                return fn_t2p_rt_generator_ts_next_4800____49211cea50(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_18()
            return _Function(fn_t2p_rt_generator_ts_next_4800____49211cea50, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_next_4800____49211cea50), (state, ))
        value_19 = value_18()
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 1.0, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, "next", value_20, False, True, True, True)
        value_22 = local_t2p_l27_bbe1d21ecf_8
        def value_23():
            def invoke(argument0, argument1):
                return fn_t2p_rt_generator_ts_finish_4898____30bbfaa509(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_23()
            return _Function(fn_t2p_rt_generator_ts_finish_4898____30bbfaa509, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_finish_4898____30bbfaa509), (state, ))
        value_24 = value_23()
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "return", 1.0, value_24, True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_22, "return", value_25, False, True, True, True)
        value_27 = local_t2p_l27_bbe1d21ecf_8
        def value_28():
            def invoke(argument0, argument1):
                return fn_t2p_rt_generator_ts_fail_4998____efa92da340(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_28()
            return _Function(fn_t2p_rt_generator_ts_fail_4998____efa92da340, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_fail_4998____efa92da340), (state, ))
        value_29 = value_28()
        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "throw", 1.0, value_29, True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, "throw", value_30, False, True, True, True)
        value_32 = local_t2p_l27_bbe1d21ecf_8
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_32, "Generator.prototype", True)
        value_34 = local_t2p_l28_fa5f01525c_11
        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0(state, value_34, True)
        value_36 = local_t2p_l28_fa5f01525c_11
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59 = False
def fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
        local_t2p_l31_c45a39a612_2 = local_t2p_l31_c45a39a612_2._value if not local_t2p_l31_c45a39a612_2._state else local_t2p_l31_c45a39a612_2.get()
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59 = True
    try:
        value_4 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_5, True)
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_6, True)
        local_t2p_l32_adacdc6612_7 = value_7
        value_9 = local_t2p_l29_4c5d1997b2_0
        value_10 = local_t2p_l30_f4b3324412_1
        value_11 = local_t2p_l31_c45a39a612_2
        value_12 = local_t2p_l32_adacdc6612_7
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_7caa0dab22(state, value_9, value_10, value_11, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e = False
def fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l35_b2aa569bbd_2 = local_t2p_l35_b2aa569bbd_2._value if not local_t2p_l35_b2aa569bbd_2._state else local_t2p_l35_b2aa569bbd_2.get()
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_jsGeneratorMethod_62_f4e278081e = True
    try:
        value_5 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l37_91a9f6584d_8 = value_8
        value_10 = local_t2p_l33_2273933e52_0
        value_11 = local_t2p_l34_ff37ecc8ca_1
        value_12 = local_t2p_l35_b2aa569bbd_2
        value_13 = local_t2p_l36_817f2a98e4_3
        value_14 = local_t2p_l37_91a9f6584d_8
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8(state, value_10, value_11, value_12, value_13, value_14, True)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450 = False
def fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
        local_t2p_l40_8779ef86a9_2 = local_t2p_l40_8779ef86a9_2._value if not local_t2p_l40_8779ef86a9_2._state else local_t2p_l40_8779ef86a9_2.get()
        local_t2p_l41_2e65edf862_3 = local_t2p_l41_2e65edf862_3._value if not local_t2p_l41_2e65edf862_3._state else local_t2p_l41_2e65edf862_3.get()
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450, unit_a28d0c353178
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450 = True
    try:
        value_5 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
        local_t2p_l42_cf6373f4d7_5 = value_5
        value_7 = local_t2p_l39_f5e4bdac94_1
        value_8 = local_t2p_l40_8779ef86a9_2
        value_9 = local_t2p_l42_cf6373f4d7_5
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a(state, value_7, value_8, value_14, True)
        local_t2p_l43_afdf41e8b9_15 = value_15
        value_17 = None
        try:
            value_19 = local_t2p_l43_afdf41e8b9_15
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = local_t2p_l41_2e65edf862_3
        if value_17 is not None:
            raise value_17
        value_18._cell(4).value = value_22
        value_23 = local_t2p_l42_cf6373f4d7_5
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = local_t2p_l43_afdf41e8b9_15
        value_28 = value_26.capacity
        try:
            value_26.cells.append(_Cell(value_27))
            value_29 = len(value_26.cells)
            value_26.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
            if value_26.capacity != value_28:
                value_26.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_30 = local_t2p_l38_1ba6fabe56_0
        value_31 = local_t2p_l42_cf6373f4d7_5
        value_32 = fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, value_30, value_31, True)
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4 = False
def fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l46_1d7e83e9bb_2 = local_t2p_l46_1d7e83e9bb_2._value if not local_t2p_l46_1d7e83e9bb_2._state else local_t2p_l46_1d7e83e9bb_2.get()
    global _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_generator_ts_jsGeneratorStart_733_ce8b76aeb4 = True
    try:
        value_4 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
        local_t2p_l47_e24738c294_4 = value_4
        value_6 = local_t2p_l45_43479e4ff3_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[12].get() if value_7._addressed & (1 << 12) else value_7._fields[12])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = local_t2p_l47_e24738c294_4
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f, invoke, clone, state._function_code(fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = value_9.capacity
        try:
            value_9.cells.append(_Cell(value_15))
            value_17 = len(value_9.cells)
            value_9.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
            if value_9.capacity != value_16:
                value_9.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_18 = None
        try:
            value_20 = local_t2p_l45_43479e4ff3_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l46_1d7e83e9bb_2
        if value_18 is not None:
            raise value_18
        value_19._cell(4).value = value_23
        value_24 = local_t2p_l47_e24738c294_4
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = local_t2p_l45_43479e4ff3_1
        value_29 = value_27.capacity
        try:
            value_27.cells.append(_Cell(value_28))
            value_30 = len(value_27.cells)
            value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
            if value_27.capacity != value_29:
                value_27.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_31 = None
        try:
            value_33 = local_t2p_l47_e24738c294_4
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_32 = value_34
        except PortableFault as value_35:
            value_31 = value_35
            value_32 = None
        if value_31 is not None:
            raise value_31
        value_32._cell(2).value = True
        value_36 = None
        try:
            try:
                value_38 = local_t2p_l45_43479e4ff3_1
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_38, True)
            except _Thrown as value_37:
                raise
        except BaseException as value_37:
            value_36 = value_37
        if not isinstance(value_36, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_36):
                    value_40 = None
                    try:
                        value_42 = local_t2p_l47_e24738c294_4
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42._value if not value_42._state else value_42.get()
                        value_41 = value_43
                    except PortableFault as value_44:
                        value_40 = value_44
                        value_41 = None
                    if value_40 is not None:
                        raise value_40
                    value_41._cell(2).value = False
            except BaseException as value_37:
                value_36 = value_37
        if value_36 is not None:
            raise value_36
        value_45 = local_t2p_l47_e24738c294_4
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
        if value_47:
            value_48 = local_t2p_l47_e24738c294_4
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
            if value_50:
                value_51 = local_t2p_l47_e24738c294_4
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = (value_52._fields[5].get() if value_52._addressed & (1 << 5) else value_52._fields[5])
                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_53, True)
                raise _Return(value_54)
            else:
                pass
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a generator completed during parameter initialization", True)
            raise _Return(value_55)
        else:
            pass
        value_56 = local_t2p_l44_98e87f3811_0
        value_57 = local_t2p_l47_e24738c294_4
        value_58 = fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, value_56, value_57, True)
        raise _Return(value_58)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771 = False
def fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
        local_t2p_l50_a93244f920_2 = local_t2p_l50_a93244f920_2._value if not local_t2p_l50_a93244f920_2._state else local_t2p_l50_a93244f920_2.get()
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
    try:
        value_4 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2
        value_4 = value_4._value if not value_4._state else value_4.get()
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: yield* outside a running generator", True)
            return None
        else:
            pass
        value_11 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2
        value_11 = value_11._value if not value_11._state else value_11.get()
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = state.global_t2p_rt_generator_ts_running_1776____1c072c8fc2
        value_13 = value_13._value if not value_13._state else value_13.get()
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = len(value_14.cells)
        value_16 = int(value_15) & ((1 << 64) - 1)
        value_17 = float(value_16)
        value_18 = value_17 - 1.0
        value_19 = value_18
        if math.isnan(value_19):
            value_19 = 0
        elif math.isinf(value_19):
            value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
        else:
            value_19 = int(value_19)
        value_20 = int(value_19) & ((1 << 64) - 1)
        if value_20 < 0 or value_20 >= len(value_12.cells):
            raise PortableFault(1, None)
        value_21 = value_12.cells[value_20]
        value_21 = value_21._value if not value_21._state else value_21.get()
        local_t2p_l51_495981ac44_21 = value_21
        value_23 = local_t2p_l49_dfa465f779_1
        value_24 = value_23.tag
        value_25 = value_24 == 0
        value_26 = value_25
        if not value_25:
            value_27 = local_t2p_l49_dfa465f779_1
            value_28 = value_27.tag
            value_29 = value_28 == 1
            value_26 = value_29
        local_t2p_l52_4223434bf1_29 = value_26
        value_31 = local_t2p_l52_4223434bf1_29
        if value_31:
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_32 = value_33
        else:
            value_34 = local_t2p_l49_dfa465f779_1
            value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
            value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
            value_32 = value_36
        local_t2p_l53_5fc9cb59f5_36 = value_32
        value_38 = local_t2p_l53_5fc9cb59f5_36
        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_38, True)
        value_40 = not (value_39)
        if value_40:
            value_41 = local_t2p_l52_4223434bf1_29
            if value_41:
                value_43 = local_t2p_l49_dfa465f779_1
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_43, True)
                value_42 = value_44
            else:
                value_45 = local_t2p_l49_dfa465f779_1
                value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_45, True)
                value_42 = value_46
            value_47 = value_42 + " is not iterable"
            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_47, True)
            return None
        else:
            pass
        value_49 = local_t2p_l53_5fc9cb59f5_36
        value_50 = local_t2p_l49_dfa465f779_1
        value_51 = _Vector([], 0)
        local_t2p_l54_0591951947_51 = _Cell(value_51)
        value_53 = local_t2p_l54_0591951947_51
        value_54 = value_53
        value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_49, value_50, value_54, True)
        local_t2p_l55_88de113ff7_55 = value_55
        value_57 = local_t2p_l55_88de113ff7_55
        value_58 = value_57.tag
        value_59 = value_58 != 7
        if value_59:
            value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Result of the Symbol.iterator method is not an object", True)
            return None
        else:
            pass
        value_61 = None
        try:
            value_63 = local_t2p_l51_495981ac44_21
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_62 = value_64
        except PortableFault as value_65:
            value_61 = value_65
            value_62 = None
        value_66 = local_t2p_l55_88de113ff7_55
        if value_61 is not None:
            raise value_61
        value_62._cell(7).value = value_66
        value_67 = None
        try:
            value_69 = local_t2p_l51_495981ac44_21
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_68 = value_70
        except PortableFault as value_71:
            value_67 = value_71
            value_68 = None
        value_72 = local_t2p_l55_88de113ff7_55
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "next", True)
        if value_67 is not None:
            raise value_67
        value_68._cell(8).value = value_73
        value_74 = None
        try:
            value_76 = local_t2p_l51_495981ac44_21
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_75 = value_77
        except PortableFault as value_78:
            value_74 = value_78
            value_75 = None
        value_79 = local_t2p_l50_a93244f920_2
        if value_74 is not None:
            raise value_74
        value_75._cell(9).value = value_79
        value_80 = local_t2p_l51_495981ac44_21
        value_81 = local_t2p_l48_6e13c3f6c3_0
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_83 = fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, value_80, value_81, value_82, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e = False
def fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l58_6c79e4146d_2 = local_t2p_l58_6c79e4146d_2._value if not local_t2p_l58_6c79e4146d_2._state else local_t2p_l58_6c79e4146d_2.get()
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
    global _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e, unit_51fda80c043a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_delegateStep_8928____13f4658a0e = True
    try:
        value_5 = local_t2p_l56_3eec12e389_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
        local_t2p_l60_9f8a8b22eb_7 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l61_2f58a2b6a6_9 = _Cell(value_9)
        value_11 = local_t2p_l59_1390630493_3
        value_12 = value_11 == 0.0
        if value_12:
            value_13 = local_t2p_l56_3eec12e389_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[8].get() if value_14._addressed & (1 << 8) else value_14._fields[8])
            value_16 = local_t2p_l60_9f8a8b22eb_7
            value_17 = local_t2p_l58_6c79e4146d_2
            value_18 = _Cell(value_17)
            value_19 = _Vector([value_18], 1)
            local_t2p_l62_b3013a9588_19 = _Cell(value_19)
            value_21 = local_t2p_l62_b3013a9588_19
            value_22 = value_21
            value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_15, value_16, value_22, True)
            local_t2p_l61_2f58a2b6a6_9._value = value_23
            local_t2p_l61_2f58a2b6a6_9._state = 0
        else:
            value_24 = local_t2p_l59_1390630493_3
            value_25 = value_24 == 2.0
            if value_25:
                value_26 = local_t2p_l60_9f8a8b22eb_7
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "throw", True)
                local_t2p_l63_db453540ac_27 = value_27
                value_29 = local_t2p_l63_db453540ac_27
                value_30 = value_29.tag
                value_31 = value_30 == 0
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l63_db453540ac_27
                    value_34 = value_33.tag
                    value_35 = value_34 == 1
                    value_32 = value_35
                if value_32:
                    value_36 = local_t2p_l60_9f8a8b22eb_7
                    value_37 = fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990(state, value_36, True)
                    value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "The iterator does not provide a 'throw' method", True)
                    return None
                else:
                    pass
                value_39 = local_t2p_l63_db453540ac_27
                value_40 = local_t2p_l60_9f8a8b22eb_7
                value_41 = local_t2p_l58_6c79e4146d_2
                value_42 = _Cell(value_41)
                value_43 = _Vector([value_42], 1)
                local_t2p_l64_adcd6ff785_43 = _Cell(value_43)
                value_45 = local_t2p_l64_adcd6ff785_43
                value_46 = value_45
                value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_39, value_40, value_46, True)
                local_t2p_l61_2f58a2b6a6_9._value = value_47
                local_t2p_l61_2f58a2b6a6_9._state = 0
            else:
                value_48 = local_t2p_l60_9f8a8b22eb_7
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "return", True)
                local_t2p_l65_f9c133897b_49 = value_49
                value_51 = local_t2p_l65_f9c133897b_49
                value_52 = value_51.tag
                value_53 = value_52 == 0
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l65_f9c133897b_49
                    value_56 = value_55.tag
                    value_57 = value_56 == 1
                    value_54 = value_57
                if value_54:
                    value_58 = local_t2p_l57_b6d032597d_1
                    value_59 = local_t2p_l58_6c79e4146d_2
                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_58, value_59, True)
                    return None
                else:
                    pass
                value_61 = local_t2p_l65_f9c133897b_49
                value_62 = local_t2p_l60_9f8a8b22eb_7
                value_63 = local_t2p_l58_6c79e4146d_2
                value_64 = _Cell(value_63)
                value_65 = _Vector([value_64], 1)
                local_t2p_l66_5e235f308e_65 = _Cell(value_65)
                value_67 = local_t2p_l66_5e235f308e_65
                value_68 = value_67
                value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_61, value_62, value_68, True)
                local_t2p_l61_2f58a2b6a6_9._value = value_69
                local_t2p_l61_2f58a2b6a6_9._state = 0
                value_70 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
                value_71 = value_70.tag
                value_72 = value_71 != 7
                if value_72:
                    value_73 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
                    value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_73, True)
                    value_75 = "Iterator result " + value_74
                    value_76 = value_75 + " is not an object"
                    value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_76, True)
                    return None
                else:
                    pass
                value_78 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "done", True)
                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
                if value_80:
                    value_81 = local_t2p_l57_b6d032597d_1
                    value_82 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
                    value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "value", True)
                    value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_81, value_83, True)
                    return None
                else:
                    pass
                value_85 = local_t2p_l56_3eec12e389_0
                value_86 = local_t2p_l57_b6d032597d_1
                value_87 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
                value_88 = fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, value_85, value_86, value_87, True)
                return None
        value_89 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
        value_90 = value_89.tag
        value_91 = value_90 != 7
        if value_91:
            value_92 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
            value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_92, True)
            value_94 = "Iterator result " + value_93
            value_95 = value_94 + " is not an object"
            value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_95, True)
            return None
        else:
            pass
        value_97 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_97, "done", True)
        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_98, True)
        if value_99:
            value_100 = None
            try:
                value_102 = local_t2p_l57_b6d032597d_1
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_101 = value_103
            except PortableFault as value_104:
                value_100 = value_104
                value_101 = None
            value_105 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, "value", True)
            if value_100 is not None:
                raise value_100
            value_101._cell(5).value = value_106
            value_107 = None
            try:
                value_109 = local_t2p_l57_b6d032597d_1
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_108 = value_110
            except PortableFault as value_111:
                value_107 = value_111
                value_108 = None
            value_112 = local_t2p_l56_3eec12e389_0
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = (value_113._fields[9].get() if value_113._addressed & (1 << 9) else value_113._fields[9])
            if value_107 is not None:
                raise value_107
            value_108._cell(4).value = value_114
            value_115 = None
            try:
                value_117 = local_t2p_l57_b6d032597d_1
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117._value if not value_117._state else value_117.get()
                value_116 = value_118
            except PortableFault as value_119:
                value_115 = value_119
                value_116 = None
            if value_115 is not None:
                raise value_115
            value_116._cell(7).value = False
            return None
        else:
            pass
        value_120 = local_t2p_l56_3eec12e389_0
        value_121 = local_t2p_l57_b6d032597d_1
        value_122 = local_t2p_l61_2f58a2b6a6_9._value if not local_t2p_l61_2f58a2b6a6_9._state else local_t2p_l61_2f58a2b6a6_9.get()
        value_123 = fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, value_120, value_121, value_122, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_generator_ts_suspendDelegate_1031_95ca602126"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
        local_t2p_l68_7c1e8a52bd_1 = local_t2p_l68_7c1e8a52bd_1._value if not local_t2p_l68_7c1e8a52bd_1._state else local_t2p_l68_7c1e8a52bd_1.get()
        local_t2p_l69_b7c6e616fa_2 = local_t2p_l69_b7c6e616fa_2._value if not local_t2p_l69_b7c6e616fa_2._state else local_t2p_l69_b7c6e616fa_2.get()
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l67_c324e1f797_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        if value_4 is not None:
            raise value_4
        value_5._cell(6).value = True
        value_9 = None
        try:
            value_11 = local_t2p_l67_c324e1f797_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        if value_9 is not None:
            raise value_9
        value_10._cell(10).value = True
        value_14 = None
        try:
            value_16 = local_t2p_l67_c324e1f797_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_15 = value_17
        except PortableFault as value_18:
            value_14 = value_18
            value_15 = None
        value_19 = local_t2p_l69_b7c6e616fa_2
        if value_14 is not None:
            raise value_14
        value_15._cell(11).value = value_19
        value_20 = None
        try:
            value_22 = local_t2p_l68_7c1e8a52bd_1
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_21 = value_23
        except PortableFault as value_24:
            value_20 = value_24
            value_21 = None
        if value_20 is not None:
            raise value_20
        value_21._cell(7).value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990 = False
def fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990(state, local_t2p_l70_df915044d4_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
    global _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_closeDelegate_10521__68646b5990 = True
    try:
        value_2 = local_t2p_l70_df915044d4_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "return", True)
        local_t2p_l71_410ee583b3_3 = value_3
        value_5 = local_t2p_l71_410ee583b3_3
        value_6 = value_5.tag
        value_7 = value_6 == 0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l71_410ee583b3_3
            value_10 = value_9.tag
            value_11 = value_10 == 1
            value_8 = value_11
        if value_8:
            return None
        else:
            pass
        value_12 = local_t2p_l71_410ee583b3_3
        value_13 = local_t2p_l70_df915044d4_0
        value_14 = _Vector([], 0)
        local_t2p_l72_8a8b358134_14 = _Cell(value_14)
        value_16 = local_t2p_l72_8a8b358134_14
        value_17 = value_16
        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_13, value_17, True)
        local_t2p_l73_0c46b7f83c_18 = value_18
        value_20 = local_t2p_l73_0c46b7f83c_18
        value_21 = value_20.tag
        value_22 = value_21 != 7
        if value_22:
            value_23 = local_t2p_l73_0c46b7f83c_18
            value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_23, True)
            value_25 = "Iterator result " + value_24
            value_26 = value_25 + " is not an object"
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5 = False
def fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
    global _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_generator_ts_generatorObject_1084_a0311034c5 = True
    try:
        value_3 = local_t2p_l74_dfd2936577_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "prototype", True)
        local_t2p_l76_7abea40ec6_4 = value_4
        value_6 = local_t2p_l76_7abea40ec6_4
        value_7 = value_6.tag
        value_8 = value_7 == 7
        if value_8:
            value_10 = local_t2p_l76_7abea40ec6_4
            value_9 = value_10
        else:
            value_11 = fn_t2p_rt_generator_ts_generatorPrototype_5_a4bc7ecba5(state)
            value_9 = value_11
        local_t2p_l77_93acd82ba8_11 = value_9
        value_13 = local_t2p_l77_93acd82ba8_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(25, ())
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_13, value_14, True)
        local_t2p_l78_74f2c69a00_15 = value_15
        value_17 = state.global_t2p_rt_generator_ts_states_2169____fb8c907eca
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = local_t2p_l78_74f2c69a00_15
        value_19 = local_t2p_l75_8904cfc5f1_1
        if not isinstance(value_17, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_17.check(state._heap, value_18, 1, "t2p: invalid weak-table handle")
        value_17.set_entry(value_18, value_19)
        value_20 = local_t2p_l78_74f2c69a00_15
        value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_20, True)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3, _by_value=False):
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_3418___cc111d45f3"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
        local_t2p_l81_ac80d6242e_2 = local_t2p_l81_ac80d6242e_2._value if not local_t2p_l81_ac80d6242e_2._state else local_t2p_l81_ac80d6242e_2.get()
        local_t2p_l82_620cd159b2_3 = local_t2p_l82_620cd159b2_3._value if not local_t2p_l82_620cd159b2_3._state else local_t2p_l82_620cd159b2_3.get()
    try:
        value_5 = local_t2p_l81_ac80d6242e_2
        value_6 = local_t2p_l82_620cd159b2_3
        value_7 = local_t2p_l79_e582939d8a_0
        value_8 = local_t2p_l80_57d75c6e32_1
        value_9 = fn_t2p_rt_generator_ts_resumeOwned_3538____afc2510932(state, value_5, value_6, value_7, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_6780___6fe9c84cba"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l85_d19e62c43f_2 = local_t2p_l85_d19e62c43f_2._value if not local_t2p_l85_d19e62c43f_2._state else local_t2p_l85_d19e62c43f_2.get()
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l83_8862fa430a_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        if value_4 is not None:
            raise value_4
        value_5._cell(3).value = True
        value_9 = None
        try:
            value_11 = local_t2p_l83_8862fa430a_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l84_b80febd6a6_1
        if value_9 is not None:
            raise value_9
        value_10._cell(4).value = value_14
        value_15 = None
        try:
            value_17 = local_t2p_l83_8862fa430a_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_16 = value_18
        except PortableFault as value_19:
            value_15 = value_19
            value_16 = None
        value_20 = local_t2p_l85_d19e62c43f_2
        if value_15 is not None:
            raise value_15
        value_16._cell(5).value = value_20
        value_21 = None
        try:
            value_23 = local_t2p_l83_8862fa430a_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_22 = value_24
        except PortableFault as value_25:
            value_21 = value_25
            value_22 = None
        value_26 = _Vector([], 0)
        local_t2p_l86_e42fdd540d_26 = _Cell(value_26)
        value_28 = local_t2p_l86_e42fdd540d_26
        value_29 = value_28
        if value_21 is not None:
            raise value_21
        value_22._cell(0).value = value_29
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_generator_ts_t2p_static_fn_7475___6078060b6f"
    if not _by_value:
        local_t2p_l87_b8501ed3b0_0 = local_t2p_l87_b8501ed3b0_0._value if not local_t2p_l87_b8501ed3b0_0._state else local_t2p_l87_b8501ed3b0_0.get()
        local_t2p_l88_53a4f681e3_1 = local_t2p_l88_53a4f681e3_1._value if not local_t2p_l88_53a4f681e3_1._state else local_t2p_l88_53a4f681e3_1.get()
        local_t2p_l89_8ab40717a2_2 = local_t2p_l89_8ab40717a2_2._value if not local_t2p_l89_8ab40717a2_2._state else local_t2p_l89_8ab40717a2_2.get()
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l87_b8501ed3b0_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        if value_4 is not None:
            raise value_4
        value_5._cell(3).value = True
        value_9 = None
        try:
            value_11 = local_t2p_l87_b8501ed3b0_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l88_53a4f681e3_1
        if value_9 is not None:
            raise value_9
        value_10._cell(4).value = value_14
        value_15 = None
        try:
            value_17 = local_t2p_l87_b8501ed3b0_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_16 = value_18
        except PortableFault as value_19:
            value_15 = value_19
            value_16 = None
        value_20 = local_t2p_l89_8ab40717a2_2
        if value_15 is not None:
            raise value_15
        value_16._cell(5).value = value_20
        value_21 = None
        try:
            value_23 = local_t2p_l87_b8501ed3b0_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_22 = value_24
        except PortableFault as value_25:
            value_21 = value_25
            value_22 = None
        value_26 = _Vector([], 0)
        local_t2p_l90_7eadb0def4_26 = _Cell(value_26)
        value_28 = local_t2p_l90_7eadb0def4_26
        value_29 = value_28
        if value_21 is not None:
            raise value_21
        value_22._cell(0).value = value_29
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_generator_ts_running_1776___initi_82935e23da(state):
    "Generated function: fn_t2p_rt_generator_ts_running_1776___initi_82935e23da"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_generator_ts_states_2169___initia_5592357fe3(state):
    "Generated function: fn_t2p_rt_generator_ts_states_2169___initia_5592357fe3"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_generator_ts_missingState_2241____71807e0499(state):
    "Generated function: fn_t2p_rt_generator_ts_missingState_2241____71807e0499"
    try:
        value_1 = fn_t2p_rt_generator_ts_newState_1388____5d116b4fa6(state)
        return value_1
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
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result
