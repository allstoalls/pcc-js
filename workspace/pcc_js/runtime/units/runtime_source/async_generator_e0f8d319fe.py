# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f67656e657261746f725f7473_s4173796e6347656e657261746f72526571756573745f31333935"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_capability_38a5be91af(self):
        return self._cell(2)

class Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f67656e657261746f725f7473_s44656c6567617465644974657261746f725f31373232"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_synchronous_c1c96793d6(self):
        return self._cell(0)

    @property
    def _slot_iterator_ef9baedff2(self):
        return self._cell(1)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(2)

    @property
    def _slot_continuation_18274cfeee(self):
        return self._cell(3)

class Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f67656e657261746f725f7473_s4173796e6347656e657261746f7253746174655f31383336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_delegated_cb04073e57(self):
        return self._cell(0)

    @property
    def _slot_frames_594cfd2607(self):
        return self._cell(1)

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(2)

    @property
    def _slot_queue_00b109cf11(self):
        return self._cell(3)

    @property
    def _slot_head_9f2e6d33a3(self):
        return self._cell(4)

_linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507 = False
def fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    global _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507 = True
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

_linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227 = False
def fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_settle_3065____1622931227"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
        local_t2p_l10_bfb1783f2d_3 = local_t2p_l10_bfb1783f2d_3._value if not local_t2p_l10_bfb1783f2d_3._state else local_t2p_l10_bfb1783f2d_3.get()
    global _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_settle_3065____1622931227 = True
    try:
        value_5 = local_t2p_l8_73d7c64049_1
        value_6 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = value_5 == value_6
        if value_7:
            value_8 = local_t2p_l7_cf2c831fd4_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_12 = local_t2p_l9_48b1474cb7_2
            value_13 = _Cell(value_12)
            value_14 = _Vector([value_13], 1)
            local_t2p_l11_3de17e38ad_14 = _Cell(value_14)
            value_16 = local_t2p_l11_3de17e38ad_14
            value_17 = value_16
            value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_10, value_11, value_17, True)
        else:
            value_19 = local_t2p_l7_cf2c831fd4_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = local_t2p_l9_48b1474cb7_2
            value_24 = local_t2p_l10_bfb1783f2d_3
            value_25 = fn_t2p_rt_async_generator_ts_iteratorResult_2249f3f507(state, value_23, value_24, True)
            value_26 = _Cell(value_25)
            value_27 = _Vector([value_26], 1)
            local_t2p_l12_ce5cecb714_27 = _Cell(value_27)
            value_29 = local_t2p_l12_ce5cecb714_27
            value_30 = value_29
            value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_21, value_22, value_30, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, local_t2p_l13_7c5e0b83ce_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
    _leaf_result = None
    value_2 = local_t2p_l13_7c5e0b83ce_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
    if value_4 is None:
        raise PortableFault(1, None)
    value_5 = value_4._value if not value_4._state else value_4.get()
    value_6 = len(value_5.cells)
    value_7 = int(value_6) & ((1 << 64) - 1)
    value_8 = float(value_7)
    value_9 = local_t2p_l13_7c5e0b83ce_0
    if value_9 is None:
        raise PortableFault(1, None)
    value_10 = value_9._value if not value_9._state else value_9.get()
    value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
    value_12 = value_8 - value_11
    _leaf_result = value_12
    return _leaf_result

def fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_completeStep_3_5302851592"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
        local_t2p_l16_0ee134e0ea_2 = local_t2p_l16_0ee134e0ea_2._value if not local_t2p_l16_0ee134e0ea_2._state else local_t2p_l16_0ee134e0ea_2.get()
        local_t2p_l17_abcbcd630c_3 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
    try:
        value_5 = local_t2p_l14_1e0578a88a_0
        value_6 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_5, True)
        value_7 = value_6 == 0.0
        if value_7:
            return None
        else:
            pass
        value_8 = local_t2p_l14_1e0578a88a_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l14_1e0578a88a_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
        value_15 = value_14
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        if value_16 < 0 or value_16 >= len(value_11.cells):
            raise PortableFault(1, None)
        value_17 = value_11.cells[value_16]
        value_17 = value_17._value if not value_17._state else value_17.get()
        local_t2p_l18_8601e4b9fd_17 = value_17
        value_19 = None
        try:
            value_21 = local_t2p_l14_1e0578a88a_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l14_1e0578a88a_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
        value_27 = value_26 + 1.0
        if value_19 is not None:
            raise value_19
        value_20._cell(4).value = value_27
        value_28 = local_t2p_l14_1e0578a88a_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
        value_31 = local_t2p_l14_1e0578a88a_0
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = len(value_34.cells)
        value_36 = int(value_35) & ((1 << 64) - 1)
        value_37 = float(value_36)
        value_38 = value_30 == value_37
        if value_38:
            value_39 = None
            try:
                value_41 = local_t2p_l14_1e0578a88a_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_40 = value_42
            except PortableFault as value_43:
                value_39 = value_43
                value_40 = None
            value_44 = _Vector([], 0)
            local_t2p_l19_4c1a73dcb3_44 = _Cell(value_44)
            value_46 = local_t2p_l19_4c1a73dcb3_44
            value_47 = value_46
            if value_39 is not None:
                raise value_39
            value_40._cell(3).value = value_47
            value_48 = None
            try:
                value_50 = local_t2p_l14_1e0578a88a_0
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_49 = value_51
            except PortableFault as value_52:
                value_48 = value_52
                value_49 = None
            if value_48 is not None:
                raise value_48
            value_49._cell(4).value = 0.0
        else:
            value_53 = local_t2p_l14_1e0578a88a_0
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
            value_56 = value_55 >= 16.0
            value_57 = value_56
            if value_56:
                value_58 = local_t2p_l14_1e0578a88a_0
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[4].get() if value_59._addressed & (1 << 4) else value_59._fields[4])
                value_61 = value_60 * 2.0
                value_62 = local_t2p_l14_1e0578a88a_0
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = len(value_65.cells)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = float(value_67)
                value_69 = value_61 >= value_68
                value_57 = value_69
            if value_57:
                value_70 = _Vector([], 0)
                local_t2p_l20_414de710bd_70 = _Cell(value_70)
                value_72 = local_t2p_l20_414de710bd_70
                value_73 = value_72
                local_t2p_l21_5df930dc86_73 = value_73
                value_75 = local_t2p_l14_1e0578a88a_0
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                local_t2p_l22_ac72df1520_77 = value_77
                while True:
                    value_79 = local_t2p_l22_ac72df1520_77
                    value_80 = local_t2p_l14_1e0578a88a_0
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_82 = (value_81._fields[3].get() if value_81._addressed & (1 << 3) else value_81._fields[3])
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = len(value_83.cells)
                    value_85 = int(value_84) & ((1 << 64) - 1)
                    value_86 = float(value_85)
                    value_87 = value_79 < value_86
                    value_88 = value_87
                    if not value_88:
                        break
                    try:
                        value_89 = local_t2p_l21_5df930dc86_73
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_91 = local_t2p_l14_1e0578a88a_0
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91._value if not value_91._state else value_91.get()
                        value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93._value if not value_93._state else value_93.get()
                        value_95 = local_t2p_l22_ac72df1520_77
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
                        value_98 = value_94.cells[value_97]
                        value_98 = value_98._value if not value_98._state else value_98.get()
                        value_99 = value_90.capacity
                        try:
                            value_90.cells.append(_Cell(value_98))
                            value_100 = len(value_90.cells)
                            value_90.capacity = value_99 if value_100 <= value_99 else max(value_100, max(1, value_99 * 2))
                            if value_90.capacity != value_99:
                                value_90.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_101 = local_t2p_l22_ac72df1520_77
                        value_102 = value_101 + 1.0
                        local_t2p_l22_ac72df1520_77 = value_102
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_103 = None
                try:
                    value_105 = local_t2p_l14_1e0578a88a_0
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_104 = value_106
                except PortableFault as value_107:
                    value_103 = value_107
                    value_104 = None
                value_108 = local_t2p_l21_5df930dc86_73
                if value_103 is not None:
                    raise value_103
                value_104._cell(3).value = value_108
                value_109 = None
                try:
                    value_111 = local_t2p_l14_1e0578a88a_0
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111._value if not value_111._state else value_111.get()
                    value_110 = value_112
                except PortableFault as value_113:
                    value_109 = value_113
                    value_110 = None
                if value_109 is not None:
                    raise value_109
                value_110._cell(4).value = 0.0
            else:
                pass
        value_114 = local_t2p_l18_8601e4b9fd_17
        if value_114 is None:
            raise PortableFault(1, None)
        value_115 = value_114._value if not value_114._state else value_114.get()
        value_116 = (value_115._fields[2].get() if value_115._addressed & (1 << 2) else value_115._fields[2])
        value_117 = local_t2p_l15_c11a0aeb31_1
        value_118 = local_t2p_l16_0ee134e0ea_2
        value_119 = local_t2p_l17_abcbcd630c_3
        value_120 = fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, value_116, value_117, value_118, value_119, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, local_t2p_l23_70c7383ef8_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l23_70c7383ef8_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e
        value_7 = value_7._value if not value_7._state else value_7.get()
        if value_2 is not None:
            raise value_2
        value_3._cell(2).value = value_7
        value_8 = None
        try:
            value_10 = local_t2p_l23_70c7383ef8_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = _Vector([], 0)
        local_t2p_l24_80c640f929_13 = _Cell(value_13)
        value_15 = local_t2p_l24_80c640f929_13
        value_16 = value_15
        if value_8 is not None:
            raise value_8
        value_9._cell(1).value = value_16
        value_17 = None
        try:
            value_19 = local_t2p_l23_70c7383ef8_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = _Vector([], 0)
        local_t2p_l25_e68f9c066f_22 = _Cell(value_22)
        value_24 = local_t2p_l25_e68f9c066f_22
        value_25 = value_24
        if value_17 is not None:
            raise value_17
        value_18._cell(0).value = value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387 = False
def fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, local_t2p_l26_3953cfda15_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
    global _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387 = True
    try:
        while True:
            value_2 = True
            if not value_2:
                break
            try:
                value_3 = local_t2p_l26_3953cfda15_0
                value_4 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_3, True)
                value_5 = value_4 == 0.0
                if value_5:
                    value_6 = local_t2p_l26_3953cfda15_0
                    value_7 = fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, value_6, True)
                    return None
                else:
                    pass
                value_8 = local_t2p_l26_3953cfda15_0
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8._value if not value_8._state else value_8.get()
                value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = local_t2p_l26_3953cfda15_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_11.cells):
                    raise PortableFault(1, None)
                value_17 = value_11.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                local_t2p_l27_bbe1d21ecf_17 = value_17
                value_19 = local_t2p_l27_bbe1d21ecf_17
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
                value_22 = value_22._value if not value_22._state else value_22.get()
                value_23 = value_21 == value_22
                if value_23:
                    value_24 = local_t2p_l26_3953cfda15_0
                    value_25 = fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, value_24, True)
                    return None
                else:
                    pass
                value_26 = local_t2p_l26_3953cfda15_0
                value_27 = local_t2p_l27_bbe1d21ecf_17
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                value_30 = local_t2p_l27_bbe1d21ecf_17
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
                value_33 = value_33._value if not value_33._state else value_33.get()
                value_34 = value_32 == value_33
                if value_34:
                    value_36 = local_t2p_l27_bbe1d21ecf_17
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                    value_35 = value_38
                else:
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_35 = value_39
                value_40 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_26, value_29, value_35, True, True)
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

_linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8 = False
def fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, local_t2p_l28_fa5f01525c_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
    global _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l28_fa5f01525c_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b
        value_7 = value_7._value if not value_7._state else value_7.get()
        if value_2 is not None:
            raise value_2
        value_3._cell(2).value = value_7
        value_8 = local_t2p_l28_fa5f01525c_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l28_fa5f01525c_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
        value_15 = value_14
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        if value_16 < 0 or value_16 >= len(value_11.cells):
            raise PortableFault(1, None)
        value_17 = value_11.cells[value_16]
        value_17 = value_17._value if not value_17._state else value_17.get()
        local_t2p_l29_4c5d1997b2_17 = value_17
        value_19 = local_t2p_l28_fa5f01525c_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_24, True)
        local_t2p_l30_f4b3324412_25 = value_25
        value_27 = local_t2p_l28_fa5f01525c_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_32, True)
        local_t2p_l31_c45a39a612_33 = value_33
        value_35 = None
        try:
            try:
                value_37 = local_t2p_l29_4c5d1997b2_17
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                value_40 = local_t2p_l30_f4b3324412_25
                value_41 = local_t2p_l31_c45a39a612_33
                value_42 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_39, value_40, value_41, True)
            except _Thrown as value_36:
                if value_36.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l32_adacdc6612_42 = _Cell(value_36.value)
                    value_44 = local_t2p_l28_fa5f01525c_0
                    value_45 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    value_46 = local_t2p_l32_adacdc6612_42._value if not local_t2p_l32_adacdc6612_42._state else local_t2p_l32_adacdc6612_42.get()
                    value_47 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_44, value_45, value_46, True, True)
                    value_48 = local_t2p_l28_fa5f01525c_0
                    value_49 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_48, True)
                else:
                    raise
        except BaseException as value_36:
            value_35 = value_36
        if not isinstance(value_35, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_35):
                    pass
            except BaseException as value_36:
                value_35 = value_36
        if value_35 is not None:
            raise value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714 = False
def fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l35_b2aa569bbd_2 = local_t2p_l35_b2aa569bbd_2._value if not local_t2p_l35_b2aa569bbd_2._state else local_t2p_l35_b2aa569bbd_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714 = True
    try:
        value_4 = local_t2p_l33_2273933e52_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = 0.0
        if math.isnan(value_8):
            value_8 = 0
        elif math.isinf(value_8):
            value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
        else:
            value_8 = int(value_8)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if value_9 < 0 or value_9 >= len(value_7.cells):
            raise PortableFault(1, None)
        value_10 = value_7.cells[value_9]
        value_10 = value_10._value if not value_10._state else value_10.get()
        local_t2p_l36_817f2a98e4_10 = value_10
        value_12 = None
        try:
            value_14 = local_t2p_l36_817f2a98e4_10
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        if value_12 is not None:
            raise value_12
        value_13._cell(7).value = False
        value_17 = local_t2p_l33_2273933e52_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = len(value_20.cells)
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = float(value_22)
        value_24 = value_23 > 0.0
        if value_24:
            value_25 = local_t2p_l33_2273933e52_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = 0.0
            if math.isnan(value_29):
                value_29 = 0
            elif math.isinf(value_29):
                value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
            else:
                value_29 = int(value_29)
            value_30 = int(value_29) & ((1 << 64) - 1)
            if value_30 < 0 or value_30 >= len(value_28.cells):
                raise PortableFault(1, None)
            value_31 = value_28.cells[value_30]
            value_31 = value_31._value if not value_31._state else value_31.get()
            local_t2p_l37_91a9f6584d_31 = value_31
            value_33 = None
            try:
                value_35 = local_t2p_l33_2273933e52_0
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_34 = value_36
            except PortableFault as value_37:
                value_33 = value_37
                value_34 = None
            value_38 = _Vector([], 0)
            local_t2p_l38_1ba6fabe56_38 = _Cell(value_38)
            value_40 = local_t2p_l38_1ba6fabe56_38
            value_41 = value_40
            if value_33 is not None:
                raise value_33
            value_34._cell(0).value = value_41
            value_42 = None
            try:
                value_44 = local_t2p_l36_817f2a98e4_10
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_43 = value_45
            except PortableFault as value_46:
                value_42 = value_46
                value_43 = None
            value_47 = local_t2p_l34_ff37ecc8ca_1
            value_48 = _Cell(value_47)
            value_49 = local_t2p_l35_b2aa569bbd_2
            value_50 = _Cell(value_49)
            value_51 = local_t2p_l37_91a9f6584d_31
            value_52 = _Cell(value_51)
            def value_53(capture0, capture1, capture2):
                def invoke(argument3):
                    return fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_54 = capture0._value if not capture0._state else capture0.get()
                    value_55 = _Cell(value_54)
                    value_56 = capture1._value if not capture1._state else capture1.get()
                    value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                    value_58 = _Cell(value_57)
                    value_59 = capture2._value if not capture2._state else capture2.get()
                    value_60 = _Cell(value_59)
                    return value_53(value_55, value_58, value_60)
                return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa), (state, capture0, capture1, capture2,))
            value_61 = value_53(value_48, value_50, value_52)
            if value_42 is not None:
                raise value_42
            value_43._cell(4).value = value_61
        else:
            value_62 = local_t2p_l34_ff37ecc8ca_1
            value_63 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
            value_63 = value_63._value if not value_63._state else value_63.get()
            value_64 = value_62 == value_63
            if value_64:
                value_65 = None
                try:
                    value_67 = local_t2p_l36_817f2a98e4_10
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_66 = value_68
                except PortableFault as value_69:
                    value_65 = value_69
                    value_66 = None
                value_70 = local_t2p_l35_b2aa569bbd_2
                if value_65 is not None:
                    raise value_65
                value_66._cell(5).value = value_70
            else:
                value_71 = local_t2p_l34_ff37ecc8ca_1
                value_72 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
                value_72 = value_72._value if not value_72._state else value_72.get()
                value_73 = value_71 == value_72
                if value_73:
                    value_74 = local_t2p_l36_817f2a98e4_10
                    value_75 = local_t2p_l35_b2aa569bbd_2
                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_74, value_75, True)
                else:
                    value_77 = local_t2p_l36_817f2a98e4_10
                    value_78 = local_t2p_l35_b2aa569bbd_2
                    value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_77, value_78, True)
        value_80 = local_t2p_l36_817f2a98e4_10
        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_80, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46 = False
def fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46 = True
    try:
        value_4 = local_t2p_l39_f5e4bdac94_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = 0.0
        if math.isnan(value_8):
            value_8 = 0
        elif math.isinf(value_8):
            value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
        else:
            value_8 = int(value_8)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if value_9 < 0 or value_9 >= len(value_7.cells):
            raise PortableFault(1, None)
        value_10 = value_7.cells[value_9]
        value_10 = value_10._value if not value_10._state else value_10.get()
        local_t2p_l42_cf6373f4d7_10 = value_10
        value_12 = None
        try:
            value_14 = local_t2p_l39_f5e4bdac94_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        value_17 = state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc
        value_17 = value_17._value if not value_17._state else value_17.get()
        if value_12 is not None:
            raise value_12
        value_13._cell(2).value = value_17
        value_18 = local_t2p_l39_f5e4bdac94_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l42_cf6373f4d7_10
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                value_25 = capture1._value if not capture1._state else capture1.get()
                value_26 = _Cell(value_25)
                return value_22(value_24, value_26)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4), (state, capture0, capture1,))
        value_27 = value_22(value_19, value_21)
        local_t2p_l43_afdf41e8b9_27 = value_27
        value_29 = local_t2p_l40_8779ef86a9_1
        value_30 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = value_29 != value_30
        if value_31:
            value_32 = local_t2p_l43_afdf41e8b9_27
            value_33 = local_t2p_l40_8779ef86a9_1
            value_34 = local_t2p_l41_2e65edf862_2
            if value_32 is None:
                raise PortableFault(1, None)
            value_35 = value_32.invoke(value_33, value_34)
            raise _Return(None)
        else:
            pass
        value_36 = None
        try:
            value_38 = local_t2p_l42_cf6373f4d7_10
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_37 = value_39
        except PortableFault as value_40:
            value_36 = value_40
            value_37 = None
        if value_36 is not None:
            raise value_36
        value_37._cell(7).value = True
        value_41 = local_t2p_l43_afdf41e8b9_27
        value_42 = _Cell(value_41)
        def value_43(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = value_44.clone() if value_44 is not None else None
                value_46 = _Cell(value_45)
                return value_43(value_46)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a), (state, capture0,))
        value_47 = value_43(value_42)
        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_47, True)
        local_t2p_l44_98e87f3811_48 = value_48
        value_50 = local_t2p_l39_f5e4bdac94_0
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l43_afdf41e8b9_27
        value_53 = _Cell(value_52)
        def value_54(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_55 = capture0._value if not capture0._state else capture0.get()
                value_56 = _Cell(value_55)
                value_57 = capture1._value if not capture1._state else capture1.get()
                value_58 = value_57.clone() if value_57 is not None else None
                value_59 = _Cell(value_58)
                return value_54(value_56, value_59)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935), (state, capture0, capture1,))
        value_60 = value_54(value_51, value_53)
        value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_60, True)
        local_t2p_l45_43479e4ff3_61 = value_61
        value_63 = None
        try:
            try:
                value_65 = local_t2p_l41_2e65edf862_2
                value_66 = local_t2p_l44_98e87f3811_48
                value_67 = local_t2p_l45_43479e4ff3_61
                value_68 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_65, value_66, value_67, True)
            except _Thrown as value_64:
                if value_64.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l46_1d7e83e9bb_68 = _Cell(value_64.value)
                    value_70 = local_t2p_l43_afdf41e8b9_27
                    value_71 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
                    value_71 = value_71._value if not value_71._state else value_71.get()
                    value_72 = local_t2p_l46_1d7e83e9bb_68._value if not local_t2p_l46_1d7e83e9bb_68._state else local_t2p_l46_1d7e83e9bb_68.get()
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_73 = value_70.invoke(value_71, value_72)
                else:
                    raise
        except BaseException as value_64:
            value_63 = value_64
        if not isinstance(value_63, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_63):
                    pass
            except BaseException as value_64:
                value_63 = value_64
        if value_63 is not None:
            raise value_63
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1 = False
def fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l49_dfa465f779_2 = local_t2p_l49_dfa465f779_2._value if not local_t2p_l49_dfa465f779_2._state else local_t2p_l49_dfa465f779_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1 = True
    try:
        value_4 = local_t2p_l47_e24738c294_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        value_7 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_6 == value_7
        if value_8:
            value_9 = None
            try:
                value_11 = local_t2p_l47_e24738c294_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_10 = value_12
            except PortableFault as value_13:
                value_9 = value_13
                value_10 = None
            value_14 = state.global_t2p_rt_async_generator_ts_EXECUTING_1260_3d492fd3cc
            value_14 = value_14._value if not value_14._state else value_14.get()
            if value_9 is not None:
                raise value_9
            value_10._cell(2).value = value_14
            value_15 = local_t2p_l47_e24738c294_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = 0.0
            if math.isnan(value_19):
                value_19 = 0
            elif math.isinf(value_19):
                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
            else:
                value_19 = int(value_19)
            value_20 = int(value_19) & ((1 << 64) - 1)
            if value_20 < 0 or value_20 >= len(value_18.cells):
                raise PortableFault(1, None)
            value_21 = value_18.cells[value_20]
            value_21 = value_21._value if not value_21._state else value_21.get()
            local_t2p_l50_a93244f920_21 = value_21
            value_23 = None
            try:
                value_25 = local_t2p_l50_a93244f920_21
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_24 = value_26
            except PortableFault as value_27:
                value_23 = value_27
                value_24 = None
            if value_23 is not None:
                raise value_23
            value_24._cell(7).value = False
            value_28 = local_t2p_l50_a93244f920_21
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_28, True)
            return None
        else:
            pass
        value_30 = local_t2p_l47_e24738c294_0
        value_31 = local_t2p_l48_6e13c3f6c3_1
        value_32 = local_t2p_l49_dfa465f779_2
        value_33 = fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, value_30, value_31, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e = False
def fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l53_5fc9cb59f5_2 = local_t2p_l53_5fc9cb59f5_2._value if not local_t2p_l53_5fc9cb59f5_2._state else local_t2p_l53_5fc9cb59f5_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e, unit_276a81d31fb4, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e = True
    try:
        value_4 = local_t2p_l52_4223434bf1_1
        value_5 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = value_4 == value_5
        if value_6:
            value_7 = "next"
        else:
            value_8 = local_t2p_l52_4223434bf1_1
            value_9 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
            value_9 = value_9._value if not value_9._state else value_9.get()
            value_10 = value_8 == value_9
            if value_10:
                value_11 = "return"
            else:
                value_11 = "throw"
            value_7 = value_11
        local_t2p_l54_0591951947_11 = value_7
        value_13 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l55_88de113ff7_13 = value_13
        value_15 = local_t2p_l51_495981ac44_0
        value_16 = value_15.tag
        value_17 = value_16 != 7
        value_18 = value_17
        if not value_17:
            value_19 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47
            value_19 = value_19._value if not value_19._state else value_19.get()
            value_20 = local_t2p_l51_495981ac44_0
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            if not isinstance(value_19, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_19.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
            value_22 = id(value_21) in value_19.entries
            value_23 = not (value_22)
            value_18 = value_23
        if value_18:
            value_24 = None
            try:
                try:
                    value_26 = local_t2p_l54_0591951947_11
                    value_27 = local_t2p_l51_495981ac44_0
                    value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, "[AsyncGenerator]", value_26, value_27, True)
                except _Thrown as value_25:
                    if value_25.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l56_3eec12e389_28 = _Cell(value_25.value)
                        value_30 = local_t2p_l55_88de113ff7_13
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        def value_34():
                            nonlocal local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_11
                            value_35 = local_t2p_l56_3eec12e389_28._value if not local_t2p_l56_3eec12e389_28._state else local_t2p_l56_3eec12e389_28.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l57_b6d032597d_37 = _Cell(value_37)
                            value_39 = local_t2p_l57_b6d032597d_37
                            value_40 = value_39
                            return value_40
                        value_41 = value_34()
                        value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_32, value_33, value_41, True)
                    else:
                        raise
            except BaseException as value_25:
                value_24 = value_25
            if not isinstance(value_24, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_24):
                        pass
                except BaseException as value_25:
                    value_24 = value_25
            if value_24 is not None:
                raise value_24
            value_43 = local_t2p_l55_88de113ff7_13
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
            raise _Return(value_45)
        else:
            pass
        value_46 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = local_t2p_l51_495981ac44_0
        if value_47.tag != 7:
            raise PortableFault(1, None)
        value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
        value_49 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2
        value_49 = value_49._value if not value_49._state else value_49.get()
        if not isinstance(value_46, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_46.check(state._heap, value_48, 1, "t2p: invalid weak-table handle")
        value_50 = value_46.entries.get(id(value_48))
        if value_50 is None:
            value_51 = value_49
        else:
            value_51 = value_50[1]
        value_52 = value_51
        local_t2p_l58_6c79e4146d_52 = value_52
        value_54 = local_t2p_l52_4223434bf1_1
        value_55 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = value_54 == value_55
        value_57 = value_56
        if value_56:
            value_58 = local_t2p_l58_6c79e4146d_52
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
            value_61 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e
            value_61 = value_61._value if not value_61._state else value_61.get()
            value_62 = value_60 == value_61
            value_57 = value_62
        if value_57:
            value_63 = local_t2p_l55_88de113ff7_13
            value_64 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
            value_64 = value_64._value if not value_64._state else value_64.get()
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_66 = fn_t2p_rt_async_generator_ts_settle_3065____1622931227(state, value_63, value_64, value_65, True, True)
            value_67 = local_t2p_l55_88de113ff7_13
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
            raise _Return(value_69)
        else:
            pass
        value_70 = local_t2p_l52_4223434bf1_1
        value_71 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
        value_71 = value_71._value if not value_71._state else value_71.get()
        value_72 = value_70 == value_71
        if value_72:
            value_73 = local_t2p_l58_6c79e4146d_52
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
            value_76 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f
            value_76 = value_76._value if not value_76._state else value_76.get()
            value_77 = value_75 == value_76
            if value_77:
                value_78 = local_t2p_l58_6c79e4146d_52
                value_79 = fn_t2p_rt_async_generator_ts_complete_4126__413ca4ad5b(state, value_78, True)
            else:
                pass
            value_80 = local_t2p_l58_6c79e4146d_52
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = (value_81._fields[2].get() if value_81._addressed & (1 << 2) else value_81._fields[2])
            value_83 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e
            value_83 = value_83._value if not value_83._state else value_83.get()
            value_84 = value_82 == value_83
            if value_84:
                value_85 = local_t2p_l55_88de113ff7_13
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_89 = local_t2p_l53_5fc9cb59f5_2
                value_90 = _Cell(value_89)
                value_91 = _Vector([value_90], 1)
                local_t2p_l59_1390630493_91 = _Cell(value_91)
                value_93 = local_t2p_l59_1390630493_91
                value_94 = value_93
                value_95 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_87, value_88, value_94, True)
                value_96 = local_t2p_l55_88de113ff7_13
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96._value if not value_96._state else value_96.get()
                value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                raise _Return(value_98)
            else:
                pass
        else:
            pass
        value_99 = local_t2p_l58_6c79e4146d_52
        if value_99 is None:
            raise PortableFault(1, None)
        value_100 = value_99._value if not value_99._state else value_99.get()
        value_101 = (value_100._fields[3].get() if value_100._addressed & (1 << 3) else value_100._fields[3])
        if value_101 is None:
            raise PortableFault(1, None)
        value_102 = value_101._value if not value_101._state else value_101.get()
        value_103 = local_t2p_l52_4223434bf1_1
        value_104 = local_t2p_l53_5fc9cb59f5_2
        value_105 = local_t2p_l55_88de113ff7_13
        value_106 = Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(value_103, value_104, value_105)
        local_t2p_l60_9f8a8b22eb_106 = _Cell(value_106)
        value_108 = local_t2p_l60_9f8a8b22eb_106
        value_109 = value_108
        value_110 = value_102.capacity
        try:
            value_102.cells.append(_Cell(value_109))
            value_111 = len(value_102.cells)
            value_102.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
            if value_102.capacity != value_110:
                value_102.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_112 = local_t2p_l52_4223434bf1_1
        value_113 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
        value_113 = value_113._value if not value_113._state else value_113.get()
        value_114 = value_112 == value_113
        value_115 = value_114
        if value_114:
            value_116 = local_t2p_l58_6c79e4146d_52
            if value_116 is None:
                raise PortableFault(1, None)
            value_117 = value_116._value if not value_116._state else value_116.get()
            value_118 = (value_117._fields[2].get() if value_117._addressed & (1 << 2) else value_117._fields[2])
            value_119 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f
            value_119 = value_119._value if not value_119._state else value_119.get()
            value_120 = value_118 == value_119
            value_121 = value_120
            if not value_120:
                value_122 = local_t2p_l58_6c79e4146d_52
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122._value if not value_122._state else value_122.get()
                value_124 = (value_123._fields[2].get() if value_123._addressed & (1 << 2) else value_123._fields[2])
                value_125 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e
                value_125 = value_125._value if not value_125._state else value_125.get()
                value_126 = value_124 == value_125
                value_121 = value_126
            value_115 = value_121
        if value_115:
            value_127 = local_t2p_l58_6c79e4146d_52
            value_128 = fn_t2p_rt_async_generator_ts_awaitReturn_46_24157a26f8(state, value_127, True)
        else:
            value_129 = local_t2p_l58_6c79e4146d_52
            if value_129 is None:
                raise PortableFault(1, None)
            value_130 = value_129._value if not value_129._state else value_129.get()
            value_131 = (value_130._fields[2].get() if value_130._addressed & (1 << 2) else value_130._fields[2])
            value_132 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f
            value_132 = value_132._value if not value_132._state else value_132.get()
            value_133 = value_131 == value_132
            value_134 = value_133
            if not value_133:
                value_135 = local_t2p_l58_6c79e4146d_52
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = (value_136._fields[2].get() if value_136._addressed & (1 << 2) else value_136._fields[2])
                value_138 = state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3
                value_138 = value_138._value if not value_138._state else value_138.get()
                value_139 = value_137 == value_138
                value_134 = value_139
            if value_134:
                value_140 = local_t2p_l58_6c79e4146d_52
                value_141 = local_t2p_l52_4223434bf1_1
                value_142 = local_t2p_l53_5fc9cb59f5_2
                value_143 = fn_t2p_rt_async_generator_ts_resume_7177____8a831944b1(state, value_140, value_141, value_142, True)
            else:
                pass
        value_144 = local_t2p_l55_88de113ff7_13
        if value_144 is None:
            raise PortableFault(1, None)
        value_145 = value_144._value if not value_144._state else value_144.get()
        value_146 = (value_145._fields[0].get() if value_145._addressed & (1 << 0) else value_145._fields[0])
        raise _Return(value_146)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee = False
