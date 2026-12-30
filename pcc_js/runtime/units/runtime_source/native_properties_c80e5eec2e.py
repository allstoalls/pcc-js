# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_native_properties_ts_NativeProper_c81247816b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536313734363937363635356637303732366637303635373237343639363537333566373437335f7334653631373436393736363535303732366637303635373237343739353336383631373036353566333133383331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_symbol_b76a7ca153(self):
        return self._cell(1)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(2)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(3)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(4)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(5)

    @property
    def _slot_known_7117fff2d0(self):
        return self._cell(6)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(7)

    @property
    def _slot_functionName_300969bd3b(self):
        return self._cell(8)

    @property
    def _slot_functionLength_95c72db810(self):
        return self._cell(9)

_linked_fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173 = False
def fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173(state, local_t2p_l32_adacdc6612_0):
    "Generated function: fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173"
    global _linked_fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l32_adacdc6612_0.get()
                value_3 = value_2 == "Object"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_4 = 1.0
                                        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
                                        value_6 = -(1.0)
                                        value_7 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_5, "", value_6)
                                        local_t2p_l33_2273933e52_7 = _roots.bind(_Cell(value_7))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_9 = _roots.keep(local_t2p_l33_2273933e52_7)
                                    value_10 = value_9
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                with _roots.heap.scope_context:
                                    try:
                                        value_12 = "Object"
                                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                        value_14 = -(1.0)
                                        value_15 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_13, "", value_14)
                                        local_t2p_l34_ff37ecc8ca_15 = _roots.bind(_Cell(value_15))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_17 = _roots.keep(local_t2p_l34_ff37ecc8ca_15)
                                    value_18 = value_17
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                with _roots.heap.scope_context:
                                    try:
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_21 = -(1.0)
                                        value_22 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_20, "", value_21)
                                        local_t2p_l35_b2aa569bbd_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_24 = _roots.keep(local_t2p_l35_b2aa569bbd_22)
                                    value_25 = value_24
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_28 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("assign", False, False, True, True, False, False, value_27, "assign", 2.0)
                                        local_t2p_l36_817f2a98e4_28 = _roots.bind(_Cell(value_28))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_30 = _roots.keep(local_t2p_l36_817f2a98e4_28)
                                    value_31 = value_30
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                with _roots.heap.scope_context:
                                    try:
                                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_34 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOwnPropertyDescriptor", False, False, True, True, False, False, value_33, "getOwnPropertyDescriptor", 2.0)
                                        local_t2p_l37_91a9f6584d_34 = _roots.bind(_Cell(value_34))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_36 = _roots.keep(local_t2p_l37_91a9f6584d_34)
                                    value_37 = value_36
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_40 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOwnPropertyDescriptors", False, False, True, True, False, False, value_39, "getOwnPropertyDescriptors", 1.0)
                                        local_t2p_l38_1ba6fabe56_40 = _roots.bind(_Cell(value_40))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_42 = _roots.keep(local_t2p_l38_1ba6fabe56_40)
                                    value_43 = value_42
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                with _roots.heap.scope_context:
                                    try:
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_46 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOwnPropertyNames", False, False, True, True, False, False, value_45, "getOwnPropertyNames", 1.0)
                                        local_t2p_l39_f5e4bdac94_46 = _roots.bind(_Cell(value_46))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_48 = _roots.keep(local_t2p_l39_f5e4bdac94_46)
                                    value_49 = value_48
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_52 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOwnPropertySymbols", False, False, True, True, False, False, value_51, "getOwnPropertySymbols", 1.0)
                                        local_t2p_l40_8779ef86a9_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_54 = _roots.keep(local_t2p_l40_8779ef86a9_52)
                                    value_55 = value_54
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                with _roots.heap.scope_context:
                                    try:
                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_58 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasOwn", False, False, True, True, False, False, value_57, "hasOwn", 2.0)
                                        local_t2p_l41_2e65edf862_58 = _roots.bind(_Cell(value_58))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_60 = _roots.keep(local_t2p_l41_2e65edf862_58)
                                    value_61 = value_60
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                with _roots.heap.scope_context:
                                    try:
                                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_64 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("is", False, False, True, True, False, False, value_63, "is", 2.0)
                                        local_t2p_l42_cf6373f4d7_64 = _roots.bind(_Cell(value_64))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_66 = _roots.keep(local_t2p_l42_cf6373f4d7_64)
                                    value_67 = value_66
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                with _roots.heap.scope_context:
                                    try:
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_70 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("preventExtensions", False, False, True, True, False, False, value_69, "preventExtensions", 1.0)
                                        local_t2p_l43_afdf41e8b9_70 = _roots.bind(_Cell(value_70))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_72 = _roots.keep(local_t2p_l43_afdf41e8b9_70)
                                    value_73 = value_72
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                with _roots.heap.scope_context:
                                    try:
                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_76 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("seal", False, False, True, True, False, False, value_75, "seal", 1.0)
                                        local_t2p_l44_98e87f3811_76 = _roots.bind(_Cell(value_76))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_78 = _roots.keep(local_t2p_l44_98e87f3811_76)
                                    value_79 = value_78
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                with _roots.heap.scope_context:
                                    try:
                                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_82 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("create", False, False, True, True, False, False, value_81, "create", 2.0)
                                        local_t2p_l45_43479e4ff3_82 = _roots.bind(_Cell(value_82))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_84 = _roots.keep(local_t2p_l45_43479e4ff3_82)
                                    value_85 = value_84
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                with _roots.heap.scope_context:
                                    try:
                                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_88 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("defineProperties", False, False, True, True, False, False, value_87, "defineProperties", 2.0)
                                        local_t2p_l46_1d7e83e9bb_88 = _roots.bind(_Cell(value_88))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_90 = _roots.keep(local_t2p_l46_1d7e83e9bb_88)
                                    value_91 = value_90
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_94 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("defineProperty", False, False, True, True, False, False, value_93, "defineProperty", 3.0)
                                        local_t2p_l47_e24738c294_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_96 = _roots.keep(local_t2p_l47_e24738c294_94)
                                    value_97 = value_96
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                with _roots.heap.scope_context:
                                    try:
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_100 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("freeze", False, False, True, True, False, False, value_99, "freeze", 1.0)
                                        local_t2p_l48_6e13c3f6c3_100 = _roots.bind(_Cell(value_100))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_102 = _roots.keep(local_t2p_l48_6e13c3f6c3_100)
                                    value_103 = value_102
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                with _roots.heap.scope_context:
                                    try:
                                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_106 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getPrototypeOf", False, False, True, True, False, False, value_105, "getPrototypeOf", 1.0)
                                        local_t2p_l49_dfa465f779_106 = _roots.bind(_Cell(value_106))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_108 = _roots.keep(local_t2p_l49_dfa465f779_106)
                                    value_109 = value_108
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                with _roots.heap.scope_context:
                                    try:
                                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_112 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setPrototypeOf", False, False, True, True, False, False, value_111, "setPrototypeOf", 2.0)
                                        local_t2p_l50_a93244f920_112 = _roots.bind(_Cell(value_112))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_114 = _roots.keep(local_t2p_l50_a93244f920_112)
                                    value_115 = value_114
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                with _roots.heap.scope_context:
                                    try:
                                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_118 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isExtensible", False, False, True, True, False, False, value_117, "isExtensible", 1.0)
                                        local_t2p_l51_495981ac44_118 = _roots.bind(_Cell(value_118))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_120 = _roots.keep(local_t2p_l51_495981ac44_118)
                                    value_121 = value_120
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                with _roots.heap.scope_context:
                                    try:
                                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_124 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isFrozen", False, False, True, True, False, False, value_123, "isFrozen", 1.0)
                                        local_t2p_l52_4223434bf1_124 = _roots.bind(_Cell(value_124))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_126 = _roots.keep(local_t2p_l52_4223434bf1_124)
                                    value_127 = value_126
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                with _roots.heap.scope_context:
                                    try:
                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_130 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isSealed", False, False, True, True, False, False, value_129, "isSealed", 1.0)
                                        local_t2p_l53_5fc9cb59f5_130 = _roots.bind(_Cell(value_130))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_132 = _roots.keep(local_t2p_l53_5fc9cb59f5_130)
                                    value_133 = value_132
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                with _roots.heap.scope_context:
                                    try:
                                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_136 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keys", False, False, True, True, False, False, value_135, "keys", 1.0)
                                        local_t2p_l54_0591951947_136 = _roots.bind(_Cell(value_136))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_138 = _roots.keep(local_t2p_l54_0591951947_136)
                                    value_139 = value_138
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                with _roots.heap.scope_context:
                                    try:
                                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_142 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("entries", False, False, True, True, False, False, value_141, "entries", 1.0)
                                        local_t2p_l55_88de113ff7_142 = _roots.bind(_Cell(value_142))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_144 = _roots.keep(local_t2p_l55_88de113ff7_142)
                                    value_145 = value_144
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                with _roots.heap.scope_context:
                                    try:
                                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_148 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fromEntries", False, False, True, True, False, False, value_147, "fromEntries", 1.0)
                                        local_t2p_l56_3eec12e389_148 = _roots.bind(_Cell(value_148))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_150 = _roots.keep(local_t2p_l56_3eec12e389_148)
                                    value_151 = value_150
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                with _roots.heap.scope_context:
                                    try:
                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_154 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("values", False, False, True, True, False, False, value_153, "values", 1.0)
                                        local_t2p_l57_b6d032597d_154 = _roots.bind(_Cell(value_154))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_156 = _roots.keep(local_t2p_l57_b6d032597d_154)
                                    value_157 = value_156
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                with _roots.heap.scope_context:
                                    try:
                                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_160 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("groupBy", False, False, True, True, False, False, value_159, "groupBy", 2.0)
                                        local_t2p_l58_6c79e4146d_160 = _roots.bind(_Cell(value_160))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_162 = _roots.keep(local_t2p_l58_6c79e4146d_160)
                                    value_163 = value_162
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _roots.keep(_Vector([value_11, value_19, value_26, value_32, value_38, value_44, value_50, value_56, value_62, value_68, value_74, value_80, value_86, value_92, value_98, value_104, value_110, value_116, value_122, value_128, value_134, value_140, value_146, value_152, value_158, value_164], 26))
                                local_t2p_l59_1390630493_165 = _roots.bind(_Cell(value_165))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_167 = _roots.keep(local_t2p_l59_1390630493_165)
                            value_168 = value_167
                        _roots.operands[0].append(value_168)
                        return value_168
                    except (_Return, _Thrown) as _stmt_error:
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
                value_169 = local_t2p_l32_adacdc6612_0.get()
                value_170 = value_169 == "Reflect"
                if value_170:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_172 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("defineProperty", False, False, True, True, False, False, value_171, "defineProperty", 3.0)
                                        local_t2p_l60_9f8a8b22eb_172 = _roots.bind(_Cell(value_172))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_174 = _roots.keep(local_t2p_l60_9f8a8b22eb_172)
                                    value_175 = value_174
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                with _roots.heap.scope_context:
                                    try:
                                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_178 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("deleteProperty", False, False, True, True, False, False, value_177, "deleteProperty", 2.0)
                                        local_t2p_l61_2f58a2b6a6_178 = _roots.bind(_Cell(value_178))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_180 = _roots.keep(local_t2p_l61_2f58a2b6a6_178)
                                    value_181 = value_180
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                with _roots.heap.scope_context:
                                    try:
                                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_184 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("apply", False, False, True, True, False, False, value_183, "apply", 3.0)
                                        local_t2p_l62_b3013a9588_184 = _roots.bind(_Cell(value_184))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_186 = _roots.keep(local_t2p_l62_b3013a9588_184)
                                    value_187 = value_186
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                with _roots.heap.scope_context:
                                    try:
                                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_190 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("construct", False, False, True, True, False, False, value_189, "construct", 2.0)
                                        local_t2p_l63_db453540ac_190 = _roots.bind(_Cell(value_190))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_192 = _roots.keep(local_t2p_l63_db453540ac_190)
                                    value_193 = value_192
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                with _roots.heap.scope_context:
                                    try:
                                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_196 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("get", False, False, True, True, False, False, value_195, "get", 2.0)
                                        local_t2p_l64_adcd6ff785_196 = _roots.bind(_Cell(value_196))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_198 = _roots.keep(local_t2p_l64_adcd6ff785_196)
                                    value_199 = value_198
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                with _roots.heap.scope_context:
                                    try:
                                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_202 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOwnPropertyDescriptor", False, False, True, True, False, False, value_201, "getOwnPropertyDescriptor", 2.0)
                                        local_t2p_l65_f9c133897b_202 = _roots.bind(_Cell(value_202))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_204 = _roots.keep(local_t2p_l65_f9c133897b_202)
                                    value_205 = value_204
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                with _roots.heap.scope_context:
                                    try:
                                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_208 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getPrototypeOf", False, False, True, True, False, False, value_207, "getPrototypeOf", 1.0)
                                        local_t2p_l66_5e235f308e_208 = _roots.bind(_Cell(value_208))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_210 = _roots.keep(local_t2p_l66_5e235f308e_208)
                                    value_211 = value_210
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                with _roots.heap.scope_context:
                                    try:
                                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_214 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_213, "has", 2.0)
                                        local_t2p_l67_c324e1f797_214 = _roots.bind(_Cell(value_214))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_216 = _roots.keep(local_t2p_l67_c324e1f797_214)
                                    value_217 = value_216
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                with _roots.heap.scope_context:
                                    try:
                                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_220 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isExtensible", False, False, True, True, False, False, value_219, "isExtensible", 1.0)
                                        local_t2p_l68_7c1e8a52bd_220 = _roots.bind(_Cell(value_220))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_222 = _roots.keep(local_t2p_l68_7c1e8a52bd_220)
                                    value_223 = value_222
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                with _roots.heap.scope_context:
                                    try:
                                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_226 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("ownKeys", False, False, True, True, False, False, value_225, "ownKeys", 1.0)
                                        local_t2p_l69_b7c6e616fa_226 = _roots.bind(_Cell(value_226))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_228 = _roots.keep(local_t2p_l69_b7c6e616fa_226)
                                    value_229 = value_228
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                with _roots.heap.scope_context:
                                    try:
                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_232 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("preventExtensions", False, False, True, True, False, False, value_231, "preventExtensions", 1.0)
                                        local_t2p_l70_df915044d4_232 = _roots.bind(_Cell(value_232))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_234 = _roots.keep(local_t2p_l70_df915044d4_232)
                                    value_235 = value_234
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                with _roots.heap.scope_context:
                                    try:
                                        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_238 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("set", False, False, True, True, False, False, value_237, "set", 3.0)
                                        local_t2p_l71_410ee583b3_238 = _roots.bind(_Cell(value_238))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_240 = _roots.keep(local_t2p_l71_410ee583b3_238)
                                    value_241 = value_240
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                with _roots.heap.scope_context:
                                    try:
                                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_244 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setPrototypeOf", False, False, True, True, False, False, value_243, "setPrototypeOf", 2.0)
                                        local_t2p_l72_8a8b358134_244 = _roots.bind(_Cell(value_244))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_246 = _roots.keep(local_t2p_l72_8a8b358134_244)
                                    value_247 = value_246
                                value_248 = _Cell(value_247)
                                _stmt_stack[-1].append(value_248)
                                with _roots.heap.scope_context:
                                    try:
                                        value_249 = "Reflect"
                                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                                        value_251 = -(1.0)
                                        value_252 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_250, "", value_251)
                                        local_t2p_l73_0c46b7f83c_252 = _roots.bind(_Cell(value_252))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_254 = _roots.keep(local_t2p_l73_0c46b7f83c_252)
                                    value_255 = value_254
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = _roots.keep(_Vector([value_176, value_182, value_188, value_194, value_200, value_206, value_212, value_218, value_224, value_230, value_236, value_242, value_248, value_256], 14))
                                local_t2p_l74_dfd2936577_257 = _roots.bind(_Cell(value_257))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_259 = _roots.keep(local_t2p_l74_dfd2936577_257)
                            value_260 = value_259
                        _roots.operands[0].append(value_260)
                        return value_260
                    except (_Return, _Thrown) as _stmt_error:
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
                value_261 = local_t2p_l32_adacdc6612_0.get()
                value_262 = value_261 == "Array"
                if value_262:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_263 = 1.0
                                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_263,))
                                        value_265 = -(1.0)
                                        value_266 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_264, "", value_265)
                                        local_t2p_l75_8904cfc5f1_266 = _roots.bind(_Cell(value_266))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_268 = _roots.keep(local_t2p_l75_8904cfc5f1_266)
                                    value_269 = value_268
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                with _roots.heap.scope_context:
                                    try:
                                        value_271 = "Array"
                                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                        value_273 = -(1.0)
                                        value_274 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_272, "", value_273)
                                        local_t2p_l76_7abea40ec6_274 = _roots.bind(_Cell(value_274))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_276 = _roots.keep(local_t2p_l76_7abea40ec6_274)
                                    value_277 = value_276
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                with _roots.heap.scope_context:
                                    try:
                                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_280 = -(1.0)
                                        value_281 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_279, "", value_280)
                                        local_t2p_l77_93acd82ba8_281 = _roots.bind(_Cell(value_281))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_283 = _roots.keep(local_t2p_l77_93acd82ba8_281)
                                    value_284 = value_283
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                with _roots.heap.scope_context:
                                    try:
                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_287 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isArray", False, False, True, True, False, False, value_286, "isArray", 1.0)
                                        local_t2p_l78_74f2c69a00_287 = _roots.bind(_Cell(value_287))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_289 = _roots.keep(local_t2p_l78_74f2c69a00_287)
                                    value_290 = value_289
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                with _roots.heap.scope_context:
                                    try:
                                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_293 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("from", False, False, True, True, False, False, value_292, "from", 1.0)
                                        local_t2p_l79_e582939d8a_293 = _roots.bind(_Cell(value_293))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_295 = _roots.keep(local_t2p_l79_e582939d8a_293)
                                    value_296 = value_295
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                with _roots.heap.scope_context:
                                    try:
                                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_299 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fromAsync", False, False, True, True, False, False, value_298, "fromAsync", 1.0)
                                        local_t2p_l80_57d75c6e32_299 = _roots.bind(_Cell(value_299))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_301 = _roots.keep(local_t2p_l80_57d75c6e32_299)
                                    value_302 = value_301
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                with _roots.heap.scope_context:
                                    try:
                                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_305 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("of", False, False, True, True, False, False, value_304, "of", 0.0)
                                        local_t2p_l81_ac80d6242e_305 = _roots.bind(_Cell(value_305))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_307 = _roots.keep(local_t2p_l81_ac80d6242e_305)
                                    value_308 = value_307
                                value_309 = _Cell(value_308)
                                _stmt_stack[-1].append(value_309)
                                with _roots.heap.scope_context:
                                    try:
                                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_311 = -(1.0)
                                        value_312 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_310, "", value_311)
                                        local_t2p_l82_620cd159b2_312 = _roots.bind(_Cell(value_312))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_314 = _roots.keep(local_t2p_l82_620cd159b2_312)
                                    value_315 = value_314
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                value_317 = _roots.keep(_Vector([value_270, value_278, value_285, value_291, value_297, value_303, value_309, value_316], 8))
                                local_t2p_l83_8862fa430a_317 = _roots.bind(_Cell(value_317))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_319 = _roots.keep(local_t2p_l83_8862fa430a_317)
                            value_320 = value_319
                        _roots.operands[0].append(value_320)
                        return value_320
                    except (_Return, _Thrown) as _stmt_error:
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
                value_321 = local_t2p_l32_adacdc6612_0.get()
                value_322 = value_321 == "Math"
                if value_322:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_324 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("abs", False, False, True, True, False, False, value_323, "abs", 1.0)
                                        local_t2p_l84_b80febd6a6_324 = _roots.bind(_Cell(value_324))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_326 = _roots.keep(local_t2p_l84_b80febd6a6_324)
                                    value_327 = value_326
                                value_328 = _Cell(value_327)
                                _stmt_stack[-1].append(value_328)
                                with _roots.heap.scope_context:
                                    try:
                                        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_330 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("acos", False, False, True, True, False, False, value_329, "acos", 1.0)
                                        local_t2p_l85_d19e62c43f_330 = _roots.bind(_Cell(value_330))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_332 = _roots.keep(local_t2p_l85_d19e62c43f_330)
                                    value_333 = value_332
                                value_334 = _Cell(value_333)
                                _stmt_stack[-1].append(value_334)
                                with _roots.heap.scope_context:
                                    try:
                                        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_336 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("acosh", False, False, True, True, False, False, value_335, "acosh", 1.0)
                                        local_t2p_l86_e42fdd540d_336 = _roots.bind(_Cell(value_336))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_338 = _roots.keep(local_t2p_l86_e42fdd540d_336)
                                    value_339 = value_338
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                with _roots.heap.scope_context:
                                    try:
                                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_342 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asin", False, False, True, True, False, False, value_341, "asin", 1.0)
                                        local_t2p_l87_b8501ed3b0_342 = _roots.bind(_Cell(value_342))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_344 = _roots.keep(local_t2p_l87_b8501ed3b0_342)
                                    value_345 = value_344
                                value_346 = _Cell(value_345)
                                _stmt_stack[-1].append(value_346)
                                with _roots.heap.scope_context:
                                    try:
                                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_348 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asinh", False, False, True, True, False, False, value_347, "asinh", 1.0)
                                        local_t2p_l88_53a4f681e3_348 = _roots.bind(_Cell(value_348))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_350 = _roots.keep(local_t2p_l88_53a4f681e3_348)
                                    value_351 = value_350
                                value_352 = _Cell(value_351)
                                _stmt_stack[-1].append(value_352)
                                with _roots.heap.scope_context:
                                    try:
                                        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_354 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("atan", False, False, True, True, False, False, value_353, "atan", 1.0)
                                        local_t2p_l89_8ab40717a2_354 = _roots.bind(_Cell(value_354))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_356 = _roots.keep(local_t2p_l89_8ab40717a2_354)
                                    value_357 = value_356
                                value_358 = _Cell(value_357)
                                _stmt_stack[-1].append(value_358)
                                with _roots.heap.scope_context:
                                    try:
                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_360 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("atanh", False, False, True, True, False, False, value_359, "atanh", 1.0)
                                        local_t2p_l90_7eadb0def4_360 = _roots.bind(_Cell(value_360))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_362 = _roots.keep(local_t2p_l90_7eadb0def4_360)
                                    value_363 = value_362
                                value_364 = _Cell(value_363)
                                _stmt_stack[-1].append(value_364)
                                with _roots.heap.scope_context:
                                    try:
                                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_366 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("atan2", False, False, True, True, False, False, value_365, "atan2", 2.0)
                                        local_t2p_l91_73f9084c56_366 = _roots.bind(_Cell(value_366))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_368 = _roots.keep(local_t2p_l91_73f9084c56_366)
                                    value_369 = value_368
                                value_370 = _Cell(value_369)
                                _stmt_stack[-1].append(value_370)
                                with _roots.heap.scope_context:
                                    try:
                                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_372 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("ceil", False, False, True, True, False, False, value_371, "ceil", 1.0)
                                        local_t2p_l92_887e886a3b_372 = _roots.bind(_Cell(value_372))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_374 = _roots.keep(local_t2p_l92_887e886a3b_372)
                                    value_375 = value_374
                                value_376 = _Cell(value_375)
                                _stmt_stack[-1].append(value_376)
                                with _roots.heap.scope_context:
                                    try:
                                        value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_378 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("cbrt", False, False, True, True, False, False, value_377, "cbrt", 1.0)
                                        local_t2p_l93_bae8f70828_378 = _roots.bind(_Cell(value_378))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_380 = _roots.keep(local_t2p_l93_bae8f70828_378)
                                    value_381 = value_380
                                value_382 = _Cell(value_381)
                                _stmt_stack[-1].append(value_382)
                                with _roots.heap.scope_context:
                                    try:
                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_384 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("expm1", False, False, True, True, False, False, value_383, "expm1", 1.0)
                                        local_t2p_l94_457d2acd90_384 = _roots.bind(_Cell(value_384))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_386 = _roots.keep(local_t2p_l94_457d2acd90_384)
                                    value_387 = value_386
                                value_388 = _Cell(value_387)
                                _stmt_stack[-1].append(value_388)
                                with _roots.heap.scope_context:
                                    try:
                                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_390 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("clz32", False, False, True, True, False, False, value_389, "clz32", 1.0)
                                        local_t2p_l95_83189293b8_390 = _roots.bind(_Cell(value_390))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_392 = _roots.keep(local_t2p_l95_83189293b8_390)
                                    value_393 = value_392
                                value_394 = _Cell(value_393)
                                _stmt_stack[-1].append(value_394)
                                with _roots.heap.scope_context:
                                    try:
                                        value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_396 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("cos", False, False, True, True, False, False, value_395, "cos", 1.0)
                                        local_t2p_l96_15cb31a92e_396 = _roots.bind(_Cell(value_396))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_398 = _roots.keep(local_t2p_l96_15cb31a92e_396)
                                    value_399 = value_398
                                value_400 = _Cell(value_399)
                                _stmt_stack[-1].append(value_400)
                                with _roots.heap.scope_context:
                                    try:
                                        value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_402 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("cosh", False, False, True, True, False, False, value_401, "cosh", 1.0)
                                        local_t2p_l97_710aa6b62f_402 = _roots.bind(_Cell(value_402))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_404 = _roots.keep(local_t2p_l97_710aa6b62f_402)
                                    value_405 = value_404
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                with _roots.heap.scope_context:
                                    try:
                                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_408 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("exp", False, False, True, True, False, False, value_407, "exp", 1.0)
                                        local_t2p_l98_fb80d8a83a_408 = _roots.bind(_Cell(value_408))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_410 = _roots.keep(local_t2p_l98_fb80d8a83a_408)
                                    value_411 = value_410
                                value_412 = _Cell(value_411)
                                _stmt_stack[-1].append(value_412)
                                with _roots.heap.scope_context:
                                    try:
                                        value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_414 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("floor", False, False, True, True, False, False, value_413, "floor", 1.0)
                                        local_t2p_l99_92f082e013_414 = _roots.bind(_Cell(value_414))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_416 = _roots.keep(local_t2p_l99_92f082e013_414)
                                    value_417 = value_416
                                value_418 = _Cell(value_417)
                                _stmt_stack[-1].append(value_418)
                                with _roots.heap.scope_context:
                                    try:
                                        value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_420 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fround", False, False, True, True, False, False, value_419, "fround", 1.0)
                                        local_t2p_l100_b145b592de_420 = _roots.bind(_Cell(value_420))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_422 = _roots.keep(local_t2p_l100_b145b592de_420)
                                    value_423 = value_422
                                value_424 = _Cell(value_423)
                                _stmt_stack[-1].append(value_424)
                                with _roots.heap.scope_context:
                                    try:
                                        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_426 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hypot", False, False, True, True, False, False, value_425, "hypot", 2.0)
                                        local_t2p_l101_11840e347f_426 = _roots.bind(_Cell(value_426))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_428 = _roots.keep(local_t2p_l101_11840e347f_426)
                                    value_429 = value_428
                                value_430 = _Cell(value_429)
                                _stmt_stack[-1].append(value_430)
                                with _roots.heap.scope_context:
                                    try:
                                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_432 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("imul", False, False, True, True, False, False, value_431, "imul", 2.0)
                                        local_t2p_l102_cfdbf1cea5_432 = _roots.bind(_Cell(value_432))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_434 = _roots.keep(local_t2p_l102_cfdbf1cea5_432)
                                    value_435 = value_434
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                with _roots.heap.scope_context:
                                    try:
                                        value_437 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_438 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("log", False, False, True, True, False, False, value_437, "log", 1.0)
                                        local_t2p_l103_c6600a5705_438 = _roots.bind(_Cell(value_438))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_440 = _roots.keep(local_t2p_l103_c6600a5705_438)
                                    value_441 = value_440
                                value_442 = _Cell(value_441)
                                _stmt_stack[-1].append(value_442)
                                with _roots.heap.scope_context:
                                    try:
                                        value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_444 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("log1p", False, False, True, True, False, False, value_443, "log1p", 1.0)
                                        local_t2p_l104_7e36effbcb_444 = _roots.bind(_Cell(value_444))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_446 = _roots.keep(local_t2p_l104_7e36effbcb_444)
                                    value_447 = value_446
                                value_448 = _Cell(value_447)
                                _stmt_stack[-1].append(value_448)
                                with _roots.heap.scope_context:
                                    try:
                                        value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_450 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("log2", False, False, True, True, False, False, value_449, "log2", 1.0)
                                        local_t2p_l105_94afa48e74_450 = _roots.bind(_Cell(value_450))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_452 = _roots.keep(local_t2p_l105_94afa48e74_450)
                                    value_453 = value_452
                                value_454 = _Cell(value_453)
                                _stmt_stack[-1].append(value_454)
                                with _roots.heap.scope_context:
                                    try:
                                        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_456 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("log10", False, False, True, True, False, False, value_455, "log10", 1.0)
                                        local_t2p_l106_ce297db04e_456 = _roots.bind(_Cell(value_456))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_458 = _roots.keep(local_t2p_l106_ce297db04e_456)
                                    value_459 = value_458
                                value_460 = _Cell(value_459)
                                _stmt_stack[-1].append(value_460)
                                with _roots.heap.scope_context:
                                    try:
                                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_462 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("max", False, False, True, True, False, False, value_461, "max", 2.0)
                                        local_t2p_l107_4e12ac27c8_462 = _roots.bind(_Cell(value_462))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_464 = _roots.keep(local_t2p_l107_4e12ac27c8_462)
                                    value_465 = value_464
                                value_466 = _Cell(value_465)
                                _stmt_stack[-1].append(value_466)
                                with _roots.heap.scope_context:
                                    try:
                                        value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_468 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("min", False, False, True, True, False, False, value_467, "min", 2.0)
                                        local_t2p_l108_d9cd7b3475_468 = _roots.bind(_Cell(value_468))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_470 = _roots.keep(local_t2p_l108_d9cd7b3475_468)
                                    value_471 = value_470
                                value_472 = _Cell(value_471)
                                _stmt_stack[-1].append(value_472)
                                with _roots.heap.scope_context:
                                    try:
                                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_474 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("pow", False, False, True, True, False, False, value_473, "pow", 2.0)
                                        local_t2p_l109_9cb708f1bd_474 = _roots.bind(_Cell(value_474))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_476 = _roots.keep(local_t2p_l109_9cb708f1bd_474)
                                    value_477 = value_476
                                value_478 = _Cell(value_477)
                                _stmt_stack[-1].append(value_478)
                                with _roots.heap.scope_context:
                                    try:
                                        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_480 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("random", False, False, True, True, False, False, value_479, "random", 0.0)
                                        local_t2p_l110_ea352cdc7a_480 = _roots.bind(_Cell(value_480))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_482 = _roots.keep(local_t2p_l110_ea352cdc7a_480)
                                    value_483 = value_482
                                value_484 = _Cell(value_483)
                                _stmt_stack[-1].append(value_484)
                                with _roots.heap.scope_context:
                                    try:
                                        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_486 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("round", False, False, True, True, False, False, value_485, "round", 1.0)
                                        local_t2p_l111_90fcc95819_486 = _roots.bind(_Cell(value_486))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_488 = _roots.keep(local_t2p_l111_90fcc95819_486)
                                    value_489 = value_488
                                value_490 = _Cell(value_489)
                                _stmt_stack[-1].append(value_490)
                                with _roots.heap.scope_context:
                                    try:
                                        value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_492 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sign", False, False, True, True, False, False, value_491, "sign", 1.0)
                                        local_t2p_l112_d2555c70f0_492 = _roots.bind(_Cell(value_492))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_494 = _roots.keep(local_t2p_l112_d2555c70f0_492)
                                    value_495 = value_494
                                value_496 = _Cell(value_495)
                                _stmt_stack[-1].append(value_496)
                                with _roots.heap.scope_context:
                                    try:
                                        value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_498 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sin", False, False, True, True, False, False, value_497, "sin", 1.0)
                                        local_t2p_l113_2af19f2002_498 = _roots.bind(_Cell(value_498))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_500 = _roots.keep(local_t2p_l113_2af19f2002_498)
                                    value_501 = value_500
                                value_502 = _Cell(value_501)
                                _stmt_stack[-1].append(value_502)
                                with _roots.heap.scope_context:
                                    try:
                                        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_504 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sinh", False, False, True, True, False, False, value_503, "sinh", 1.0)
                                        local_t2p_l114_c1b047f1d0_504 = _roots.bind(_Cell(value_504))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_506 = _roots.keep(local_t2p_l114_c1b047f1d0_504)
                                    value_507 = value_506
                                value_508 = _Cell(value_507)
                                _stmt_stack[-1].append(value_508)
                                with _roots.heap.scope_context:
                                    try:
                                        value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_510 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sqrt", False, False, True, True, False, False, value_509, "sqrt", 1.0)
                                        local_t2p_l115_7d3eede67d_510 = _roots.bind(_Cell(value_510))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_512 = _roots.keep(local_t2p_l115_7d3eede67d_510)
                                    value_513 = value_512
                                value_514 = _Cell(value_513)
                                _stmt_stack[-1].append(value_514)
                                with _roots.heap.scope_context:
                                    try:
                                        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_516 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("tan", False, False, True, True, False, False, value_515, "tan", 1.0)
                                        local_t2p_l116_1b5eaeac14_516 = _roots.bind(_Cell(value_516))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_518 = _roots.keep(local_t2p_l116_1b5eaeac14_516)
                                    value_519 = value_518
                                value_520 = _Cell(value_519)
                                _stmt_stack[-1].append(value_520)
                                with _roots.heap.scope_context:
                                    try:
                                        value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_522 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("tanh", False, False, True, True, False, False, value_521, "tanh", 1.0)
                                        local_t2p_l117_eddef7ff3e_522 = _roots.bind(_Cell(value_522))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_524 = _roots.keep(local_t2p_l117_eddef7ff3e_522)
                                    value_525 = value_524
                                value_526 = _Cell(value_525)
                                _stmt_stack[-1].append(value_526)
                                with _roots.heap.scope_context:
                                    try:
                                        value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_528 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trunc", False, False, True, True, False, False, value_527, "trunc", 1.0)
                                        local_t2p_l118_0f6ac37989_528 = _roots.bind(_Cell(value_528))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_530 = _roots.keep(local_t2p_l118_0f6ac37989_528)
                                    value_531 = value_530
                                value_532 = _Cell(value_531)
                                _stmt_stack[-1].append(value_532)
                                with _roots.heap.scope_context:
                                    try:
                                        value_533 = 2.718281828459045
                                        value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_533,))
                                        value_535 = -(1.0)
                                        value_536 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("E", False, False, False, False, False, True, value_534, "", value_535)
                                        local_t2p_l119_ee62bc8e3f_536 = _roots.bind(_Cell(value_536))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_538 = _roots.keep(local_t2p_l119_ee62bc8e3f_536)
                                    value_539 = value_538
                                value_540 = _Cell(value_539)
                                _stmt_stack[-1].append(value_540)
                                with _roots.heap.scope_context:
                                    try:
                                        value_541 = 2.302585092994046
                                        value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_541,))
                                        value_543 = -(1.0)
                                        value_544 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("LN10", False, False, False, False, False, True, value_542, "", value_543)
                                        local_t2p_l120_83e9545801_544 = _roots.bind(_Cell(value_544))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_546 = _roots.keep(local_t2p_l120_83e9545801_544)
                                    value_547 = value_546
                                value_548 = _Cell(value_547)
                                _stmt_stack[-1].append(value_548)
                                with _roots.heap.scope_context:
                                    try:
                                        value_549 = 0.6931471805599453
                                        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_549,))
                                        value_551 = -(1.0)
                                        value_552 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("LN2", False, False, False, False, False, True, value_550, "", value_551)
                                        local_t2p_l121_e79894b9e9_552 = _roots.bind(_Cell(value_552))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_554 = _roots.keep(local_t2p_l121_e79894b9e9_552)
                                    value_555 = value_554
                                value_556 = _Cell(value_555)
                                _stmt_stack[-1].append(value_556)
                                with _roots.heap.scope_context:
                                    try:
                                        value_557 = 0.4342944819032518
                                        value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_557,))
                                        value_559 = -(1.0)
                                        value_560 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("LOG10E", False, False, False, False, False, True, value_558, "", value_559)
                                        local_t2p_l122_6062ad4e09_560 = _roots.bind(_Cell(value_560))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_562 = _roots.keep(local_t2p_l122_6062ad4e09_560)
                                    value_563 = value_562
                                value_564 = _Cell(value_563)
                                _stmt_stack[-1].append(value_564)
                                with _roots.heap.scope_context:
                                    try:
                                        value_565 = 1.4426950408889634
                                        value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_565,))
                                        value_567 = -(1.0)
                                        value_568 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("LOG2E", False, False, False, False, False, True, value_566, "", value_567)
                                        local_t2p_l123_b768544202_568 = _roots.bind(_Cell(value_568))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_570 = _roots.keep(local_t2p_l123_b768544202_568)
                                    value_571 = value_570
                                value_572 = _Cell(value_571)
                                _stmt_stack[-1].append(value_572)
                                with _roots.heap.scope_context:
                                    try:
                                        value_573 = 3.141592653589793
                                        value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_573,))
                                        value_575 = -(1.0)
                                        value_576 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("PI", False, False, False, False, False, True, value_574, "", value_575)
                                        local_t2p_l124_90f030d837_576 = _roots.bind(_Cell(value_576))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_578 = _roots.keep(local_t2p_l124_90f030d837_576)
                                    value_579 = value_578
                                value_580 = _Cell(value_579)
                                _stmt_stack[-1].append(value_580)
                                with _roots.heap.scope_context:
                                    try:
                                        value_581 = 0.7071067811865476
                                        value_582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_581,))
                                        value_583 = -(1.0)
                                        value_584 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("SQRT1_2", False, False, False, False, False, True, value_582, "", value_583)
                                        local_t2p_l125_dfc203f750_584 = _roots.bind(_Cell(value_584))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_586 = _roots.keep(local_t2p_l125_dfc203f750_584)
                                    value_587 = value_586
                                value_588 = _Cell(value_587)
                                _stmt_stack[-1].append(value_588)
                                with _roots.heap.scope_context:
                                    try:
                                        value_589 = 1.4142135623730951
                                        value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_589,))
                                        value_591 = -(1.0)
                                        value_592 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("SQRT2", False, False, False, False, False, True, value_590, "", value_591)
                                        local_t2p_l126_a538c967b7_592 = _roots.bind(_Cell(value_592))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_594 = _roots.keep(local_t2p_l126_a538c967b7_592)
                                    value_595 = value_594
                                value_596 = _Cell(value_595)
                                _stmt_stack[-1].append(value_596)
                                with _roots.heap.scope_context:
                                    try:
                                        value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_598 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("f16round", False, False, True, True, False, False, value_597, "f16round", 1.0)
                                        local_t2p_l127_ca7e0756c7_598 = _roots.bind(_Cell(value_598))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_600 = _roots.keep(local_t2p_l127_ca7e0756c7_598)
                                    value_601 = value_600
                                value_602 = _Cell(value_601)
                                _stmt_stack[-1].append(value_602)
                                with _roots.heap.scope_context:
                                    try:
                                        value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_604 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sumPrecise", False, False, True, True, False, False, value_603, "sumPrecise", 1.0)
                                        local_t2p_l128_3a025aedb1_604 = _roots.bind(_Cell(value_604))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_606 = _roots.keep(local_t2p_l128_3a025aedb1_604)
                                    value_607 = value_606
                                value_608 = _Cell(value_607)
                                _stmt_stack[-1].append(value_608)
                                with _roots.heap.scope_context:
                                    try:
                                        value_609 = "Math"
                                        value_610 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_609,))
                                        value_611 = -(1.0)
                                        value_612 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_610, "", value_611)
                                        local_t2p_l129_56603719a4_612 = _roots.bind(_Cell(value_612))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_614 = _roots.keep(local_t2p_l129_56603719a4_612)
                                    value_615 = value_614
                                value_616 = _Cell(value_615)
                                _stmt_stack[-1].append(value_616)
                                value_617 = _roots.keep(_Vector([value_328, value_334, value_340, value_346, value_352, value_358, value_364, value_370, value_376, value_382, value_388, value_394, value_400, value_406, value_412, value_418, value_424, value_430, value_436, value_442, value_448, value_454, value_460, value_466, value_472, value_478, value_484, value_490, value_496, value_502, value_508, value_514, value_520, value_526, value_532, value_540, value_548, value_556, value_564, value_572, value_580, value_588, value_596, value_602, value_608, value_616], 46))
                                local_t2p_l130_57da4bd172_617 = _roots.bind(_Cell(value_617))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_619 = _roots.keep(local_t2p_l130_57da4bd172_617)
                            value_620 = value_619
                        _roots.operands[0].append(value_620)
                        return value_620
                    except (_Return, _Thrown) as _stmt_error:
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
                value_621 = local_t2p_l32_adacdc6612_0.get()
                value_622 = value_621 == "Number"
                if value_622:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_623 = 1.0
                                        value_624 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_623,))
                                        value_625 = -(1.0)
                                        value_626 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_624, "", value_625)
                                        local_t2p_l131_8161343142_626 = _roots.bind(_Cell(value_626))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_628 = _roots.keep(local_t2p_l131_8161343142_626)
                                    value_629 = value_628
                                value_630 = _Cell(value_629)
                                _stmt_stack[-1].append(value_630)
                                with _roots.heap.scope_context:
                                    try:
                                        value_631 = "Number"
                                        value_632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_631,))
                                        value_633 = -(1.0)
                                        value_634 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_632, "", value_633)
                                        local_t2p_l132_5f21fb8a24_634 = _roots.bind(_Cell(value_634))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_636 = _roots.keep(local_t2p_l132_5f21fb8a24_634)
                                    value_637 = value_636
                                value_638 = _Cell(value_637)
                                _stmt_stack[-1].append(value_638)
                                with _roots.heap.scope_context:
                                    try:
                                        value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_640 = -(1.0)
                                        value_641 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_639, "", value_640)
                                        local_t2p_l133_93c8fd8dd5_641 = _roots.bind(_Cell(value_641))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_643 = _roots.keep(local_t2p_l133_93c8fd8dd5_641)
                                    value_644 = value_643
                                value_645 = _Cell(value_644)
                                _stmt_stack[-1].append(value_645)
                                with _roots.heap.scope_context:
                                    try:
                                        value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_647 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isFinite", False, False, True, True, False, False, value_646, "isFinite", 1.0)
                                        local_t2p_l134_a802cd0be7_647 = _roots.bind(_Cell(value_647))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_649 = _roots.keep(local_t2p_l134_a802cd0be7_647)
                                    value_650 = value_649
                                value_651 = _Cell(value_650)
                                _stmt_stack[-1].append(value_651)
                                with _roots.heap.scope_context:
                                    try:
                                        value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_653 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isInteger", False, False, True, True, False, False, value_652, "isInteger", 1.0)
                                        local_t2p_l135_096085a258_653 = _roots.bind(_Cell(value_653))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_655 = _roots.keep(local_t2p_l135_096085a258_653)
                                    value_656 = value_655
                                value_657 = _Cell(value_656)
                                _stmt_stack[-1].append(value_657)
                                with _roots.heap.scope_context:
                                    try:
                                        value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_659 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isNaN", False, False, True, True, False, False, value_658, "isNaN", 1.0)
                                        local_t2p_l136_ae846fa7aa_659 = _roots.bind(_Cell(value_659))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_661 = _roots.keep(local_t2p_l136_ae846fa7aa_659)
                                    value_662 = value_661
                                value_663 = _Cell(value_662)
                                _stmt_stack[-1].append(value_663)
                                with _roots.heap.scope_context:
                                    try:
                                        value_664 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_665 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isSafeInteger", False, False, True, True, False, False, value_664, "isSafeInteger", 1.0)
                                        local_t2p_l137_81d478ef98_665 = _roots.bind(_Cell(value_665))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_667 = _roots.keep(local_t2p_l137_81d478ef98_665)
                                    value_668 = value_667
                                value_669 = _Cell(value_668)
                                _stmt_stack[-1].append(value_669)
                                with _roots.heap.scope_context:
                                    try:
                                        value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_671 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parseFloat", False, False, True, True, False, False, value_670, "parseFloat", 1.0)
                                        local_t2p_l138_ca7e7b6362_671 = _roots.bind(_Cell(value_671))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_673 = _roots.keep(local_t2p_l138_ca7e7b6362_671)
                                    value_674 = value_673
                                value_675 = _Cell(value_674)
                                _stmt_stack[-1].append(value_675)
                                with _roots.heap.scope_context:
                                    try:
                                        value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_677 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parseInt", False, False, True, True, False, False, value_676, "parseInt", 2.0)
                                        local_t2p_l139_5521bc3a57_677 = _roots.bind(_Cell(value_677))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_679 = _roots.keep(local_t2p_l139_5521bc3a57_677)
                                    value_680 = value_679
                                value_681 = _Cell(value_680)
                                _stmt_stack[-1].append(value_681)
                                with _roots.heap.scope_context:
                                    try:
                                        value_682 = 1.7976931348623157e308
                                        value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_682,))
                                        value_684 = -(1.0)
                                        value_685 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MAX_VALUE", False, False, False, False, False, True, value_683, "", value_684)
                                        local_t2p_l140_e536a2cffc_685 = _roots.bind(_Cell(value_685))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_687 = _roots.keep(local_t2p_l140_e536a2cffc_685)
                                    value_688 = value_687
                                value_689 = _Cell(value_688)
                                _stmt_stack[-1].append(value_689)
                                with _roots.heap.scope_context:
                                    try:
                                        value_690 = 5e-324
                                        value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_690,))
                                        value_692 = -(1.0)
                                        value_693 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MIN_VALUE", False, False, False, False, False, True, value_691, "", value_692)
                                        local_t2p_l141_870182163f_693 = _roots.bind(_Cell(value_693))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_695 = _roots.keep(local_t2p_l141_870182163f_693)
                                    value_696 = value_695
                                value_697 = _Cell(value_696)
                                _stmt_stack[-1].append(value_697)
                                with _roots.heap.scope_context:
                                    try:
                                        if 0.0 == 0.0:
                                            value_698 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                        else:
                                            value_698 = 0.0 / 0.0
                                        value_699 = value_698
                                        value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_699,))
                                        value_701 = -(1.0)
                                        value_702 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("NaN", False, False, False, False, False, True, value_700, "", value_701)
                                        local_t2p_l142_7614050236_702 = _roots.bind(_Cell(value_702))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_704 = _roots.keep(local_t2p_l142_7614050236_702)
                                    value_705 = value_704
                                value_706 = _Cell(value_705)
                                _stmt_stack[-1].append(value_706)
                                with _roots.heap.scope_context:
                                    try:
                                        value_707 = -(1.0)
                                        if 0.0 == 0.0:
                                            value_708 = float('nan') if value_707 == 0.0 or math.isnan(value_707) else math.copysign(float('inf'), value_707 * math.copysign(1.0, 0.0))
                                        else:
                                            value_708 = value_707 / 0.0
                                        value_709 = value_708
                                        value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_709,))
                                        value_711 = -(1.0)
                                        value_712 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("NEGATIVE_INFINITY", False, False, False, False, False, True, value_710, "", value_711)
                                        local_t2p_l143_6d81c35155_712 = _roots.bind(_Cell(value_712))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_714 = _roots.keep(local_t2p_l143_6d81c35155_712)
                                    value_715 = value_714
                                value_716 = _Cell(value_715)
                                _stmt_stack[-1].append(value_716)
                                with _roots.heap.scope_context:
                                    try:
                                        if 0.0 == 0.0:
                                            value_717 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                        else:
                                            value_717 = 1.0 / 0.0
                                        value_718 = value_717
                                        value_719 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_718,))
                                        value_720 = -(1.0)
                                        value_721 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("POSITIVE_INFINITY", False, False, False, False, False, True, value_719, "", value_720)
                                        local_t2p_l144_afba9a0f90_721 = _roots.bind(_Cell(value_721))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_723 = _roots.keep(local_t2p_l144_afba9a0f90_721)
                                    value_724 = value_723
                                value_725 = _Cell(value_724)
                                _stmt_stack[-1].append(value_725)
                                with _roots.heap.scope_context:
                                    try:
                                        value_726 = 9007199254740991.0
                                        value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_726,))
                                        value_728 = -(1.0)
                                        value_729 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MAX_SAFE_INTEGER", False, False, False, False, False, True, value_727, "", value_728)
                                        local_t2p_l145_0cd52f4c23_729 = _roots.bind(_Cell(value_729))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_731 = _roots.keep(local_t2p_l145_0cd52f4c23_729)
                                    value_732 = value_731
                                value_733 = _Cell(value_732)
                                _stmt_stack[-1].append(value_733)
                                with _roots.heap.scope_context:
                                    try:
                                        value_734 = -(9007199254740991.0)
                                        value_735 = value_734
                                        value_736 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_735,))
                                        value_737 = -(1.0)
                                        value_738 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MIN_SAFE_INTEGER", False, False, False, False, False, True, value_736, "", value_737)
                                        local_t2p_l146_e0c98ecf34_738 = _roots.bind(_Cell(value_738))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_740 = _roots.keep(local_t2p_l146_e0c98ecf34_738)
                                    value_741 = value_740
                                value_742 = _Cell(value_741)
                                _stmt_stack[-1].append(value_742)
                                with _roots.heap.scope_context:
                                    try:
                                        value_743 = 2.220446049250313e-16
                                        value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_743,))
                                        value_745 = -(1.0)
                                        value_746 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("EPSILON", False, False, False, False, False, True, value_744, "", value_745)
                                        local_t2p_l147_f90dc91665_746 = _roots.bind(_Cell(value_746))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_748 = _roots.keep(local_t2p_l147_f90dc91665_746)
                                    value_749 = value_748
                                value_750 = _Cell(value_749)
                                _stmt_stack[-1].append(value_750)
                                value_751 = _roots.keep(_Vector([value_630, value_638, value_645, value_651, value_657, value_663, value_669, value_675, value_681, value_689, value_697, value_706, value_716, value_725, value_733, value_742, value_750], 17))
                                local_t2p_l148_6d4368a803_751 = _roots.bind(_Cell(value_751))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_753 = _roots.keep(local_t2p_l148_6d4368a803_751)
                            value_754 = value_753
                        _roots.operands[0].append(value_754)
                        return value_754
                    except (_Return, _Thrown) as _stmt_error:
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
                value_755 = local_t2p_l32_adacdc6612_0.get()
                value_756 = value_755 == "String"
                if value_756:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_757 = 1.0
                                        value_758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_757,))
                                        value_759 = -(1.0)
                                        value_760 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_758, "", value_759)
                                        local_t2p_l149_a3697c3e83_760 = _roots.bind(_Cell(value_760))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_762 = _roots.keep(local_t2p_l149_a3697c3e83_760)
                                    value_763 = value_762
                                value_764 = _Cell(value_763)
                                _stmt_stack[-1].append(value_764)
                                with _roots.heap.scope_context:
                                    try:
                                        value_765 = "String"
                                        value_766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_765,))
                                        value_767 = -(1.0)
                                        value_768 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_766, "", value_767)
                                        local_t2p_l150_e87f8ce08f_768 = _roots.bind(_Cell(value_768))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_770 = _roots.keep(local_t2p_l150_e87f8ce08f_768)
                                    value_771 = value_770
                                value_772 = _Cell(value_771)
                                _stmt_stack[-1].append(value_772)
                                with _roots.heap.scope_context:
                                    try:
                                        value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_774 = -(1.0)
                                        value_775 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_773, "", value_774)
                                        local_t2p_l151_9fc4f6207a_775 = _roots.bind(_Cell(value_775))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_777 = _roots.keep(local_t2p_l151_9fc4f6207a_775)
                                    value_778 = value_777
                                value_779 = _Cell(value_778)
                                _stmt_stack[-1].append(value_779)
                                with _roots.heap.scope_context:
                                    try:
                                        value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_781 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fromCharCode", False, False, True, True, False, False, value_780, "fromCharCode", 1.0)
                                        local_t2p_l152_3241db987f_781 = _roots.bind(_Cell(value_781))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_783 = _roots.keep(local_t2p_l152_3241db987f_781)
                                    value_784 = value_783
                                value_785 = _Cell(value_784)
                                _stmt_stack[-1].append(value_785)
                                with _roots.heap.scope_context:
                                    try:
                                        value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_787 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fromCodePoint", False, False, True, True, False, False, value_786, "fromCodePoint", 1.0)
                                        local_t2p_l153_32630c5be0_787 = _roots.bind(_Cell(value_787))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_789 = _roots.keep(local_t2p_l153_32630c5be0_787)
                                    value_790 = value_789
                                value_791 = _Cell(value_790)
                                _stmt_stack[-1].append(value_791)
                                with _roots.heap.scope_context:
                                    try:
                                        value_792 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_793 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("raw", False, False, True, True, False, False, value_792, "raw", 1.0)
                                        local_t2p_l154_d6377fcd0c_793 = _roots.bind(_Cell(value_793))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_795 = _roots.keep(local_t2p_l154_d6377fcd0c_793)
                                    value_796 = value_795
                                value_797 = _Cell(value_796)
                                _stmt_stack[-1].append(value_797)
                                value_798 = _roots.keep(_Vector([value_764, value_772, value_779, value_785, value_791, value_797], 6))
                                local_t2p_l155_a896252f35_798 = _roots.bind(_Cell(value_798))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_800 = _roots.keep(local_t2p_l155_a896252f35_798)
                            value_801 = value_800
                        _roots.operands[0].append(value_801)
                        return value_801
                    except (_Return, _Thrown) as _stmt_error:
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
                value_802 = local_t2p_l32_adacdc6612_0.get()
                value_803 = value_802 == "Map"
                if value_803:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_804 = 0.0
                                        value_805 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_804,))
                                        value_806 = -(1.0)
                                        value_807 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_805, "", value_806)
                                        local_t2p_l156_cfe87aebb9_807 = _roots.bind(_Cell(value_807))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_809 = _roots.keep(local_t2p_l156_cfe87aebb9_807)
                                    value_810 = value_809
                                value_811 = _Cell(value_810)
                                _stmt_stack[-1].append(value_811)
                                with _roots.heap.scope_context:
                                    try:
                                        value_812 = "Map"
                                        value_813 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_812,))
                                        value_814 = -(1.0)
                                        value_815 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_813, "", value_814)
                                        local_t2p_l157_50fb04dc1b_815 = _roots.bind(_Cell(value_815))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_817 = _roots.keep(local_t2p_l157_50fb04dc1b_815)
                                    value_818 = value_817
                                value_819 = _Cell(value_818)
                                _stmt_stack[-1].append(value_819)
                                with _roots.heap.scope_context:
                                    try:
                                        value_820 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_821 = -(1.0)
                                        value_822 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_820, "", value_821)
                                        local_t2p_l158_d72a5b5a82_822 = _roots.bind(_Cell(value_822))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_824 = _roots.keep(local_t2p_l158_d72a5b5a82_822)
                                    value_825 = value_824
                                value_826 = _Cell(value_825)
                                _stmt_stack[-1].append(value_826)
                                with _roots.heap.scope_context:
                                    try:
                                        value_827 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_828 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("groupBy", False, False, True, True, False, False, value_827, "groupBy", 2.0)
                                        local_t2p_l159_6525af1b89_828 = _roots.bind(_Cell(value_828))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_830 = _roots.keep(local_t2p_l159_6525af1b89_828)
                                    value_831 = value_830
                                value_832 = _Cell(value_831)
                                _stmt_stack[-1].append(value_832)
                                with _roots.heap.scope_context:
                                    try:
                                        value_833 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_834 = -(1.0)
                                        value_835 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_833, "", value_834)
                                        local_t2p_l160_dba3228c45_835 = _roots.bind(_Cell(value_835))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_837 = _roots.keep(local_t2p_l160_dba3228c45_835)
                                    value_838 = value_837
                                value_839 = _Cell(value_838)
                                _stmt_stack[-1].append(value_839)
                                value_840 = _roots.keep(_Vector([value_811, value_819, value_826, value_832, value_839], 5))
                                local_t2p_l161_56399994a4_840 = _roots.bind(_Cell(value_840))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_842 = _roots.keep(local_t2p_l161_56399994a4_840)
                            value_843 = value_842
                        _roots.operands[0].append(value_843)
                        return value_843
                    except (_Return, _Thrown) as _stmt_error:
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
                value_844 = local_t2p_l32_adacdc6612_0.get()
                value_845 = value_844 == "Set"
                if value_845:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_846 = 0.0
                                        value_847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_846,))
                                        value_848 = -(1.0)
                                        value_849 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_847, "", value_848)
                                        local_t2p_l162_8080691cd2_849 = _roots.bind(_Cell(value_849))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_851 = _roots.keep(local_t2p_l162_8080691cd2_849)
                                    value_852 = value_851
                                value_853 = _Cell(value_852)
                                _stmt_stack[-1].append(value_853)
                                with _roots.heap.scope_context:
                                    try:
                                        value_854 = "Set"
                                        value_855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_854,))
                                        value_856 = -(1.0)
                                        value_857 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_855, "", value_856)
                                        local_t2p_l163_2b47db7f96_857 = _roots.bind(_Cell(value_857))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_859 = _roots.keep(local_t2p_l163_2b47db7f96_857)
                                    value_860 = value_859
                                value_861 = _Cell(value_860)
                                _stmt_stack[-1].append(value_861)
                                with _roots.heap.scope_context:
                                    try:
                                        value_862 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_863 = -(1.0)
                                        value_864 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_862, "", value_863)
                                        local_t2p_l164_eedf7b2887_864 = _roots.bind(_Cell(value_864))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_866 = _roots.keep(local_t2p_l164_eedf7b2887_864)
                                    value_867 = value_866
                                value_868 = _Cell(value_867)
                                _stmt_stack[-1].append(value_868)
                                with _roots.heap.scope_context:
                                    try:
                                        value_869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_870 = -(1.0)
                                        value_871 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_869, "", value_870)
                                        local_t2p_l165_e9f40e69ab_871 = _roots.bind(_Cell(value_871))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_873 = _roots.keep(local_t2p_l165_e9f40e69ab_871)
                                    value_874 = value_873
                                value_875 = _Cell(value_874)
                                _stmt_stack[-1].append(value_875)
                                value_876 = _roots.keep(_Vector([value_853, value_861, value_868, value_875], 4))
                                local_t2p_l166_17780fbaaa_876 = _roots.bind(_Cell(value_876))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_878 = _roots.keep(local_t2p_l166_17780fbaaa_876)
                            value_879 = value_878
                        _roots.operands[0].append(value_879)
                        return value_879
                    except (_Return, _Thrown) as _stmt_error:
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
                value_880 = local_t2p_l32_adacdc6612_0.get()
                value_881 = value_880 == "WeakMap"
                if value_881:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_882 = 0.0
                                        value_883 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_882,))
                                        value_884 = -(1.0)
                                        value_885 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_883, "", value_884)
                                        local_t2p_l167_539316a31d_885 = _roots.bind(_Cell(value_885))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_887 = _roots.keep(local_t2p_l167_539316a31d_885)
                                    value_888 = value_887
                                value_889 = _Cell(value_888)
                                _stmt_stack[-1].append(value_889)
                                with _roots.heap.scope_context:
                                    try:
                                        value_890 = "WeakMap"
                                        value_891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_890,))
                                        value_892 = -(1.0)
                                        value_893 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_891, "", value_892)
                                        local_t2p_l168_b0cb593167_893 = _roots.bind(_Cell(value_893))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_895 = _roots.keep(local_t2p_l168_b0cb593167_893)
                                    value_896 = value_895
                                value_897 = _Cell(value_896)
                                _stmt_stack[-1].append(value_897)
                                with _roots.heap.scope_context:
                                    try:
                                        value_898 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_899 = -(1.0)
                                        value_900 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_898, "", value_899)
                                        local_t2p_l169_cfb1510321_900 = _roots.bind(_Cell(value_900))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_902 = _roots.keep(local_t2p_l169_cfb1510321_900)
                                    value_903 = value_902
                                value_904 = _Cell(value_903)
                                _stmt_stack[-1].append(value_904)
                                value_905 = _roots.keep(_Vector([value_889, value_897, value_904], 3))
                                local_t2p_l170_ee05324780_905 = _roots.bind(_Cell(value_905))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_907 = _roots.keep(local_t2p_l170_ee05324780_905)
                            value_908 = value_907
                        _roots.operands[0].append(value_908)
                        return value_908
                    except (_Return, _Thrown) as _stmt_error:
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
                value_909 = local_t2p_l32_adacdc6612_0.get()
                value_910 = value_909 == "WeakSet"
                if value_910:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_911 = 0.0
                                        value_912 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_911,))
                                        value_913 = -(1.0)
                                        value_914 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_912, "", value_913)
                                        local_t2p_l171_a234491217_914 = _roots.bind(_Cell(value_914))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_916 = _roots.keep(local_t2p_l171_a234491217_914)
                                    value_917 = value_916
                                value_918 = _Cell(value_917)
                                _stmt_stack[-1].append(value_918)
                                with _roots.heap.scope_context:
                                    try:
                                        value_919 = "WeakSet"
                                        value_920 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_919,))
                                        value_921 = -(1.0)
                                        value_922 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_920, "", value_921)
                                        local_t2p_l172_329f1406cf_922 = _roots.bind(_Cell(value_922))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_924 = _roots.keep(local_t2p_l172_329f1406cf_922)
                                    value_925 = value_924
                                value_926 = _Cell(value_925)
                                _stmt_stack[-1].append(value_926)
                                with _roots.heap.scope_context:
                                    try:
                                        value_927 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_928 = -(1.0)
                                        value_929 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_927, "", value_928)
                                        local_t2p_l173_06567c6827_929 = _roots.bind(_Cell(value_929))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_931 = _roots.keep(local_t2p_l173_06567c6827_929)
                                    value_932 = value_931
                                value_933 = _Cell(value_932)
                                _stmt_stack[-1].append(value_933)
                                value_934 = _roots.keep(_Vector([value_918, value_926, value_933], 3))
                                local_t2p_l174_40543aba3e_934 = _roots.bind(_Cell(value_934))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_936 = _roots.keep(local_t2p_l174_40543aba3e_934)
                            value_937 = value_936
                        _roots.operands[0].append(value_937)
                        return value_937
                    except (_Return, _Thrown) as _stmt_error:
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
                value_938 = local_t2p_l32_adacdc6612_0.get()
                value_939 = value_938 == "JSON"
                if value_939:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_940 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_941 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parse", False, False, True, True, False, False, value_940, "parse", 2.0)
                                        local_t2p_l175_9a4619eb6b_941 = _roots.bind(_Cell(value_941))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_943 = _roots.keep(local_t2p_l175_9a4619eb6b_941)
                                    value_944 = value_943
                                value_945 = _Cell(value_944)
                                _stmt_stack[-1].append(value_945)
                                with _roots.heap.scope_context:
                                    try:
                                        value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_947 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("stringify", False, False, True, True, False, False, value_946, "stringify", 3.0)
                                        local_t2p_l176_e12fe5541c_947 = _roots.bind(_Cell(value_947))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_949 = _roots.keep(local_t2p_l176_e12fe5541c_947)
                                    value_950 = value_949
                                value_951 = _Cell(value_950)
                                _stmt_stack[-1].append(value_951)
                                with _roots.heap.scope_context:
                                    try:
                                        value_952 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_953 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("rawJSON", False, False, True, True, False, False, value_952, "rawJSON", 1.0)
                                        local_t2p_l177_6943ff4e80_953 = _roots.bind(_Cell(value_953))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_955 = _roots.keep(local_t2p_l177_6943ff4e80_953)
                                    value_956 = value_955
                                value_957 = _Cell(value_956)
                                _stmt_stack[-1].append(value_957)
                                with _roots.heap.scope_context:
                                    try:
                                        value_958 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_959 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isRawJSON", False, False, True, True, False, False, value_958, "isRawJSON", 1.0)
                                        local_t2p_l178_3fae759af4_959 = _roots.bind(_Cell(value_959))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_961 = _roots.keep(local_t2p_l178_3fae759af4_959)
                                    value_962 = value_961
                                value_963 = _Cell(value_962)
                                _stmt_stack[-1].append(value_963)
                                with _roots.heap.scope_context:
                                    try:
                                        value_964 = "JSON"
                                        value_965 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_964,))
                                        value_966 = -(1.0)
                                        value_967 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_965, "", value_966)
                                        local_t2p_l179_3f91bb9e57_967 = _roots.bind(_Cell(value_967))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_969 = _roots.keep(local_t2p_l179_3f91bb9e57_967)
                                    value_970 = value_969
                                value_971 = _Cell(value_970)
                                _stmt_stack[-1].append(value_971)
                                value_972 = _roots.keep(_Vector([value_945, value_951, value_957, value_963, value_971], 5))
                                local_t2p_l180_1b5db7117d_972 = _roots.bind(_Cell(value_972))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_974 = _roots.keep(local_t2p_l180_1b5db7117d_972)
                            value_975 = value_974
                        _roots.operands[0].append(value_975)
                        return value_975
                    except (_Return, _Thrown) as _stmt_error:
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
                value_976 = local_t2p_l32_adacdc6612_0.get()
                value_977 = value_976 == "RegExp"
                if value_977:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_978 = 2.0
                                        value_979 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_978,))
                                        value_980 = -(1.0)
                                        value_981 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_979, "", value_980)
                                        local_t2p_l181_d33c509333_981 = _roots.bind(_Cell(value_981))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_983 = _roots.keep(local_t2p_l181_d33c509333_981)
                                    value_984 = value_983
                                value_985 = _Cell(value_984)
                                _stmt_stack[-1].append(value_985)
                                with _roots.heap.scope_context:
                                    try:
                                        value_986 = "RegExp"
                                        value_987 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_986,))
                                        value_988 = -(1.0)
                                        value_989 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_987, "", value_988)
                                        local_t2p_l182_cadb927072_989 = _roots.bind(_Cell(value_989))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_991 = _roots.keep(local_t2p_l182_cadb927072_989)
                                    value_992 = value_991
                                value_993 = _Cell(value_992)
                                _stmt_stack[-1].append(value_993)
                                with _roots.heap.scope_context:
                                    try:
                                        value_994 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_995 = -(1.0)
                                        value_996 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_994, "", value_995)
                                        local_t2p_l183_c8ce4b4dfb_996 = _roots.bind(_Cell(value_996))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_998 = _roots.keep(local_t2p_l183_c8ce4b4dfb_996)
                                    value_999 = value_998
                                value_1000 = _Cell(value_999)
                                _stmt_stack[-1].append(value_1000)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1001 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1002 = -(1.0)
                                        value_1003 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("input", False, False, True, False, True, False, value_1001, "", value_1002)
                                        local_t2p_l184_b59a86a168_1003 = _roots.bind(_Cell(value_1003))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1005 = _roots.keep(local_t2p_l184_b59a86a168_1003)
                                    value_1006 = value_1005
                                value_1007 = _Cell(value_1006)
                                _stmt_stack[-1].append(value_1007)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1008 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1009 = -(1.0)
                                        value_1010 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$_", False, False, True, False, True, False, value_1008, "", value_1009)
                                        local_t2p_l185_cf50a3ed13_1010 = _roots.bind(_Cell(value_1010))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1012 = _roots.keep(local_t2p_l185_cf50a3ed13_1010)
                                    value_1013 = value_1012
                                value_1014 = _Cell(value_1013)
                                _stmt_stack[-1].append(value_1014)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1015 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1016 = -(1.0)
                                        value_1017 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastMatch", False, False, True, False, True, False, value_1015, "", value_1016)
                                        local_t2p_l186_9ff616a9ae_1017 = _roots.bind(_Cell(value_1017))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1019 = _roots.keep(local_t2p_l186_9ff616a9ae_1017)
                                    value_1020 = value_1019
                                value_1021 = _Cell(value_1020)
                                _stmt_stack[-1].append(value_1021)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1022 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1023 = -(1.0)
                                        value_1024 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$&", False, False, True, False, True, False, value_1022, "", value_1023)
                                        local_t2p_l187_a8ac76b31e_1024 = _roots.bind(_Cell(value_1024))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1026 = _roots.keep(local_t2p_l187_a8ac76b31e_1024)
                                    value_1027 = value_1026
                                value_1028 = _Cell(value_1027)
                                _stmt_stack[-1].append(value_1028)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1029 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1030 = -(1.0)
                                        value_1031 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastParen", False, False, True, False, True, False, value_1029, "", value_1030)
                                        local_t2p_l188_42f5e9db0d_1031 = _roots.bind(_Cell(value_1031))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1033 = _roots.keep(local_t2p_l188_42f5e9db0d_1031)
                                    value_1034 = value_1033
                                value_1035 = _Cell(value_1034)
                                _stmt_stack[-1].append(value_1035)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1036 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1037 = -(1.0)
                                        value_1038 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$+", False, False, True, False, True, False, value_1036, "", value_1037)
                                        local_t2p_l189_8a5c294126_1038 = _roots.bind(_Cell(value_1038))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1040 = _roots.keep(local_t2p_l189_8a5c294126_1038)
                                    value_1041 = value_1040
                                value_1042 = _Cell(value_1041)
                                _stmt_stack[-1].append(value_1042)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1043 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1044 = -(1.0)
                                        value_1045 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("leftContext", False, False, True, False, True, False, value_1043, "", value_1044)
                                        local_t2p_l190_f685e4f0ec_1045 = _roots.bind(_Cell(value_1045))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1047 = _roots.keep(local_t2p_l190_f685e4f0ec_1045)
                                    value_1048 = value_1047
                                value_1049 = _Cell(value_1048)
                                _stmt_stack[-1].append(value_1049)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1051 = -(1.0)
                                        value_1052 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$`", False, False, True, False, True, False, value_1050, "", value_1051)
                                        local_t2p_l191_cb775d94fb_1052 = _roots.bind(_Cell(value_1052))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1054 = _roots.keep(local_t2p_l191_cb775d94fb_1052)
                                    value_1055 = value_1054
                                value_1056 = _Cell(value_1055)
                                _stmt_stack[-1].append(value_1056)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1057 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1058 = -(1.0)
                                        value_1059 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("rightContext", False, False, True, False, True, False, value_1057, "", value_1058)
                                        local_t2p_l192_b4c235048b_1059 = _roots.bind(_Cell(value_1059))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1061 = _roots.keep(local_t2p_l192_b4c235048b_1059)
                                    value_1062 = value_1061
                                value_1063 = _Cell(value_1062)
                                _stmt_stack[-1].append(value_1063)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1064 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1065 = -(1.0)
                                        value_1066 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$'", False, False, True, False, True, False, value_1064, "", value_1065)
                                        local_t2p_l193_447a231ebb_1066 = _roots.bind(_Cell(value_1066))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1068 = _roots.keep(local_t2p_l193_447a231ebb_1066)
                                    value_1069 = value_1068
                                value_1070 = _Cell(value_1069)
                                _stmt_stack[-1].append(value_1070)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1071 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1072 = -(1.0)
                                        value_1073 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$1", False, False, True, False, True, False, value_1071, "", value_1072)
                                        local_t2p_l194_cfeac37c04_1073 = _roots.bind(_Cell(value_1073))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1075 = _roots.keep(local_t2p_l194_cfeac37c04_1073)
                                    value_1076 = value_1075
                                value_1077 = _Cell(value_1076)
                                _stmt_stack[-1].append(value_1077)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1078 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1079 = -(1.0)
                                        value_1080 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$2", False, False, True, False, True, False, value_1078, "", value_1079)
                                        local_t2p_l195_c327a541d6_1080 = _roots.bind(_Cell(value_1080))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1082 = _roots.keep(local_t2p_l195_c327a541d6_1080)
                                    value_1083 = value_1082
                                value_1084 = _Cell(value_1083)
                                _stmt_stack[-1].append(value_1084)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1085 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1086 = -(1.0)
                                        value_1087 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$3", False, False, True, False, True, False, value_1085, "", value_1086)
                                        local_t2p_l196_c7afb23433_1087 = _roots.bind(_Cell(value_1087))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1089 = _roots.keep(local_t2p_l196_c7afb23433_1087)
                                    value_1090 = value_1089
                                value_1091 = _Cell(value_1090)
                                _stmt_stack[-1].append(value_1091)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1092 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1093 = -(1.0)
                                        value_1094 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$4", False, False, True, False, True, False, value_1092, "", value_1093)
                                        local_t2p_l197_205f8a75d2_1094 = _roots.bind(_Cell(value_1094))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1096 = _roots.keep(local_t2p_l197_205f8a75d2_1094)
                                    value_1097 = value_1096
                                value_1098 = _Cell(value_1097)
                                _stmt_stack[-1].append(value_1098)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1099 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1100 = -(1.0)
                                        value_1101 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$5", False, False, True, False, True, False, value_1099, "", value_1100)
                                        local_t2p_l198_da5bf2b888_1101 = _roots.bind(_Cell(value_1101))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1103 = _roots.keep(local_t2p_l198_da5bf2b888_1101)
                                    value_1104 = value_1103
                                value_1105 = _Cell(value_1104)
                                _stmt_stack[-1].append(value_1105)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1107 = -(1.0)
                                        value_1108 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$6", False, False, True, False, True, False, value_1106, "", value_1107)
                                        local_t2p_l199_7c77063e68_1108 = _roots.bind(_Cell(value_1108))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1110 = _roots.keep(local_t2p_l199_7c77063e68_1108)
                                    value_1111 = value_1110
                                value_1112 = _Cell(value_1111)
                                _stmt_stack[-1].append(value_1112)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1114 = -(1.0)
                                        value_1115 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$7", False, False, True, False, True, False, value_1113, "", value_1114)
                                        local_t2p_l200_41909c15b8_1115 = _roots.bind(_Cell(value_1115))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1117 = _roots.keep(local_t2p_l200_41909c15b8_1115)
                                    value_1118 = value_1117
                                value_1119 = _Cell(value_1118)
                                _stmt_stack[-1].append(value_1119)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1121 = -(1.0)
                                        value_1122 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$8", False, False, True, False, True, False, value_1120, "", value_1121)
                                        local_t2p_l201_6cec617665_1122 = _roots.bind(_Cell(value_1122))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1124 = _roots.keep(local_t2p_l201_6cec617665_1122)
                                    value_1125 = value_1124
                                value_1126 = _Cell(value_1125)
                                _stmt_stack[-1].append(value_1126)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1128 = -(1.0)
                                        value_1129 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$9", False, False, True, False, True, False, value_1127, "", value_1128)
                                        local_t2p_l202_29620d5fd4_1129 = _roots.bind(_Cell(value_1129))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1131 = _roots.keep(local_t2p_l202_29620d5fd4_1129)
                                    value_1132 = value_1131
                                value_1133 = _Cell(value_1132)
                                _stmt_stack[-1].append(value_1133)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1135 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("escape", False, False, True, True, False, False, value_1134, "escape", 1.0)
                                        local_t2p_l203_4e0e49947a_1135 = _roots.bind(_Cell(value_1135))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1137 = _roots.keep(local_t2p_l203_4e0e49947a_1135)
                                    value_1138 = value_1137
                                value_1139 = _Cell(value_1138)
                                _stmt_stack[-1].append(value_1139)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1141 = -(1.0)
                                        value_1142 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_1140, "", value_1141)
                                        local_t2p_l204_5d2babe075_1142 = _roots.bind(_Cell(value_1142))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1144 = _roots.keep(local_t2p_l204_5d2babe075_1142)
                                    value_1145 = value_1144
                                value_1146 = _Cell(value_1145)
                                _stmt_stack[-1].append(value_1146)
                                value_1147 = _roots.keep(_Vector([value_985, value_993, value_1000, value_1007, value_1014, value_1021, value_1028, value_1035, value_1042, value_1049, value_1056, value_1063, value_1070, value_1077, value_1084, value_1091, value_1098, value_1105, value_1112, value_1119, value_1126, value_1133, value_1139, value_1146], 24))
                                local_t2p_l205_1523613f66_1147 = _roots.bind(_Cell(value_1147))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1149 = _roots.keep(local_t2p_l205_1523613f66_1147)
                            value_1150 = value_1149
                        _roots.operands[0].append(value_1150)
                        return value_1150
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1151 = local_t2p_l32_adacdc6612_0.get()
                value_1152 = value_1151 == "Promise"
                if value_1152:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1153 = 1.0
                                        value_1154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1153,))
                                        value_1155 = -(1.0)
                                        value_1156 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1154, "", value_1155)
                                        local_t2p_l206_5d7f623191_1156 = _roots.bind(_Cell(value_1156))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1158 = _roots.keep(local_t2p_l206_5d7f623191_1156)
                                    value_1159 = value_1158
                                value_1160 = _Cell(value_1159)
                                _stmt_stack[-1].append(value_1160)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1161 = "Promise"
                                        value_1162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1161,))
                                        value_1163 = -(1.0)
                                        value_1164 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1162, "", value_1163)
                                        local_t2p_l207_f203ca8f52_1164 = _roots.bind(_Cell(value_1164))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1166 = _roots.keep(local_t2p_l207_f203ca8f52_1164)
                                    value_1167 = value_1166
                                value_1168 = _Cell(value_1167)
                                _stmt_stack[-1].append(value_1168)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1170 = -(1.0)
                                        value_1171 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1169, "", value_1170)
                                        local_t2p_l208_22c452a454_1171 = _roots.bind(_Cell(value_1171))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1173 = _roots.keep(local_t2p_l208_22c452a454_1171)
                                    value_1174 = value_1173
                                value_1175 = _Cell(value_1174)
                                _stmt_stack[-1].append(value_1175)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1177 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("all", False, False, True, True, False, False, value_1176, "all", 1.0)
                                        local_t2p_l209_724b6680cc_1177 = _roots.bind(_Cell(value_1177))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1179 = _roots.keep(local_t2p_l209_724b6680cc_1177)
                                    value_1180 = value_1179
                                value_1181 = _Cell(value_1180)
                                _stmt_stack[-1].append(value_1181)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1183 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("allSettled", False, False, True, True, False, False, value_1182, "allSettled", 1.0)
                                        local_t2p_l210_0f00f135c2_1183 = _roots.bind(_Cell(value_1183))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1185 = _roots.keep(local_t2p_l210_0f00f135c2_1183)
                                    value_1186 = value_1185
                                value_1187 = _Cell(value_1186)
                                _stmt_stack[-1].append(value_1187)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1189 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("any", False, False, True, True, False, False, value_1188, "any", 1.0)
                                        local_t2p_l211_804722c2e7_1189 = _roots.bind(_Cell(value_1189))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1191 = _roots.keep(local_t2p_l211_804722c2e7_1189)
                                    value_1192 = value_1191
                                value_1193 = _Cell(value_1192)
                                _stmt_stack[-1].append(value_1193)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1195 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("race", False, False, True, True, False, False, value_1194, "race", 1.0)
                                        local_t2p_l212_c44a312e45_1195 = _roots.bind(_Cell(value_1195))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1197 = _roots.keep(local_t2p_l212_c44a312e45_1195)
                                    value_1198 = value_1197
                                value_1199 = _Cell(value_1198)
                                _stmt_stack[-1].append(value_1199)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1201 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("resolve", False, False, True, True, False, False, value_1200, "resolve", 1.0)
                                        local_t2p_l213_82c75efeee_1201 = _roots.bind(_Cell(value_1201))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1203 = _roots.keep(local_t2p_l213_82c75efeee_1201)
                                    value_1204 = value_1203
                                value_1205 = _Cell(value_1204)
                                _stmt_stack[-1].append(value_1205)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1207 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reject", False, False, True, True, False, False, value_1206, "reject", 1.0)
                                        local_t2p_l214_0cab2ba1c0_1207 = _roots.bind(_Cell(value_1207))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1209 = _roots.keep(local_t2p_l214_0cab2ba1c0_1207)
                                    value_1210 = value_1209
                                value_1211 = _Cell(value_1210)
                                _stmt_stack[-1].append(value_1211)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1213 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("withResolvers", False, False, True, True, False, False, value_1212, "withResolvers", 0.0)
                                        local_t2p_l215_d22d0faa12_1213 = _roots.bind(_Cell(value_1213))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1215 = _roots.keep(local_t2p_l215_d22d0faa12_1213)
                                    value_1216 = value_1215
                                value_1217 = _Cell(value_1216)
                                _stmt_stack[-1].append(value_1217)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1219 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("try", False, False, True, True, False, False, value_1218, "try", 1.0)
                                        local_t2p_l216_8c17a7d239_1219 = _roots.bind(_Cell(value_1219))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1221 = _roots.keep(local_t2p_l216_8c17a7d239_1219)
                                    value_1222 = value_1221
                                value_1223 = _Cell(value_1222)
                                _stmt_stack[-1].append(value_1223)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1225 = -(1.0)
                                        value_1226 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_1224, "", value_1225)
                                        local_t2p_l217_b4ca42f6f8_1226 = _roots.bind(_Cell(value_1226))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1228 = _roots.keep(local_t2p_l217_b4ca42f6f8_1226)
                                    value_1229 = value_1228
                                value_1230 = _Cell(value_1229)
                                _stmt_stack[-1].append(value_1230)
                                value_1231 = _roots.keep(_Vector([value_1160, value_1168, value_1175, value_1181, value_1187, value_1193, value_1199, value_1205, value_1211, value_1217, value_1223, value_1230], 12))
                                local_t2p_l218_d0778f7314_1231 = _roots.bind(_Cell(value_1231))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1233 = _roots.keep(local_t2p_l218_d0778f7314_1231)
                            value_1234 = value_1233
                        _roots.operands[0].append(value_1234)
                        return value_1234
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1235 = local_t2p_l32_adacdc6612_0.get()
                value_1236 = value_1235 == "AggregateError"
                if value_1236:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1237 = 2.0
                                        value_1238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1237,))
                                        value_1239 = -(1.0)
                                        value_1240 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1238, "", value_1239)
                                        local_t2p_l219_02df5149c4_1240 = _roots.bind(_Cell(value_1240))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1242 = _roots.keep(local_t2p_l219_02df5149c4_1240)
                                    value_1243 = value_1242
                                value_1244 = _Cell(value_1243)
                                _stmt_stack[-1].append(value_1244)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1245 = "AggregateError"
                                        value_1246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1245,))
                                        value_1247 = -(1.0)
                                        value_1248 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1246, "", value_1247)
                                        local_t2p_l220_e44eb8cb0e_1248 = _roots.bind(_Cell(value_1248))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1250 = _roots.keep(local_t2p_l220_e44eb8cb0e_1248)
                                    value_1251 = value_1250
                                value_1252 = _Cell(value_1251)
                                _stmt_stack[-1].append(value_1252)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1254 = -(1.0)
                                        value_1255 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1253, "", value_1254)
                                        local_t2p_l221_d6c300ab65_1255 = _roots.bind(_Cell(value_1255))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1257 = _roots.keep(local_t2p_l221_d6c300ab65_1255)
                                    value_1258 = value_1257
                                value_1259 = _Cell(value_1258)
                                _stmt_stack[-1].append(value_1259)
                                value_1260 = _roots.keep(_Vector([value_1244, value_1252, value_1259], 3))
                                local_t2p_l222_6f0d581dde_1260 = _roots.bind(_Cell(value_1260))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1262 = _roots.keep(local_t2p_l222_6f0d581dde_1260)
                            value_1263 = value_1262
                        _roots.operands[0].append(value_1263)
                        return value_1263
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1264 = local_t2p_l32_adacdc6612_0.get()
                value_1265 = value_1264 == "Function"
                if value_1265:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1266 = 1.0
                                        value_1267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1266,))
                                        value_1268 = -(1.0)
                                        value_1269 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1267, "", value_1268)
                                        local_t2p_l223_5ab93ccfa9_1269 = _roots.bind(_Cell(value_1269))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1271 = _roots.keep(local_t2p_l223_5ab93ccfa9_1269)
                                    value_1272 = value_1271
                                value_1273 = _Cell(value_1272)
                                _stmt_stack[-1].append(value_1273)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1274 = "Function"
                                        value_1275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1274,))
                                        value_1276 = -(1.0)
                                        value_1277 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1275, "", value_1276)
                                        local_t2p_l224_cf6aece5de_1277 = _roots.bind(_Cell(value_1277))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1279 = _roots.keep(local_t2p_l224_cf6aece5de_1277)
                                    value_1280 = value_1279
                                value_1281 = _Cell(value_1280)
                                _stmt_stack[-1].append(value_1281)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1283 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1282, "", 0.0)
                                        local_t2p_l225_a8efe57cb0_1283 = _roots.bind(_Cell(value_1283))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1285 = _roots.keep(local_t2p_l225_a8efe57cb0_1283)
                                    value_1286 = value_1285
                                value_1287 = _Cell(value_1286)
                                _stmt_stack[-1].append(value_1287)
                                value_1288 = _roots.keep(_Vector([value_1273, value_1281, value_1287], 3))
                                local_t2p_l226_6c9e9c148d_1288 = _roots.bind(_Cell(value_1288))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1290 = _roots.keep(local_t2p_l226_6c9e9c148d_1288)
                            value_1291 = value_1290
                        _roots.operands[0].append(value_1291)
                        return value_1291
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1292 = local_t2p_l32_adacdc6612_0.get()
                value_1293 = value_1292 == "Symbol"
                if value_1293:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1294 = 0.0
                                        value_1295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1294,))
                                        value_1296 = -(1.0)
                                        value_1297 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1295, "", value_1296)
                                        local_t2p_l227_2d4d13c241_1297 = _roots.bind(_Cell(value_1297))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1299 = _roots.keep(local_t2p_l227_2d4d13c241_1297)
                                    value_1300 = value_1299
                                value_1301 = _Cell(value_1300)
                                _stmt_stack[-1].append(value_1301)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1302 = "Symbol"
                                        value_1303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1302,))
                                        value_1304 = -(1.0)
                                        value_1305 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1303, "", value_1304)
                                        local_t2p_l228_6a7fb1bc94_1305 = _roots.bind(_Cell(value_1305))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1307 = _roots.keep(local_t2p_l228_6a7fb1bc94_1305)
                                    value_1308 = value_1307
                                value_1309 = _Cell(value_1308)
                                _stmt_stack[-1].append(value_1309)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1311 = -(1.0)
                                        value_1312 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1310, "", value_1311)
                                        local_t2p_l229_5aaa784563_1312 = _roots.bind(_Cell(value_1312))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1314 = _roots.keep(local_t2p_l229_5aaa784563_1312)
                                    value_1315 = value_1314
                                value_1316 = _Cell(value_1315)
                                _stmt_stack[-1].append(value_1316)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1318 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("for", False, False, True, True, False, False, value_1317, "for", 1.0)
                                        local_t2p_l230_8e22a7c75d_1318 = _roots.bind(_Cell(value_1318))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1320 = _roots.keep(local_t2p_l230_8e22a7c75d_1318)
                                    value_1321 = value_1320
                                value_1322 = _Cell(value_1321)
                                _stmt_stack[-1].append(value_1322)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1324 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keyFor", False, False, True, True, False, False, value_1323, "keyFor", 1.0)
                                        local_t2p_l231_a364d5672e_1324 = _roots.bind(_Cell(value_1324))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1326 = _roots.keep(local_t2p_l231_a364d5672e_1324)
                                    value_1327 = value_1326
                                value_1328 = _Cell(value_1327)
                                _stmt_stack[-1].append(value_1328)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1330 = -(1.0)
                                        value_1331 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asyncIterator", False, False, False, False, False, False, value_1329, "", value_1330)
                                        local_t2p_l232_30d45adcf1_1331 = _roots.bind(_Cell(value_1331))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1333 = _roots.keep(local_t2p_l232_30d45adcf1_1331)
                                    value_1334 = value_1333
                                value_1335 = _Cell(value_1334)
                                _stmt_stack[-1].append(value_1335)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1337 = -(1.0)
                                        value_1338 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasInstance", False, False, False, False, False, False, value_1336, "", value_1337)
                                        local_t2p_l233_e0ea624ee3_1338 = _roots.bind(_Cell(value_1338))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1340 = _roots.keep(local_t2p_l233_e0ea624ee3_1338)
                                    value_1341 = value_1340
                                value_1342 = _Cell(value_1341)
                                _stmt_stack[-1].append(value_1342)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1344 = -(1.0)
                                        value_1345 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isConcatSpreadable", False, False, False, False, False, False, value_1343, "", value_1344)
                                        local_t2p_l234_99f8724dff_1345 = _roots.bind(_Cell(value_1345))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1347 = _roots.keep(local_t2p_l234_99f8724dff_1345)
                                    value_1348 = value_1347
                                value_1349 = _Cell(value_1348)
                                _stmt_stack[-1].append(value_1349)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1351 = -(1.0)
                                        value_1352 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", False, False, False, False, False, False, value_1350, "", value_1351)
                                        local_t2p_l235_26c22d455c_1352 = _roots.bind(_Cell(value_1352))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1354 = _roots.keep(local_t2p_l235_26c22d455c_1352)
                                    value_1355 = value_1354
                                value_1356 = _Cell(value_1355)
                                _stmt_stack[-1].append(value_1356)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1358 = -(1.0)
                                        value_1359 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("match", False, False, False, False, False, False, value_1357, "", value_1358)
                                        local_t2p_l236_fe30b3e5b5_1359 = _roots.bind(_Cell(value_1359))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1361 = _roots.keep(local_t2p_l236_fe30b3e5b5_1359)
                                    value_1362 = value_1361
                                value_1363 = _Cell(value_1362)
                                _stmt_stack[-1].append(value_1363)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1365 = -(1.0)
                                        value_1366 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("matchAll", False, False, False, False, False, False, value_1364, "", value_1365)
                                        local_t2p_l237_c486ecb3d7_1366 = _roots.bind(_Cell(value_1366))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1368 = _roots.keep(local_t2p_l237_c486ecb3d7_1366)
                                    value_1369 = value_1368
                                value_1370 = _Cell(value_1369)
                                _stmt_stack[-1].append(value_1370)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1372 = -(1.0)
                                        value_1373 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replace", False, False, False, False, False, False, value_1371, "", value_1372)
                                        local_t2p_l238_82cc8a8f4f_1373 = _roots.bind(_Cell(value_1373))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1375 = _roots.keep(local_t2p_l238_82cc8a8f4f_1373)
                                    value_1376 = value_1375
                                value_1377 = _Cell(value_1376)
                                _stmt_stack[-1].append(value_1377)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1379 = -(1.0)
                                        value_1380 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("search", False, False, False, False, False, False, value_1378, "", value_1379)
                                        local_t2p_l239_4a1fc9c484_1380 = _roots.bind(_Cell(value_1380))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1382 = _roots.keep(local_t2p_l239_4a1fc9c484_1380)
                                    value_1383 = value_1382
                                value_1384 = _Cell(value_1383)
                                _stmt_stack[-1].append(value_1384)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1386 = -(1.0)
                                        value_1387 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", False, False, False, False, False, False, value_1385, "", value_1386)
                                        local_t2p_l240_b2de68daa3_1387 = _roots.bind(_Cell(value_1387))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1389 = _roots.keep(local_t2p_l240_b2de68daa3_1387)
                                    value_1390 = value_1389
                                value_1391 = _Cell(value_1390)
                                _stmt_stack[-1].append(value_1391)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1393 = -(1.0)
                                        value_1394 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("split", False, False, False, False, False, False, value_1392, "", value_1393)
                                        local_t2p_l241_ea025e53d8_1394 = _roots.bind(_Cell(value_1394))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1396 = _roots.keep(local_t2p_l241_ea025e53d8_1394)
                                    value_1397 = value_1396
                                value_1398 = _Cell(value_1397)
                                _stmt_stack[-1].append(value_1398)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1400 = -(1.0)
                                        value_1401 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrimitive", False, False, False, False, False, False, value_1399, "", value_1400)
                                        local_t2p_l242_b6edf2537f_1401 = _roots.bind(_Cell(value_1401))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1403 = _roots.keep(local_t2p_l242_b6edf2537f_1401)
                                    value_1404 = value_1403
                                value_1405 = _Cell(value_1404)
                                _stmt_stack[-1].append(value_1405)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1407 = -(1.0)
                                        value_1408 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", False, False, False, False, False, False, value_1406, "", value_1407)
                                        local_t2p_l243_ca8ea9adc4_1408 = _roots.bind(_Cell(value_1408))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1410 = _roots.keep(local_t2p_l243_ca8ea9adc4_1408)
                                    value_1411 = value_1410
                                value_1412 = _Cell(value_1411)
                                _stmt_stack[-1].append(value_1412)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1414 = -(1.0)
                                        value_1415 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unscopables", False, False, False, False, False, False, value_1413, "", value_1414)
                                        local_t2p_l244_a1c0e986e2_1415 = _roots.bind(_Cell(value_1415))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1417 = _roots.keep(local_t2p_l244_a1c0e986e2_1415)
                                    value_1418 = value_1417
                                value_1419 = _Cell(value_1418)
                                _stmt_stack[-1].append(value_1419)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1421 = -(1.0)
                                        value_1422 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("dispose", False, False, False, False, False, False, value_1420, "", value_1421)
                                        local_t2p_l245_2dbae27358_1422 = _roots.bind(_Cell(value_1422))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1424 = _roots.keep(local_t2p_l245_2dbae27358_1422)
                                    value_1425 = value_1424
                                value_1426 = _Cell(value_1425)
                                _stmt_stack[-1].append(value_1426)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1428 = -(1.0)
                                        value_1429 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asyncDispose", False, False, False, False, False, False, value_1427, "", value_1428)
                                        local_t2p_l246_0cb76d6b74_1429 = _roots.bind(_Cell(value_1429))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1431 = _roots.keep(local_t2p_l246_0cb76d6b74_1429)
                                    value_1432 = value_1431
                                value_1433 = _Cell(value_1432)
                                _stmt_stack[-1].append(value_1433)
                                value_1434 = _roots.keep(_Vector([value_1301, value_1309, value_1316, value_1322, value_1328, value_1335, value_1342, value_1349, value_1356, value_1363, value_1370, value_1377, value_1384, value_1391, value_1398, value_1405, value_1412, value_1419, value_1426, value_1433], 20))
                                local_t2p_l247_8ba40fafca_1434 = _roots.bind(_Cell(value_1434))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1436 = _roots.keep(local_t2p_l247_8ba40fafca_1434)
                            value_1437 = value_1436
                        _roots.operands[0].append(value_1437)
                        return value_1437
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1438 = local_t2p_l32_adacdc6612_0.get()
                value_1439 = value_1438 == "Date"
                if value_1439:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1440 = 7.0
                                        value_1441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1440,))
                                        value_1442 = -(1.0)
                                        value_1443 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1441, "", value_1442)
                                        local_t2p_l248_babe08786a_1443 = _roots.bind(_Cell(value_1443))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1445 = _roots.keep(local_t2p_l248_babe08786a_1443)
                                    value_1446 = value_1445
                                value_1447 = _Cell(value_1446)
                                _stmt_stack[-1].append(value_1447)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1448 = "Date"
                                        value_1449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1448,))
                                        value_1450 = -(1.0)
                                        value_1451 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1449, "", value_1450)
                                        local_t2p_l249_fdaedc4341_1451 = _roots.bind(_Cell(value_1451))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1453 = _roots.keep(local_t2p_l249_fdaedc4341_1451)
                                    value_1454 = value_1453
                                value_1455 = _Cell(value_1454)
                                _stmt_stack[-1].append(value_1455)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1457 = -(1.0)
                                        value_1458 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1456, "", value_1457)
                                        local_t2p_l250_56655f14ae_1458 = _roots.bind(_Cell(value_1458))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1460 = _roots.keep(local_t2p_l250_56655f14ae_1458)
                                    value_1461 = value_1460
                                value_1462 = _Cell(value_1461)
                                _stmt_stack[-1].append(value_1462)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1464 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("now", False, False, True, True, False, False, value_1463, "now", 0.0)
                                        local_t2p_l251_ee109d0e5e_1464 = _roots.bind(_Cell(value_1464))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1466 = _roots.keep(local_t2p_l251_ee109d0e5e_1464)
                                    value_1467 = value_1466
                                value_1468 = _Cell(value_1467)
                                _stmt_stack[-1].append(value_1468)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1470 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parse", False, False, True, True, False, False, value_1469, "parse", 1.0)
                                        local_t2p_l252_8ef0626be3_1470 = _roots.bind(_Cell(value_1470))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1472 = _roots.keep(local_t2p_l252_8ef0626be3_1470)
                                    value_1473 = value_1472
                                value_1474 = _Cell(value_1473)
                                _stmt_stack[-1].append(value_1474)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1476 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("UTC", False, False, True, True, False, False, value_1475, "UTC", 7.0)
                                        local_t2p_l253_976a7ba71d_1476 = _roots.bind(_Cell(value_1476))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1478 = _roots.keep(local_t2p_l253_976a7ba71d_1476)
                                    value_1479 = value_1478
                                value_1480 = _Cell(value_1479)
                                _stmt_stack[-1].append(value_1480)
                                value_1481 = _roots.keep(_Vector([value_1447, value_1455, value_1462, value_1468, value_1474, value_1480], 6))
                                local_t2p_l254_9eb1c5a67d_1481 = _roots.bind(_Cell(value_1481))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1483 = _roots.keep(local_t2p_l254_9eb1c5a67d_1481)
                            value_1484 = value_1483
                        _roots.operands[0].append(value_1484)
                        return value_1484
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1485 = local_t2p_l32_adacdc6612_0.get()
                value_1486 = value_1485 == "Proxy"
                if value_1486:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1487 = 2.0
                                        value_1488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1487,))
                                        value_1489 = -(1.0)
                                        value_1490 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1488, "", value_1489)
                                        local_t2p_l255_f3b5395029_1490 = _roots.bind(_Cell(value_1490))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1492 = _roots.keep(local_t2p_l255_f3b5395029_1490)
                                    value_1493 = value_1492
                                value_1494 = _Cell(value_1493)
                                _stmt_stack[-1].append(value_1494)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1495 = "Proxy"
                                        value_1496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1495,))
                                        value_1497 = -(1.0)
                                        value_1498 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1496, "", value_1497)
                                        local_t2p_l256_f6bd75e590_1498 = _roots.bind(_Cell(value_1498))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1500 = _roots.keep(local_t2p_l256_f6bd75e590_1498)
                                    value_1501 = value_1500
                                value_1502 = _Cell(value_1501)
                                _stmt_stack[-1].append(value_1502)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1504 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("revocable", False, False, True, True, False, False, value_1503, "revocable", 2.0)
                                        local_t2p_l257_5f50f1db47_1504 = _roots.bind(_Cell(value_1504))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1506 = _roots.keep(local_t2p_l257_5f50f1db47_1504)
                                    value_1507 = value_1506
                                value_1508 = _Cell(value_1507)
                                _stmt_stack[-1].append(value_1508)
                                value_1509 = _roots.keep(_Vector([value_1494, value_1502, value_1508], 3))
                                local_t2p_l258_e93f55970c_1509 = _roots.bind(_Cell(value_1509))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1511 = _roots.keep(local_t2p_l258_e93f55970c_1509)
                            value_1512 = value_1511
                        _roots.operands[0].append(value_1512)
                        return value_1512
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1513 = local_t2p_l32_adacdc6612_0.get()
                value_1514 = value_1513 == "Error"
                if value_1514:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1515 = 1.0
                                        value_1516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1515,))
                                        value_1517 = -(1.0)
                                        value_1518 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1516, "", value_1517)
                                        local_t2p_l259_a965fa378c_1518 = _roots.bind(_Cell(value_1518))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1520 = _roots.keep(local_t2p_l259_a965fa378c_1518)
                                    value_1521 = value_1520
                                value_1522 = _Cell(value_1521)
                                _stmt_stack[-1].append(value_1522)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1523 = "Error"
                                        value_1524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1523,))
                                        value_1525 = -(1.0)
                                        value_1526 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1524, "", value_1525)
                                        local_t2p_l260_14554628c3_1526 = _roots.bind(_Cell(value_1526))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1528 = _roots.keep(local_t2p_l260_14554628c3_1526)
                                    value_1529 = value_1528
                                value_1530 = _Cell(value_1529)
                                _stmt_stack[-1].append(value_1530)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1532 = -(1.0)
                                        value_1533 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1531, "", value_1532)
                                        local_t2p_l261_2cf8e99793_1533 = _roots.bind(_Cell(value_1533))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1535 = _roots.keep(local_t2p_l261_2cf8e99793_1533)
                                    value_1536 = value_1535
                                value_1537 = _Cell(value_1536)
                                _stmt_stack[-1].append(value_1537)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1539 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("captureStackTrace", False, False, True, True, False, False, value_1538, "captureStackTrace", 2.0)
                                        local_t2p_l262_1a84a42345_1539 = _roots.bind(_Cell(value_1539))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1541 = _roots.keep(local_t2p_l262_1a84a42345_1539)
                                    value_1542 = value_1541
                                value_1543 = _Cell(value_1542)
                                _stmt_stack[-1].append(value_1543)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1545 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prepareStackTrace", False, False, True, True, False, False, value_1544, "ErrorPrepareStackTrace", 2.0)
                                        local_t2p_l263_8a9df07565_1545 = _roots.bind(_Cell(value_1545))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1547 = _roots.keep(local_t2p_l263_8a9df07565_1545)
                                    value_1548 = value_1547
                                value_1549 = _Cell(value_1548)
                                _stmt_stack[-1].append(value_1549)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1551 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isError", False, False, True, True, False, False, value_1550, "isError", 1.0)
                                        local_t2p_l264_f5e4a8caf5_1551 = _roots.bind(_Cell(value_1551))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1553 = _roots.keep(local_t2p_l264_f5e4a8caf5_1551)
                                    value_1554 = value_1553
                                value_1555 = _Cell(value_1554)
                                _stmt_stack[-1].append(value_1555)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1557 = -(1.0)
                                        value_1558 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("stackTraceLimit", False, True, True, True, False, False, value_1556, "", value_1557)
                                        local_t2p_l265_b22032509d_1558 = _roots.bind(_Cell(value_1558))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1560 = _roots.keep(local_t2p_l265_b22032509d_1558)
                                    value_1561 = value_1560
                                value_1562 = _Cell(value_1561)
                                _stmt_stack[-1].append(value_1562)
                                value_1563 = _roots.keep(_Vector([value_1522, value_1530, value_1537, value_1543, value_1549, value_1555, value_1562], 7))
                                local_t2p_l266_fee92970db_1563 = _roots.bind(_Cell(value_1563))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1565 = _roots.keep(local_t2p_l266_fee92970db_1563)
                            value_1566 = value_1565
                        _roots.operands[0].append(value_1566)
                        return value_1566
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1567 = local_t2p_l32_adacdc6612_0.get()
                value_1568 = value_1567 == "TypeError"
                if value_1568:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1569 = 1.0
                                        value_1570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1569,))
                                        value_1571 = -(1.0)
                                        value_1572 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1570, "", value_1571)
                                        local_t2p_l267_652bd99482_1572 = _roots.bind(_Cell(value_1572))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1574 = _roots.keep(local_t2p_l267_652bd99482_1572)
                                    value_1575 = value_1574
                                value_1576 = _Cell(value_1575)
                                _stmt_stack[-1].append(value_1576)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1577 = "TypeError"
                                        value_1578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1577,))
                                        value_1579 = -(1.0)
                                        value_1580 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1578, "", value_1579)
                                        local_t2p_l268_7121389634_1580 = _roots.bind(_Cell(value_1580))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1582 = _roots.keep(local_t2p_l268_7121389634_1580)
                                    value_1583 = value_1582
                                value_1584 = _Cell(value_1583)
                                _stmt_stack[-1].append(value_1584)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1586 = -(1.0)
                                        value_1587 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1585, "", value_1586)
                                        local_t2p_l269_2fffba3d24_1587 = _roots.bind(_Cell(value_1587))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1589 = _roots.keep(local_t2p_l269_2fffba3d24_1587)
                                    value_1590 = value_1589
                                value_1591 = _Cell(value_1590)
                                _stmt_stack[-1].append(value_1591)
                                value_1592 = _roots.keep(_Vector([value_1576, value_1584, value_1591], 3))
                                local_t2p_l270_e75ef8568a_1592 = _roots.bind(_Cell(value_1592))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1594 = _roots.keep(local_t2p_l270_e75ef8568a_1592)
                            value_1595 = value_1594
                        _roots.operands[0].append(value_1595)
                        return value_1595
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1596 = local_t2p_l32_adacdc6612_0.get()
                value_1597 = value_1596 == "RangeError"
                if value_1597:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1598 = 1.0
                                        value_1599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1598,))
                                        value_1600 = -(1.0)
                                        value_1601 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1599, "", value_1600)
                                        local_t2p_l271_bf8de92c10_1601 = _roots.bind(_Cell(value_1601))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1603 = _roots.keep(local_t2p_l271_bf8de92c10_1601)
                                    value_1604 = value_1603
                                value_1605 = _Cell(value_1604)
                                _stmt_stack[-1].append(value_1605)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1606 = "RangeError"
                                        value_1607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1606,))
                                        value_1608 = -(1.0)
                                        value_1609 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1607, "", value_1608)
                                        local_t2p_l272_de3e04135b_1609 = _roots.bind(_Cell(value_1609))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1611 = _roots.keep(local_t2p_l272_de3e04135b_1609)
                                    value_1612 = value_1611
                                value_1613 = _Cell(value_1612)
                                _stmt_stack[-1].append(value_1613)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1615 = -(1.0)
                                        value_1616 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1614, "", value_1615)
                                        local_t2p_l273_599ca134c8_1616 = _roots.bind(_Cell(value_1616))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1618 = _roots.keep(local_t2p_l273_599ca134c8_1616)
                                    value_1619 = value_1618
                                value_1620 = _Cell(value_1619)
                                _stmt_stack[-1].append(value_1620)
                                value_1621 = _roots.keep(_Vector([value_1605, value_1613, value_1620], 3))
                                local_t2p_l274_814c01004e_1621 = _roots.bind(_Cell(value_1621))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1623 = _roots.keep(local_t2p_l274_814c01004e_1621)
                            value_1624 = value_1623
                        _roots.operands[0].append(value_1624)
                        return value_1624
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1625 = local_t2p_l32_adacdc6612_0.get()
                value_1626 = value_1625 == "SyntaxError"
                if value_1626:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1627 = 1.0
                                        value_1628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1627,))
                                        value_1629 = -(1.0)
                                        value_1630 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1628, "", value_1629)
                                        local_t2p_l275_13f950b6f8_1630 = _roots.bind(_Cell(value_1630))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1632 = _roots.keep(local_t2p_l275_13f950b6f8_1630)
                                    value_1633 = value_1632
                                value_1634 = _Cell(value_1633)
                                _stmt_stack[-1].append(value_1634)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1635 = "SyntaxError"
                                        value_1636 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1635,))
                                        value_1637 = -(1.0)
                                        value_1638 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1636, "", value_1637)
                                        local_t2p_l276_55f02fefb6_1638 = _roots.bind(_Cell(value_1638))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1640 = _roots.keep(local_t2p_l276_55f02fefb6_1638)
                                    value_1641 = value_1640
                                value_1642 = _Cell(value_1641)
                                _stmt_stack[-1].append(value_1642)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1644 = -(1.0)
                                        value_1645 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1643, "", value_1644)
                                        local_t2p_l277_0aa4415d08_1645 = _roots.bind(_Cell(value_1645))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1647 = _roots.keep(local_t2p_l277_0aa4415d08_1645)
                                    value_1648 = value_1647
                                value_1649 = _Cell(value_1648)
                                _stmt_stack[-1].append(value_1649)
                                value_1650 = _roots.keep(_Vector([value_1634, value_1642, value_1649], 3))
                                local_t2p_l278_ed361bf816_1650 = _roots.bind(_Cell(value_1650))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1652 = _roots.keep(local_t2p_l278_ed361bf816_1650)
                            value_1653 = value_1652
                        _roots.operands[0].append(value_1653)
                        return value_1653
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1654 = local_t2p_l32_adacdc6612_0.get()
                value_1655 = value_1654 == "ReferenceError"
                if value_1655:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1656 = 1.0
                                        value_1657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1656,))
                                        value_1658 = -(1.0)
                                        value_1659 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1657, "", value_1658)
                                        local_t2p_l279_6d31a1df08_1659 = _roots.bind(_Cell(value_1659))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1661 = _roots.keep(local_t2p_l279_6d31a1df08_1659)
                                    value_1662 = value_1661
                                value_1663 = _Cell(value_1662)
                                _stmt_stack[-1].append(value_1663)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1664 = "ReferenceError"
                                        value_1665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1664,))
                                        value_1666 = -(1.0)
                                        value_1667 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1665, "", value_1666)
                                        local_t2p_l280_ccb2842d97_1667 = _roots.bind(_Cell(value_1667))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1669 = _roots.keep(local_t2p_l280_ccb2842d97_1667)
                                    value_1670 = value_1669
                                value_1671 = _Cell(value_1670)
                                _stmt_stack[-1].append(value_1671)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1673 = -(1.0)
                                        value_1674 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1672, "", value_1673)
                                        local_t2p_l281_864fd093f5_1674 = _roots.bind(_Cell(value_1674))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1676 = _roots.keep(local_t2p_l281_864fd093f5_1674)
                                    value_1677 = value_1676
                                value_1678 = _Cell(value_1677)
                                _stmt_stack[-1].append(value_1678)
                                value_1679 = _roots.keep(_Vector([value_1663, value_1671, value_1678], 3))
                                local_t2p_l282_eccd916f33_1679 = _roots.bind(_Cell(value_1679))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1681 = _roots.keep(local_t2p_l282_eccd916f33_1679)
                            value_1682 = value_1681
                        _roots.operands[0].append(value_1682)
                        return value_1682
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1683 = local_t2p_l32_adacdc6612_0.get()
                value_1684 = value_1683 == "URIError"
                if value_1684:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1685 = 1.0
                                        value_1686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1685,))
                                        value_1687 = -(1.0)
                                        value_1688 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1686, "", value_1687)
                                        local_t2p_l283_a60f7df81f_1688 = _roots.bind(_Cell(value_1688))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1690 = _roots.keep(local_t2p_l283_a60f7df81f_1688)
                                    value_1691 = value_1690
                                value_1692 = _Cell(value_1691)
                                _stmt_stack[-1].append(value_1692)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1693 = "URIError"
                                        value_1694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1693,))
                                        value_1695 = -(1.0)
                                        value_1696 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1694, "", value_1695)
                                        local_t2p_l284_dfa7d30a39_1696 = _roots.bind(_Cell(value_1696))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1698 = _roots.keep(local_t2p_l284_dfa7d30a39_1696)
                                    value_1699 = value_1698
                                value_1700 = _Cell(value_1699)
                                _stmt_stack[-1].append(value_1700)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1702 = -(1.0)
                                        value_1703 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1701, "", value_1702)
                                        local_t2p_l285_2425caa580_1703 = _roots.bind(_Cell(value_1703))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1705 = _roots.keep(local_t2p_l285_2425caa580_1703)
                                    value_1706 = value_1705
                                value_1707 = _Cell(value_1706)
                                _stmt_stack[-1].append(value_1707)
                                value_1708 = _roots.keep(_Vector([value_1692, value_1700, value_1707], 3))
                                local_t2p_l286_8dc26dbca8_1708 = _roots.bind(_Cell(value_1708))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1710 = _roots.keep(local_t2p_l286_8dc26dbca8_1708)
                            value_1711 = value_1710
                        _roots.operands[0].append(value_1711)
                        return value_1711
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1712 = local_t2p_l32_adacdc6612_0.get()
                value_1713 = value_1712 == "Object.prototype"
                if value_1713:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1714 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1715 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_1714, "Object", 1.0)
                                        local_t2p_l287_01dde00aec_1715 = _roots.bind(_Cell(value_1715))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1717 = _roots.keep(local_t2p_l287_01dde00aec_1715)
                                    value_1718 = value_1717
                                value_1719 = _Cell(value_1718)
                                _stmt_stack[-1].append(value_1719)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1721 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__defineGetter__", False, False, True, True, False, False, value_1720, "__defineGetter__", 2.0)
                                        local_t2p_l288_8122bdc4d3_1721 = _roots.bind(_Cell(value_1721))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1723 = _roots.keep(local_t2p_l288_8122bdc4d3_1721)
                                    value_1724 = value_1723
                                value_1725 = _Cell(value_1724)
                                _stmt_stack[-1].append(value_1725)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1726 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1727 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__defineSetter__", False, False, True, True, False, False, value_1726, "__defineSetter__", 2.0)
                                        local_t2p_l289_4cb4af9464_1727 = _roots.bind(_Cell(value_1727))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1729 = _roots.keep(local_t2p_l289_4cb4af9464_1727)
                                    value_1730 = value_1729
                                value_1731 = _Cell(value_1730)
                                _stmt_stack[-1].append(value_1731)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1732 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1733 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasOwnProperty", False, False, True, True, False, False, value_1732, "hasOwnProperty", 1.0)
                                        local_t2p_l290_3751000242_1733 = _roots.bind(_Cell(value_1733))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1735 = _roots.keep(local_t2p_l290_3751000242_1733)
                                    value_1736 = value_1735
                                value_1737 = _Cell(value_1736)
                                _stmt_stack[-1].append(value_1737)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1739 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__lookupGetter__", False, False, True, True, False, False, value_1738, "__lookupGetter__", 1.0)
                                        local_t2p_l291_5809a249c8_1739 = _roots.bind(_Cell(value_1739))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1741 = _roots.keep(local_t2p_l291_5809a249c8_1739)
                                    value_1742 = value_1741
                                value_1743 = _Cell(value_1742)
                                _stmt_stack[-1].append(value_1743)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1745 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__lookupSetter__", False, False, True, True, False, False, value_1744, "__lookupSetter__", 1.0)
                                        local_t2p_l292_88a9b18506_1745 = _roots.bind(_Cell(value_1745))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1747 = _roots.keep(local_t2p_l292_88a9b18506_1745)
                                    value_1748 = value_1747
                                value_1749 = _Cell(value_1748)
                                _stmt_stack[-1].append(value_1749)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1751 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isPrototypeOf", False, False, True, True, False, False, value_1750, "isPrototypeOf", 1.0)
                                        local_t2p_l293_f687b2b006_1751 = _roots.bind(_Cell(value_1751))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1753 = _roots.keep(local_t2p_l293_f687b2b006_1751)
                                    value_1754 = value_1753
                                value_1755 = _Cell(value_1754)
                                _stmt_stack[-1].append(value_1755)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1757 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("propertyIsEnumerable", False, False, True, True, False, False, value_1756, "propertyIsEnumerable", 1.0)
                                        local_t2p_l294_45012bf809_1757 = _roots.bind(_Cell(value_1757))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1759 = _roots.keep(local_t2p_l294_45012bf809_1757)
                                    value_1760 = value_1759
                                value_1761 = _Cell(value_1760)
                                _stmt_stack[-1].append(value_1761)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1762 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1763 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_1762, "toString", 0.0)
                                        local_t2p_l295_2000fa4f39_1763 = _roots.bind(_Cell(value_1763))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1765 = _roots.keep(local_t2p_l295_2000fa4f39_1763)
                                    value_1766 = value_1765
                                value_1767 = _Cell(value_1766)
                                _stmt_stack[-1].append(value_1767)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1768 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1769 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_1768, "valueOf", 0.0)
                                        local_t2p_l296_e9b6d1fa5b_1769 = _roots.bind(_Cell(value_1769))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1771 = _roots.keep(local_t2p_l296_e9b6d1fa5b_1769)
                                    value_1772 = value_1771
                                value_1773 = _Cell(value_1772)
                                _stmt_stack[-1].append(value_1773)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1775 = -(1.0)
                                        value_1776 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__proto__", False, False, True, False, True, False, value_1774, "", value_1775)
                                        local_t2p_l297_2848b409cc_1776 = _roots.bind(_Cell(value_1776))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1778 = _roots.keep(local_t2p_l297_2848b409cc_1776)
                                    value_1779 = value_1778
                                value_1780 = _Cell(value_1779)
                                _stmt_stack[-1].append(value_1780)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1781 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1782 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_1781, "toLocaleString", 0.0)
                                        local_t2p_l298_485020c907_1782 = _roots.bind(_Cell(value_1782))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1784 = _roots.keep(local_t2p_l298_485020c907_1782)
                                    value_1785 = value_1784
                                value_1786 = _Cell(value_1785)
                                _stmt_stack[-1].append(value_1786)
                                value_1787 = _roots.keep(_Vector([value_1719, value_1725, value_1731, value_1737, value_1743, value_1749, value_1755, value_1761, value_1767, value_1773, value_1780, value_1786], 12))
                                local_t2p_l299_75376850f1_1787 = _roots.bind(_Cell(value_1787))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1789 = _roots.keep(local_t2p_l299_75376850f1_1787)
                            value_1790 = value_1789
                        _roots.operands[0].append(value_1790)
                        return value_1790
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1791 = local_t2p_l32_adacdc6612_0.get()
                value_1792 = value_1791 == "Array.prototype"
                if value_1792:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1793 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1794 = -(1.0)
                                        value_1795 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, False, True, False, False, value_1793, "", value_1794)
                                        local_t2p_l300_5837fcac6d_1795 = _roots.bind(_Cell(value_1795))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1797 = _roots.keep(local_t2p_l300_5837fcac6d_1795)
                                    value_1798 = value_1797
                                value_1799 = _Cell(value_1798)
                                _stmt_stack[-1].append(value_1799)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1800 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1801 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_1800, "Array", 1.0)
                                        local_t2p_l301_ffbfeb1fe0_1801 = _roots.bind(_Cell(value_1801))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1803 = _roots.keep(local_t2p_l301_ffbfeb1fe0_1801)
                                    value_1804 = value_1803
                                value_1805 = _Cell(value_1804)
                                _stmt_stack[-1].append(value_1805)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1806 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1807 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("at", False, False, True, True, False, False, value_1806, "at", 1.0)
                                        local_t2p_l302_10e8864d93_1807 = _roots.bind(_Cell(value_1807))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1809 = _roots.keep(local_t2p_l302_10e8864d93_1807)
                                    value_1810 = value_1809
                                value_1811 = _Cell(value_1810)
                                _stmt_stack[-1].append(value_1811)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1813 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("concat", False, False, True, True, False, False, value_1812, "concat", 1.0)
                                        local_t2p_l303_3e82642130_1813 = _roots.bind(_Cell(value_1813))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1815 = _roots.keep(local_t2p_l303_3e82642130_1813)
                                    value_1816 = value_1815
                                value_1817 = _Cell(value_1816)
                                _stmt_stack[-1].append(value_1817)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1818 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1819 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("copyWithin", False, False, True, True, False, False, value_1818, "copyWithin", 2.0)
                                        local_t2p_l304_f7bf752b09_1819 = _roots.bind(_Cell(value_1819))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1821 = _roots.keep(local_t2p_l304_f7bf752b09_1819)
                                    value_1822 = value_1821
                                value_1823 = _Cell(value_1822)
                                _stmt_stack[-1].append(value_1823)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1825 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fill", False, False, True, True, False, False, value_1824, "fill", 1.0)
                                        local_t2p_l305_b60955803d_1825 = _roots.bind(_Cell(value_1825))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1827 = _roots.keep(local_t2p_l305_b60955803d_1825)
                                    value_1828 = value_1827
                                value_1829 = _Cell(value_1828)
                                _stmt_stack[-1].append(value_1829)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1830 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1831 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("find", False, False, True, True, False, False, value_1830, "find", 1.0)
                                        local_t2p_l306_e215249c92_1831 = _roots.bind(_Cell(value_1831))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1833 = _roots.keep(local_t2p_l306_e215249c92_1831)
                                    value_1834 = value_1833
                                value_1835 = _Cell(value_1834)
                                _stmt_stack[-1].append(value_1835)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1836 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1837 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("findIndex", False, False, True, True, False, False, value_1836, "findIndex", 1.0)
                                        local_t2p_l307_165bfd6498_1837 = _roots.bind(_Cell(value_1837))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1839 = _roots.keep(local_t2p_l307_165bfd6498_1837)
                                    value_1840 = value_1839
                                value_1841 = _Cell(value_1840)
                                _stmt_stack[-1].append(value_1841)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1843 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("findLast", False, False, True, True, False, False, value_1842, "findLast", 1.0)
                                        local_t2p_l308_3e54626ab3_1843 = _roots.bind(_Cell(value_1843))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1845 = _roots.keep(local_t2p_l308_3e54626ab3_1843)
                                    value_1846 = value_1845
                                value_1847 = _Cell(value_1846)
                                _stmt_stack[-1].append(value_1847)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1849 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("findLastIndex", False, False, True, True, False, False, value_1848, "findLastIndex", 1.0)
                                        local_t2p_l309_1a90556cb8_1849 = _roots.bind(_Cell(value_1849))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1851 = _roots.keep(local_t2p_l309_1a90556cb8_1849)
                                    value_1852 = value_1851
                                value_1853 = _Cell(value_1852)
                                _stmt_stack[-1].append(value_1853)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1854 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1855 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastIndexOf", False, False, True, True, False, False, value_1854, "lastIndexOf", 1.0)
                                        local_t2p_l310_3975a271aa_1855 = _roots.bind(_Cell(value_1855))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1857 = _roots.keep(local_t2p_l310_3975a271aa_1855)
                                    value_1858 = value_1857
                                value_1859 = _Cell(value_1858)
                                _stmt_stack[-1].append(value_1859)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1861 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("pop", False, False, True, True, False, False, value_1860, "pop", 0.0)
                                        local_t2p_l311_53ad2dc0e0_1861 = _roots.bind(_Cell(value_1861))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1863 = _roots.keep(local_t2p_l311_53ad2dc0e0_1861)
                                    value_1864 = value_1863
                                value_1865 = _Cell(value_1864)
                                _stmt_stack[-1].append(value_1865)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1866 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1867 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("push", False, False, True, True, False, False, value_1866, "push", 1.0)
                                        local_t2p_l312_ab6f8b126c_1867 = _roots.bind(_Cell(value_1867))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1869 = _roots.keep(local_t2p_l312_ab6f8b126c_1867)
                                    value_1870 = value_1869
                                value_1871 = _Cell(value_1870)
                                _stmt_stack[-1].append(value_1871)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1872 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1873 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reverse", False, False, True, True, False, False, value_1872, "reverse", 0.0)
                                        local_t2p_l313_f74b5ddcdd_1873 = _roots.bind(_Cell(value_1873))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1875 = _roots.keep(local_t2p_l313_f74b5ddcdd_1873)
                                    value_1876 = value_1875
                                value_1877 = _Cell(value_1876)
                                _stmt_stack[-1].append(value_1877)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1878 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1879 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("shift", False, False, True, True, False, False, value_1878, "shift", 0.0)
                                        local_t2p_l314_1c638b37ab_1879 = _roots.bind(_Cell(value_1879))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1881 = _roots.keep(local_t2p_l314_1c638b37ab_1879)
                                    value_1882 = value_1881
                                value_1883 = _Cell(value_1882)
                                _stmt_stack[-1].append(value_1883)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1884 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1885 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unshift", False, False, True, True, False, False, value_1884, "unshift", 1.0)
                                        local_t2p_l315_124c45f2b1_1885 = _roots.bind(_Cell(value_1885))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1887 = _roots.keep(local_t2p_l315_124c45f2b1_1885)
                                    value_1888 = value_1887
                                value_1889 = _Cell(value_1888)
                                _stmt_stack[-1].append(value_1889)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1890 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1891 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("slice", False, False, True, True, False, False, value_1890, "slice", 2.0)
                                        local_t2p_l316_152145f1e3_1891 = _roots.bind(_Cell(value_1891))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1893 = _roots.keep(local_t2p_l316_152145f1e3_1891)
                                    value_1894 = value_1893
                                value_1895 = _Cell(value_1894)
                                _stmt_stack[-1].append(value_1895)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1897 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sort", False, False, True, True, False, False, value_1896, "sort", 1.0)
                                        local_t2p_l317_421895d534_1897 = _roots.bind(_Cell(value_1897))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1899 = _roots.keep(local_t2p_l317_421895d534_1897)
                                    value_1900 = value_1899
                                value_1901 = _Cell(value_1900)
                                _stmt_stack[-1].append(value_1901)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1902 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1903 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("splice", False, False, True, True, False, False, value_1902, "splice", 2.0)
                                        local_t2p_l318_9016ab678c_1903 = _roots.bind(_Cell(value_1903))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1905 = _roots.keep(local_t2p_l318_9016ab678c_1903)
                                    value_1906 = value_1905
                                value_1907 = _Cell(value_1906)
                                _stmt_stack[-1].append(value_1907)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1908 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1909 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("includes", False, False, True, True, False, False, value_1908, "includes", 1.0)
                                        local_t2p_l319_55f9447d0a_1909 = _roots.bind(_Cell(value_1909))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1911 = _roots.keep(local_t2p_l319_55f9447d0a_1909)
                                    value_1912 = value_1911
                                value_1913 = _Cell(value_1912)
                                _stmt_stack[-1].append(value_1913)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1914 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1915 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("indexOf", False, False, True, True, False, False, value_1914, "indexOf", 1.0)
                                        local_t2p_l320_011cf9de93_1915 = _roots.bind(_Cell(value_1915))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1917 = _roots.keep(local_t2p_l320_011cf9de93_1915)
                                    value_1918 = value_1917
                                value_1919 = _Cell(value_1918)
                                _stmt_stack[-1].append(value_1919)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1920 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1921 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("join", False, False, True, True, False, False, value_1920, "join", 1.0)
                                        local_t2p_l321_fbd27d887b_1921 = _roots.bind(_Cell(value_1921))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1923 = _roots.keep(local_t2p_l321_fbd27d887b_1921)
                                    value_1924 = value_1923
                                value_1925 = _Cell(value_1924)
                                _stmt_stack[-1].append(value_1925)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1927 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keys", False, False, True, True, False, False, value_1926, "keys", 0.0)
                                        local_t2p_l322_de35ee4485_1927 = _roots.bind(_Cell(value_1927))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1929 = _roots.keep(local_t2p_l322_de35ee4485_1927)
                                    value_1930 = value_1929
                                value_1931 = _Cell(value_1930)
                                _stmt_stack[-1].append(value_1931)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1933 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("entries", False, False, True, True, False, False, value_1932, "entries", 0.0)
                                        local_t2p_l323_ed570822ba_1933 = _roots.bind(_Cell(value_1933))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1935 = _roots.keep(local_t2p_l323_ed570822ba_1933)
                                    value_1936 = value_1935
                                value_1937 = _Cell(value_1936)
                                _stmt_stack[-1].append(value_1937)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1939 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("values", False, False, True, True, False, False, value_1938, "values", 0.0)
                                        local_t2p_l324_b4cf9a5979_1939 = _roots.bind(_Cell(value_1939))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1941 = _roots.keep(local_t2p_l324_b4cf9a5979_1939)
                                    value_1942 = value_1941
                                value_1943 = _Cell(value_1942)
                                _stmt_stack[-1].append(value_1943)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1944 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1945 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_1944, "forEach", 1.0)
                                        local_t2p_l325_70cef00322_1945 = _roots.bind(_Cell(value_1945))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1947 = _roots.keep(local_t2p_l325_70cef00322_1945)
                                    value_1948 = value_1947
                                value_1949 = _Cell(value_1948)
                                _stmt_stack[-1].append(value_1949)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1950 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1951 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("filter", False, False, True, True, False, False, value_1950, "filter", 1.0)
                                        local_t2p_l326_c078a6d1d4_1951 = _roots.bind(_Cell(value_1951))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1953 = _roots.keep(local_t2p_l326_c078a6d1d4_1951)
                                    value_1954 = value_1953
                                value_1955 = _Cell(value_1954)
                                _stmt_stack[-1].append(value_1955)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1957 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flat", False, False, True, True, False, False, value_1956, "flat", 0.0)
                                        local_t2p_l327_e6eb69a503_1957 = _roots.bind(_Cell(value_1957))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1959 = _roots.keep(local_t2p_l327_e6eb69a503_1957)
                                    value_1960 = value_1959
                                value_1961 = _Cell(value_1960)
                                _stmt_stack[-1].append(value_1961)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1962 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1963 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flatMap", False, False, True, True, False, False, value_1962, "flatMap", 1.0)
                                        local_t2p_l328_670452ffce_1963 = _roots.bind(_Cell(value_1963))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1965 = _roots.keep(local_t2p_l328_670452ffce_1963)
                                    value_1966 = value_1965
                                value_1967 = _Cell(value_1966)
                                _stmt_stack[-1].append(value_1967)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1968 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1969 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("map", False, False, True, True, False, False, value_1968, "map", 1.0)
                                        local_t2p_l329_66e44cccec_1969 = _roots.bind(_Cell(value_1969))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1971 = _roots.keep(local_t2p_l329_66e44cccec_1969)
                                    value_1972 = value_1971
                                value_1973 = _Cell(value_1972)
                                _stmt_stack[-1].append(value_1973)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1974 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1975 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("every", False, False, True, True, False, False, value_1974, "every", 1.0)
                                        local_t2p_l330_a7a556d2e6_1975 = _roots.bind(_Cell(value_1975))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1977 = _roots.keep(local_t2p_l330_a7a556d2e6_1975)
                                    value_1978 = value_1977
                                value_1979 = _Cell(value_1978)
                                _stmt_stack[-1].append(value_1979)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1980 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1981 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("some", False, False, True, True, False, False, value_1980, "some", 1.0)
                                        local_t2p_l331_04a0b96ad3_1981 = _roots.bind(_Cell(value_1981))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1983 = _roots.keep(local_t2p_l331_04a0b96ad3_1981)
                                    value_1984 = value_1983
                                value_1985 = _Cell(value_1984)
                                _stmt_stack[-1].append(value_1985)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1986 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1987 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reduce", False, False, True, True, False, False, value_1986, "reduce", 1.0)
                                        local_t2p_l332_2e8e5cea2c_1987 = _roots.bind(_Cell(value_1987))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1989 = _roots.keep(local_t2p_l332_2e8e5cea2c_1987)
                                    value_1990 = value_1989
                                value_1991 = _Cell(value_1990)
                                _stmt_stack[-1].append(value_1991)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1992 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1993 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reduceRight", False, False, True, True, False, False, value_1992, "reduceRight", 1.0)
                                        local_t2p_l333_c4a0bbdee7_1993 = _roots.bind(_Cell(value_1993))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1995 = _roots.keep(local_t2p_l333_c4a0bbdee7_1993)
                                    value_1996 = value_1995
                                value_1997 = _Cell(value_1996)
                                _stmt_stack[-1].append(value_1997)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1998 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_1999 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toReversed", False, False, True, True, False, False, value_1998, "toReversed", 0.0)
                                        local_t2p_l334_b526001ead_1999 = _roots.bind(_Cell(value_1999))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2001 = _roots.keep(local_t2p_l334_b526001ead_1999)
                                    value_2002 = value_2001
                                value_2003 = _Cell(value_2002)
                                _stmt_stack[-1].append(value_2003)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2004 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2005 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toSorted", False, False, True, True, False, False, value_2004, "toSorted", 1.0)
                                        local_t2p_l335_a902c26e78_2005 = _roots.bind(_Cell(value_2005))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2007 = _roots.keep(local_t2p_l335_a902c26e78_2005)
                                    value_2008 = value_2007
                                value_2009 = _Cell(value_2008)
                                _stmt_stack[-1].append(value_2009)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2010 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2011 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toSpliced", False, False, True, True, False, False, value_2010, "toSpliced", 2.0)
                                        local_t2p_l336_38fbb941ca_2011 = _roots.bind(_Cell(value_2011))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2013 = _roots.keep(local_t2p_l336_38fbb941ca_2011)
                                    value_2014 = value_2013
                                value_2015 = _Cell(value_2014)
                                _stmt_stack[-1].append(value_2015)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2016 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2017 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("with", False, False, True, True, False, False, value_2016, "with", 2.0)
                                        local_t2p_l337_e2a8cb9c5b_2017 = _roots.bind(_Cell(value_2017))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2019 = _roots.keep(local_t2p_l337_e2a8cb9c5b_2017)
                                    value_2020 = value_2019
                                value_2021 = _Cell(value_2020)
                                _stmt_stack[-1].append(value_2021)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2022 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2023 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_2022, "toLocaleString", 0.0)
                                        local_t2p_l338_73e917c1d2_2023 = _roots.bind(_Cell(value_2023))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2025 = _roots.keep(local_t2p_l338_73e917c1d2_2023)
                                    value_2026 = value_2025
                                value_2027 = _Cell(value_2026)
                                _stmt_stack[-1].append(value_2027)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2028 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2029 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2028, "toString", 0.0)
                                        local_t2p_l339_697156627f_2029 = _roots.bind(_Cell(value_2029))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2031 = _roots.keep(local_t2p_l339_697156627f_2029)
                                    value_2032 = value_2031
                                value_2033 = _Cell(value_2032)
                                _stmt_stack[-1].append(value_2033)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2035 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_2034, "values", 0.0)
                                        local_t2p_l340_8671252379_2035 = _roots.bind(_Cell(value_2035))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2037 = _roots.keep(local_t2p_l340_8671252379_2035)
                                    value_2038 = value_2037
                                value_2039 = _Cell(value_2038)
                                _stmt_stack[-1].append(value_2039)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2040 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2041 = -(1.0)
                                        value_2042 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unscopables", True, False, True, False, False, False, value_2040, "", value_2041)
                                        local_t2p_l341_e05c5baa67_2042 = _roots.bind(_Cell(value_2042))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2044 = _roots.keep(local_t2p_l341_e05c5baa67_2042)
                                    value_2045 = value_2044
                                value_2046 = _Cell(value_2045)
                                _stmt_stack[-1].append(value_2046)
                                value_2047 = _roots.keep(_Vector([value_1799, value_1805, value_1811, value_1817, value_1823, value_1829, value_1835, value_1841, value_1847, value_1853, value_1859, value_1865, value_1871, value_1877, value_1883, value_1889, value_1895, value_1901, value_1907, value_1913, value_1919, value_1925, value_1931, value_1937, value_1943, value_1949, value_1955, value_1961, value_1967, value_1973, value_1979, value_1985, value_1991, value_1997, value_2003, value_2009, value_2015, value_2021, value_2027, value_2033, value_2039, value_2046], 42))
                                local_t2p_l342_b343c6b969_2047 = _roots.bind(_Cell(value_2047))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2049 = _roots.keep(local_t2p_l342_b343c6b969_2047)
                            value_2050 = value_2049
                        _roots.operands[0].append(value_2050)
                        return value_2050
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2051 = local_t2p_l32_adacdc6612_0.get()
                value_2052 = value_2051 == "Number.prototype"
                if value_2052:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2053 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2054 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2053, "Number", 1.0)
                                        local_t2p_l343_a5205c3b57_2054 = _roots.bind(_Cell(value_2054))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2056 = _roots.keep(local_t2p_l343_a5205c3b57_2054)
                                    value_2057 = value_2056
                                value_2058 = _Cell(value_2057)
                                _stmt_stack[-1].append(value_2058)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2059 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2060 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toExponential", False, False, True, True, False, False, value_2059, "toExponential", 1.0)
                                        local_t2p_l344_14dfc5db96_2060 = _roots.bind(_Cell(value_2060))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2062 = _roots.keep(local_t2p_l344_14dfc5db96_2060)
                                    value_2063 = value_2062
                                value_2064 = _Cell(value_2063)
                                _stmt_stack[-1].append(value_2064)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2065 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2066 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toFixed", False, False, True, True, False, False, value_2065, "toFixed", 1.0)
                                        local_t2p_l345_3f7dd99a61_2066 = _roots.bind(_Cell(value_2066))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2068 = _roots.keep(local_t2p_l345_3f7dd99a61_2066)
                                    value_2069 = value_2068
                                value_2070 = _Cell(value_2069)
                                _stmt_stack[-1].append(value_2070)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2071 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2072 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrecision", False, False, True, True, False, False, value_2071, "toPrecision", 1.0)
                                        local_t2p_l346_6915abd1f2_2072 = _roots.bind(_Cell(value_2072))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2074 = _roots.keep(local_t2p_l346_6915abd1f2_2072)
                                    value_2075 = value_2074
                                value_2076 = _Cell(value_2075)
                                _stmt_stack[-1].append(value_2076)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2077 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2078 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2077, "toString", 1.0)
                                        local_t2p_l347_8684e3be51_2078 = _roots.bind(_Cell(value_2078))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2080 = _roots.keep(local_t2p_l347_8684e3be51_2078)
                                    value_2081 = value_2080
                                value_2082 = _Cell(value_2081)
                                _stmt_stack[-1].append(value_2082)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2083 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2084 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_2083, "valueOf", 0.0)
                                        local_t2p_l348_5ae7dcd2e8_2084 = _roots.bind(_Cell(value_2084))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2086 = _roots.keep(local_t2p_l348_5ae7dcd2e8_2084)
                                    value_2087 = value_2086
                                value_2088 = _Cell(value_2087)
                                _stmt_stack[-1].append(value_2088)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2089 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2090 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_2089, "toLocaleString", 0.0)
                                        local_t2p_l349_5e2d6d5316_2090 = _roots.bind(_Cell(value_2090))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2092 = _roots.keep(local_t2p_l349_5e2d6d5316_2090)
                                    value_2093 = value_2092
                                value_2094 = _Cell(value_2093)
                                _stmt_stack[-1].append(value_2094)
                                value_2095 = _roots.keep(_Vector([value_2058, value_2064, value_2070, value_2076, value_2082, value_2088, value_2094], 7))
                                local_t2p_l350_8dda48208b_2095 = _roots.bind(_Cell(value_2095))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2097 = _roots.keep(local_t2p_l350_8dda48208b_2095)
                            value_2098 = value_2097
                        _roots.operands[0].append(value_2098)
                        return value_2098
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2099 = local_t2p_l32_adacdc6612_0.get()
                value_2100 = value_2099 == "String.prototype"
                if value_2100:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2101 = 0.0
                                        value_2102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_2101,))
                                        value_2103 = -(1.0)
                                        value_2104 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, False, False, False, True, value_2102, "", value_2103)
                                        local_t2p_l351_b2d5fd1391_2104 = _roots.bind(_Cell(value_2104))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2106 = _roots.keep(local_t2p_l351_b2d5fd1391_2104)
                                    value_2107 = value_2106
                                value_2108 = _Cell(value_2107)
                                _stmt_stack[-1].append(value_2108)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2110 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2109, "String", 1.0)
                                        local_t2p_l352_a99d0414e6_2110 = _roots.bind(_Cell(value_2110))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2112 = _roots.keep(local_t2p_l352_a99d0414e6_2110)
                                    value_2113 = value_2112
                                value_2114 = _Cell(value_2113)
                                _stmt_stack[-1].append(value_2114)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2116 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("anchor", False, False, True, True, False, False, value_2115, "anchor", 1.0)
                                        local_t2p_l353_e7ab0aad91_2116 = _roots.bind(_Cell(value_2116))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2118 = _roots.keep(local_t2p_l353_e7ab0aad91_2116)
                                    value_2119 = value_2118
                                value_2120 = _Cell(value_2119)
                                _stmt_stack[-1].append(value_2120)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2122 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("at", False, False, True, True, False, False, value_2121, "at", 1.0)
                                        local_t2p_l354_3cc7795cc5_2122 = _roots.bind(_Cell(value_2122))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2124 = _roots.keep(local_t2p_l354_3cc7795cc5_2122)
                                    value_2125 = value_2124
                                value_2126 = _Cell(value_2125)
                                _stmt_stack[-1].append(value_2126)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2128 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("big", False, False, True, True, False, False, value_2127, "big", 0.0)
                                        local_t2p_l355_f589554cb5_2128 = _roots.bind(_Cell(value_2128))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2130 = _roots.keep(local_t2p_l355_f589554cb5_2128)
                                    value_2131 = value_2130
                                value_2132 = _Cell(value_2131)
                                _stmt_stack[-1].append(value_2132)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2134 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("blink", False, False, True, True, False, False, value_2133, "blink", 0.0)
                                        local_t2p_l356_bd67c8ae33_2134 = _roots.bind(_Cell(value_2134))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2136 = _roots.keep(local_t2p_l356_bd67c8ae33_2134)
                                    value_2137 = value_2136
                                value_2138 = _Cell(value_2137)
                                _stmt_stack[-1].append(value_2138)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2140 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("bold", False, False, True, True, False, False, value_2139, "bold", 0.0)
                                        local_t2p_l357_942e417ea2_2140 = _roots.bind(_Cell(value_2140))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2142 = _roots.keep(local_t2p_l357_942e417ea2_2140)
                                    value_2143 = value_2142
                                value_2144 = _Cell(value_2143)
                                _stmt_stack[-1].append(value_2144)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2146 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("charAt", False, False, True, True, False, False, value_2145, "charAt", 1.0)
                                        local_t2p_l358_0a0b7adb78_2146 = _roots.bind(_Cell(value_2146))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2148 = _roots.keep(local_t2p_l358_0a0b7adb78_2146)
                                    value_2149 = value_2148
                                value_2150 = _Cell(value_2149)
                                _stmt_stack[-1].append(value_2150)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2152 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("charCodeAt", False, False, True, True, False, False, value_2151, "charCodeAt", 1.0)
                                        local_t2p_l359_4d42653e51_2152 = _roots.bind(_Cell(value_2152))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2154 = _roots.keep(local_t2p_l359_4d42653e51_2152)
                                    value_2155 = value_2154
                                value_2156 = _Cell(value_2155)
                                _stmt_stack[-1].append(value_2156)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2158 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("codePointAt", False, False, True, True, False, False, value_2157, "codePointAt", 1.0)
                                        local_t2p_l360_0fb3d2e78f_2158 = _roots.bind(_Cell(value_2158))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2160 = _roots.keep(local_t2p_l360_0fb3d2e78f_2158)
                                    value_2161 = value_2160
                                value_2162 = _Cell(value_2161)
                                _stmt_stack[-1].append(value_2162)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2164 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("concat", False, False, True, True, False, False, value_2163, "concat", 1.0)
                                        local_t2p_l361_5f6d7b4964_2164 = _roots.bind(_Cell(value_2164))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2166 = _roots.keep(local_t2p_l361_5f6d7b4964_2164)
                                    value_2167 = value_2166
                                value_2168 = _Cell(value_2167)
                                _stmt_stack[-1].append(value_2168)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2170 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("endsWith", False, False, True, True, False, False, value_2169, "endsWith", 1.0)
                                        local_t2p_l362_879b73cb89_2170 = _roots.bind(_Cell(value_2170))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2172 = _roots.keep(local_t2p_l362_879b73cb89_2170)
                                    value_2173 = value_2172
                                value_2174 = _Cell(value_2173)
                                _stmt_stack[-1].append(value_2174)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2176 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fontcolor", False, False, True, True, False, False, value_2175, "fontcolor", 1.0)
                                        local_t2p_l363_609a962c3d_2176 = _roots.bind(_Cell(value_2176))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2178 = _roots.keep(local_t2p_l363_609a962c3d_2176)
                                    value_2179 = value_2178
                                value_2180 = _Cell(value_2179)
                                _stmt_stack[-1].append(value_2180)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2182 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fontsize", False, False, True, True, False, False, value_2181, "fontsize", 1.0)
                                        local_t2p_l364_986e6144f4_2182 = _roots.bind(_Cell(value_2182))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2184 = _roots.keep(local_t2p_l364_986e6144f4_2182)
                                    value_2185 = value_2184
                                value_2186 = _Cell(value_2185)
                                _stmt_stack[-1].append(value_2186)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2188 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fixed", False, False, True, True, False, False, value_2187, "fixed", 0.0)
                                        local_t2p_l365_dc11485d25_2188 = _roots.bind(_Cell(value_2188))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2190 = _roots.keep(local_t2p_l365_dc11485d25_2188)
                                    value_2191 = value_2190
                                value_2192 = _Cell(value_2191)
                                _stmt_stack[-1].append(value_2192)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2194 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("includes", False, False, True, True, False, False, value_2193, "includes", 1.0)
                                        local_t2p_l366_a68c10f84e_2194 = _roots.bind(_Cell(value_2194))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2196 = _roots.keep(local_t2p_l366_a68c10f84e_2194)
                                    value_2197 = value_2196
                                value_2198 = _Cell(value_2197)
                                _stmt_stack[-1].append(value_2198)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2200 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("indexOf", False, False, True, True, False, False, value_2199, "indexOf", 1.0)
                                        local_t2p_l367_14d9630820_2200 = _roots.bind(_Cell(value_2200))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2202 = _roots.keep(local_t2p_l367_14d9630820_2200)
                                    value_2203 = value_2202
                                value_2204 = _Cell(value_2203)
                                _stmt_stack[-1].append(value_2204)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2206 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isWellFormed", False, False, True, True, False, False, value_2205, "isWellFormed", 0.0)
                                        local_t2p_l368_362cc58a57_2206 = _roots.bind(_Cell(value_2206))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2208 = _roots.keep(local_t2p_l368_362cc58a57_2206)
                                    value_2209 = value_2208
                                value_2210 = _Cell(value_2209)
                                _stmt_stack[-1].append(value_2210)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2212 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("italics", False, False, True, True, False, False, value_2211, "italics", 0.0)
                                        local_t2p_l369_94f30f14f9_2212 = _roots.bind(_Cell(value_2212))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2214 = _roots.keep(local_t2p_l369_94f30f14f9_2212)
                                    value_2215 = value_2214
                                value_2216 = _Cell(value_2215)
                                _stmt_stack[-1].append(value_2216)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2218 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastIndexOf", False, False, True, True, False, False, value_2217, "lastIndexOf", 1.0)
                                        local_t2p_l370_2b87c65c33_2218 = _roots.bind(_Cell(value_2218))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2220 = _roots.keep(local_t2p_l370_2b87c65c33_2218)
                                    value_2221 = value_2220
                                value_2222 = _Cell(value_2221)
                                _stmt_stack[-1].append(value_2222)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2224 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("link", False, False, True, True, False, False, value_2223, "link", 1.0)
                                        local_t2p_l371_6ecd3c440e_2224 = _roots.bind(_Cell(value_2224))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2226 = _roots.keep(local_t2p_l371_6ecd3c440e_2224)
                                    value_2227 = value_2226
                                value_2228 = _Cell(value_2227)
                                _stmt_stack[-1].append(value_2228)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2230 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("localeCompare", False, False, True, True, False, False, value_2229, "localeCompare", 1.0)
                                        local_t2p_l372_e9c71ca793_2230 = _roots.bind(_Cell(value_2230))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2232 = _roots.keep(local_t2p_l372_e9c71ca793_2230)
                                    value_2233 = value_2232
                                value_2234 = _Cell(value_2233)
                                _stmt_stack[-1].append(value_2234)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2236 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("match", False, False, True, True, False, False, value_2235, "match", 1.0)
                                        local_t2p_l373_fd1ef3ff75_2236 = _roots.bind(_Cell(value_2236))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2238 = _roots.keep(local_t2p_l373_fd1ef3ff75_2236)
                                    value_2239 = value_2238
                                value_2240 = _Cell(value_2239)
                                _stmt_stack[-1].append(value_2240)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2242 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("matchAll", False, False, True, True, False, False, value_2241, "matchAll", 1.0)
                                        local_t2p_l374_9ec5c4477e_2242 = _roots.bind(_Cell(value_2242))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2244 = _roots.keep(local_t2p_l374_9ec5c4477e_2242)
                                    value_2245 = value_2244
                                value_2246 = _Cell(value_2245)
                                _stmt_stack[-1].append(value_2246)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2248 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("normalize", False, False, True, True, False, False, value_2247, "normalize", 0.0)
                                        local_t2p_l375_d66d67585e_2248 = _roots.bind(_Cell(value_2248))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2250 = _roots.keep(local_t2p_l375_d66d67585e_2248)
                                    value_2251 = value_2250
                                value_2252 = _Cell(value_2251)
                                _stmt_stack[-1].append(value_2252)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2254 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("padEnd", False, False, True, True, False, False, value_2253, "padEnd", 1.0)
                                        local_t2p_l376_fb16f85676_2254 = _roots.bind(_Cell(value_2254))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2256 = _roots.keep(local_t2p_l376_fb16f85676_2254)
                                    value_2257 = value_2256
                                value_2258 = _Cell(value_2257)
                                _stmt_stack[-1].append(value_2258)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2260 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("padStart", False, False, True, True, False, False, value_2259, "padStart", 1.0)
                                        local_t2p_l377_3c3776ac74_2260 = _roots.bind(_Cell(value_2260))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2262 = _roots.keep(local_t2p_l377_3c3776ac74_2260)
                                    value_2263 = value_2262
                                value_2264 = _Cell(value_2263)
                                _stmt_stack[-1].append(value_2264)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2266 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("repeat", False, False, True, True, False, False, value_2265, "repeat", 1.0)
                                        local_t2p_l378_4cbf8bf8ea_2266 = _roots.bind(_Cell(value_2266))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2268 = _roots.keep(local_t2p_l378_4cbf8bf8ea_2266)
                                    value_2269 = value_2268
                                value_2270 = _Cell(value_2269)
                                _stmt_stack[-1].append(value_2270)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2272 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replace", False, False, True, True, False, False, value_2271, "replace", 2.0)
                                        local_t2p_l379_bc5cb47596_2272 = _roots.bind(_Cell(value_2272))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2274 = _roots.keep(local_t2p_l379_bc5cb47596_2272)
                                    value_2275 = value_2274
                                value_2276 = _Cell(value_2275)
                                _stmt_stack[-1].append(value_2276)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2278 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replaceAll", False, False, True, True, False, False, value_2277, "replaceAll", 2.0)
                                        local_t2p_l380_2a14d53fa9_2278 = _roots.bind(_Cell(value_2278))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2280 = _roots.keep(local_t2p_l380_2a14d53fa9_2278)
                                    value_2281 = value_2280
                                value_2282 = _Cell(value_2281)
                                _stmt_stack[-1].append(value_2282)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2284 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("search", False, False, True, True, False, False, value_2283, "search", 1.0)
                                        local_t2p_l381_1f63369ed3_2284 = _roots.bind(_Cell(value_2284))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2286 = _roots.keep(local_t2p_l381_1f63369ed3_2284)
                                    value_2287 = value_2286
                                value_2288 = _Cell(value_2287)
                                _stmt_stack[-1].append(value_2288)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2290 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("slice", False, False, True, True, False, False, value_2289, "slice", 2.0)
                                        local_t2p_l382_eec980ca0d_2290 = _roots.bind(_Cell(value_2290))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2292 = _roots.keep(local_t2p_l382_eec980ca0d_2290)
                                    value_2293 = value_2292
                                value_2294 = _Cell(value_2293)
                                _stmt_stack[-1].append(value_2294)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2296 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("small", False, False, True, True, False, False, value_2295, "small", 0.0)
                                        local_t2p_l383_c3ad26a57c_2296 = _roots.bind(_Cell(value_2296))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2298 = _roots.keep(local_t2p_l383_c3ad26a57c_2296)
                                    value_2299 = value_2298
                                value_2300 = _Cell(value_2299)
                                _stmt_stack[-1].append(value_2300)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2302 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("split", False, False, True, True, False, False, value_2301, "split", 2.0)
                                        local_t2p_l384_0b8bfe78f7_2302 = _roots.bind(_Cell(value_2302))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2304 = _roots.keep(local_t2p_l384_0b8bfe78f7_2302)
                                    value_2305 = value_2304
                                value_2306 = _Cell(value_2305)
                                _stmt_stack[-1].append(value_2306)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2308 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("strike", False, False, True, True, False, False, value_2307, "strike", 0.0)
                                        local_t2p_l385_56d5c46ce1_2308 = _roots.bind(_Cell(value_2308))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2310 = _roots.keep(local_t2p_l385_56d5c46ce1_2308)
                                    value_2311 = value_2310
                                value_2312 = _Cell(value_2311)
                                _stmt_stack[-1].append(value_2312)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2314 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sub", False, False, True, True, False, False, value_2313, "sub", 0.0)
                                        local_t2p_l386_24bcf44e94_2314 = _roots.bind(_Cell(value_2314))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2316 = _roots.keep(local_t2p_l386_24bcf44e94_2314)
                                    value_2317 = value_2316
                                value_2318 = _Cell(value_2317)
                                _stmt_stack[-1].append(value_2318)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2320 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("substr", False, False, True, True, False, False, value_2319, "substr", 2.0)
                                        local_t2p_l387_4172b1a838_2320 = _roots.bind(_Cell(value_2320))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2322 = _roots.keep(local_t2p_l387_4172b1a838_2320)
                                    value_2323 = value_2322
                                value_2324 = _Cell(value_2323)
                                _stmt_stack[-1].append(value_2324)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2326 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("substring", False, False, True, True, False, False, value_2325, "substring", 2.0)
                                        local_t2p_l388_6f31287587_2326 = _roots.bind(_Cell(value_2326))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2328 = _roots.keep(local_t2p_l388_6f31287587_2326)
                                    value_2329 = value_2328
                                value_2330 = _Cell(value_2329)
                                _stmt_stack[-1].append(value_2330)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2332 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sup", False, False, True, True, False, False, value_2331, "sup", 0.0)
                                        local_t2p_l389_3da7494dc8_2332 = _roots.bind(_Cell(value_2332))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2334 = _roots.keep(local_t2p_l389_3da7494dc8_2332)
                                    value_2335 = value_2334
                                value_2336 = _Cell(value_2335)
                                _stmt_stack[-1].append(value_2336)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2338 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("startsWith", False, False, True, True, False, False, value_2337, "startsWith", 1.0)
                                        local_t2p_l390_a7b6cdc305_2338 = _roots.bind(_Cell(value_2338))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2340 = _roots.keep(local_t2p_l390_a7b6cdc305_2338)
                                    value_2341 = value_2340
                                value_2342 = _Cell(value_2341)
                                _stmt_stack[-1].append(value_2342)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2344 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2343, "toString", 0.0)
                                        local_t2p_l391_0a6d4143c5_2344 = _roots.bind(_Cell(value_2344))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2346 = _roots.keep(local_t2p_l391_0a6d4143c5_2344)
                                    value_2347 = value_2346
                                value_2348 = _Cell(value_2347)
                                _stmt_stack[-1].append(value_2348)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2350 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toWellFormed", False, False, True, True, False, False, value_2349, "toWellFormed", 0.0)
                                        local_t2p_l392_0156687b58_2350 = _roots.bind(_Cell(value_2350))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2352 = _roots.keep(local_t2p_l392_0156687b58_2350)
                                    value_2353 = value_2352
                                value_2354 = _Cell(value_2353)
                                _stmt_stack[-1].append(value_2354)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2356 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trim", False, False, True, True, False, False, value_2355, "trim", 0.0)
                                        local_t2p_l393_684f42a4bb_2356 = _roots.bind(_Cell(value_2356))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2358 = _roots.keep(local_t2p_l393_684f42a4bb_2356)
                                    value_2359 = value_2358
                                value_2360 = _Cell(value_2359)
                                _stmt_stack[-1].append(value_2360)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2362 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimStart", False, False, True, True, False, False, value_2361, "trimStart", 0.0)
                                        local_t2p_l394_ee865972b1_2362 = _roots.bind(_Cell(value_2362))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2364 = _roots.keep(local_t2p_l394_ee865972b1_2362)
                                    value_2365 = value_2364
                                value_2366 = _Cell(value_2365)
                                _stmt_stack[-1].append(value_2366)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2368 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimLeft", False, False, True, True, False, False, value_2367, "trimStart", 0.0)
                                        local_t2p_l395_a63f6b0a08_2368 = _roots.bind(_Cell(value_2368))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2370 = _roots.keep(local_t2p_l395_a63f6b0a08_2368)
                                    value_2371 = value_2370
                                value_2372 = _Cell(value_2371)
                                _stmt_stack[-1].append(value_2372)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2374 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimEnd", False, False, True, True, False, False, value_2373, "trimEnd", 0.0)
                                        local_t2p_l396_9ca710b6bd_2374 = _roots.bind(_Cell(value_2374))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2376 = _roots.keep(local_t2p_l396_9ca710b6bd_2374)
                                    value_2377 = value_2376
                                value_2378 = _Cell(value_2377)
                                _stmt_stack[-1].append(value_2378)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2380 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimRight", False, False, True, True, False, False, value_2379, "trimEnd", 0.0)
                                        local_t2p_l397_42544d1d8d_2380 = _roots.bind(_Cell(value_2380))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2382 = _roots.keep(local_t2p_l397_42544d1d8d_2380)
                                    value_2383 = value_2382
                                value_2384 = _Cell(value_2383)
                                _stmt_stack[-1].append(value_2384)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2386 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleLowerCase", False, False, True, True, False, False, value_2385, "toLocaleLowerCase", 0.0)
                                        local_t2p_l398_6356d2a8f4_2386 = _roots.bind(_Cell(value_2386))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2388 = _roots.keep(local_t2p_l398_6356d2a8f4_2386)
                                    value_2389 = value_2388
                                value_2390 = _Cell(value_2389)
                                _stmt_stack[-1].append(value_2390)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2392 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleUpperCase", False, False, True, True, False, False, value_2391, "toLocaleUpperCase", 0.0)
                                        local_t2p_l399_3667e9a70a_2392 = _roots.bind(_Cell(value_2392))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2394 = _roots.keep(local_t2p_l399_3667e9a70a_2392)
                                    value_2395 = value_2394
                                value_2396 = _Cell(value_2395)
                                _stmt_stack[-1].append(value_2396)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2398 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLowerCase", False, False, True, True, False, False, value_2397, "toLowerCase", 0.0)
                                        local_t2p_l400_502dc902b0_2398 = _roots.bind(_Cell(value_2398))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2400 = _roots.keep(local_t2p_l400_502dc902b0_2398)
                                    value_2401 = value_2400
                                value_2402 = _Cell(value_2401)
                                _stmt_stack[-1].append(value_2402)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2404 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toUpperCase", False, False, True, True, False, False, value_2403, "toUpperCase", 0.0)
                                        local_t2p_l401_708029a851_2404 = _roots.bind(_Cell(value_2404))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2406 = _roots.keep(local_t2p_l401_708029a851_2404)
                                    value_2407 = value_2406
                                value_2408 = _Cell(value_2407)
                                _stmt_stack[-1].append(value_2408)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2410 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_2409, "valueOf", 0.0)
                                        local_t2p_l402_f15f260e94_2410 = _roots.bind(_Cell(value_2410))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2412 = _roots.keep(local_t2p_l402_f15f260e94_2410)
                                    value_2413 = value_2412
                                value_2414 = _Cell(value_2413)
                                _stmt_stack[-1].append(value_2414)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2416 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_2415, "[Symbol.iterator]", 0.0)
                                        local_t2p_l403_6b35d8057f_2416 = _roots.bind(_Cell(value_2416))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2418 = _roots.keep(local_t2p_l403_6b35d8057f_2416)
                                    value_2419 = value_2418
                                value_2420 = _Cell(value_2419)
                                _stmt_stack[-1].append(value_2420)
                                value_2421 = _roots.keep(_Vector([value_2108, value_2114, value_2120, value_2126, value_2132, value_2138, value_2144, value_2150, value_2156, value_2162, value_2168, value_2174, value_2180, value_2186, value_2192, value_2198, value_2204, value_2210, value_2216, value_2222, value_2228, value_2234, value_2240, value_2246, value_2252, value_2258, value_2264, value_2270, value_2276, value_2282, value_2288, value_2294, value_2300, value_2306, value_2312, value_2318, value_2324, value_2330, value_2336, value_2342, value_2348, value_2354, value_2360, value_2366, value_2372, value_2378, value_2384, value_2390, value_2396, value_2402, value_2408, value_2414, value_2420], 53))
                                local_t2p_l404_5f22ac6c13_2421 = _roots.bind(_Cell(value_2421))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2423 = _roots.keep(local_t2p_l404_5f22ac6c13_2421)
                            value_2424 = value_2423
                        _roots.operands[0].append(value_2424)
                        return value_2424
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2425 = local_t2p_l32_adacdc6612_0.get()
                value_2426 = value_2425 == "Map.prototype"
                if value_2426:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2428 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2427, "Map", 0.0)
                                        local_t2p_l405_1e5446f27f_2428 = _roots.bind(_Cell(value_2428))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2430 = _roots.keep(local_t2p_l405_1e5446f27f_2428)
                                    value_2431 = value_2430
                                value_2432 = _Cell(value_2431)
                                _stmt_stack[-1].append(value_2432)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2434 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("get", False, False, True, True, False, False, value_2433, "get", 1.0)
                                        local_t2p_l406_d8306e591d_2434 = _roots.bind(_Cell(value_2434))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2436 = _roots.keep(local_t2p_l406_d8306e591d_2434)
                                    value_2437 = value_2436
                                value_2438 = _Cell(value_2437)
                                _stmt_stack[-1].append(value_2438)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2440 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("set", False, False, True, True, False, False, value_2439, "set", 2.0)
                                        local_t2p_l407_abe4c55afc_2440 = _roots.bind(_Cell(value_2440))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2442 = _roots.keep(local_t2p_l407_abe4c55afc_2440)
                                    value_2443 = value_2442
                                value_2444 = _Cell(value_2443)
                                _stmt_stack[-1].append(value_2444)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2446 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2445, "has", 1.0)
                                        local_t2p_l408_0278637f05_2446 = _roots.bind(_Cell(value_2446))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2448 = _roots.keep(local_t2p_l408_0278637f05_2446)
                                    value_2449 = value_2448
                                value_2450 = _Cell(value_2449)
                                _stmt_stack[-1].append(value_2450)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2452 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2451, "delete", 1.0)
                                        local_t2p_l409_9f61996219_2452 = _roots.bind(_Cell(value_2452))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2454 = _roots.keep(local_t2p_l409_9f61996219_2452)
                                    value_2455 = value_2454
                                value_2456 = _Cell(value_2455)
                                _stmt_stack[-1].append(value_2456)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2458 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("clear", False, False, True, True, False, False, value_2457, "clear", 0.0)
                                        local_t2p_l410_988862de5b_2458 = _roots.bind(_Cell(value_2458))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2460 = _roots.keep(local_t2p_l410_988862de5b_2458)
                                    value_2461 = value_2460
                                value_2462 = _Cell(value_2461)
                                _stmt_stack[-1].append(value_2462)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2464 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("entries", False, False, True, True, False, False, value_2463, "entries", 0.0)
                                        local_t2p_l411_d1da75cbbd_2464 = _roots.bind(_Cell(value_2464))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2466 = _roots.keep(local_t2p_l411_d1da75cbbd_2464)
                                    value_2467 = value_2466
                                value_2468 = _Cell(value_2467)
                                _stmt_stack[-1].append(value_2468)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2470 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_2469, "forEach", 1.0)
                                        local_t2p_l412_d6f2a82f83_2470 = _roots.bind(_Cell(value_2470))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2472 = _roots.keep(local_t2p_l412_d6f2a82f83_2470)
                                    value_2473 = value_2472
                                value_2474 = _Cell(value_2473)
                                _stmt_stack[-1].append(value_2474)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2476 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keys", False, False, True, True, False, False, value_2475, "keys", 0.0)
                                        local_t2p_l413_db0194291d_2476 = _roots.bind(_Cell(value_2476))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2478 = _roots.keep(local_t2p_l413_db0194291d_2476)
                                    value_2479 = value_2478
                                value_2480 = _Cell(value_2479)
                                _stmt_stack[-1].append(value_2480)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2482 = -(1.0)
                                        value_2483 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("size", False, False, True, False, True, False, value_2481, "", value_2482)
                                        local_t2p_l414_2e85eb511f_2483 = _roots.bind(_Cell(value_2483))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2485 = _roots.keep(local_t2p_l414_2e85eb511f_2483)
                                    value_2486 = value_2485
                                value_2487 = _Cell(value_2486)
                                _stmt_stack[-1].append(value_2487)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2489 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("values", False, False, True, True, False, False, value_2488, "values", 0.0)
                                        local_t2p_l415_301f0c8f2d_2489 = _roots.bind(_Cell(value_2489))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2491 = _roots.keep(local_t2p_l415_301f0c8f2d_2489)
                                    value_2492 = value_2491
                                value_2493 = _Cell(value_2492)
                                _stmt_stack[-1].append(value_2493)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2495 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOrInsert", False, False, True, True, False, False, value_2494, "getOrInsert", 2.0)
                                        local_t2p_l416_80449e707c_2495 = _roots.bind(_Cell(value_2495))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2497 = _roots.keep(local_t2p_l416_80449e707c_2495)
                                    value_2498 = value_2497
                                value_2499 = _Cell(value_2498)
                                _stmt_stack[-1].append(value_2499)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2501 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOrInsertComputed", False, False, True, True, False, False, value_2500, "getOrInsertComputed", 2.0)
                                        local_t2p_l417_d86c330bbb_2501 = _roots.bind(_Cell(value_2501))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2503 = _roots.keep(local_t2p_l417_d86c330bbb_2501)
                                    value_2504 = value_2503
                                value_2505 = _Cell(value_2504)
                                _stmt_stack[-1].append(value_2505)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2506 = "Map"
                                        value_2507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2506,))
                                        value_2508 = -(1.0)
                                        value_2509 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2507, "", value_2508)
                                        local_t2p_l418_86f5d81ddc_2509 = _roots.bind(_Cell(value_2509))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2511 = _roots.keep(local_t2p_l418_86f5d81ddc_2509)
                                    value_2512 = value_2511
                                value_2513 = _Cell(value_2512)
                                _stmt_stack[-1].append(value_2513)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2515 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_2514, "entries", 0.0)
                                        local_t2p_l419_2e543eb58d_2515 = _roots.bind(_Cell(value_2515))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2517 = _roots.keep(local_t2p_l419_2e543eb58d_2515)
                                    value_2518 = value_2517
                                value_2519 = _Cell(value_2518)
                                _stmt_stack[-1].append(value_2519)
                                value_2520 = _roots.keep(_Vector([value_2432, value_2438, value_2444, value_2450, value_2456, value_2462, value_2468, value_2474, value_2480, value_2487, value_2493, value_2499, value_2505, value_2513, value_2519], 15))
                                local_t2p_l420_2323411c5e_2520 = _roots.bind(_Cell(value_2520))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2522 = _roots.keep(local_t2p_l420_2323411c5e_2520)
                            value_2523 = value_2522
                        _roots.operands[0].append(value_2523)
                        return value_2523
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2524 = local_t2p_l32_adacdc6612_0.get()
                value_2525 = value_2524 == "Set.prototype"
                if value_2525:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2527 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2526, "Set", 0.0)
                                        local_t2p_l421_8683cd7679_2527 = _roots.bind(_Cell(value_2527))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2529 = _roots.keep(local_t2p_l421_8683cd7679_2527)
                                    value_2530 = value_2529
                                value_2531 = _Cell(value_2530)
                                _stmt_stack[-1].append(value_2531)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2532 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2533 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2532, "has", 1.0)
                                        local_t2p_l422_e0d8907585_2533 = _roots.bind(_Cell(value_2533))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2535 = _roots.keep(local_t2p_l422_e0d8907585_2533)
                                    value_2536 = value_2535
                                value_2537 = _Cell(value_2536)
                                _stmt_stack[-1].append(value_2537)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2539 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("add", False, False, True, True, False, False, value_2538, "add", 1.0)
                                        local_t2p_l423_fc274b76e1_2539 = _roots.bind(_Cell(value_2539))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2541 = _roots.keep(local_t2p_l423_fc274b76e1_2539)
                                    value_2542 = value_2541
                                value_2543 = _Cell(value_2542)
                                _stmt_stack[-1].append(value_2543)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2545 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2544, "delete", 1.0)
                                        local_t2p_l424_7b20a309d4_2545 = _roots.bind(_Cell(value_2545))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2547 = _roots.keep(local_t2p_l424_7b20a309d4_2545)
                                    value_2548 = value_2547
                                value_2549 = _Cell(value_2548)
                                _stmt_stack[-1].append(value_2549)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2551 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("difference", False, False, True, True, False, False, value_2550, "difference", 1.0)
                                        local_t2p_l425_ecf64a3b95_2551 = _roots.bind(_Cell(value_2551))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2553 = _roots.keep(local_t2p_l425_ecf64a3b95_2551)
                                    value_2554 = value_2553
                                value_2555 = _Cell(value_2554)
                                _stmt_stack[-1].append(value_2555)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2557 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("clear", False, False, True, True, False, False, value_2556, "clear", 0.0)
                                        local_t2p_l426_7af04a8f4d_2557 = _roots.bind(_Cell(value_2557))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2559 = _roots.keep(local_t2p_l426_7af04a8f4d_2557)
                                    value_2560 = value_2559
                                value_2561 = _Cell(value_2560)
                                _stmt_stack[-1].append(value_2561)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2563 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("entries", False, False, True, True, False, False, value_2562, "entries", 0.0)
                                        local_t2p_l427_7597dba74e_2563 = _roots.bind(_Cell(value_2563))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2565 = _roots.keep(local_t2p_l427_7597dba74e_2563)
                                    value_2566 = value_2565
                                value_2567 = _Cell(value_2566)
                                _stmt_stack[-1].append(value_2567)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2569 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_2568, "forEach", 1.0)
                                        local_t2p_l428_bb839307d8_2569 = _roots.bind(_Cell(value_2569))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2571 = _roots.keep(local_t2p_l428_bb839307d8_2569)
                                    value_2572 = value_2571
                                value_2573 = _Cell(value_2572)
                                _stmt_stack[-1].append(value_2573)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2575 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("intersection", False, False, True, True, False, False, value_2574, "intersection", 1.0)
                                        local_t2p_l429_566fb868c4_2575 = _roots.bind(_Cell(value_2575))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2577 = _roots.keep(local_t2p_l429_566fb868c4_2575)
                                    value_2578 = value_2577
                                value_2579 = _Cell(value_2578)
                                _stmt_stack[-1].append(value_2579)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2581 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isSubsetOf", False, False, True, True, False, False, value_2580, "isSubsetOf", 1.0)
                                        local_t2p_l430_688a88d892_2581 = _roots.bind(_Cell(value_2581))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2583 = _roots.keep(local_t2p_l430_688a88d892_2581)
                                    value_2584 = value_2583
                                value_2585 = _Cell(value_2584)
                                _stmt_stack[-1].append(value_2585)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2587 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isSupersetOf", False, False, True, True, False, False, value_2586, "isSupersetOf", 1.0)
                                        local_t2p_l431_a3c7a6ae7b_2587 = _roots.bind(_Cell(value_2587))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2589 = _roots.keep(local_t2p_l431_a3c7a6ae7b_2587)
                                    value_2590 = value_2589
                                value_2591 = _Cell(value_2590)
                                _stmt_stack[-1].append(value_2591)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2592 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2593 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isDisjointFrom", False, False, True, True, False, False, value_2592, "isDisjointFrom", 1.0)
                                        local_t2p_l432_a407c87dff_2593 = _roots.bind(_Cell(value_2593))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2595 = _roots.keep(local_t2p_l432_a407c87dff_2593)
                                    value_2596 = value_2595
                                value_2597 = _Cell(value_2596)
                                _stmt_stack[-1].append(value_2597)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2599 = -(1.0)
                                        value_2600 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("size", False, False, True, False, True, False, value_2598, "", value_2599)
                                        local_t2p_l433_9754cc4ce1_2600 = _roots.bind(_Cell(value_2600))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2602 = _roots.keep(local_t2p_l433_9754cc4ce1_2600)
                                    value_2603 = value_2602
                                value_2604 = _Cell(value_2603)
                                _stmt_stack[-1].append(value_2604)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2606 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("symmetricDifference", False, False, True, True, False, False, value_2605, "symmetricDifference", 1.0)
                                        local_t2p_l434_82ee72bd7a_2606 = _roots.bind(_Cell(value_2606))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2608 = _roots.keep(local_t2p_l434_82ee72bd7a_2606)
                                    value_2609 = value_2608
                                value_2610 = _Cell(value_2609)
                                _stmt_stack[-1].append(value_2610)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2612 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("union", False, False, True, True, False, False, value_2611, "union", 1.0)
                                        local_t2p_l435_db9aa165d2_2612 = _roots.bind(_Cell(value_2612))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2614 = _roots.keep(local_t2p_l435_db9aa165d2_2612)
                                    value_2615 = value_2614
                                value_2616 = _Cell(value_2615)
                                _stmt_stack[-1].append(value_2616)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2618 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("values", False, False, True, True, False, False, value_2617, "values", 0.0)
                                        local_t2p_l436_f9299e6a57_2618 = _roots.bind(_Cell(value_2618))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2620 = _roots.keep(local_t2p_l436_f9299e6a57_2618)
                                    value_2621 = value_2620
                                value_2622 = _Cell(value_2621)
                                _stmt_stack[-1].append(value_2622)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2624 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keys", False, False, True, True, False, False, value_2623, "values", 0.0)
                                        local_t2p_l437_889804e607_2624 = _roots.bind(_Cell(value_2624))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2626 = _roots.keep(local_t2p_l437_889804e607_2624)
                                    value_2627 = value_2626
                                value_2628 = _Cell(value_2627)
                                _stmt_stack[-1].append(value_2628)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2629 = "Set"
                                        value_2630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2629,))
                                        value_2631 = -(1.0)
                                        value_2632 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2630, "", value_2631)
                                        local_t2p_l438_aa2616c465_2632 = _roots.bind(_Cell(value_2632))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2634 = _roots.keep(local_t2p_l438_aa2616c465_2632)
                                    value_2635 = value_2634
                                value_2636 = _Cell(value_2635)
                                _stmt_stack[-1].append(value_2636)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2638 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_2637, "values", 0.0)
                                        local_t2p_l439_3c123da189_2638 = _roots.bind(_Cell(value_2638))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2640 = _roots.keep(local_t2p_l439_3c123da189_2638)
                                    value_2641 = value_2640
                                value_2642 = _Cell(value_2641)
                                _stmt_stack[-1].append(value_2642)
                                value_2643 = _roots.keep(_Vector([value_2531, value_2537, value_2543, value_2549, value_2555, value_2561, value_2567, value_2573, value_2579, value_2585, value_2591, value_2597, value_2604, value_2610, value_2616, value_2622, value_2628, value_2636, value_2642], 19))
                                local_t2p_l440_8d797c0d3a_2643 = _roots.bind(_Cell(value_2643))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2645 = _roots.keep(local_t2p_l440_8d797c0d3a_2643)
                            value_2646 = value_2645
                        _roots.operands[0].append(value_2646)
                        return value_2646
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2647 = local_t2p_l32_adacdc6612_0.get()
                value_2648 = value_2647 == "WeakMap.prototype"
                if value_2648:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2649 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2650 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2649, "WeakMap", 0.0)
                                        local_t2p_l441_8510a59661_2650 = _roots.bind(_Cell(value_2650))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2652 = _roots.keep(local_t2p_l441_8510a59661_2650)
                                    value_2653 = value_2652
                                value_2654 = _Cell(value_2653)
                                _stmt_stack[-1].append(value_2654)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2656 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2655, "delete", 1.0)
                                        local_t2p_l442_981916214f_2656 = _roots.bind(_Cell(value_2656))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2658 = _roots.keep(local_t2p_l442_981916214f_2656)
                                    value_2659 = value_2658
                                value_2660 = _Cell(value_2659)
                                _stmt_stack[-1].append(value_2660)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2662 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("get", False, False, True, True, False, False, value_2661, "get", 1.0)
                                        local_t2p_l443_7cdff1acde_2662 = _roots.bind(_Cell(value_2662))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2664 = _roots.keep(local_t2p_l443_7cdff1acde_2662)
                                    value_2665 = value_2664
                                value_2666 = _Cell(value_2665)
                                _stmt_stack[-1].append(value_2666)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2668 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("set", False, False, True, True, False, False, value_2667, "set", 2.0)
                                        local_t2p_l444_0c7325cf67_2668 = _roots.bind(_Cell(value_2668))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2670 = _roots.keep(local_t2p_l444_0c7325cf67_2668)
                                    value_2671 = value_2670
                                value_2672 = _Cell(value_2671)
                                _stmt_stack[-1].append(value_2672)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2674 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2673, "has", 1.0)
                                        local_t2p_l445_8af2c7bced_2674 = _roots.bind(_Cell(value_2674))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2676 = _roots.keep(local_t2p_l445_8af2c7bced_2674)
                                    value_2677 = value_2676
                                value_2678 = _Cell(value_2677)
                                _stmt_stack[-1].append(value_2678)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2680 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOrInsert", False, False, True, True, False, False, value_2679, "getOrInsert", 2.0)
                                        local_t2p_l446_a340583acc_2680 = _roots.bind(_Cell(value_2680))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2682 = _roots.keep(local_t2p_l446_a340583acc_2680)
                                    value_2683 = value_2682
                                value_2684 = _Cell(value_2683)
                                _stmt_stack[-1].append(value_2684)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2686 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getOrInsertComputed", False, False, True, True, False, False, value_2685, "getOrInsertComputed", 2.0)
                                        local_t2p_l447_55e12650b7_2686 = _roots.bind(_Cell(value_2686))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2688 = _roots.keep(local_t2p_l447_55e12650b7_2686)
                                    value_2689 = value_2688
                                value_2690 = _Cell(value_2689)
                                _stmt_stack[-1].append(value_2690)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2691 = "WeakMap"
                                        value_2692 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2691,))
                                        value_2693 = -(1.0)
                                        value_2694 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2692, "", value_2693)
                                        local_t2p_l448_5962b1b3fa_2694 = _roots.bind(_Cell(value_2694))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2696 = _roots.keep(local_t2p_l448_5962b1b3fa_2694)
                                    value_2697 = value_2696
                                value_2698 = _Cell(value_2697)
                                _stmt_stack[-1].append(value_2698)
                                value_2699 = _roots.keep(_Vector([value_2654, value_2660, value_2666, value_2672, value_2678, value_2684, value_2690, value_2698], 8))
                                local_t2p_l449_a4336b834a_2699 = _roots.bind(_Cell(value_2699))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2701 = _roots.keep(local_t2p_l449_a4336b834a_2699)
                            value_2702 = value_2701
                        _roots.operands[0].append(value_2702)
                        return value_2702
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2703 = local_t2p_l32_adacdc6612_0.get()
                value_2704 = value_2703 == "WeakSet.prototype"
                if value_2704:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2705 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2706 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2705, "WeakSet", 0.0)
                                        local_t2p_l450_ac16e4845a_2706 = _roots.bind(_Cell(value_2706))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2708 = _roots.keep(local_t2p_l450_ac16e4845a_2706)
                                    value_2709 = value_2708
                                value_2710 = _Cell(value_2709)
                                _stmt_stack[-1].append(value_2710)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2711 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2712 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2711, "delete", 1.0)
                                        local_t2p_l451_be64301109_2712 = _roots.bind(_Cell(value_2712))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2714 = _roots.keep(local_t2p_l451_be64301109_2712)
                                    value_2715 = value_2714
                                value_2716 = _Cell(value_2715)
                                _stmt_stack[-1].append(value_2716)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2717 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2718 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2717, "has", 1.0)
                                        local_t2p_l452_bb5b1c697e_2718 = _roots.bind(_Cell(value_2718))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2720 = _roots.keep(local_t2p_l452_bb5b1c697e_2718)
                                    value_2721 = value_2720
                                value_2722 = _Cell(value_2721)
                                _stmt_stack[-1].append(value_2722)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2724 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("add", False, False, True, True, False, False, value_2723, "add", 1.0)
                                        local_t2p_l453_89415d9cf4_2724 = _roots.bind(_Cell(value_2724))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2726 = _roots.keep(local_t2p_l453_89415d9cf4_2724)
                                    value_2727 = value_2726
                                value_2728 = _Cell(value_2727)
                                _stmt_stack[-1].append(value_2728)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2729 = "WeakSet"
                                        value_2730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2729,))
                                        value_2731 = -(1.0)
                                        value_2732 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2730, "", value_2731)
                                        local_t2p_l454_5c168e2a85_2732 = _roots.bind(_Cell(value_2732))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2734 = _roots.keep(local_t2p_l454_5c168e2a85_2732)
                                    value_2735 = value_2734
                                value_2736 = _Cell(value_2735)
                                _stmt_stack[-1].append(value_2736)
                                value_2737 = _roots.keep(_Vector([value_2710, value_2716, value_2722, value_2728, value_2736], 5))
                                local_t2p_l455_0676711305_2737 = _roots.bind(_Cell(value_2737))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2739 = _roots.keep(local_t2p_l455_0676711305_2737)
                            value_2740 = value_2739
                        _roots.operands[0].append(value_2740)
                        return value_2740
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2741 = local_t2p_l32_adacdc6612_0.get()
                value_2742 = value_2741 == "RegExp.prototype"
                if value_2742:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2743 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2744 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2743, "RegExp", 2.0)
                                        local_t2p_l456_b9221b7e47_2744 = _roots.bind(_Cell(value_2744))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2746 = _roots.keep(local_t2p_l456_b9221b7e47_2744)
                                    value_2747 = value_2746
                                value_2748 = _Cell(value_2747)
                                _stmt_stack[-1].append(value_2748)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2750 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("exec", False, False, True, True, False, False, value_2749, "exec", 1.0)
                                        local_t2p_l457_5c93c63624_2750 = _roots.bind(_Cell(value_2750))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2752 = _roots.keep(local_t2p_l457_5c93c63624_2750)
                                    value_2753 = value_2752
                                value_2754 = _Cell(value_2753)
                                _stmt_stack[-1].append(value_2754)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2756 = -(1.0)
                                        value_2757 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("dotAll", False, False, True, False, True, False, value_2755, "", value_2756)
                                        local_t2p_l458_738c2d6f83_2757 = _roots.bind(_Cell(value_2757))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2759 = _roots.keep(local_t2p_l458_738c2d6f83_2757)
                                    value_2760 = value_2759
                                value_2761 = _Cell(value_2760)
                                _stmt_stack[-1].append(value_2761)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2762 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2763 = -(1.0)
                                        value_2764 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flags", False, False, True, False, True, False, value_2762, "", value_2763)
                                        local_t2p_l459_f025a8fe43_2764 = _roots.bind(_Cell(value_2764))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2766 = _roots.keep(local_t2p_l459_f025a8fe43_2764)
                                    value_2767 = value_2766
                                value_2768 = _Cell(value_2767)
                                _stmt_stack[-1].append(value_2768)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2769 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2770 = -(1.0)
                                        value_2771 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("global", False, False, True, False, True, False, value_2769, "", value_2770)
                                        local_t2p_l460_9b507ad7c4_2771 = _roots.bind(_Cell(value_2771))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2773 = _roots.keep(local_t2p_l460_9b507ad7c4_2771)
                                    value_2774 = value_2773
                                value_2775 = _Cell(value_2774)
                                _stmt_stack[-1].append(value_2775)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2777 = -(1.0)
                                        value_2778 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasIndices", False, False, True, False, True, False, value_2776, "", value_2777)
                                        local_t2p_l461_2459c399db_2778 = _roots.bind(_Cell(value_2778))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2780 = _roots.keep(local_t2p_l461_2459c399db_2778)
                                    value_2781 = value_2780
                                value_2782 = _Cell(value_2781)
                                _stmt_stack[-1].append(value_2782)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2784 = -(1.0)
                                        value_2785 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("ignoreCase", False, False, True, False, True, False, value_2783, "", value_2784)
                                        local_t2p_l462_8dbc4a143e_2785 = _roots.bind(_Cell(value_2785))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2787 = _roots.keep(local_t2p_l462_8dbc4a143e_2785)
                                    value_2788 = value_2787
                                value_2789 = _Cell(value_2788)
                                _stmt_stack[-1].append(value_2789)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2790 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2791 = -(1.0)
                                        value_2792 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("multiline", False, False, True, False, True, False, value_2790, "", value_2791)
                                        local_t2p_l463_04970c883d_2792 = _roots.bind(_Cell(value_2792))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2794 = _roots.keep(local_t2p_l463_04970c883d_2792)
                                    value_2795 = value_2794
                                value_2796 = _Cell(value_2795)
                                _stmt_stack[-1].append(value_2796)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2797 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2798 = -(1.0)
                                        value_2799 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("source", False, False, True, False, True, False, value_2797, "", value_2798)
                                        local_t2p_l464_06b95a23fa_2799 = _roots.bind(_Cell(value_2799))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2801 = _roots.keep(local_t2p_l464_06b95a23fa_2799)
                                    value_2802 = value_2801
                                value_2803 = _Cell(value_2802)
                                _stmt_stack[-1].append(value_2803)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2804 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2805 = -(1.0)
                                        value_2806 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sticky", False, False, True, False, True, False, value_2804, "", value_2805)
                                        local_t2p_l465_674f3ec0aa_2806 = _roots.bind(_Cell(value_2806))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2808 = _roots.keep(local_t2p_l465_674f3ec0aa_2806)
                                    value_2809 = value_2808
                                value_2810 = _Cell(value_2809)
                                _stmt_stack[-1].append(value_2810)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2811 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2812 = -(1.0)
                                        value_2813 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unicode", False, False, True, False, True, False, value_2811, "", value_2812)
                                        local_t2p_l466_b2a921a891_2813 = _roots.bind(_Cell(value_2813))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2815 = _roots.keep(local_t2p_l466_b2a921a891_2813)
                                    value_2816 = value_2815
                                value_2817 = _Cell(value_2816)
                                _stmt_stack[-1].append(value_2817)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2818 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2819 = -(1.0)
                                        value_2820 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unicodeSets", False, False, True, False, True, False, value_2818, "", value_2819)
                                        local_t2p_l467_77efe3b9a4_2820 = _roots.bind(_Cell(value_2820))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2822 = _roots.keep(local_t2p_l467_77efe3b9a4_2820)
                                    value_2823 = value_2822
                                value_2824 = _Cell(value_2823)
                                _stmt_stack[-1].append(value_2824)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2826 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("compile", False, False, True, True, False, False, value_2825, "compile", 2.0)
                                        local_t2p_l468_2160f67ed6_2826 = _roots.bind(_Cell(value_2826))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2828 = _roots.keep(local_t2p_l468_2160f67ed6_2826)
                                    value_2829 = value_2828
                                value_2830 = _Cell(value_2829)
                                _stmt_stack[-1].append(value_2830)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2832 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2831, "toString", 0.0)
                                        local_t2p_l469_aa49a37ac2_2832 = _roots.bind(_Cell(value_2832))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2834 = _roots.keep(local_t2p_l469_aa49a37ac2_2832)
                                    value_2835 = value_2834
                                value_2836 = _Cell(value_2835)
                                _stmt_stack[-1].append(value_2836)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2838 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("test", False, False, True, True, False, False, value_2837, "test", 1.0)
                                        local_t2p_l470_0dc2b312c2_2838 = _roots.bind(_Cell(value_2838))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2840 = _roots.keep(local_t2p_l470_0dc2b312c2_2838)
                                    value_2841 = value_2840
                                value_2842 = _Cell(value_2841)
                                _stmt_stack[-1].append(value_2842)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2843 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2844 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("match", True, False, True, True, False, False, value_2843, "[Symbol.match]", 1.0)
                                        local_t2p_l471_c83676c4ec_2844 = _roots.bind(_Cell(value_2844))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2846 = _roots.keep(local_t2p_l471_c83676c4ec_2844)
                                    value_2847 = value_2846
                                value_2848 = _Cell(value_2847)
                                _stmt_stack[-1].append(value_2848)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2849 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2850 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("matchAll", True, False, True, True, False, False, value_2849, "[Symbol.matchAll]", 1.0)
                                        local_t2p_l472_0e053d156a_2850 = _roots.bind(_Cell(value_2850))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2852 = _roots.keep(local_t2p_l472_0e053d156a_2850)
                                    value_2853 = value_2852
                                value_2854 = _Cell(value_2853)
                                _stmt_stack[-1].append(value_2854)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2856 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replace", True, False, True, True, False, False, value_2855, "[Symbol.replace]", 2.0)
                                        local_t2p_l473_c953517ffb_2856 = _roots.bind(_Cell(value_2856))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2858 = _roots.keep(local_t2p_l473_c953517ffb_2856)
                                    value_2859 = value_2858
                                value_2860 = _Cell(value_2859)
                                _stmt_stack[-1].append(value_2860)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2862 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("search", True, False, True, True, False, False, value_2861, "[Symbol.search]", 1.0)
                                        local_t2p_l474_1c07885d0b_2862 = _roots.bind(_Cell(value_2862))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2864 = _roots.keep(local_t2p_l474_1c07885d0b_2862)
                                    value_2865 = value_2864
                                value_2866 = _Cell(value_2865)
                                _stmt_stack[-1].append(value_2866)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2867 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2868 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("split", True, False, True, True, False, False, value_2867, "[Symbol.split]", 2.0)
                                        local_t2p_l475_7e914a0058_2868 = _roots.bind(_Cell(value_2868))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2870 = _roots.keep(local_t2p_l475_7e914a0058_2868)
                                    value_2871 = value_2870
                                value_2872 = _Cell(value_2871)
                                _stmt_stack[-1].append(value_2872)
                                value_2873 = _roots.keep(_Vector([value_2748, value_2754, value_2761, value_2768, value_2775, value_2782, value_2789, value_2796, value_2803, value_2810, value_2817, value_2824, value_2830, value_2836, value_2842, value_2848, value_2854, value_2860, value_2866, value_2872], 20))
                                local_t2p_l476_ffeb3cef7b_2873 = _roots.bind(_Cell(value_2873))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2875 = _roots.keep(local_t2p_l476_ffeb3cef7b_2873)
                            value_2876 = value_2875
                        _roots.operands[0].append(value_2876)
                        return value_2876
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2877 = local_t2p_l32_adacdc6612_0.get()
                value_2878 = value_2877 == "Promise.prototype"
                if value_2878:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2879 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2880 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2879, "Promise", 1.0)
                                        local_t2p_l477_c38470c0d3_2880 = _roots.bind(_Cell(value_2880))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2882 = _roots.keep(local_t2p_l477_c38470c0d3_2880)
                                    value_2883 = value_2882
                                value_2884 = _Cell(value_2883)
                                _stmt_stack[-1].append(value_2884)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2885 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2886 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("then", False, False, True, True, False, False, value_2885, "then", 2.0)
                                        local_t2p_l478_ae37251f97_2886 = _roots.bind(_Cell(value_2886))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2888 = _roots.keep(local_t2p_l478_ae37251f97_2886)
                                    value_2889 = value_2888
                                value_2890 = _Cell(value_2889)
                                _stmt_stack[-1].append(value_2890)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2892 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("catch", False, False, True, True, False, False, value_2891, "catch", 1.0)
                                        local_t2p_l479_05409d6a8c_2892 = _roots.bind(_Cell(value_2892))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2894 = _roots.keep(local_t2p_l479_05409d6a8c_2892)
                                    value_2895 = value_2894
                                value_2896 = _Cell(value_2895)
                                _stmt_stack[-1].append(value_2896)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2897 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2898 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("finally", False, False, True, True, False, False, value_2897, "finally", 1.0)
                                        local_t2p_l480_3616a0eccc_2898 = _roots.bind(_Cell(value_2898))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2900 = _roots.keep(local_t2p_l480_3616a0eccc_2898)
                                    value_2901 = value_2900
                                value_2902 = _Cell(value_2901)
                                _stmt_stack[-1].append(value_2902)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2903 = "Promise"
                                        value_2904 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2903,))
                                        value_2905 = -(1.0)
                                        value_2906 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2904, "", value_2905)
                                        local_t2p_l481_b96326ab50_2906 = _roots.bind(_Cell(value_2906))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2908 = _roots.keep(local_t2p_l481_b96326ab50_2906)
                                    value_2909 = value_2908
                                value_2910 = _Cell(value_2909)
                                _stmt_stack[-1].append(value_2910)
                                value_2911 = _roots.keep(_Vector([value_2884, value_2890, value_2896, value_2902, value_2910], 5))
                                local_t2p_l482_951451dd01_2911 = _roots.bind(_Cell(value_2911))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2913 = _roots.keep(local_t2p_l482_951451dd01_2911)
                            value_2914 = value_2913
                        _roots.operands[0].append(value_2914)
                        return value_2914
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2915 = local_t2p_l32_adacdc6612_0.get()
                value_2916 = value_2915 == "AggregateError.prototype"
                if value_2916:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2917 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2918 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2917, "AggregateError", 2.0)
                                        local_t2p_l483_22f2ebc3d5_2918 = _roots.bind(_Cell(value_2918))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2920 = _roots.keep(local_t2p_l483_22f2ebc3d5_2918)
                                    value_2921 = value_2920
                                value_2922 = _Cell(value_2921)
                                _stmt_stack[-1].append(value_2922)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2923 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2924 = -(1.0)
                                        value_2925 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_2923, "", value_2924)
                                        local_t2p_l484_6f79ce13b2_2925 = _roots.bind(_Cell(value_2925))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2927 = _roots.keep(local_t2p_l484_6f79ce13b2_2925)
                                    value_2928 = value_2927
                                value_2929 = _Cell(value_2928)
                                _stmt_stack[-1].append(value_2929)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2930 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2931 = -(1.0)
                                        value_2932 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_2930, "", value_2931)
                                        local_t2p_l485_5c45851d91_2932 = _roots.bind(_Cell(value_2932))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2934 = _roots.keep(local_t2p_l485_5c45851d91_2932)
                                    value_2935 = value_2934
                                value_2936 = _Cell(value_2935)
                                _stmt_stack[-1].append(value_2936)
                                value_2937 = _roots.keep(_Vector([value_2922, value_2929, value_2936], 3))
                                local_t2p_l486_cac44bebe9_2937 = _roots.bind(_Cell(value_2937))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2939 = _roots.keep(local_t2p_l486_cac44bebe9_2937)
                            value_2940 = value_2939
                        _roots.operands[0].append(value_2940)
                        return value_2940
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2941 = local_t2p_l32_adacdc6612_0.get()
                value_2942 = value_2941 == "Function.prototype"
                if value_2942:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2943 = 0.0
                                        value_2944 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_2943,))
                                        value_2945 = -(1.0)
                                        value_2946 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_2944, "", value_2945)
                                        local_t2p_l487_b0a398fc1c_2946 = _roots.bind(_Cell(value_2946))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2948 = _roots.keep(local_t2p_l487_b0a398fc1c_2946)
                                    value_2949 = value_2948
                                value_2950 = _Cell(value_2949)
                                _stmt_stack[-1].append(value_2950)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2951 = ""
                                        value_2952 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2951,))
                                        value_2953 = -(1.0)
                                        value_2954 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_2952, "", value_2953)
                                        local_t2p_l488_78b76163f2_2954 = _roots.bind(_Cell(value_2954))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2956 = _roots.keep(local_t2p_l488_78b76163f2_2954)
                                    value_2957 = value_2956
                                value_2958 = _Cell(value_2957)
                                _stmt_stack[-1].append(value_2958)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2959 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2960 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2959, "Function", 1.0)
                                        local_t2p_l489_42336b02b8_2960 = _roots.bind(_Cell(value_2960))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2962 = _roots.keep(local_t2p_l489_42336b02b8_2960)
                                    value_2963 = value_2962
                                value_2964 = _Cell(value_2963)
                                _stmt_stack[-1].append(value_2964)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2965 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2966 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("apply", False, False, True, True, False, False, value_2965, "apply", 2.0)
                                        local_t2p_l490_58e23165ad_2966 = _roots.bind(_Cell(value_2966))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2968 = _roots.keep(local_t2p_l490_58e23165ad_2966)
                                    value_2969 = value_2968
                                value_2970 = _Cell(value_2969)
                                _stmt_stack[-1].append(value_2970)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2971 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2972 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("bind", False, False, True, True, False, False, value_2971, "bind", 1.0)
                                        local_t2p_l491_126243e8fb_2972 = _roots.bind(_Cell(value_2972))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2974 = _roots.keep(local_t2p_l491_126243e8fb_2972)
                                    value_2975 = value_2974
                                value_2976 = _Cell(value_2975)
                                _stmt_stack[-1].append(value_2976)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2977 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2978 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("call", False, False, True, True, False, False, value_2977, "call", 1.0)
                                        local_t2p_l492_e3178678e3_2978 = _roots.bind(_Cell(value_2978))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2980 = _roots.keep(local_t2p_l492_e3178678e3_2978)
                                    value_2981 = value_2980
                                value_2982 = _Cell(value_2981)
                                _stmt_stack[-1].append(value_2982)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2983 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2984 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2983, "toString", 0.0)
                                        local_t2p_l493_fa8f39ed4f_2984 = _roots.bind(_Cell(value_2984))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2986 = _roots.keep(local_t2p_l493_fa8f39ed4f_2984)
                                    value_2987 = value_2986
                                value_2988 = _Cell(value_2987)
                                _stmt_stack[-1].append(value_2988)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2989 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2990 = -(1.0)
                                        value_2991 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("arguments", False, False, True, False, True, False, value_2989, "", value_2990)
                                        local_t2p_l494_ab787e6efb_2991 = _roots.bind(_Cell(value_2991))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2993 = _roots.keep(local_t2p_l494_ab787e6efb_2991)
                                    value_2994 = value_2993
                                value_2995 = _Cell(value_2994)
                                _stmt_stack[-1].append(value_2995)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2996 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_2997 = -(1.0)
                                        value_2998 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("caller", False, False, True, False, True, False, value_2996, "", value_2997)
                                        local_t2p_l495_67f356c5ec_2998 = _roots.bind(_Cell(value_2998))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3000 = _roots.keep(local_t2p_l495_67f356c5ec_2998)
                                    value_3001 = value_3000
                                value_3002 = _Cell(value_3001)
                                _stmt_stack[-1].append(value_3002)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3003 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3004 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasInstance", True, False, False, False, False, False, value_3003, "[Symbol.hasInstance]", 1.0)
                                        local_t2p_l496_5b2a6fdfe1_3004 = _roots.bind(_Cell(value_3004))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3006 = _roots.keep(local_t2p_l496_5b2a6fdfe1_3004)
                                    value_3007 = value_3006
                                value_3008 = _Cell(value_3007)
                                _stmt_stack[-1].append(value_3008)
                                value_3009 = _roots.keep(_Vector([value_2950, value_2958, value_2964, value_2970, value_2976, value_2982, value_2988, value_2995, value_3002, value_3008], 10))
                                local_t2p_l497_ae6655a79d_3009 = _roots.bind(_Cell(value_3009))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3011 = _roots.keep(local_t2p_l497_ae6655a79d_3009)
                            value_3012 = value_3011
                        _roots.operands[0].append(value_3012)
                        return value_3012
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3013 = local_t2p_l32_adacdc6612_0.get()
                value_3014 = value_3013 == "Symbol.prototype"
                if value_3014:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3015 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3016 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3015, "Symbol", 0.0)
                                        local_t2p_l498_469f77a78e_3016 = _roots.bind(_Cell(value_3016))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3018 = _roots.keep(local_t2p_l498_469f77a78e_3016)
                                    value_3019 = value_3018
                                value_3020 = _Cell(value_3019)
                                _stmt_stack[-1].append(value_3020)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3021 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3022 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_3021, "toString", 0.0)
                                        local_t2p_l499_e1383f4d52_3022 = _roots.bind(_Cell(value_3022))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3024 = _roots.keep(local_t2p_l499_e1383f4d52_3022)
                                    value_3025 = value_3024
                                value_3026 = _Cell(value_3025)
                                _stmt_stack[-1].append(value_3026)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3027 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3028 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_3027, "valueOf", 0.0)
                                        local_t2p_l500_93817ce5d7_3028 = _roots.bind(_Cell(value_3028))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3030 = _roots.keep(local_t2p_l500_93817ce5d7_3028)
                                    value_3031 = value_3030
                                value_3032 = _Cell(value_3031)
                                _stmt_stack[-1].append(value_3032)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3033 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3034 = -(1.0)
                                        value_3035 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("description", False, False, True, False, True, False, value_3033, "", value_3034)
                                        local_t2p_l501_1fb8749e80_3035 = _roots.bind(_Cell(value_3035))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3037 = _roots.keep(local_t2p_l501_1fb8749e80_3035)
                                    value_3038 = value_3037
                                value_3039 = _Cell(value_3038)
                                _stmt_stack[-1].append(value_3039)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3040 = "Symbol"
                                        value_3041 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3040,))
                                        value_3042 = -(1.0)
                                        value_3043 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3041, "", value_3042)
                                        local_t2p_l502_99e128b1e4_3043 = _roots.bind(_Cell(value_3043))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3045 = _roots.keep(local_t2p_l502_99e128b1e4_3043)
                                    value_3046 = value_3045
                                value_3047 = _Cell(value_3046)
                                _stmt_stack[-1].append(value_3047)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3048 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3049 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrimitive", True, False, True, False, False, False, value_3048, "[Symbol.toPrimitive]", 1.0)
                                        local_t2p_l503_ed16e6bea3_3049 = _roots.bind(_Cell(value_3049))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3051 = _roots.keep(local_t2p_l503_ed16e6bea3_3049)
                                    value_3052 = value_3051
                                value_3053 = _Cell(value_3052)
                                _stmt_stack[-1].append(value_3053)
                                value_3054 = _roots.keep(_Vector([value_3020, value_3026, value_3032, value_3039, value_3047, value_3053], 6))
                                local_t2p_l504_6040cb87d3_3054 = _roots.bind(_Cell(value_3054))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3056 = _roots.keep(local_t2p_l504_6040cb87d3_3054)
                            value_3057 = value_3056
                        _roots.operands[0].append(value_3057)
                        return value_3057
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3058 = local_t2p_l32_adacdc6612_0.get()
                value_3059 = value_3058 == "Date.prototype"
                if value_3059:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3060 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3061 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3060, "Date", 7.0)
                                        local_t2p_l505_c54c4e8bce_3061 = _roots.bind(_Cell(value_3061))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3063 = _roots.keep(local_t2p_l505_c54c4e8bce_3061)
                                    value_3064 = value_3063
                                value_3065 = _Cell(value_3064)
                                _stmt_stack[-1].append(value_3065)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3066 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3067 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_3066, "toString", 0.0)
                                        local_t2p_l506_edb8dfdf9f_3067 = _roots.bind(_Cell(value_3067))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3069 = _roots.keep(local_t2p_l506_edb8dfdf9f_3067)
                                    value_3070 = value_3069
                                value_3071 = _Cell(value_3070)
                                _stmt_stack[-1].append(value_3071)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3072 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3073 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toDateString", False, False, True, True, False, False, value_3072, "toDateString", 0.0)
                                        local_t2p_l507_974132fc1e_3073 = _roots.bind(_Cell(value_3073))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3075 = _roots.keep(local_t2p_l507_974132fc1e_3073)
                                    value_3076 = value_3075
                                value_3077 = _Cell(value_3076)
                                _stmt_stack[-1].append(value_3077)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3078 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3079 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toTimeString", False, False, True, True, False, False, value_3078, "toTimeString", 0.0)
                                        local_t2p_l508_c00033ee7a_3079 = _roots.bind(_Cell(value_3079))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3081 = _roots.keep(local_t2p_l508_c00033ee7a_3079)
                                    value_3082 = value_3081
                                value_3083 = _Cell(value_3082)
                                _stmt_stack[-1].append(value_3083)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3084 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3085 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toISOString", False, False, True, True, False, False, value_3084, "toISOString", 0.0)
                                        local_t2p_l509_30ff9f5cf5_3085 = _roots.bind(_Cell(value_3085))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3087 = _roots.keep(local_t2p_l509_30ff9f5cf5_3085)
                                    value_3088 = value_3087
                                value_3089 = _Cell(value_3088)
                                _stmt_stack[-1].append(value_3089)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3090 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3091 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toUTCString", False, False, True, True, False, False, value_3090, "toUTCString", 0.0)
                                        local_t2p_l510_f728cb540b_3091 = _roots.bind(_Cell(value_3091))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3093 = _roots.keep(local_t2p_l510_f728cb540b_3091)
                                    value_3094 = value_3093
                                value_3095 = _Cell(value_3094)
                                _stmt_stack[-1].append(value_3095)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3096 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3097 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toGMTString", False, False, True, True, False, False, value_3096, "toUTCString", 0.0)
                                        local_t2p_l511_fda375da5f_3097 = _roots.bind(_Cell(value_3097))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3099 = _roots.keep(local_t2p_l511_fda375da5f_3097)
                                    value_3100 = value_3099
                                value_3101 = _Cell(value_3100)
                                _stmt_stack[-1].append(value_3101)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3103 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getDate", False, False, True, True, False, False, value_3102, "getDate", 0.0)
                                        local_t2p_l512_06d1e42187_3103 = _roots.bind(_Cell(value_3103))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3105 = _roots.keep(local_t2p_l512_06d1e42187_3103)
                                    value_3106 = value_3105
                                value_3107 = _Cell(value_3106)
                                _stmt_stack[-1].append(value_3107)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3109 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setDate", False, False, True, True, False, False, value_3108, "setDate", 1.0)
                                        local_t2p_l513_e75f8ec5d5_3109 = _roots.bind(_Cell(value_3109))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3111 = _roots.keep(local_t2p_l513_e75f8ec5d5_3109)
                                    value_3112 = value_3111
                                value_3113 = _Cell(value_3112)
                                _stmt_stack[-1].append(value_3113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3115 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getDay", False, False, True, True, False, False, value_3114, "getDay", 0.0)
                                        local_t2p_l514_a1b60fd3d9_3115 = _roots.bind(_Cell(value_3115))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3117 = _roots.keep(local_t2p_l514_a1b60fd3d9_3115)
                                    value_3118 = value_3117
                                value_3119 = _Cell(value_3118)
                                _stmt_stack[-1].append(value_3119)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3121 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getFullYear", False, False, True, True, False, False, value_3120, "getFullYear", 0.0)
                                        local_t2p_l515_5a7553e71f_3121 = _roots.bind(_Cell(value_3121))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3123 = _roots.keep(local_t2p_l515_5a7553e71f_3121)
                                    value_3124 = value_3123
                                value_3125 = _Cell(value_3124)
                                _stmt_stack[-1].append(value_3125)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3127 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setFullYear", False, False, True, True, False, False, value_3126, "setFullYear", 3.0)
                                        local_t2p_l516_ae30b01bc5_3127 = _roots.bind(_Cell(value_3127))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3129 = _roots.keep(local_t2p_l516_ae30b01bc5_3127)
                                    value_3130 = value_3129
                                value_3131 = _Cell(value_3130)
                                _stmt_stack[-1].append(value_3131)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3133 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getHours", False, False, True, True, False, False, value_3132, "getHours", 0.0)
                                        local_t2p_l517_0d317d136f_3133 = _roots.bind(_Cell(value_3133))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3135 = _roots.keep(local_t2p_l517_0d317d136f_3133)
                                    value_3136 = value_3135
                                value_3137 = _Cell(value_3136)
                                _stmt_stack[-1].append(value_3137)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3139 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setHours", False, False, True, True, False, False, value_3138, "setHours", 4.0)
                                        local_t2p_l518_0660c091ee_3139 = _roots.bind(_Cell(value_3139))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3141 = _roots.keep(local_t2p_l518_0660c091ee_3139)
                                    value_3142 = value_3141
                                value_3143 = _Cell(value_3142)
                                _stmt_stack[-1].append(value_3143)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3145 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getMilliseconds", False, False, True, True, False, False, value_3144, "getMilliseconds", 0.0)
                                        local_t2p_l519_8cffd8b1b1_3145 = _roots.bind(_Cell(value_3145))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3147 = _roots.keep(local_t2p_l519_8cffd8b1b1_3145)
                                    value_3148 = value_3147
                                value_3149 = _Cell(value_3148)
                                _stmt_stack[-1].append(value_3149)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3151 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setMilliseconds", False, False, True, True, False, False, value_3150, "setMilliseconds", 1.0)
                                        local_t2p_l520_24a0ed1c81_3151 = _roots.bind(_Cell(value_3151))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3153 = _roots.keep(local_t2p_l520_24a0ed1c81_3151)
                                    value_3154 = value_3153
                                value_3155 = _Cell(value_3154)
                                _stmt_stack[-1].append(value_3155)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3157 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getMinutes", False, False, True, True, False, False, value_3156, "getMinutes", 0.0)
                                        local_t2p_l521_fb7dbd9e24_3157 = _roots.bind(_Cell(value_3157))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3159 = _roots.keep(local_t2p_l521_fb7dbd9e24_3157)
                                    value_3160 = value_3159
                                value_3161 = _Cell(value_3160)
                                _stmt_stack[-1].append(value_3161)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3163 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setMinutes", False, False, True, True, False, False, value_3162, "setMinutes", 3.0)
                                        local_t2p_l522_60f1e343f3_3163 = _roots.bind(_Cell(value_3163))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3165 = _roots.keep(local_t2p_l522_60f1e343f3_3163)
                                    value_3166 = value_3165
                                value_3167 = _Cell(value_3166)
                                _stmt_stack[-1].append(value_3167)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3169 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getMonth", False, False, True, True, False, False, value_3168, "getMonth", 0.0)
                                        local_t2p_l523_dc52ff6926_3169 = _roots.bind(_Cell(value_3169))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3171 = _roots.keep(local_t2p_l523_dc52ff6926_3169)
                                    value_3172 = value_3171
                                value_3173 = _Cell(value_3172)
                                _stmt_stack[-1].append(value_3173)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3175 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setMonth", False, False, True, True, False, False, value_3174, "setMonth", 2.0)
                                        local_t2p_l524_fe15ee999e_3175 = _roots.bind(_Cell(value_3175))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3177 = _roots.keep(local_t2p_l524_fe15ee999e_3175)
                                    value_3178 = value_3177
                                value_3179 = _Cell(value_3178)
                                _stmt_stack[-1].append(value_3179)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3181 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getSeconds", False, False, True, True, False, False, value_3180, "getSeconds", 0.0)
                                        local_t2p_l525_a3d70e171d_3181 = _roots.bind(_Cell(value_3181))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3183 = _roots.keep(local_t2p_l525_a3d70e171d_3181)
                                    value_3184 = value_3183
                                value_3185 = _Cell(value_3184)
                                _stmt_stack[-1].append(value_3185)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3187 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setSeconds", False, False, True, True, False, False, value_3186, "setSeconds", 2.0)
                                        local_t2p_l526_573d1a5220_3187 = _roots.bind(_Cell(value_3187))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3189 = _roots.keep(local_t2p_l526_573d1a5220_3187)
                                    value_3190 = value_3189
                                value_3191 = _Cell(value_3190)
                                _stmt_stack[-1].append(value_3191)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3193 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getTime", False, False, True, True, False, False, value_3192, "getTime", 0.0)
                                        local_t2p_l527_e0c5459c24_3193 = _roots.bind(_Cell(value_3193))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3195 = _roots.keep(local_t2p_l527_e0c5459c24_3193)
                                    value_3196 = value_3195
                                value_3197 = _Cell(value_3196)
                                _stmt_stack[-1].append(value_3197)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3199 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setTime", False, False, True, True, False, False, value_3198, "setTime", 1.0)
                                        local_t2p_l528_c499f3437c_3199 = _roots.bind(_Cell(value_3199))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3201 = _roots.keep(local_t2p_l528_c499f3437c_3199)
                                    value_3202 = value_3201
                                value_3203 = _Cell(value_3202)
                                _stmt_stack[-1].append(value_3203)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3205 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getTimezoneOffset", False, False, True, True, False, False, value_3204, "getTimezoneOffset", 0.0)
                                        local_t2p_l529_e1ecbfe862_3205 = _roots.bind(_Cell(value_3205))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3207 = _roots.keep(local_t2p_l529_e1ecbfe862_3205)
                                    value_3208 = value_3207
                                value_3209 = _Cell(value_3208)
                                _stmt_stack[-1].append(value_3209)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3211 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCDate", False, False, True, True, False, False, value_3210, "getUTCDate", 0.0)
                                        local_t2p_l530_ba9203539e_3211 = _roots.bind(_Cell(value_3211))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3213 = _roots.keep(local_t2p_l530_ba9203539e_3211)
                                    value_3214 = value_3213
                                value_3215 = _Cell(value_3214)
                                _stmt_stack[-1].append(value_3215)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3217 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCDate", False, False, True, True, False, False, value_3216, "setUTCDate", 1.0)
                                        local_t2p_l531_fc838e851f_3217 = _roots.bind(_Cell(value_3217))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3219 = _roots.keep(local_t2p_l531_fc838e851f_3217)
                                    value_3220 = value_3219
                                value_3221 = _Cell(value_3220)
                                _stmt_stack[-1].append(value_3221)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3223 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCDay", False, False, True, True, False, False, value_3222, "getUTCDay", 0.0)
                                        local_t2p_l532_691e756ac2_3223 = _roots.bind(_Cell(value_3223))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3225 = _roots.keep(local_t2p_l532_691e756ac2_3223)
                                    value_3226 = value_3225
                                value_3227 = _Cell(value_3226)
                                _stmt_stack[-1].append(value_3227)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3229 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCFullYear", False, False, True, True, False, False, value_3228, "getUTCFullYear", 0.0)
                                        local_t2p_l533_ecda6dd5e5_3229 = _roots.bind(_Cell(value_3229))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3231 = _roots.keep(local_t2p_l533_ecda6dd5e5_3229)
                                    value_3232 = value_3231
                                value_3233 = _Cell(value_3232)
                                _stmt_stack[-1].append(value_3233)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3235 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCFullYear", False, False, True, True, False, False, value_3234, "setUTCFullYear", 3.0)
                                        local_t2p_l534_4bfc2a95c8_3235 = _roots.bind(_Cell(value_3235))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3237 = _roots.keep(local_t2p_l534_4bfc2a95c8_3235)
                                    value_3238 = value_3237
                                value_3239 = _Cell(value_3238)
                                _stmt_stack[-1].append(value_3239)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3241 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCHours", False, False, True, True, False, False, value_3240, "getUTCHours", 0.0)
                                        local_t2p_l535_ce7ac7303c_3241 = _roots.bind(_Cell(value_3241))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3243 = _roots.keep(local_t2p_l535_ce7ac7303c_3241)
                                    value_3244 = value_3243
                                value_3245 = _Cell(value_3244)
                                _stmt_stack[-1].append(value_3245)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3247 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCHours", False, False, True, True, False, False, value_3246, "setUTCHours", 4.0)
                                        local_t2p_l536_9efe786c56_3247 = _roots.bind(_Cell(value_3247))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3249 = _roots.keep(local_t2p_l536_9efe786c56_3247)
                                    value_3250 = value_3249
                                value_3251 = _Cell(value_3250)
                                _stmt_stack[-1].append(value_3251)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3253 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCMilliseconds", False, False, True, True, False, False, value_3252, "getUTCMilliseconds", 0.0)
                                        local_t2p_l537_b6bbef3564_3253 = _roots.bind(_Cell(value_3253))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3255 = _roots.keep(local_t2p_l537_b6bbef3564_3253)
                                    value_3256 = value_3255
                                value_3257 = _Cell(value_3256)
                                _stmt_stack[-1].append(value_3257)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3259 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCMilliseconds", False, False, True, True, False, False, value_3258, "setUTCMilliseconds", 1.0)
                                        local_t2p_l538_5b7157ca52_3259 = _roots.bind(_Cell(value_3259))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3261 = _roots.keep(local_t2p_l538_5b7157ca52_3259)
                                    value_3262 = value_3261
                                value_3263 = _Cell(value_3262)
                                _stmt_stack[-1].append(value_3263)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3265 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCMinutes", False, False, True, True, False, False, value_3264, "getUTCMinutes", 0.0)
                                        local_t2p_l539_8d81df9e6d_3265 = _roots.bind(_Cell(value_3265))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3267 = _roots.keep(local_t2p_l539_8d81df9e6d_3265)
                                    value_3268 = value_3267
                                value_3269 = _Cell(value_3268)
                                _stmt_stack[-1].append(value_3269)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3271 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCMinutes", False, False, True, True, False, False, value_3270, "setUTCMinutes", 3.0)
                                        local_t2p_l540_bee0969299_3271 = _roots.bind(_Cell(value_3271))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3273 = _roots.keep(local_t2p_l540_bee0969299_3271)
                                    value_3274 = value_3273
                                value_3275 = _Cell(value_3274)
                                _stmt_stack[-1].append(value_3275)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3277 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCMonth", False, False, True, True, False, False, value_3276, "getUTCMonth", 0.0)
                                        local_t2p_l541_21c83f85b0_3277 = _roots.bind(_Cell(value_3277))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3279 = _roots.keep(local_t2p_l541_21c83f85b0_3277)
                                    value_3280 = value_3279
                                value_3281 = _Cell(value_3280)
                                _stmt_stack[-1].append(value_3281)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3283 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCMonth", False, False, True, True, False, False, value_3282, "setUTCMonth", 2.0)
                                        local_t2p_l542_38d677de85_3283 = _roots.bind(_Cell(value_3283))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3285 = _roots.keep(local_t2p_l542_38d677de85_3283)
                                    value_3286 = value_3285
                                value_3287 = _Cell(value_3286)
                                _stmt_stack[-1].append(value_3287)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3289 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCSeconds", False, False, True, True, False, False, value_3288, "getUTCSeconds", 0.0)
                                        local_t2p_l543_2f6cc98940_3289 = _roots.bind(_Cell(value_3289))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3291 = _roots.keep(local_t2p_l543_2f6cc98940_3289)
                                    value_3292 = value_3291
                                value_3293 = _Cell(value_3292)
                                _stmt_stack[-1].append(value_3293)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3295 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCSeconds", False, False, True, True, False, False, value_3294, "setUTCSeconds", 2.0)
                                        local_t2p_l544_4bfd037262_3295 = _roots.bind(_Cell(value_3295))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3297 = _roots.keep(local_t2p_l544_4bfd037262_3295)
                                    value_3298 = value_3297
                                value_3299 = _Cell(value_3298)
                                _stmt_stack[-1].append(value_3299)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3301 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_3300, "valueOf", 0.0)
                                        local_t2p_l545_923cc8f8e1_3301 = _roots.bind(_Cell(value_3301))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3303 = _roots.keep(local_t2p_l545_923cc8f8e1_3301)
                                    value_3304 = value_3303
                                value_3305 = _Cell(value_3304)
                                _stmt_stack[-1].append(value_3305)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3307 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getYear", False, False, True, True, False, False, value_3306, "getYear", 0.0)
                                        local_t2p_l546_a6850d7b55_3307 = _roots.bind(_Cell(value_3307))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3309 = _roots.keep(local_t2p_l546_a6850d7b55_3307)
                                    value_3310 = value_3309
                                value_3311 = _Cell(value_3310)
                                _stmt_stack[-1].append(value_3311)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3313 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setYear", False, False, True, True, False, False, value_3312, "setYear", 1.0)
                                        local_t2p_l547_9596fa1b52_3313 = _roots.bind(_Cell(value_3313))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3315 = _roots.keep(local_t2p_l547_9596fa1b52_3313)
                                    value_3316 = value_3315
                                value_3317 = _Cell(value_3316)
                                _stmt_stack[-1].append(value_3317)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3319 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toJSON", False, False, True, True, False, False, value_3318, "toJSON", 1.0)
                                        local_t2p_l548_ea772ff224_3319 = _roots.bind(_Cell(value_3319))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3321 = _roots.keep(local_t2p_l548_ea772ff224_3319)
                                    value_3322 = value_3321
                                value_3323 = _Cell(value_3322)
                                _stmt_stack[-1].append(value_3323)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3325 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_3324, "toLocaleString", 0.0)
                                        local_t2p_l549_ee579b0f4e_3325 = _roots.bind(_Cell(value_3325))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3327 = _roots.keep(local_t2p_l549_ee579b0f4e_3325)
                                    value_3328 = value_3327
                                value_3329 = _Cell(value_3328)
                                _stmt_stack[-1].append(value_3329)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3331 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleDateString", False, False, True, True, False, False, value_3330, "toLocaleDateString", 0.0)
                                        local_t2p_l550_f2642d36b1_3331 = _roots.bind(_Cell(value_3331))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3333 = _roots.keep(local_t2p_l550_f2642d36b1_3331)
                                    value_3334 = value_3333
                                value_3335 = _Cell(value_3334)
                                _stmt_stack[-1].append(value_3335)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3337 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleTimeString", False, False, True, True, False, False, value_3336, "toLocaleTimeString", 0.0)
                                        local_t2p_l551_4aa9d21e64_3337 = _roots.bind(_Cell(value_3337))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3339 = _roots.keep(local_t2p_l551_4aa9d21e64_3337)
                                    value_3340 = value_3339
                                value_3341 = _Cell(value_3340)
                                _stmt_stack[-1].append(value_3341)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3343 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toTemporalInstant", False, False, True, True, False, False, value_3342, "toTemporalInstant", 0.0)
                                        local_t2p_l552_26016538c9_3343 = _roots.bind(_Cell(value_3343))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3345 = _roots.keep(local_t2p_l552_26016538c9_3343)
                                    value_3346 = value_3345
                                value_3347 = _Cell(value_3346)
                                _stmt_stack[-1].append(value_3347)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3349 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrimitive", True, False, True, False, False, False, value_3348, "[Symbol.toPrimitive]", 1.0)
                                        local_t2p_l553_2a47907632_3349 = _roots.bind(_Cell(value_3349))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3351 = _roots.keep(local_t2p_l553_2a47907632_3349)
                                    value_3352 = value_3351
                                value_3353 = _Cell(value_3352)
                                _stmt_stack[-1].append(value_3353)
                                value_3354 = _roots.keep(_Vector([value_3065, value_3071, value_3077, value_3083, value_3089, value_3095, value_3101, value_3107, value_3113, value_3119, value_3125, value_3131, value_3137, value_3143, value_3149, value_3155, value_3161, value_3167, value_3173, value_3179, value_3185, value_3191, value_3197, value_3203, value_3209, value_3215, value_3221, value_3227, value_3233, value_3239, value_3245, value_3251, value_3257, value_3263, value_3269, value_3275, value_3281, value_3287, value_3293, value_3299, value_3305, value_3311, value_3317, value_3323, value_3329, value_3335, value_3341, value_3347, value_3353], 49))
                                local_t2p_l554_0f472eb6b2_3354 = _roots.bind(_Cell(value_3354))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3356 = _roots.keep(local_t2p_l554_0f472eb6b2_3354)
                            value_3357 = value_3356
                        _roots.operands[0].append(value_3357)
                        return value_3357
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3358 = local_t2p_l32_adacdc6612_0.get()
                value_3359 = value_3358 == "Error.prototype"
                if value_3359:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3361 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3360, "Error", 1.0)
                                        local_t2p_l555_dfdcbc3755_3361 = _roots.bind(_Cell(value_3361))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3363 = _roots.keep(local_t2p_l555_dfdcbc3755_3361)
                                    value_3364 = value_3363
                                value_3365 = _Cell(value_3364)
                                _stmt_stack[-1].append(value_3365)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3367 = -(1.0)
                                        value_3368 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3366, "", value_3367)
                                        local_t2p_l556_15b400df29_3368 = _roots.bind(_Cell(value_3368))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3370 = _roots.keep(local_t2p_l556_15b400df29_3368)
                                    value_3371 = value_3370
                                value_3372 = _Cell(value_3371)
                                _stmt_stack[-1].append(value_3372)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3374 = -(1.0)
                                        value_3375 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3373, "", value_3374)
                                        local_t2p_l557_e2803761bd_3375 = _roots.bind(_Cell(value_3375))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3377 = _roots.keep(local_t2p_l557_e2803761bd_3375)
                                    value_3378 = value_3377
                                value_3379 = _Cell(value_3378)
                                _stmt_stack[-1].append(value_3379)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3381 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_3380, "toString", 0.0)
                                        local_t2p_l558_a50ee4c0e6_3381 = _roots.bind(_Cell(value_3381))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3383 = _roots.keep(local_t2p_l558_a50ee4c0e6_3381)
                                    value_3384 = value_3383
                                value_3385 = _Cell(value_3384)
                                _stmt_stack[-1].append(value_3385)
                                value_3386 = _roots.keep(_Vector([value_3365, value_3372, value_3379, value_3385], 4))
                                local_t2p_l559_2c535902bc_3386 = _roots.bind(_Cell(value_3386))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3388 = _roots.keep(local_t2p_l559_2c535902bc_3386)
                            value_3389 = value_3388
                        _roots.operands[0].append(value_3389)
                        return value_3389
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3390 = local_t2p_l32_adacdc6612_0.get()
                value_3391 = value_3390 == "TypeError.prototype"
                if value_3391:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3393 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3392, "TypeError", 1.0)
                                        local_t2p_l560_5d6fc149fa_3393 = _roots.bind(_Cell(value_3393))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3395 = _roots.keep(local_t2p_l560_5d6fc149fa_3393)
                                    value_3396 = value_3395
                                value_3397 = _Cell(value_3396)
                                _stmt_stack[-1].append(value_3397)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3399 = -(1.0)
                                        value_3400 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3398, "", value_3399)
                                        local_t2p_l561_b018810c9d_3400 = _roots.bind(_Cell(value_3400))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3402 = _roots.keep(local_t2p_l561_b018810c9d_3400)
                                    value_3403 = value_3402
                                value_3404 = _Cell(value_3403)
                                _stmt_stack[-1].append(value_3404)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3406 = -(1.0)
                                        value_3407 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3405, "", value_3406)
                                        local_t2p_l562_5ff29ab6b7_3407 = _roots.bind(_Cell(value_3407))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3409 = _roots.keep(local_t2p_l562_5ff29ab6b7_3407)
                                    value_3410 = value_3409
                                value_3411 = _Cell(value_3410)
                                _stmt_stack[-1].append(value_3411)
                                value_3412 = _roots.keep(_Vector([value_3397, value_3404, value_3411], 3))
                                local_t2p_l563_4270d02cdb_3412 = _roots.bind(_Cell(value_3412))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3414 = _roots.keep(local_t2p_l563_4270d02cdb_3412)
                            value_3415 = value_3414
                        _roots.operands[0].append(value_3415)
                        return value_3415
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3416 = local_t2p_l32_adacdc6612_0.get()
                value_3417 = value_3416 == "RangeError.prototype"
                if value_3417:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3419 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3418, "RangeError", 1.0)
                                        local_t2p_l564_efa1141083_3419 = _roots.bind(_Cell(value_3419))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3421 = _roots.keep(local_t2p_l564_efa1141083_3419)
                                    value_3422 = value_3421
                                value_3423 = _Cell(value_3422)
                                _stmt_stack[-1].append(value_3423)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3425 = -(1.0)
                                        value_3426 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3424, "", value_3425)
                                        local_t2p_l565_579a05e406_3426 = _roots.bind(_Cell(value_3426))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3428 = _roots.keep(local_t2p_l565_579a05e406_3426)
                                    value_3429 = value_3428
                                value_3430 = _Cell(value_3429)
                                _stmt_stack[-1].append(value_3430)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3432 = -(1.0)
                                        value_3433 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3431, "", value_3432)
                                        local_t2p_l566_9f1d9cc683_3433 = _roots.bind(_Cell(value_3433))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3435 = _roots.keep(local_t2p_l566_9f1d9cc683_3433)
                                    value_3436 = value_3435
                                value_3437 = _Cell(value_3436)
                                _stmt_stack[-1].append(value_3437)
                                value_3438 = _roots.keep(_Vector([value_3423, value_3430, value_3437], 3))
                                local_t2p_l567_87123bd059_3438 = _roots.bind(_Cell(value_3438))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3440 = _roots.keep(local_t2p_l567_87123bd059_3438)
                            value_3441 = value_3440
                        _roots.operands[0].append(value_3441)
                        return value_3441
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3442 = local_t2p_l32_adacdc6612_0.get()
                value_3443 = value_3442 == "SyntaxError.prototype"
                if value_3443:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3445 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3444, "SyntaxError", 1.0)
                                        local_t2p_l568_4d938ee070_3445 = _roots.bind(_Cell(value_3445))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3447 = _roots.keep(local_t2p_l568_4d938ee070_3445)
                                    value_3448 = value_3447
                                value_3449 = _Cell(value_3448)
                                _stmt_stack[-1].append(value_3449)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3451 = -(1.0)
                                        value_3452 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3450, "", value_3451)
                                        local_t2p_l569_e4066fede4_3452 = _roots.bind(_Cell(value_3452))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3454 = _roots.keep(local_t2p_l569_e4066fede4_3452)
                                    value_3455 = value_3454
                                value_3456 = _Cell(value_3455)
                                _stmt_stack[-1].append(value_3456)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3458 = -(1.0)
                                        value_3459 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3457, "", value_3458)
                                        local_t2p_l570_031a6232cd_3459 = _roots.bind(_Cell(value_3459))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3461 = _roots.keep(local_t2p_l570_031a6232cd_3459)
                                    value_3462 = value_3461
                                value_3463 = _Cell(value_3462)
                                _stmt_stack[-1].append(value_3463)
                                value_3464 = _roots.keep(_Vector([value_3449, value_3456, value_3463], 3))
                                local_t2p_l571_1d9b267f7c_3464 = _roots.bind(_Cell(value_3464))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3466 = _roots.keep(local_t2p_l571_1d9b267f7c_3464)
                            value_3467 = value_3466
                        _roots.operands[0].append(value_3467)
                        return value_3467
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3468 = local_t2p_l32_adacdc6612_0.get()
                value_3469 = value_3468 == "ReferenceError.prototype"
                if value_3469:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3471 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3470, "ReferenceError", 1.0)
                                        local_t2p_l572_9c6a68fa26_3471 = _roots.bind(_Cell(value_3471))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3473 = _roots.keep(local_t2p_l572_9c6a68fa26_3471)
                                    value_3474 = value_3473
                                value_3475 = _Cell(value_3474)
                                _stmt_stack[-1].append(value_3475)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3477 = -(1.0)
                                        value_3478 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3476, "", value_3477)
                                        local_t2p_l573_faea95a5e7_3478 = _roots.bind(_Cell(value_3478))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3480 = _roots.keep(local_t2p_l573_faea95a5e7_3478)
                                    value_3481 = value_3480
                                value_3482 = _Cell(value_3481)
                                _stmt_stack[-1].append(value_3482)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3484 = -(1.0)
                                        value_3485 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3483, "", value_3484)
                                        local_t2p_l574_0796ad2be3_3485 = _roots.bind(_Cell(value_3485))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3487 = _roots.keep(local_t2p_l574_0796ad2be3_3485)
                                    value_3488 = value_3487
                                value_3489 = _Cell(value_3488)
                                _stmt_stack[-1].append(value_3489)
                                value_3490 = _roots.keep(_Vector([value_3475, value_3482, value_3489], 3))
                                local_t2p_l575_47f4bb310b_3490 = _roots.bind(_Cell(value_3490))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3492 = _roots.keep(local_t2p_l575_47f4bb310b_3490)
                            value_3493 = value_3492
                        _roots.operands[0].append(value_3493)
                        return value_3493
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3494 = local_t2p_l32_adacdc6612_0.get()
                value_3495 = value_3494 == "URIError.prototype"
                if value_3495:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3497 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3496, "URIError", 1.0)
                                        local_t2p_l576_40d0b7954d_3497 = _roots.bind(_Cell(value_3497))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3499 = _roots.keep(local_t2p_l576_40d0b7954d_3497)
                                    value_3500 = value_3499
                                value_3501 = _Cell(value_3500)
                                _stmt_stack[-1].append(value_3501)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3502 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3503 = -(1.0)
                                        value_3504 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3502, "", value_3503)
                                        local_t2p_l577_ad277bd12b_3504 = _roots.bind(_Cell(value_3504))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3506 = _roots.keep(local_t2p_l577_ad277bd12b_3504)
                                    value_3507 = value_3506
                                value_3508 = _Cell(value_3507)
                                _stmt_stack[-1].append(value_3508)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3510 = -(1.0)
                                        value_3511 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3509, "", value_3510)
                                        local_t2p_l578_3cf192e1e4_3511 = _roots.bind(_Cell(value_3511))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3513 = _roots.keep(local_t2p_l578_3cf192e1e4_3511)
                                    value_3514 = value_3513
                                value_3515 = _Cell(value_3514)
                                _stmt_stack[-1].append(value_3515)
                                value_3516 = _roots.keep(_Vector([value_3501, value_3508, value_3515], 3))
                                local_t2p_l579_5663c96628_3516 = _roots.bind(_Cell(value_3516))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3518 = _roots.keep(local_t2p_l579_5663c96628_3516)
                            value_3519 = value_3518
                        _roots.operands[0].append(value_3519)
                        return value_3519
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3520 = local_t2p_l32_adacdc6612_0.get()
                value_3521 = value_3520 == "Boolean.prototype"
                if value_3521:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3523 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3522, "Boolean", 1.0)
                                        local_t2p_l580_2e3b90f1e5_3523 = _roots.bind(_Cell(value_3523))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3525 = _roots.keep(local_t2p_l580_2e3b90f1e5_3523)
                                    value_3526 = value_3525
                                value_3527 = _Cell(value_3526)
                                _stmt_stack[-1].append(value_3527)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3529 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_3528, "toString", 0.0)
                                        local_t2p_l581_a21ccbd132_3529 = _roots.bind(_Cell(value_3529))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3531 = _roots.keep(local_t2p_l581_a21ccbd132_3529)
                                    value_3532 = value_3531
                                value_3533 = _Cell(value_3532)
                                _stmt_stack[-1].append(value_3533)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3535 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_3534, "valueOf", 0.0)
                                        local_t2p_l582_9d7e92cd4c_3535 = _roots.bind(_Cell(value_3535))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3537 = _roots.keep(local_t2p_l582_9d7e92cd4c_3535)
                                    value_3538 = value_3537
                                value_3539 = _Cell(value_3538)
                                _stmt_stack[-1].append(value_3539)
                                value_3540 = _roots.keep(_Vector([value_3527, value_3533, value_3539], 3))
                                local_t2p_l583_86a49d153c_3540 = _roots.bind(_Cell(value_3540))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3542 = _roots.keep(local_t2p_l583_86a49d153c_3540)
                            value_3543 = value_3542
                        _roots.operands[0].append(value_3543)
                        return value_3543
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3544 = local_t2p_l32_adacdc6612_0.get()
                value_3545 = value_3544 == "Error.instance"
                if value_3545:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3547 = -(1.0)
                                        value_3548 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("stack", False, False, True, False, True, False, value_3546, "", value_3547)
                                        local_t2p_l584_57f02854f9_3548 = _roots.bind(_Cell(value_3548))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3550 = _roots.keep(local_t2p_l584_57f02854f9_3548)
                                    value_3551 = value_3550
                                value_3552 = _Cell(value_3551)
                                _stmt_stack[-1].append(value_3552)
                                value_3553 = _roots.keep(_Vector([value_3552], 1))
                                local_t2p_l585_ac66cdd81c_3553 = _roots.bind(_Cell(value_3553))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3555 = _roots.keep(local_t2p_l585_ac66cdd81c_3553)
                            value_3556 = value_3555
                        _roots.operands[0].append(value_3556)
                        return value_3556
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3557 = local_t2p_l32_adacdc6612_0.get()
                value_3558 = value_3557 == "ArrayIterator.prototype"
                if value_3558:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3560 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3559, "next", 0.0)
                                        local_t2p_l586_d888c7611e_3560 = _roots.bind(_Cell(value_3560))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3562 = _roots.keep(local_t2p_l586_d888c7611e_3560)
                                    value_3563 = value_3562
                                value_3564 = _Cell(value_3563)
                                _stmt_stack[-1].append(value_3564)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3565 = "Array Iterator"
                                        value_3566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3565,))
                                        value_3567 = -(1.0)
                                        value_3568 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3566, "", value_3567)
                                        local_t2p_l587_ef53ba7415_3568 = _roots.bind(_Cell(value_3568))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3570 = _roots.keep(local_t2p_l587_ef53ba7415_3568)
                                    value_3571 = value_3570
                                value_3572 = _Cell(value_3571)
                                _stmt_stack[-1].append(value_3572)
                                value_3573 = _roots.keep(_Vector([value_3564, value_3572], 2))
                                local_t2p_l588_bc059e6636_3573 = _roots.bind(_Cell(value_3573))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3575 = _roots.keep(local_t2p_l588_bc059e6636_3573)
                            value_3576 = value_3575
                        _roots.operands[0].append(value_3576)
                        return value_3576
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3577 = local_t2p_l32_adacdc6612_0.get()
                value_3578 = value_3577 == "StringIterator.prototype"
                if value_3578:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3580 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3579, "next", 0.0)
                                        local_t2p_l589_4a5b73129b_3580 = _roots.bind(_Cell(value_3580))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3582 = _roots.keep(local_t2p_l589_4a5b73129b_3580)
                                    value_3583 = value_3582
                                value_3584 = _Cell(value_3583)
                                _stmt_stack[-1].append(value_3584)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3585 = "String Iterator"
                                        value_3586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3585,))
                                        value_3587 = -(1.0)
                                        value_3588 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3586, "", value_3587)
                                        local_t2p_l590_c8a82b8591_3588 = _roots.bind(_Cell(value_3588))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3590 = _roots.keep(local_t2p_l590_c8a82b8591_3588)
                                    value_3591 = value_3590
                                value_3592 = _Cell(value_3591)
                                _stmt_stack[-1].append(value_3592)
                                value_3593 = _roots.keep(_Vector([value_3584, value_3592], 2))
                                local_t2p_l591_f4ccb114d8_3593 = _roots.bind(_Cell(value_3593))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3595 = _roots.keep(local_t2p_l591_f4ccb114d8_3593)
                            value_3596 = value_3595
                        _roots.operands[0].append(value_3596)
                        return value_3596
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3597 = local_t2p_l32_adacdc6612_0.get()
                value_3598 = value_3597 == "MapIterator.prototype"
                if value_3598:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3600 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3599, "next", 0.0)
                                        local_t2p_l592_8741627745_3600 = _roots.bind(_Cell(value_3600))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3602 = _roots.keep(local_t2p_l592_8741627745_3600)
                                    value_3603 = value_3602
                                value_3604 = _Cell(value_3603)
                                _stmt_stack[-1].append(value_3604)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3605 = "Map Iterator"
                                        value_3606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3605,))
                                        value_3607 = -(1.0)
                                        value_3608 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3606, "", value_3607)
                                        local_t2p_l593_49880a0aff_3608 = _roots.bind(_Cell(value_3608))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3610 = _roots.keep(local_t2p_l593_49880a0aff_3608)
                                    value_3611 = value_3610
                                value_3612 = _Cell(value_3611)
                                _stmt_stack[-1].append(value_3612)
                                value_3613 = _roots.keep(_Vector([value_3604, value_3612], 2))
                                local_t2p_l594_2eb9e74e20_3613 = _roots.bind(_Cell(value_3613))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3615 = _roots.keep(local_t2p_l594_2eb9e74e20_3613)
                            value_3616 = value_3615
                        _roots.operands[0].append(value_3616)
                        return value_3616
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3617 = local_t2p_l32_adacdc6612_0.get()
                value_3618 = value_3617 == "SetIterator.prototype"
                if value_3618:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3620 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3619, "next", 0.0)
                                        local_t2p_l595_702cd2a90c_3620 = _roots.bind(_Cell(value_3620))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3622 = _roots.keep(local_t2p_l595_702cd2a90c_3620)
                                    value_3623 = value_3622
                                value_3624 = _Cell(value_3623)
                                _stmt_stack[-1].append(value_3624)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3625 = "Set Iterator"
                                        value_3626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3625,))
                                        value_3627 = -(1.0)
                                        value_3628 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3626, "", value_3627)
                                        local_t2p_l596_a29b823e1a_3628 = _roots.bind(_Cell(value_3628))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3630 = _roots.keep(local_t2p_l596_a29b823e1a_3628)
                                    value_3631 = value_3630
                                value_3632 = _Cell(value_3631)
                                _stmt_stack[-1].append(value_3632)
                                value_3633 = _roots.keep(_Vector([value_3624, value_3632], 2))
                                local_t2p_l597_1c17ea01e4_3633 = _roots.bind(_Cell(value_3633))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3635 = _roots.keep(local_t2p_l597_1c17ea01e4_3633)
                            value_3636 = value_3635
                        _roots.operands[0].append(value_3636)
                        return value_3636
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3637 = local_t2p_l32_adacdc6612_0.get()
                value_3638 = value_3637 == "Iterator.prototype"
                if value_3638:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3640 = -(1.0)
                                        value_3641 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, True, False, value_3639, "", value_3640)
                                        local_t2p_l598_9c43c683aa_3641 = _roots.bind(_Cell(value_3641))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3643 = _roots.keep(local_t2p_l598_9c43c683aa_3641)
                                    value_3644 = value_3643
                                value_3645 = _Cell(value_3644)
                                _stmt_stack[-1].append(value_3645)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3647 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reduce", False, False, True, True, False, False, value_3646, "reduce", 1.0)
                                        local_t2p_l599_5709d435a3_3647 = _roots.bind(_Cell(value_3647))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3649 = _roots.keep(local_t2p_l599_5709d435a3_3647)
                                    value_3650 = value_3649
                                value_3651 = _Cell(value_3650)
                                _stmt_stack[-1].append(value_3651)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3653 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toArray", False, False, True, True, False, False, value_3652, "toArray", 0.0)
                                        local_t2p_l600_fe6a3b0fe8_3653 = _roots.bind(_Cell(value_3653))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3655 = _roots.keep(local_t2p_l600_fe6a3b0fe8_3653)
                                    value_3656 = value_3655
                                value_3657 = _Cell(value_3656)
                                _stmt_stack[-1].append(value_3657)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3659 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_3658, "forEach", 1.0)
                                        local_t2p_l601_17bd24895f_3659 = _roots.bind(_Cell(value_3659))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3661 = _roots.keep(local_t2p_l601_17bd24895f_3659)
                                    value_3662 = value_3661
                                value_3663 = _Cell(value_3662)
                                _stmt_stack[-1].append(value_3663)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3664 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3665 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("some", False, False, True, True, False, False, value_3664, "some", 1.0)
                                        local_t2p_l602_35ad8f350d_3665 = _roots.bind(_Cell(value_3665))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3667 = _roots.keep(local_t2p_l602_35ad8f350d_3665)
                                    value_3668 = value_3667
                                value_3669 = _Cell(value_3668)
                                _stmt_stack[-1].append(value_3669)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3671 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("every", False, False, True, True, False, False, value_3670, "every", 1.0)
                                        local_t2p_l603_659002e41b_3671 = _roots.bind(_Cell(value_3671))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3673 = _roots.keep(local_t2p_l603_659002e41b_3671)
                                    value_3674 = value_3673
                                value_3675 = _Cell(value_3674)
                                _stmt_stack[-1].append(value_3675)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3677 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("find", False, False, True, True, False, False, value_3676, "find", 1.0)
                                        local_t2p_l604_5c73495b6a_3677 = _roots.bind(_Cell(value_3677))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3679 = _roots.keep(local_t2p_l604_5c73495b6a_3677)
                                    value_3680 = value_3679
                                value_3681 = _Cell(value_3680)
                                _stmt_stack[-1].append(value_3681)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3683 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("map", False, False, True, True, False, False, value_3682, "map", 1.0)
                                        local_t2p_l605_f3210bc4db_3683 = _roots.bind(_Cell(value_3683))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3685 = _roots.keep(local_t2p_l605_f3210bc4db_3683)
                                    value_3686 = value_3685
                                value_3687 = _Cell(value_3686)
                                _stmt_stack[-1].append(value_3687)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3689 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("filter", False, False, True, True, False, False, value_3688, "filter", 1.0)
                                        local_t2p_l606_548bfca67e_3689 = _roots.bind(_Cell(value_3689))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3691 = _roots.keep(local_t2p_l606_548bfca67e_3689)
                                    value_3692 = value_3691
                                value_3693 = _Cell(value_3692)
                                _stmt_stack[-1].append(value_3693)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3695 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("take", False, False, True, True, False, False, value_3694, "take", 1.0)
                                        local_t2p_l607_d1388aeabe_3695 = _roots.bind(_Cell(value_3695))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3697 = _roots.keep(local_t2p_l607_d1388aeabe_3695)
                                    value_3698 = value_3697
                                value_3699 = _Cell(value_3698)
                                _stmt_stack[-1].append(value_3699)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3701 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("drop", False, False, True, True, False, False, value_3700, "drop", 1.0)
                                        local_t2p_l608_0813a5c274_3701 = _roots.bind(_Cell(value_3701))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3703 = _roots.keep(local_t2p_l608_0813a5c274_3701)
                                    value_3704 = value_3703
                                value_3705 = _Cell(value_3704)
                                _stmt_stack[-1].append(value_3705)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3707 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flatMap", False, False, True, True, False, False, value_3706, "flatMap", 1.0)
                                        local_t2p_l609_8eb6f84026_3707 = _roots.bind(_Cell(value_3707))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3709 = _roots.keep(local_t2p_l609_8eb6f84026_3707)
                                    value_3710 = value_3709
                                value_3711 = _Cell(value_3710)
                                _stmt_stack[-1].append(value_3711)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3712 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3713 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_3712, "[Symbol.iterator]", 0.0)
                                        local_t2p_l610_8fcb7e5587_3713 = _roots.bind(_Cell(value_3713))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3715 = _roots.keep(local_t2p_l610_8fcb7e5587_3713)
                                    value_3716 = value_3715
                                value_3717 = _Cell(value_3716)
                                _stmt_stack[-1].append(value_3717)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3718 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3719 = -(1.0)
                                        value_3720 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, True, False, value_3718, "", value_3719)
                                        local_t2p_l611_023b6f0a0f_3720 = _roots.bind(_Cell(value_3720))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3722 = _roots.keep(local_t2p_l611_023b6f0a0f_3720)
                                    value_3723 = value_3722
                                value_3724 = _Cell(value_3723)
                                _stmt_stack[-1].append(value_3724)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3725 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3726 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("dispose", True, False, True, True, False, False, value_3725, "[Symbol.dispose]", 0.0)
                                        local_t2p_l612_762577214f_3726 = _roots.bind(_Cell(value_3726))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3728 = _roots.keep(local_t2p_l612_762577214f_3726)
                                    value_3729 = value_3728
                                value_3730 = _Cell(value_3729)
                                _stmt_stack[-1].append(value_3730)
                                value_3731 = _roots.keep(_Vector([value_3645, value_3651, value_3657, value_3663, value_3669, value_3675, value_3681, value_3687, value_3693, value_3699, value_3705, value_3711, value_3717, value_3724, value_3730], 15))
                                local_t2p_l613_d8b1291d46_3731 = _roots.bind(_Cell(value_3731))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3733 = _roots.keep(local_t2p_l613_d8b1291d46_3731)
                            value_3734 = value_3733
                        _roots.operands[0].append(value_3734)
                        return value_3734
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3735 = local_t2p_l32_adacdc6612_0.get()
                value_3736 = value_3735 == "AsyncFunction.prototype"
                if value_3736:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3737 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3738 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3737, "AsyncFunction", 1.0)
                                        local_t2p_l614_a15f3c9119_3738 = _roots.bind(_Cell(value_3738))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3740 = _roots.keep(local_t2p_l614_a15f3c9119_3738)
                                    value_3741 = value_3740
                                value_3742 = _Cell(value_3741)
                                _stmt_stack[-1].append(value_3742)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3743 = "AsyncFunction"
                                        value_3744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3743,))
                                        value_3745 = -(1.0)
                                        value_3746 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3744, "", value_3745)
                                        local_t2p_l615_35d3ad9da5_3746 = _roots.bind(_Cell(value_3746))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3748 = _roots.keep(local_t2p_l615_35d3ad9da5_3746)
                                    value_3749 = value_3748
                                value_3750 = _Cell(value_3749)
                                _stmt_stack[-1].append(value_3750)
                                value_3751 = _roots.keep(_Vector([value_3742, value_3750], 2))
                                local_t2p_l616_95e6760c10_3751 = _roots.bind(_Cell(value_3751))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3753 = _roots.keep(local_t2p_l616_95e6760c10_3751)
                            value_3754 = value_3753
                        _roots.operands[0].append(value_3754)
                        return value_3754
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3755 = local_t2p_l32_adacdc6612_0.get()
                value_3756 = value_3755 == "RegExpStringIterator.prototype"
                if value_3756:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3757 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3758 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3757, "next", 0.0)
                                        local_t2p_l617_d121c3d9aa_3758 = _roots.bind(_Cell(value_3758))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3760 = _roots.keep(local_t2p_l617_d121c3d9aa_3758)
                                    value_3761 = value_3760
                                value_3762 = _Cell(value_3761)
                                _stmt_stack[-1].append(value_3762)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3763 = "RegExp String Iterator"
                                        value_3764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3763,))
                                        value_3765 = -(1.0)
                                        value_3766 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3764, "", value_3765)
                                        local_t2p_l618_d76d2823e2_3766 = _roots.bind(_Cell(value_3766))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3768 = _roots.keep(local_t2p_l618_d76d2823e2_3766)
                                    value_3769 = value_3768
                                value_3770 = _Cell(value_3769)
                                _stmt_stack[-1].append(value_3770)
                                value_3771 = _roots.keep(_Vector([value_3762, value_3770], 2))
                                local_t2p_l619_1075a75d17_3771 = _roots.bind(_Cell(value_3771))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3773 = _roots.keep(local_t2p_l619_1075a75d17_3771)
                            value_3774 = value_3773
                        _roots.operands[0].append(value_3774)
                        return value_3774
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3775 = local_t2p_l32_adacdc6612_0.get()
                value_3776 = value_3775 == "GeneratorFunction.instance"
                if value_3776:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3777 = 0.0
                                        value_3778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3777,))
                                        value_3779 = -(1.0)
                                        value_3780 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_3778, "", value_3779)
                                        local_t2p_l620_e3a4465859_3780 = _roots.bind(_Cell(value_3780))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3782 = _roots.keep(local_t2p_l620_e3a4465859_3780)
                                    value_3783 = value_3782
                                value_3784 = _Cell(value_3783)
                                _stmt_stack[-1].append(value_3784)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3785 = ""
                                        value_3786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3785,))
                                        value_3787 = -(1.0)
                                        value_3788 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_3786, "", value_3787)
                                        local_t2p_l621_978a7447ec_3788 = _roots.bind(_Cell(value_3788))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3790 = _roots.keep(local_t2p_l621_978a7447ec_3788)
                                    value_3791 = value_3790
                                value_3792 = _Cell(value_3791)
                                _stmt_stack[-1].append(value_3792)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3793 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3794 = -(1.0)
                                        value_3795 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, True, False, False, value_3793, "", value_3794)
                                        local_t2p_l622_45ac3b43a3_3795 = _roots.bind(_Cell(value_3795))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3797 = _roots.keep(local_t2p_l622_45ac3b43a3_3795)
                                    value_3798 = value_3797
                                value_3799 = _Cell(value_3798)
                                _stmt_stack[-1].append(value_3799)
                                value_3800 = _roots.keep(_Vector([value_3784, value_3792, value_3799], 3))
                                local_t2p_l623_9ee99d117b_3800 = _roots.bind(_Cell(value_3800))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3802 = _roots.keep(local_t2p_l623_9ee99d117b_3800)
                            value_3803 = value_3802
                        _roots.operands[0].append(value_3803)
                        return value_3803
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3804 = local_t2p_l32_adacdc6612_0.get()
                value_3805 = value_3804 == "AsyncGeneratorFunction.instance"
                if value_3805:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3806 = 0.0
                                        value_3807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3806,))
                                        value_3808 = -(1.0)
                                        value_3809 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_3807, "", value_3808)
                                        local_t2p_l624_a8286437f2_3809 = _roots.bind(_Cell(value_3809))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3811 = _roots.keep(local_t2p_l624_a8286437f2_3809)
                                    value_3812 = value_3811
                                value_3813 = _Cell(value_3812)
                                _stmt_stack[-1].append(value_3813)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3814 = ""
                                        value_3815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3814,))
                                        value_3816 = -(1.0)
                                        value_3817 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_3815, "", value_3816)
                                        local_t2p_l625_0c37b66775_3817 = _roots.bind(_Cell(value_3817))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3819 = _roots.keep(local_t2p_l625_0c37b66775_3817)
                                    value_3820 = value_3819
                                value_3821 = _Cell(value_3820)
                                _stmt_stack[-1].append(value_3821)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3822 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3823 = -(1.0)
                                        value_3824 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, True, False, False, value_3822, "", value_3823)
                                        local_t2p_l626_61cc1c48af_3824 = _roots.bind(_Cell(value_3824))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3826 = _roots.keep(local_t2p_l626_61cc1c48af_3824)
                                    value_3827 = value_3826
                                value_3828 = _Cell(value_3827)
                                _stmt_stack[-1].append(value_3828)
                                value_3829 = _roots.keep(_Vector([value_3813, value_3821, value_3828], 3))
                                local_t2p_l627_ec02110cf1_3829 = _roots.bind(_Cell(value_3829))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3831 = _roots.keep(local_t2p_l627_ec02110cf1_3829)
                            value_3832 = value_3831
                        _roots.operands[0].append(value_3832)
                        return value_3832
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3833 = local_t2p_l32_adacdc6612_0.get()
                value_3834 = value_3833 == "Generator.prototype"
                if value_3834:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3835 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3836 = -(1.0)
                                        value_3837 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3835, "", value_3836)
                                        local_t2p_l628_7e537a3793_3837 = _roots.bind(_Cell(value_3837))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3839 = _roots.keep(local_t2p_l628_7e537a3793_3837)
                                    value_3840 = value_3839
                                value_3841 = _Cell(value_3840)
                                _stmt_stack[-1].append(value_3841)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3843 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3842, "next", 1.0)
                                        local_t2p_l629_84820646ce_3843 = _roots.bind(_Cell(value_3843))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3845 = _roots.keep(local_t2p_l629_84820646ce_3843)
                                    value_3846 = value_3845
                                value_3847 = _Cell(value_3846)
                                _stmt_stack[-1].append(value_3847)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3849 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("return", False, False, True, True, False, False, value_3848, "return", 1.0)
                                        local_t2p_l630_3cf3c6f06c_3849 = _roots.bind(_Cell(value_3849))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3851 = _roots.keep(local_t2p_l630_3cf3c6f06c_3849)
                                    value_3852 = value_3851
                                value_3853 = _Cell(value_3852)
                                _stmt_stack[-1].append(value_3853)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3854 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3855 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("throw", False, False, True, True, False, False, value_3854, "throw", 1.0)
                                        local_t2p_l631_a651988f89_3855 = _roots.bind(_Cell(value_3855))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3857 = _roots.keep(local_t2p_l631_a651988f89_3855)
                                    value_3858 = value_3857
                                value_3859 = _Cell(value_3858)
                                _stmt_stack[-1].append(value_3859)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3860 = "Generator"
                                        value_3861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3860,))
                                        value_3862 = -(1.0)
                                        value_3863 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3861, "", value_3862)
                                        local_t2p_l632_8be0073996_3863 = _roots.bind(_Cell(value_3863))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3865 = _roots.keep(local_t2p_l632_8be0073996_3863)
                                    value_3866 = value_3865
                                value_3867 = _Cell(value_3866)
                                _stmt_stack[-1].append(value_3867)
                                value_3868 = _roots.keep(_Vector([value_3841, value_3847, value_3853, value_3859, value_3867], 5))
                                local_t2p_l633_e0a42c7c9f_3868 = _roots.bind(_Cell(value_3868))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3870 = _roots.keep(local_t2p_l633_e0a42c7c9f_3868)
                            value_3871 = value_3870
                        _roots.operands[0].append(value_3871)
                        return value_3871
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3872 = local_t2p_l32_adacdc6612_0.get()
                value_3873 = value_3872 == "AsyncGenerator.prototype"
                if value_3873:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3874 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3875 = -(1.0)
                                        value_3876 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3874, "", value_3875)
                                        local_t2p_l634_a026369f9e_3876 = _roots.bind(_Cell(value_3876))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3878 = _roots.keep(local_t2p_l634_a026369f9e_3876)
                                    value_3879 = value_3878
                                value_3880 = _Cell(value_3879)
                                _stmt_stack[-1].append(value_3880)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3881 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3882 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3881, "next", 1.0)
                                        local_t2p_l635_82f0ee5a18_3882 = _roots.bind(_Cell(value_3882))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3884 = _roots.keep(local_t2p_l635_82f0ee5a18_3882)
                                    value_3885 = value_3884
                                value_3886 = _Cell(value_3885)
                                _stmt_stack[-1].append(value_3886)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3887 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3888 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("return", False, False, True, True, False, False, value_3887, "return", 1.0)
                                        local_t2p_l636_6650c94c34_3888 = _roots.bind(_Cell(value_3888))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3890 = _roots.keep(local_t2p_l636_6650c94c34_3888)
                                    value_3891 = value_3890
                                value_3892 = _Cell(value_3891)
                                _stmt_stack[-1].append(value_3892)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3893 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3894 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("throw", False, False, True, True, False, False, value_3893, "throw", 1.0)
                                        local_t2p_l637_47b830c661_3894 = _roots.bind(_Cell(value_3894))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3896 = _roots.keep(local_t2p_l637_47b830c661_3894)
                                    value_3897 = value_3896
                                value_3898 = _Cell(value_3897)
                                _stmt_stack[-1].append(value_3898)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3899 = "AsyncGenerator"
                                        value_3900 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3899,))
                                        value_3901 = -(1.0)
                                        value_3902 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3900, "", value_3901)
                                        local_t2p_l638_6444e06f1d_3902 = _roots.bind(_Cell(value_3902))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3904 = _roots.keep(local_t2p_l638_6444e06f1d_3902)
                                    value_3905 = value_3904
                                value_3906 = _Cell(value_3905)
                                _stmt_stack[-1].append(value_3906)
                                value_3907 = _roots.keep(_Vector([value_3880, value_3886, value_3892, value_3898, value_3906], 5))
                                local_t2p_l639_d53044111a_3907 = _roots.bind(_Cell(value_3907))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3909 = _roots.keep(local_t2p_l639_d53044111a_3907)
                            value_3910 = value_3909
                        _roots.operands[0].append(value_3910)
                        return value_3910
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3911 = local_t2p_l32_adacdc6612_0.get()
                value_3912 = value_3911 == "AsyncIterator.prototype"
                if value_3912:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3914 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asyncIterator", True, False, True, True, False, False, value_3913, "[Symbol.asyncIterator]", 0.0)
                                        local_t2p_l640_85f8367caa_3914 = _roots.bind(_Cell(value_3914))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3916 = _roots.keep(local_t2p_l640_85f8367caa_3914)
                                    value_3917 = value_3916
                                value_3918 = _Cell(value_3917)
                                _stmt_stack[-1].append(value_3918)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3920 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asyncDispose", True, False, True, True, False, False, value_3919, "[Symbol.asyncDispose]", 0.0)
                                        local_t2p_l641_85da2fe7a1_3920 = _roots.bind(_Cell(value_3920))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3922 = _roots.keep(local_t2p_l641_85da2fe7a1_3920)
                                    value_3923 = value_3922
                                value_3924 = _Cell(value_3923)
                                _stmt_stack[-1].append(value_3924)
                                value_3925 = _roots.keep(_Vector([value_3918, value_3924], 2))
                                local_t2p_l642_998f1173c8_3925 = _roots.bind(_Cell(value_3925))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3927 = _roots.keep(local_t2p_l642_998f1173c8_3925)
                            value_3928 = value_3927
                        _roots.operands[0].append(value_3928)
                        return value_3928
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3929 = local_t2p_l32_adacdc6612_0.get()
                value_3930 = value_3929 == "GeneratorFunction.prototype"
                if value_3930:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3931 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3932 = -(1.0)
                                        value_3933 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, True, False, False, False, value_3931, "", value_3932)
                                        local_t2p_l643_9b82357b6d_3933 = _roots.bind(_Cell(value_3933))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3935 = _roots.keep(local_t2p_l643_9b82357b6d_3933)
                                    value_3936 = value_3935
                                value_3937 = _Cell(value_3936)
                                _stmt_stack[-1].append(value_3937)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3939 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3938, "GeneratorFunction", 1.0)
                                        local_t2p_l644_1fb6468999_3939 = _roots.bind(_Cell(value_3939))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3941 = _roots.keep(local_t2p_l644_1fb6468999_3939)
                                    value_3942 = value_3941
                                value_3943 = _Cell(value_3942)
                                _stmt_stack[-1].append(value_3943)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3944 = "GeneratorFunction"
                                        value_3945 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3944,))
                                        value_3946 = -(1.0)
                                        value_3947 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3945, "", value_3946)
                                        local_t2p_l645_e74e9d1d11_3947 = _roots.bind(_Cell(value_3947))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3949 = _roots.keep(local_t2p_l645_e74e9d1d11_3947)
                                    value_3950 = value_3949
                                value_3951 = _Cell(value_3950)
                                _stmt_stack[-1].append(value_3951)
                                value_3952 = _roots.keep(_Vector([value_3937, value_3943, value_3951], 3))
                                local_t2p_l646_9f9576e58c_3952 = _roots.bind(_Cell(value_3952))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3954 = _roots.keep(local_t2p_l646_9f9576e58c_3952)
                            value_3955 = value_3954
                        _roots.operands[0].append(value_3955)
                        return value_3955
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3956 = local_t2p_l32_adacdc6612_0.get()
                value_3957 = value_3956 == "GeneratorFunction"
                if value_3957:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3958 = 1.0
                                        value_3959 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3958,))
                                        value_3960 = -(1.0)
                                        value_3961 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_3959, "", value_3960)
                                        local_t2p_l647_f7fab69391_3961 = _roots.bind(_Cell(value_3961))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3963 = _roots.keep(local_t2p_l647_f7fab69391_3961)
                                    value_3964 = value_3963
                                value_3965 = _Cell(value_3964)
                                _stmt_stack[-1].append(value_3965)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3966 = "GeneratorFunction"
                                        value_3967 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3966,))
                                        value_3968 = -(1.0)
                                        value_3969 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_3967, "", value_3968)
                                        local_t2p_l648_ad779565a6_3969 = _roots.bind(_Cell(value_3969))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3971 = _roots.keep(local_t2p_l648_ad779565a6_3969)
                                    value_3972 = value_3971
                                value_3973 = _Cell(value_3972)
                                _stmt_stack[-1].append(value_3973)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3974 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3975 = -(1.0)
                                        value_3976 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_3974, "", value_3975)
                                        local_t2p_l649_05842a0753_3976 = _roots.bind(_Cell(value_3976))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3978 = _roots.keep(local_t2p_l649_05842a0753_3976)
                                    value_3979 = value_3978
                                value_3980 = _Cell(value_3979)
                                _stmt_stack[-1].append(value_3980)
                                value_3981 = _roots.keep(_Vector([value_3965, value_3973, value_3980], 3))
                                local_t2p_l650_18d74559bc_3981 = _roots.bind(_Cell(value_3981))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3983 = _roots.keep(local_t2p_l650_18d74559bc_3981)
                            value_3984 = value_3983
                        _roots.operands[0].append(value_3984)
                        return value_3984
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3985 = local_t2p_l32_adacdc6612_0.get()
                value_3986 = value_3985 == "AsyncGeneratorFunction.prototype"
                if value_3986:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3987 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3988 = -(1.0)
                                        value_3989 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, True, False, False, False, value_3987, "", value_3988)
                                        local_t2p_l651_34cfb1359f_3989 = _roots.bind(_Cell(value_3989))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3991 = _roots.keep(local_t2p_l651_34cfb1359f_3989)
                                    value_3992 = value_3991
                                value_3993 = _Cell(value_3992)
                                _stmt_stack[-1].append(value_3993)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3994 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_3995 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3994, "AsyncGeneratorFunction", 1.0)
                                        local_t2p_l652_5894f26a25_3995 = _roots.bind(_Cell(value_3995))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3997 = _roots.keep(local_t2p_l652_5894f26a25_3995)
                                    value_3998 = value_3997
                                value_3999 = _Cell(value_3998)
                                _stmt_stack[-1].append(value_3999)
                                with _roots.heap.scope_context:
                                    try:
                                        value_4000 = "AsyncGeneratorFunction"
                                        value_4001 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4000,))
                                        value_4002 = -(1.0)
                                        value_4003 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_4001, "", value_4002)
                                        local_t2p_l653_07b27e793e_4003 = _roots.bind(_Cell(value_4003))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_4005 = _roots.keep(local_t2p_l653_07b27e793e_4003)
                                    value_4006 = value_4005
                                value_4007 = _Cell(value_4006)
                                _stmt_stack[-1].append(value_4007)
                                value_4008 = _roots.keep(_Vector([value_3993, value_3999, value_4007], 3))
                                local_t2p_l654_678a640f03_4008 = _roots.bind(_Cell(value_4008))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4010 = _roots.keep(local_t2p_l654_678a640f03_4008)
                            value_4011 = value_4010
                        _roots.operands[0].append(value_4011)
                        return value_4011
                    except (_Return, _Thrown) as _stmt_error:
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
                value_4012 = local_t2p_l32_adacdc6612_0.get()
                value_4013 = value_4012 == "AsyncGeneratorFunction"
                if value_4013:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_4014 = 1.0
                                        value_4015 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4014,))
                                        value_4016 = -(1.0)
                                        value_4017 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_4015, "", value_4016)
                                        local_t2p_l655_353af15445_4017 = _roots.bind(_Cell(value_4017))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_4019 = _roots.keep(local_t2p_l655_353af15445_4017)
                                    value_4020 = value_4019
                                value_4021 = _Cell(value_4020)
                                _stmt_stack[-1].append(value_4021)
                                with _roots.heap.scope_context:
                                    try:
                                        value_4022 = "AsyncGeneratorFunction"
                                        value_4023 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4022,))
                                        value_4024 = -(1.0)
                                        value_4025 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_4023, "", value_4024)
                                        local_t2p_l656_cd98ff9fb5_4025 = _roots.bind(_Cell(value_4025))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_4027 = _roots.keep(local_t2p_l656_cd98ff9fb5_4025)
                                    value_4028 = value_4027
                                value_4029 = _Cell(value_4028)
                                _stmt_stack[-1].append(value_4029)
                                with _roots.heap.scope_context:
                                    try:
                                        value_4030 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_4031 = -(1.0)
                                        value_4032 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_4030, "", value_4031)
                                        local_t2p_l657_7d4f4a1a81_4032 = _roots.bind(_Cell(value_4032))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_4034 = _roots.keep(local_t2p_l657_7d4f4a1a81_4032)
                                    value_4035 = value_4034
                                value_4036 = _Cell(value_4035)
                                _stmt_stack[-1].append(value_4036)
                                value_4037 = _roots.keep(_Vector([value_4021, value_4029, value_4036], 3))
                                local_t2p_l658_63d3135f75_4037 = _roots.bind(_Cell(value_4037))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4039 = _roots.keep(local_t2p_l658_63d3135f75_4037)
                            value_4040 = value_4039
                        _roots.operands[0].append(value_4040)
                        return value_4040
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_4041 = _Vector([], 0)
                        local_t2p_l659_baca5b472a_4041 = _roots.bind(_Cell(value_4041))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4043 = _roots.keep(local_t2p_l659_baca5b472a_4041)
                    value_4044 = value_4043
                _roots.operands[0].append(value_4044)
                return value_4044
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_native_properties_ts_t2p_inert_st_204ef4df22(state) -> None:
    "Generated function: fn_t2p_rt_native_properties_ts_t2p_inert_st_204ef4df22"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