def fn_t2p_rt_async_generator_ts_next_8716____2190e227ee(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_next_8716____2190e227ee"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
    global _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_next_8716____2190e227ee = True
    try:
        value_3 = local_t2p_l61_2f58a2b6a6_0
        value_4 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = local_t2p_l62_b3013a9588_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_3, value_4, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a = False
def fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
    global _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a = True
    try:
        value_3 = local_t2p_l63_db453540ac_0
        value_4 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = local_t2p_l64_adcd6ff785_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_3, value_4, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e = False
def fn_t2p_rt_async_generator_ts_fail_8926____85334f569e(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_fail_8926____85334f569e"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
    global _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_fail_8926____85334f569e = True
    try:
        value_3 = local_t2p_l65_f9c133897b_0
        value_4 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = local_t2p_l66_5e235f308e_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_async_generator_ts_request_7468___0869fbcf7e(state, value_3, value_4, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
    _leaf_result = None
    value_3 = local_t2p_l67_c324e1f797_0
    _leaf_result = value_3
    return _leaf_result

_linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7 = False
def fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7(state):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7 = True
    try:
        value_1 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        value_5 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_5, True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_7, True)
        local_t2p_l69_b7c6e616fa_8 = value_8
        value_10 = local_t2p_l69_b7c6e616fa_8
        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "asyncIterator", True)
        def value_12():
            def invoke(argument0, argument1):
                return fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_12()
            return _Function(fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_asyncIteratorS_93fa91cb5b), (state, ))
        value_13 = value_12()
        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.asyncIterator]", 0.0, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_10, value_11, value_14, False, True, True, True)
        value_16 = local_t2p_l69_b7c6e616fa_8
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_16, "AsyncIterator.prototype", True)
        value_18 = local_t2p_l69_b7c6e616fa_8
        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_18, True)
        state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2.value = value_19
        value_20 = state.global_t2p_rt_async_generator_ts_asyncIteratorC_4dc7b2ddb2
        value_20 = value_20._value if not value_20._state else value_20.get()
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388 = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388(state):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388"
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388 = True
    try:
        value_1 = state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        value_5 = fn_t2p_rt_async_generator_ts_jsAsyncIterato_2885b463e7(state)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        local_t2p_l70_df915044d4_7 = value_7
        value_9 = local_t2p_l70_df915044d4_7
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        local_t2p_l71_410ee583b3_10 = value_10
        value_12 = local_t2p_l71_410ee583b3_10
        state.global_t2p_rt_async_generator_ts_prototypeCache_0dfb48954f.value = value_12
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, True, True)
        local_t2p_l72_8a8b358134_13 = value_13
        value_15 = local_t2p_l70_df915044d4_7
        value_16 = local_t2p_l72_8a8b358134_13
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, "constructor", value_16, False, False, True, True)
        value_18 = local_t2p_l70_df915044d4_7
        def value_19():
            def invoke(argument0, argument1):
                return fn_t2p_rt_async_generator_ts_next_8716____2190e227ee(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_19()
            return _Function(fn_t2p_rt_async_generator_ts_next_8716____2190e227ee, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_next_8716____2190e227ee), (state, ))
        value_20 = value_19()
        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 1.0, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, "next", value_21, False, True, True, True)
        value_23 = local_t2p_l70_df915044d4_7
        def value_24():
            def invoke(argument0, argument1):
                return fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_24()
            return _Function(fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_finish_8820____d124de6d0a), (state, ))
        value_25 = value_24()
        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "return", 1.0, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_23, "return", value_26, False, True, True, True)
        value_28 = local_t2p_l70_df915044d4_7
        def value_29():
            def invoke(argument0, argument1):
                return fn_t2p_rt_async_generator_ts_fail_8926____85334f569e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_29()
            return _Function(fn_t2p_rt_async_generator_ts_fail_8926____85334f569e, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_fail_8926____85334f569e), (state, ))
        value_30 = value_29()
        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "throw", 1.0, value_30, True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_28, "throw", value_31, False, True, True, True)
        value_33 = local_t2p_l70_df915044d4_7
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_33, "AsyncGenerator.prototype", True)
        value_35 = local_t2p_l72_8a8b358134_13
        value_36 = value_35.tag
        value_37 = value_36 == 7
        if value_37:
            value_38 = local_t2p_l72_8a8b358134_13
            if value_38.tag != 7:
                raise PortableFault(1, None)
            value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
            value_40 = local_t2p_l71_410ee583b3_10
            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_39, "prototype", value_40, False, False, True, True)
        else:
            pass
        value_42 = local_t2p_l71_410ee583b3_10
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474 = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
        local_t2p_l74_dfd2936577_1 = local_t2p_l74_dfd2936577_1._value if not local_t2p_l74_dfd2936577_1._state else local_t2p_l74_dfd2936577_1.get()
        local_t2p_l75_8904cfc5f1_2 = local_t2p_l75_8904cfc5f1_2._value if not local_t2p_l75_8904cfc5f1_2._state else local_t2p_l75_8904cfc5f1_2.get()
        local_t2p_l76_7abea40ec6_3 = local_t2p_l76_7abea40ec6_3._value if not local_t2p_l76_7abea40ec6_3._state else local_t2p_l76_7abea40ec6_3.get()
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474 = True
    try:
        value_5 = local_t2p_l73_0c46b7f83c_0
        value_6 = local_t2p_l74_dfd2936577_1
        value_7 = local_t2p_l75_8904cfc5f1_2
        value_8 = local_t2p_l76_7abea40ec6_3
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = value_11.clone() if value_11 is not None else None
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_5, value_6, value_7, False, True, value_14, True)
        local_t2p_l77_93acd82ba8_15 = value_15
        value_17 = local_t2p_l77_93acd82ba8_15
        value_18 = value_17.tag
        value_19 = value_18 != 7
        if value_19:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_20
        else:
            pass
        value_21 = None
        try:
            value_23 = local_t2p_l77_93acd82ba8_15
            if value_23.tag != 7:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_22 = value_25
        except PortableFault as value_26:
            value_21 = value_26
            value_22 = None
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, True, True)
        if value_21 is not None:
            raise value_21
        value_22._cell(0).value = value_27
        value_28 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388(state)
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_28, value_29, True)
        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_30, True)
        local_t2p_l78_74f2c69a00_31 = value_31
        value_33 = local_t2p_l77_93acd82ba8_15
        if value_33.tag != 7:
            raise PortableFault(1, None)
        value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
        value_35 = local_t2p_l78_74f2c69a00_31
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_34, "prototype", value_35, False, True, False, True)
        value_37 = local_t2p_l77_93acd82ba8_15
        if value_37.tag != 7:
            raise PortableFault(1, None)
        value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_38, "AsyncGeneratorFunction.instance", True)
        value_40 = local_t2p_l77_93acd82ba8_15
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06 = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
        local_t2p_l81_ac80d6242e_2 = local_t2p_l81_ac80d6242e_2._value if not local_t2p_l81_ac80d6242e_2._state else local_t2p_l81_ac80d6242e_2.get()
        local_t2p_l82_620cd159b2_3 = local_t2p_l82_620cd159b2_3._value if not local_t2p_l82_620cd159b2_3._state else local_t2p_l82_620cd159b2_3.get()
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_d2d3ce5f06 = True
    try:
        value_5 = local_t2p_l80_57d75c6e32_1
        value_6 = local_t2p_l81_ac80d6242e_2
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l83_8862fa430a_7 = value_7
        value_9 = None
        try:
            value_11 = local_t2p_l83_8862fa430a_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l82_620cd159b2_3
        if value_9 is not None:
            raise value_9
        value_10._cell(4).value = value_14
        value_15 = None
        try:
            value_17 = local_t2p_l83_8862fa430a_7
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_16 = value_18
        except PortableFault as value_19:
            value_15 = value_19
            value_16 = None
        if value_15 is not None:
            raise value_15
        value_16._cell(7).value = True
        value_20 = local_t2p_l79_e582939d8a_0
        value_21 = local_t2p_l83_8862fa430a_7
        value_22 = fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, value_20, value_21, True)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
        local_t2p_l86_e42fdd540d_2 = local_t2p_l86_e42fdd540d_2._value if not local_t2p_l86_e42fdd540d_2._state else local_t2p_l86_e42fdd540d_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l87_b8501ed3b0_4 = _Cell(value_4)
        value_6 = local_t2p_l87_b8501ed3b0_4
        value_7 = value_6
        local_t2p_l88_53a4f681e3_7 = value_7
        value_9 = local_t2p_l85_d19e62c43f_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[12].get() if value_10._addressed & (1 << 12) else value_10._fields[12])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = local_t2p_l88_53a4f681e3_7
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = value_12.capacity
        try:
            value_12.cells.append(_Cell(value_18))
            value_20 = len(value_12.cells)
            value_12.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
            if value_12.capacity != value_19:
                value_12.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_21 = None
        try:
            value_23 = local_t2p_l85_d19e62c43f_1
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_22 = value_24
        except PortableFault as value_25:
            value_21 = value_25
            value_22 = None
        value_26 = local_t2p_l86_e42fdd540d_2
        if value_21 is not None:
            raise value_21
        value_22._cell(4).value = value_26
        value_27 = local_t2p_l85_d19e62c43f_1
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_27, True)
        value_29 = local_t2p_l88_53a4f681e3_7
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = len(value_30.cells)
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = float(value_32)
        value_34 = value_33 > 0.0
        if value_34:
            value_35 = local_t2p_l88_53a4f681e3_7
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = 0.0
            if math.isnan(value_37):
                value_37 = 0
            elif math.isinf(value_37):
                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
            else:
                value_37 = int(value_37)
            value_38 = int(value_37) & ((1 << 64) - 1)
            if value_38 < 0 or value_38 >= len(value_36.cells):
                raise PortableFault(1, None)
            value_39 = value_36.cells[value_38]
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_39, True)
            return value_40
        else:
            pass
        value_41 = local_t2p_l85_d19e62c43f_1
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[8].get() if value_42._addressed & (1 << 8) else value_42._fields[8])
        if value_43:
            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: async generator completed during parameter initialization", True)
            return value_44
        else:
            pass
        value_45 = local_t2p_l85_d19e62c43f_1
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[12].get() if value_46._addressed & (1 << 12) else value_46._fields[12])
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = len(value_48.cells)
        value_50 = int(value_49) & ((1 << 64) - 1)
        value_51 = value_50 > 0
        if value_51:
            value_52 = local_t2p_l85_d19e62c43f_1
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = (value_53._fields[12].get() if value_53._addressed & (1 << 12) else value_53._fields[12])
            value_55 = local_t2p_l85_d19e62c43f_1
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[12].get() if value_56._addressed & (1 << 12) else value_56._fields[12])
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = len(value_58.cells)
            value_60 = int(value_59) & ((1 << 64) - 1)
            value_61 = value_60 - 1
            value_62 = int(value_61) & ((1 << 64) - 1)
            if value_54 is None:
                raise PortableFault(1, None)
            value_63 = value_54._value if not value_54._state else value_54.get()
            if value_62 < 0 or value_62 > len(value_63.cells):
                raise PortableFault(1, None)
            for value_64 in value_63.cells[value_62:]:
                value_64.clear()
            del value_63.cells[value_62:]
        else:
            pass
        value_65 = local_t2p_l84_b80febd6a6_0
        value_66 = local_t2p_l85_d19e62c43f_1
        value_67 = fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, value_65, value_66, True)
        return value_67
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c = False
def fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c"
    if not _by_value:
        local_t2p_l89_8ab40717a2_0 = local_t2p_l89_8ab40717a2_0._value if not local_t2p_l89_8ab40717a2_0._state else local_t2p_l89_8ab40717a2_0.get()
        local_t2p_l90_7eadb0def4_1 = local_t2p_l90_7eadb0def4_1._value if not local_t2p_l90_7eadb0def4_1._state else local_t2p_l90_7eadb0def4_1.get()
    global _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_generator_ts_generatorObjec_b22956a07c = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l91_73f9084c56_3 = _Cell(value_3)
        value_5 = local_t2p_l91_73f9084c56_3
        value_6 = value_5
        value_7 = local_t2p_l90_7eadb0def4_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l92_887e886a3b_9 = _Cell(value_9)
        value_11 = local_t2p_l92_887e886a3b_9
        value_12 = value_11
        value_13 = state.global_t2p_rt_async_generator_ts_SUSPENDED_STAR_a07cfb5a2f
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = _Vector([], 0)
        local_t2p_l93_bae8f70828_14 = _Cell(value_14)
        value_16 = local_t2p_l93_bae8f70828_14
        value_17 = value_16
        value_18 = Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(value_6, value_12, value_13, value_17, 0.0)
        local_t2p_l94_457d2acd90_18 = _Cell(value_18)
        value_20 = local_t2p_l94_457d2acd90_18
        value_21 = value_20
        local_t2p_l95_83189293b8_21 = value_21
        value_23 = local_t2p_l90_7eadb0def4_1
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[12].get() if value_24._addressed & (1 << 12) else value_24._fields[12])
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = local_t2p_l95_83189293b8_21
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = value_26.capacity
        try:
            value_26.cells.append(_Cell(value_32))
            value_34 = len(value_26.cells)
            value_26.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
            if value_26.capacity != value_33:
                value_26.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_35 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = local_t2p_l90_7eadb0def4_1
        value_37 = local_t2p_l95_83189293b8_21
        if not isinstance(value_35, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_35.check(state._heap, value_36, 1, "t2p: invalid weak-table handle")
        value_35.set_entry(value_36, value_37)
        value_38 = local_t2p_l89_8ab40717a2_0
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "prototype", True)
        local_t2p_l96_15cb31a92e_39 = value_39
        value_41 = local_t2p_l96_15cb31a92e_39
        value_42 = value_41.tag
        value_43 = value_42 == 7
        if value_43:
            value_45 = local_t2p_l96_15cb31a92e_39
            value_44 = value_45
        else:
            value_46 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_42c13ec388(state)
            value_44 = value_46
        local_t2p_l97_710aa6b62f_46 = value_44
        value_48 = local_t2p_l97_710aa6b62f_46
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(25, ())
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_48, value_49, True)
        local_t2p_l98_fb80d8a83a_50 = value_50
        value_52 = state.global_t2p_rt_async_generator_ts_byObject_2345__aafe94fd47
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = local_t2p_l98_fb80d8a83a_50
        value_54 = local_t2p_l95_83189293b8_21
        if not isinstance(value_52, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_52.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
        value_52.set_entry(value_53, value_54)
        value_55 = local_t2p_l98_fb80d8a83a_50
        value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_55, True)
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
        local_t2p_l101_11840e347f_2 = local_t2p_l101_11840e347f_2._value if not local_t2p_l101_11840e347f_2._state else local_t2p_l101_11840e347f_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_377e19366c = True
    try:
        value_4 = local_t2p_l100_b145b592de_1
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "asyncIterator", True)
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_4, value_5, True)
        local_t2p_l102_cfdbf1cea5_6 = _Cell(value_6)
        value_8 = local_t2p_l102_cfdbf1cea5_6._value if not local_t2p_l102_cfdbf1cea5_6._state else local_t2p_l102_cfdbf1cea5_6.get()
        value_9 = value_8.tag
        value_10 = value_9 == 1
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l102_cfdbf1cea5_6._value if not local_t2p_l102_cfdbf1cea5_6._state else local_t2p_l102_cfdbf1cea5_6.get()
            value_13 = value_12.tag
            value_14 = value_13 == 0
            value_11 = value_14
        local_t2p_l103_c6600a5705_14 = value_11
        value_16 = local_t2p_l103_c6600a5705_14
        if value_16:
            value_17 = local_t2p_l100_b145b592de_1
            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
            local_t2p_l102_cfdbf1cea5_6._value = value_19
            local_t2p_l102_cfdbf1cea5_6._state = 0
        else:
            pass
        value_20 = local_t2p_l102_cfdbf1cea5_6._value if not local_t2p_l102_cfdbf1cea5_6._state else local_t2p_l102_cfdbf1cea5_6.get()
        value_21 = local_t2p_l100_b145b592de_1
        value_22 = _Vector([], 0)
        local_t2p_l104_7e36effbcb_22 = _Cell(value_22)
        value_24 = local_t2p_l104_7e36effbcb_22
        value_25 = value_24
        value_26 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_20, value_21, value_25, True)
        local_t2p_l105_94afa48e74_26 = value_26
        value_28 = local_t2p_l105_94afa48e74_26
        value_29 = value_28.tag
        value_30 = value_29 != 7
        if value_30:
            value_31 = local_t2p_l103_c6600a5705_14
            if value_31:
                value_32 = "Result of the Symbol.iterator method is not an object"
            else:
                value_32 = "Result of the Symbol.asyncIterator method is not an object"
            value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_32, True)
            return None
        else:
            pass
        value_34 = local_t2p_l103_c6600a5705_14
        value_35 = local_t2p_l105_94afa48e74_26
        value_36 = local_t2p_l105_94afa48e74_26
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "next", True)
        value_38 = local_t2p_l101_11840e347f_2
        value_39 = Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(value_34, value_35, value_37, value_38)
        local_t2p_l106_ce297db04e_39 = _Cell(value_39)
        value_41 = local_t2p_l106_ce297db04e_39
        value_42 = value_41
        local_t2p_l107_4e12ac27c8_42 = value_42
        value_44 = local_t2p_l99_92f082e013_0
        value_45 = local_t2p_l107_4e12ac27c8_42
        value_46 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_48 = fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, value_44, value_45, value_46, value_47, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56 = False
def fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
        local_t2p_l109_9cb708f1bd_1 = local_t2p_l109_9cb708f1bd_1._value if not local_t2p_l109_9cb708f1bd_1._state else local_t2p_l109_9cb708f1bd_1.get()
        local_t2p_l110_ea352cdc7a_2 = local_t2p_l110_ea352cdc7a_2._value if not local_t2p_l110_ea352cdc7a_2._state else local_t2p_l110_ea352cdc7a_2.get()
        local_t2p_l111_90fcc95819_3 = local_t2p_l111_90fcc95819_3._value if not local_t2p_l111_90fcc95819_3._state else local_t2p_l111_90fcc95819_3.get()
    global _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56 = True
    try:
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l112_d2555c70f0_5 = _Cell(value_5)
        value_7 = local_t2p_l109_9cb708f1bd_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        if value_9:
            value_10 = local_t2p_l110_ea352cdc7a_2
            value_11 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
            value_11 = value_11._value if not value_11._state else value_11.get()
            value_12 = value_10 == value_11
            if value_12:
                value_13 = "next"
            else:
                value_14 = local_t2p_l110_ea352cdc7a_2
                value_15 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
                value_15 = value_15._value if not value_15._state else value_15.get()
                value_16 = value_14 == value_15
                if value_16:
                    value_17 = "throw"
                else:
                    value_17 = "return"
                value_13 = value_17
            local_t2p_l113_2af19f2002_17 = value_13
            value_19 = local_t2p_l109_9cb708f1bd_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
            value_22 = local_t2p_l109_9cb708f1bd_1
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
            value_25 = local_t2p_l113_2af19f2002_17
            value_26 = local_t2p_l111_90fcc95819_3
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_27], 1)
            local_t2p_l114_c1b047f1d0_28 = _Cell(value_28)
            value_30 = local_t2p_l114_c1b047f1d0_28
            value_31 = value_30
            value_32 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, value_21, value_24, value_25, value_31, True)
            local_t2p_l112_d2555c70f0_5._value = value_32
            local_t2p_l112_d2555c70f0_5._state = 0
        else:
            value_33 = local_t2p_l109_9cb708f1bd_1
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
            local_t2p_l115_7d3eede67d_35 = _Cell(value_35)
            value_37 = local_t2p_l110_ea352cdc7a_2
            value_38 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
            value_38 = value_38._value if not value_38._state else value_38.get()
            value_39 = value_37 != value_38
            if value_39:
                value_40 = local_t2p_l109_9cb708f1bd_1
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                value_43 = local_t2p_l110_ea352cdc7a_2
                value_44 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
                value_44 = value_44._value if not value_44._state else value_44.get()
                value_45 = value_43 == value_44
                if value_45:
                    value_46 = "throw"
                else:
                    value_46 = "return"
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_46, True)
                local_t2p_l115_7d3eede67d_35._value = value_47
                local_t2p_l115_7d3eede67d_35._state = 0
                value_48 = local_t2p_l115_7d3eede67d_35._value if not local_t2p_l115_7d3eede67d_35._state else local_t2p_l115_7d3eede67d_35.get()
                value_49 = value_48.tag
                value_50 = value_49 == 0
                value_51 = value_50
                if not value_50:
                    value_52 = local_t2p_l115_7d3eede67d_35._value if not local_t2p_l115_7d3eede67d_35._state else local_t2p_l115_7d3eede67d_35.get()
                    value_53 = value_52.tag
                    value_54 = value_53 == 1
                    value_51 = value_54
                if value_51:
                    value_55 = local_t2p_l110_ea352cdc7a_2
                    value_56 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
                    value_56 = value_56._value if not value_56._state else value_56.get()
                    value_57 = value_55 == value_56
                    if value_57:
                        value_58 = local_t2p_l108_d9cd7b3475_0
                        value_59 = local_t2p_l111_90fcc95819_3
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_58, value_59, True)
                        return None
                    else:
                        pass
                    value_61 = local_t2p_l109_9cb708f1bd_1
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "return", True)
                    local_t2p_l116_1b5eaeac14_64 = value_64
                    local_t2p_l117_eddef7ff3e_65 = "The iterator does not provide a 'throw' method."
                    value_67 = local_t2p_l116_1b5eaeac14_64
                    value_68 = value_67.tag
                    value_69 = value_68 == 1
                    value_70 = value_69
                    if not value_69:
                        value_71 = local_t2p_l116_1b5eaeac14_64
                        value_72 = value_71.tag
                        value_73 = value_72 == 0
                        value_70 = value_73
                    if value_70:
                        value_74 = local_t2p_l117_eddef7ff3e_65
                        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_74, True)
                        return None
                    else:
                        pass
                    value_76 = local_t2p_l116_1b5eaeac14_64
                    value_77 = local_t2p_l109_9cb708f1bd_1
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77._value if not value_77._state else value_77.get()
                    value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                    value_80 = _Vector([], 0)
                    local_t2p_l118_0f6ac37989_80 = _Cell(value_80)
                    value_82 = local_t2p_l118_0f6ac37989_80
                    value_83 = value_82
                    value_84 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_76, value_79, value_83, True)
                    local_t2p_l119_ee62bc8e3f_84 = value_84
                    value_86 = local_t2p_l108_d9cd7b3475_0
                    value_87 = local_t2p_l119_ee62bc8e3f_84
                    value_88 = local_t2p_l117_eddef7ff3e_65
                    value_89 = _Cell(value_88)
                    def value_90(capture0):
                        def invoke(argument1):
                            return fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c(state, capture0, _Cell(argument1))
                        def clone():
                            value_91 = capture0._value if not capture0._state else capture0.get()
                            value_92 = _Cell(value_91)
                            return value_90(value_92)
                        return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c), (state, capture0,))
                    value_93 = value_90(value_89)
                    value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_86, value_87, value_93, True)
                    return None
                else:
                    pass
            else:
                pass
            value_95 = local_t2p_l115_7d3eede67d_35._value if not local_t2p_l115_7d3eede67d_35._state else local_t2p_l115_7d3eede67d_35.get()
            value_96 = local_t2p_l109_9cb708f1bd_1
            if value_96 is None:
                raise PortableFault(1, None)
            value_97 = value_96._value if not value_96._state else value_96.get()
            value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
            value_99 = local_t2p_l111_90fcc95819_3
            value_100 = _Cell(value_99)
            value_101 = _Vector([value_100], 1)
            local_t2p_l120_83e9545801_101 = _Cell(value_101)
            value_103 = local_t2p_l120_83e9545801_101
            value_104 = value_103
            value_105 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_95, value_98, value_104, True)
            local_t2p_l112_d2555c70f0_5._value = value_105
            local_t2p_l112_d2555c70f0_5._state = 0
        value_106 = local_t2p_l108_d9cd7b3475_0
        value_107 = local_t2p_l112_d2555c70f0_5._value if not local_t2p_l112_d2555c70f0_5._state else local_t2p_l112_d2555c70f0_5.get()
        value_108 = local_t2p_l109_9cb708f1bd_1
        value_109 = _Cell(value_108)
        value_110 = local_t2p_l110_ea352cdc7a_2
        value_111 = _Cell(value_110)
        def value_112(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_113 = capture0._value if not capture0._state else capture0.get()
                value_114 = _Cell(value_113)
                value_115 = capture1._value if not capture1._state else capture1.get()
                value_116 = _Cell(value_115)
                return value_112(value_114, value_116)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c), (state, capture0, capture1,))
        value_117 = value_112(value_109, value_111)
        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_106, value_107, value_117, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e = False
def fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
        local_t2p_l122_6062ad4e09_1 = local_t2p_l122_6062ad4e09_1._value if not local_t2p_l122_6062ad4e09_1._state else local_t2p_l122_6062ad4e09_1.get()
        local_t2p_l123_b768544202_2 = local_t2p_l123_b768544202_2._value if not local_t2p_l123_b768544202_2._state else local_t2p_l123_b768544202_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e = True
    try:
        value_4 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = local_t2p_l121_e79894b9e9_0
        if not isinstance(value_4, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_4.check(state._heap, value_5, 1, "t2p: invalid weak-table handle")
        value_6 = id(value_5) in value_4.entries
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "t2p: async generator yield lost its owner", True)
            return None
        else:
            pass
        value_9 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = local_t2p_l121_e79894b9e9_0
        value_11 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2
        value_11 = value_11._value if not value_11._state else value_11.get()
        if not isinstance(value_9, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_9.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
        value_12 = value_9.entries.get(id(value_10))
        if value_12 is None:
            value_13 = value_11
        else:
            value_13 = value_12[1]
        value_14 = value_13
        local_t2p_l124_90f030d837_14 = value_14
        value_16 = local_t2p_l124_90f030d837_14
        value_17 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = local_t2p_l122_6062ad4e09_1
        value_19 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_16, value_17, value_18, False, True)
        value_20 = None
        try:
            value_22 = local_t2p_l121_e79894b9e9_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_21 = value_23
        except PortableFault as value_24:
            value_20 = value_24
            value_21 = None
        value_25 = local_t2p_l123_b768544202_2
        if value_20 is not None:
            raise value_20
        value_21._cell(4).value = value_25
        value_26 = local_t2p_l124_90f030d837_14
        value_27 = fn_t2p_rt_async_generator_ts_pending_3320___780b5223e3(state, value_26, True)
        value_28 = value_27 > 0.0
        if value_28:
            value_29 = local_t2p_l124_90f030d837_14
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = local_t2p_l124_90f030d837_14
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
            value_36 = value_35
            if math.isnan(value_36):
                value_36 = 0
            elif math.isinf(value_36):
                value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
            else:
                value_36 = int(value_36)
            value_37 = int(value_36) & ((1 << 64) - 1)
            if value_37 < 0 or value_37 >= len(value_32.cells):
                raise PortableFault(1, None)
            value_38 = value_32.cells[value_37]
            value_38 = value_38._value if not value_38._state else value_38.get()
            local_t2p_l125_dfc203f750_38 = value_38
            value_40 = local_t2p_l124_90f030d837_14
            value_41 = local_t2p_l125_dfc203f750_38
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
            value_44 = local_t2p_l125_dfc203f750_38
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
            value_47 = fn_t2p_rt_async_generator_ts_resumeAtYield__c9cd7d0b46(state, value_40, value_43, value_46, True)
            return None
        else:
            pass
        value_48 = None
        try:
            value_50 = local_t2p_l121_e79894b9e9_0
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_49 = value_51
        except PortableFault as value_52:
            value_48 = value_52
            value_49 = None
        value_53 = local_t2p_l122_6062ad4e09_1
        if value_48 is not None:
            raise value_48
        value_49._cell(5).value = value_53
        value_54 = None
        try:
            value_56 = local_t2p_l121_e79894b9e9_0
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_55 = value_57
        except PortableFault as value_58:
            value_54 = value_58
            value_55 = None
        if value_54 is not None:
            raise value_54
        value_55._cell(7).value = True
        value_59 = None
        try:
            value_61 = local_t2p_l124_90f030d837_14
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_60 = value_62
        except PortableFault as value_63:
            value_59 = value_63
            value_60 = None
        value_64 = state.global_t2p_rt_async_generator_ts_SUSPENDED_YIEL_64b8e3b2a3
        value_64 = value_64._value if not value_64._state else value_64.get()
        if value_59 is not None:
            raise value_59
        value_60._cell(2).value = value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l128_3a025aedb1_2 = local_t2p_l128_3a025aedb1_2._value if not local_t2p_l128_3a025aedb1_2._state else local_t2p_l128_3a025aedb1_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__c39f90d9c8 = True
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l126_a538c967b7_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        value_9 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b
        value_9 = value_9._value if not value_9._state else value_9.get()
        if value_4 is not None:
            raise value_4
        value_5._cell(2).value = value_9
        value_10 = local_t2p_l126_a538c967b7_0
        value_11 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = local_t2p_l128_3a025aedb1_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_10, value_11, value_13, True, True)
        value_15 = local_t2p_l126_a538c967b7_0
        value_16 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10"
    if not _by_value:
        local_t2p_l129_56603719a4_0 = local_t2p_l129_56603719a4_0._value if not local_t2p_l129_56603719a4_0._state else local_t2p_l129_56603719a4_0.get()
        local_t2p_l131_8161343142_2 = local_t2p_l131_8161343142_2._value if not local_t2p_l131_8161343142_2._state else local_t2p_l131_8161343142_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__689eb72b10 = True
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l129_56603719a4_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        value_9 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b
        value_9 = value_9._value if not value_9._state else value_9.get()
        if value_4 is not None:
            raise value_4
        value_5._cell(2).value = value_9
        value_10 = local_t2p_l129_56603719a4_0
        value_11 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = local_t2p_l131_8161343142_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_10, value_11, value_13, True, True)
        value_15 = local_t2p_l129_56603719a4_0
        value_16 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__a364a903aa"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l134_a802cd0be7_2 = local_t2p_l134_a802cd0be7_2._value if not local_t2p_l134_a802cd0be7_2._state else local_t2p_l134_a802cd0be7_2.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
    try:
        value_5 = local_t2p_l135_096085a258_3
        value_6 = local_t2p_l134_a802cd0be7_2
        value_7 = local_t2p_l132_5f21fb8a24_0
        value_8 = local_t2p_l133_93c8fd8dd5_1
        value_9 = fn_t2p_rt_async_generator_ts_delegateStep_1_2a93487f56(state, value_5, value_6, value_7, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
        local_t2p_l138_ca7e7b6362_2 = local_t2p_l138_ca7e7b6362_2._value if not local_t2p_l138_ca7e7b6362_2._state else local_t2p_l138_ca7e7b6362_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070 = True
    try:
        value_4 = local_t2p_l136_ae846fa7aa_0
        value_5 = local_t2p_l137_81d478ef98_1
        value_6 = local_t2p_l138_ca7e7b6362_2
        value_7 = fn_t2p_rt_async_generator_ts_deliverResumpt_5e66bb9714(state, value_4, value_5, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__a274ba6ac4"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
        local_t2p_l141_870182163f_2 = local_t2p_l141_870182163f_2._value if not local_t2p_l141_870182163f_2._state else local_t2p_l141_870182163f_2.get()
        local_t2p_l142_7614050236_3 = local_t2p_l142_7614050236_3._value if not local_t2p_l142_7614050236_3._state else local_t2p_l142_7614050236_3.get()
    try:
        value_5 = local_t2p_l140_e536a2cffc_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l139_5521bc3a57_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l141_870182163f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l142_7614050236_3
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070(state, capture0, capture1, capture2)
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                return value_16(value_18, value_20, value_23)
            return _Function(fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070, invoke, clone, state._function_code(fn_t2p_rt_async_generator_ts_t2p_static_fn__796b5b8070), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        if value_9 is None:
            raise PortableFault(1, None)
        value_25 = value_9.invoke(value_24)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a"
    if not _by_value:
        local_t2p_l143_6d81c35155_0 = local_t2p_l143_6d81c35155_0._value if not local_t2p_l143_6d81c35155_0._state else local_t2p_l143_6d81c35155_0.get()
        local_t2p_l145_0cd52f4c23_2 = local_t2p_l145_0cd52f4c23_2._value if not local_t2p_l145_0cd52f4c23_2._state else local_t2p_l145_0cd52f4c23_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__8bac73fa1a = True
    try:
        value_4 = local_t2p_l143_6d81c35155_0
        value_5 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = local_t2p_l145_0cd52f4c23_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_8 = value_4.invoke(value_5, value_7)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935 = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_0 = local_t2p_l146_e0c98ecf34_0._value if not local_t2p_l146_e0c98ecf34_0._state else local_t2p_l146_e0c98ecf34_0.get()
        local_t2p_l147_f90dc91665_1 = local_t2p_l147_f90dc91665_1._value if not local_t2p_l147_f90dc91665_1._state else local_t2p_l147_f90dc91665_1.get()
        local_t2p_l149_a3697c3e83_3 = local_t2p_l149_a3697c3e83_3._value if not local_t2p_l149_a3697c3e83_3._state else local_t2p_l149_a3697c3e83_3.get()
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__b4960ae935 = True
    try:
        value_5 = local_t2p_l147_f90dc91665_1
        value_6 = local_t2p_l146_e0c98ecf34_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_12 > 0.0
        if value_13:
            value_15 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_15
        else:
            value_16 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_14 = value_16
        value_17 = local_t2p_l149_a3697c3e83_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        if value_5 is None:
            raise PortableFault(1, None)
        value_19 = value_5.invoke(value_14, value_18)
        return value_19
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4, _by_value=False):
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__ace2d6032c"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l153_32630c5be0_3 = local_t2p_l153_32630c5be0_3._value if not local_t2p_l153_32630c5be0_3._state else local_t2p_l153_32630c5be0_3.get()
        local_t2p_l154_d6377fcd0c_4 = local_t2p_l154_d6377fcd0c_4._value if not local_t2p_l154_d6377fcd0c_4._state else local_t2p_l154_d6377fcd0c_4.get()
    try:
        value_6 = local_t2p_l150_e87f8ce08f_0
        value_7 = local_t2p_l151_9fc4f6207a_1
        value_8 = local_t2p_l153_32630c5be0_3
        value_9 = local_t2p_l154_d6377fcd0c_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_10 = value_6.invoke(value_7, value_8, value_9)
        return value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__5b18790638"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
        local_t2p_l157_50fb04dc1b_2 = local_t2p_l157_50fb04dc1b_2._value if not local_t2p_l157_50fb04dc1b_2._state else local_t2p_l157_50fb04dc1b_2.get()
    try:
        value_4 = local_t2p_l156_cfe87aebb9_1
        if value_4:
            value_5 = local_t2p_l155_a896252f35_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = local_t2p_l157_50fb04dc1b_2
            value_8 = value_6.capacity
            try:
                value_6.cells.append(_Cell(value_7))
                value_9 = len(value_6.cells)
                value_6.capacity = value_8 if value_9 <= value_8 else max(value_9, max(1, value_8 * 2))
                if value_6.capacity != value_8:
                    value_6.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__4d8ee56340"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_0 = local_t2p_l158_d72a5b5a82_0._value if not local_t2p_l158_d72a5b5a82_0._state else local_t2p_l158_d72a5b5a82_0.get()
        local_t2p_l159_6525af1b89_1 = local_t2p_l159_6525af1b89_1._value if not local_t2p_l159_6525af1b89_1._state else local_t2p_l159_6525af1b89_1.get()
        local_t2p_l160_dba3228c45_2 = local_t2p_l160_dba3228c45_2._value if not local_t2p_l160_dba3228c45_2._state else local_t2p_l160_dba3228c45_2.get()
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l158_d72a5b5a82_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        value_9 = state.global_t2p_rt_async_generator_ts_DRAINING_1275__d7bc8b312b
        value_9 = value_9._value if not value_9._state else value_9.get()
        if value_4 is not None:
            raise value_4
        value_5._cell(2).value = value_9
        value_10 = local_t2p_l158_d72a5b5a82_0
        value_11 = local_t2p_l159_6525af1b89_1
        if value_11:
            value_13 = state.global_t2p_rt_async_generator_ts_THROW_1374____4bc623d068
            value_13 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_13
        else:
            value_14 = state.global_t2p_rt_async_generator_ts_NORMAL_1350____6b47825040
            value_14 = value_14._value if not value_14._state else value_14.get()
            value_12 = value_14
        value_15 = local_t2p_l160_dba3228c45_2
        value_16 = fn_t2p_rt_async_generator_ts_completeStep_3_5302851592(state, value_10, value_12, value_15, True, True)
        value_17 = local_t2p_l158_d72a5b5a82_0
        value_18 = fn_t2p_rt_async_generator_ts_drain_4286____9ce3338387(state, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c"
    if not _by_value:
        local_t2p_l161_56399994a4_0 = local_t2p_l161_56399994a4_0._value if not local_t2p_l161_56399994a4_0._state else local_t2p_l161_56399994a4_0.get()
        local_t2p_l162_8080691cd2_1 = local_t2p_l162_8080691cd2_1._value if not local_t2p_l162_8080691cd2_1._state else local_t2p_l162_8080691cd2_1.get()
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__d088cb107c = True
    try:
        value_3 = local_t2p_l162_8080691cd2_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
        value_6 = value_5.tag
        value_7 = value_6 != 7
        if value_7:
            value_8 = local_t2p_l162_8080691cd2_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
            value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_10, True)
            value_12 = "Iterator result " + value_11
            value_13 = value_12 + " is not an object"
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13, True)
        else:
            value_15 = local_t2p_l161_56399994a4_0
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c = False
def fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l165_e9f40e69ab_2 = local_t2p_l165_e9f40e69ab_2._value if not local_t2p_l165_e9f40e69ab_2._state else local_t2p_l165_e9f40e69ab_2.get()
    global _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_generator_ts_t2p_static_fn__29aea9877c = True
    try:
        value_4 = local_t2p_l165_e9f40e69ab_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
        local_t2p_l166_17780fbaaa_6 = value_6
        value_8 = local_t2p_l166_17780fbaaa_6
        value_9 = value_8.tag
        value_10 = value_9 != 7
        if value_10:
            value_11 = local_t2p_l166_17780fbaaa_6
            value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_11, True)
            value_13 = "Iterator result " + value_12
            value_14 = value_13 + " is not an object"
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_14, True)
            return None
        else:
            pass
        value_16 = local_t2p_l166_17780fbaaa_6
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "done", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        local_t2p_l167_539316a31d_18 = value_18
        value_20 = local_t2p_l166_17780fbaaa_6
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "value", True)
        local_t2p_l168_b0cb593167_21 = value_21
        value_23 = local_t2p_l167_539316a31d_18
        if value_23:
            value_24 = local_t2p_l164_eedf7b2887_1
            value_25 = state.global_t2p_rt_async_generator_ts_RETURN_1362____df099b5b16
            value_25 = value_25._value if not value_25._state else value_25.get()
            value_26 = value_24 == value_25
            if value_26:
                value_27 = local_t2p_l165_e9f40e69ab_2
                value_28 = local_t2p_l168_b0cb593167_21
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_27, value_28, True)
            else:
                value_30 = None
                try:
                    value_32 = local_t2p_l165_e9f40e69ab_2
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_31 = value_33
                except PortableFault as value_34:
                    value_30 = value_34
                    value_31 = None
                value_35 = local_t2p_l168_b0cb593167_21
                if value_30 is not None:
                    raise value_30
                value_31._cell(5).value = value_35
                value_36 = None
                try:
                    value_38 = local_t2p_l165_e9f40e69ab_2
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                value_41 = local_t2p_l163_2b47db7f96_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                if value_36 is not None:
                    raise value_36
                value_37._cell(4).value = value_43
            return None
        else:
            pass
        value_44 = state.global_t2p_rt_async_generator_ts_byFrame_2424___0d7f728463
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = local_t2p_l165_e9f40e69ab_2
        value_46 = state.global_t2p_rt_async_generator_ts_missingState_2_3fb44178b2
        value_46 = value_46._value if not value_46._state else value_46.get()
        if not isinstance(value_44, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_44.check(state._heap, value_45, 1, "t2p: invalid weak-table handle")
        value_47 = value_44.entries.get(id(value_45))
        if value_47 is None:
            value_48 = value_46
        else:
            value_48 = value_47[1]
        value_49 = value_48
        local_t2p_l169_cfb1510321_49 = value_49
        value_51 = local_t2p_l169_cfb1510321_49
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = len(value_54.cells)
        value_56 = int(value_55) & ((1 << 64) - 1)
        value_57 = float(value_56)
        value_58 = value_57 == 0.0
        if value_58:
            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: async yield* lost its generator", True)
            return None
        else:
            pass
        value_60 = local_t2p_l169_cfb1510321_49
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = local_t2p_l163_2b47db7f96_0
        value_65 = value_63.capacity
        try:
            value_63.cells.append(_Cell(value_64))
            value_66 = len(value_63.cells)
            value_63.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
            if value_63.capacity != value_65:
                value_63.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_67 = local_t2p_l165_e9f40e69ab_2
        value_68 = local_t2p_l168_b0cb593167_21
        value_69 = local_t2p_l163_2b47db7f96_0
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
        value_72 = fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e(state, value_67, value_68, value_71, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_SUSPENDED_STAR_a9dbcb2342(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_SUSPENDED_STAR_a9dbcb2342"
    _leaf_result = None
    _leaf_result = 0.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_SUSPENDED_YIEL_d9701015cf(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_SUSPENDED_YIEL_d9701015cf"
    _leaf_result = None
    _leaf_result = 1.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_EXECUTING_1260_6087557f2f(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_EXECUTING_1260_6087557f2f"
    _leaf_result = None
    _leaf_result = 2.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_DRAINING_1275__73c1b65f0c(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_DRAINING_1275__73c1b65f0c"
    _leaf_result = None
    _leaf_result = 3.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_COMPLETED_1289_5433d77b4e(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_COMPLETED_1289_5433d77b4e"
    _leaf_result = None
    _leaf_result = 4.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_NORMAL_1350____1b9acdfdcd(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_NORMAL_1350____1b9acdfdcd"
    _leaf_result = None
    _leaf_result = 0.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_RETURN_1362____d1dd8e5f5f(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_RETURN_1362____d1dd8e5f5f"
    _leaf_result = None
    _leaf_result = 1.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_THROW_1374___i_a2f8981b78(state) -> float:
    "Generated function: fn_t2p_rt_async_generator_ts_THROW_1374___i_a2f8981b78"
    _leaf_result = None
    _leaf_result = 2.0
    return _leaf_result

def fn_t2p_rt_async_generator_ts_byObject_2345__9fb461842a(state):
    "Generated function: fn_t2p_rt_async_generator_ts_byObject_2345__9fb461842a"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_byFrame_2424___2c98f43039(state):
    "Generated function: fn_t2p_rt_async_generator_ts_byFrame_2424___2c98f43039"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_generator_ts_missingState_2_37fef38a18(state):
    "Generated function: fn_t2p_rt_async_generator_ts_missingState_2_37fef38a18"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        value_9 = state.global_t2p_rt_async_generator_ts_COMPLETED_1289_8b297d652e
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Vector([], 0)
        local_t2p_l2_2f5406a576_10 = _Cell(value_10)
        value_12 = local_t2p_l2_2f5406a576_10
        value_13 = value_12
        value_14 = Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(value_4, value_8, value_9, value_13, 0.0)
        local_t2p_l3_4724bf89c3_14 = _Cell(value_14)
        value_16 = local_t2p_l3_4724bf89c3_14
        value_17 = value_16
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029 = False
def fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029(state):
    "Generated function: fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029"
    global _linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_asyncIteratorC_4509ed2029 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8 = False
def fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8(state):
    "Generated function: fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8"
    global _linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_generator_ts_prototypeCache_e76c9c64c8 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result
