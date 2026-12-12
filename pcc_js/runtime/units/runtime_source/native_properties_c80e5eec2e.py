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
                                        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_4,))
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
                                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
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
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_249,))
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
                                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_263,))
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
                                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_271,))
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
                                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_299 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("of", False, False, True, True, False, False, value_298, "of", 0.0)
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
                                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_305 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fromAsync", False, False, True, True, False, False, value_304, "fromAsync", 1.0)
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
                                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_437 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_533,))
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
                                        value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_541,))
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
                                        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_549,))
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
                                        value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_557,))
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
                                        value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_565,))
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
                                        value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_573,))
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
                                        value_582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_581,))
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
                                        value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_589,))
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
                                        value_597 = "Math"
                                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_597,))
                                        value_599 = -(1.0)
                                        value_600 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_598, "", value_599)
                                        local_t2p_l127_ca7e0756c7_600 = _roots.bind(_Cell(value_600))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_602 = _roots.keep(local_t2p_l127_ca7e0756c7_600)
                                    value_603 = value_602
                                value_604 = _Cell(value_603)
                                _stmt_stack[-1].append(value_604)
                                value_605 = _roots.keep(_Vector([value_328, value_334, value_340, value_346, value_352, value_358, value_364, value_370, value_376, value_382, value_388, value_394, value_400, value_406, value_412, value_418, value_424, value_430, value_436, value_442, value_448, value_454, value_460, value_466, value_472, value_478, value_484, value_490, value_496, value_502, value_508, value_514, value_520, value_526, value_532, value_540, value_548, value_556, value_564, value_572, value_580, value_588, value_596, value_604], 44))
                                local_t2p_l128_3a025aedb1_605 = _roots.bind(_Cell(value_605))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_607 = _roots.keep(local_t2p_l128_3a025aedb1_605)
                            value_608 = value_607
                        _roots.operands[0].append(value_608)
                        return value_608
                    except (_Return, _Thrown) as _stmt_error:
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
                value_609 = local_t2p_l32_adacdc6612_0.get()
                value_610 = value_609 == "Number"
                if value_610:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_611 = 1.0
                                        value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_611,))
                                        value_613 = -(1.0)
                                        value_614 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_612, "", value_613)
                                        local_t2p_l129_56603719a4_614 = _roots.bind(_Cell(value_614))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_616 = _roots.keep(local_t2p_l129_56603719a4_614)
                                    value_617 = value_616
                                value_618 = _Cell(value_617)
                                _stmt_stack[-1].append(value_618)
                                with _roots.heap.scope_context:
                                    try:
                                        value_619 = "Number"
                                        value_620 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_619,))
                                        value_621 = -(1.0)
                                        value_622 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_620, "", value_621)
                                        local_t2p_l130_57da4bd172_622 = _roots.bind(_Cell(value_622))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_624 = _roots.keep(local_t2p_l130_57da4bd172_622)
                                    value_625 = value_624
                                value_626 = _Cell(value_625)
                                _stmt_stack[-1].append(value_626)
                                with _roots.heap.scope_context:
                                    try:
                                        value_627 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_628 = -(1.0)
                                        value_629 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_627, "", value_628)
                                        local_t2p_l131_8161343142_629 = _roots.bind(_Cell(value_629))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_631 = _roots.keep(local_t2p_l131_8161343142_629)
                                    value_632 = value_631
                                value_633 = _Cell(value_632)
                                _stmt_stack[-1].append(value_633)
                                with _roots.heap.scope_context:
                                    try:
                                        value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_635 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isFinite", False, False, True, True, False, False, value_634, "isFinite", 1.0)
                                        local_t2p_l132_5f21fb8a24_635 = _roots.bind(_Cell(value_635))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_637 = _roots.keep(local_t2p_l132_5f21fb8a24_635)
                                    value_638 = value_637
                                value_639 = _Cell(value_638)
                                _stmt_stack[-1].append(value_639)
                                with _roots.heap.scope_context:
                                    try:
                                        value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_641 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isInteger", False, False, True, True, False, False, value_640, "isInteger", 1.0)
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
                                        value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_647 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isNaN", False, False, True, True, False, False, value_646, "isNaN", 1.0)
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
                                        value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_653 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isSafeInteger", False, False, True, True, False, False, value_652, "isSafeInteger", 1.0)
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
                                        value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_659 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parseFloat", False, False, True, True, False, False, value_658, "parseFloat", 1.0)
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
                                        value_664 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_665 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parseInt", False, False, True, True, False, False, value_664, "parseInt", 2.0)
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
                                        value_670 = 1.7976931348623157e308
                                        value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_670,))
                                        value_672 = -(1.0)
                                        value_673 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MAX_VALUE", False, False, False, False, False, True, value_671, "", value_672)
                                        local_t2p_l138_ca7e7b6362_673 = _roots.bind(_Cell(value_673))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_675 = _roots.keep(local_t2p_l138_ca7e7b6362_673)
                                    value_676 = value_675
                                value_677 = _Cell(value_676)
                                _stmt_stack[-1].append(value_677)
                                with _roots.heap.scope_context:
                                    try:
                                        value_678 = 5e-324
                                        value_679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_678,))
                                        value_680 = -(1.0)
                                        value_681 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MIN_VALUE", False, False, False, False, False, True, value_679, "", value_680)
                                        local_t2p_l139_5521bc3a57_681 = _roots.bind(_Cell(value_681))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_683 = _roots.keep(local_t2p_l139_5521bc3a57_681)
                                    value_684 = value_683
                                value_685 = _Cell(value_684)
                                _stmt_stack[-1].append(value_685)
                                with _roots.heap.scope_context:
                                    try:
                                        if 0.0 == 0.0:
                                            value_686 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                        else:
                                            value_686 = 0.0 / 0.0
                                        value_687 = value_686
                                        value_688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_687,))
                                        value_689 = -(1.0)
                                        value_690 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("NaN", False, False, False, False, False, True, value_688, "", value_689)
                                        local_t2p_l140_e536a2cffc_690 = _roots.bind(_Cell(value_690))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_692 = _roots.keep(local_t2p_l140_e536a2cffc_690)
                                    value_693 = value_692
                                value_694 = _Cell(value_693)
                                _stmt_stack[-1].append(value_694)
                                with _roots.heap.scope_context:
                                    try:
                                        value_695 = -(1.0)
                                        if 0.0 == 0.0:
                                            value_696 = float('nan') if value_695 == 0.0 or math.isnan(value_695) else math.copysign(float('inf'), value_695 * math.copysign(1.0, 0.0))
                                        else:
                                            value_696 = value_695 / 0.0
                                        value_697 = value_696
                                        value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_697,))
                                        value_699 = -(1.0)
                                        value_700 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("NEGATIVE_INFINITY", False, False, False, False, False, True, value_698, "", value_699)
                                        local_t2p_l141_870182163f_700 = _roots.bind(_Cell(value_700))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_702 = _roots.keep(local_t2p_l141_870182163f_700)
                                    value_703 = value_702
                                value_704 = _Cell(value_703)
                                _stmt_stack[-1].append(value_704)
                                with _roots.heap.scope_context:
                                    try:
                                        if 0.0 == 0.0:
                                            value_705 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                        else:
                                            value_705 = 1.0 / 0.0
                                        value_706 = value_705
                                        value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_706,))
                                        value_708 = -(1.0)
                                        value_709 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("POSITIVE_INFINITY", False, False, False, False, False, True, value_707, "", value_708)
                                        local_t2p_l142_7614050236_709 = _roots.bind(_Cell(value_709))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_711 = _roots.keep(local_t2p_l142_7614050236_709)
                                    value_712 = value_711
                                value_713 = _Cell(value_712)
                                _stmt_stack[-1].append(value_713)
                                with _roots.heap.scope_context:
                                    try:
                                        value_714 = 9007199254740991.0
                                        value_715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_714,))
                                        value_716 = -(1.0)
                                        value_717 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MAX_SAFE_INTEGER", False, False, False, False, False, True, value_715, "", value_716)
                                        local_t2p_l143_6d81c35155_717 = _roots.bind(_Cell(value_717))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_719 = _roots.keep(local_t2p_l143_6d81c35155_717)
                                    value_720 = value_719
                                value_721 = _Cell(value_720)
                                _stmt_stack[-1].append(value_721)
                                with _roots.heap.scope_context:
                                    try:
                                        value_722 = -(9007199254740991.0)
                                        value_723 = value_722
                                        value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_723,))
                                        value_725 = -(1.0)
                                        value_726 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("MIN_SAFE_INTEGER", False, False, False, False, False, True, value_724, "", value_725)
                                        local_t2p_l144_afba9a0f90_726 = _roots.bind(_Cell(value_726))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_728 = _roots.keep(local_t2p_l144_afba9a0f90_726)
                                    value_729 = value_728
                                value_730 = _Cell(value_729)
                                _stmt_stack[-1].append(value_730)
                                with _roots.heap.scope_context:
                                    try:
                                        value_731 = 2.220446049250313e-16
                                        value_732 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_731,))
                                        value_733 = -(1.0)
                                        value_734 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("EPSILON", False, False, False, False, False, True, value_732, "", value_733)
                                        local_t2p_l145_0cd52f4c23_734 = _roots.bind(_Cell(value_734))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_736 = _roots.keep(local_t2p_l145_0cd52f4c23_734)
                                    value_737 = value_736
                                value_738 = _Cell(value_737)
                                _stmt_stack[-1].append(value_738)
                                value_739 = _roots.keep(_Vector([value_618, value_626, value_633, value_639, value_645, value_651, value_657, value_663, value_669, value_677, value_685, value_694, value_704, value_713, value_721, value_730, value_738], 17))
                                local_t2p_l146_e0c98ecf34_739 = _roots.bind(_Cell(value_739))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_741 = _roots.keep(local_t2p_l146_e0c98ecf34_739)
                            value_742 = value_741
                        _roots.operands[0].append(value_742)
                        return value_742
                    except (_Return, _Thrown) as _stmt_error:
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
                value_743 = local_t2p_l32_adacdc6612_0.get()
                value_744 = value_743 == "String"
                if value_744:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_745 = 1.0
                                        value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_745,))
                                        value_747 = -(1.0)
                                        value_748 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_746, "", value_747)
                                        local_t2p_l147_f90dc91665_748 = _roots.bind(_Cell(value_748))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_750 = _roots.keep(local_t2p_l147_f90dc91665_748)
                                    value_751 = value_750
                                value_752 = _Cell(value_751)
                                _stmt_stack[-1].append(value_752)
                                with _roots.heap.scope_context:
                                    try:
                                        value_753 = "String"
                                        value_754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_753,))
                                        value_755 = -(1.0)
                                        value_756 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_754, "", value_755)
                                        local_t2p_l148_6d4368a803_756 = _roots.bind(_Cell(value_756))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_758 = _roots.keep(local_t2p_l148_6d4368a803_756)
                                    value_759 = value_758
                                value_760 = _Cell(value_759)
                                _stmt_stack[-1].append(value_760)
                                with _roots.heap.scope_context:
                                    try:
                                        value_761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_762 = -(1.0)
                                        value_763 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_761, "", value_762)
                                        local_t2p_l149_a3697c3e83_763 = _roots.bind(_Cell(value_763))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_765 = _roots.keep(local_t2p_l149_a3697c3e83_763)
                                    value_766 = value_765
                                value_767 = _Cell(value_766)
                                _stmt_stack[-1].append(value_767)
                                with _roots.heap.scope_context:
                                    try:
                                        value_768 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_769 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fromCharCode", False, False, True, True, False, False, value_768, "fromCharCode", 1.0)
                                        local_t2p_l150_e87f8ce08f_769 = _roots.bind(_Cell(value_769))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_771 = _roots.keep(local_t2p_l150_e87f8ce08f_769)
                                    value_772 = value_771
                                value_773 = _Cell(value_772)
                                _stmt_stack[-1].append(value_773)
                                with _roots.heap.scope_context:
                                    try:
                                        value_774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_775 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fromCodePoint", False, False, True, True, False, False, value_774, "fromCodePoint", 1.0)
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
                                        value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_781 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("raw", False, False, True, True, False, False, value_780, "raw", 1.0)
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
                                value_786 = _roots.keep(_Vector([value_752, value_760, value_767, value_773, value_779, value_785], 6))
                                local_t2p_l153_32630c5be0_786 = _roots.bind(_Cell(value_786))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_788 = _roots.keep(local_t2p_l153_32630c5be0_786)
                            value_789 = value_788
                        _roots.operands[0].append(value_789)
                        return value_789
                    except (_Return, _Thrown) as _stmt_error:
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
                value_790 = local_t2p_l32_adacdc6612_0.get()
                value_791 = value_790 == "Map"
                if value_791:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_792 = 0.0
                                        value_793 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_792,))
                                        value_794 = -(1.0)
                                        value_795 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_793, "", value_794)
                                        local_t2p_l154_d6377fcd0c_795 = _roots.bind(_Cell(value_795))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_797 = _roots.keep(local_t2p_l154_d6377fcd0c_795)
                                    value_798 = value_797
                                value_799 = _Cell(value_798)
                                _stmt_stack[-1].append(value_799)
                                with _roots.heap.scope_context:
                                    try:
                                        value_800 = "Map"
                                        value_801 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_800,))
                                        value_802 = -(1.0)
                                        value_803 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_801, "", value_802)
                                        local_t2p_l155_a896252f35_803 = _roots.bind(_Cell(value_803))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_805 = _roots.keep(local_t2p_l155_a896252f35_803)
                                    value_806 = value_805
                                value_807 = _Cell(value_806)
                                _stmt_stack[-1].append(value_807)
                                with _roots.heap.scope_context:
                                    try:
                                        value_808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_809 = -(1.0)
                                        value_810 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_808, "", value_809)
                                        local_t2p_l156_cfe87aebb9_810 = _roots.bind(_Cell(value_810))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_812 = _roots.keep(local_t2p_l156_cfe87aebb9_810)
                                    value_813 = value_812
                                value_814 = _Cell(value_813)
                                _stmt_stack[-1].append(value_814)
                                with _roots.heap.scope_context:
                                    try:
                                        value_815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_816 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("groupBy", False, False, True, True, False, False, value_815, "groupBy", 2.0)
                                        local_t2p_l157_50fb04dc1b_816 = _roots.bind(_Cell(value_816))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_818 = _roots.keep(local_t2p_l157_50fb04dc1b_816)
                                    value_819 = value_818
                                value_820 = _Cell(value_819)
                                _stmt_stack[-1].append(value_820)
                                with _roots.heap.scope_context:
                                    try:
                                        value_821 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_822 = -(1.0)
                                        value_823 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_821, "", value_822)
                                        local_t2p_l158_d72a5b5a82_823 = _roots.bind(_Cell(value_823))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_825 = _roots.keep(local_t2p_l158_d72a5b5a82_823)
                                    value_826 = value_825
                                value_827 = _Cell(value_826)
                                _stmt_stack[-1].append(value_827)
                                value_828 = _roots.keep(_Vector([value_799, value_807, value_814, value_820, value_827], 5))
                                local_t2p_l159_6525af1b89_828 = _roots.bind(_Cell(value_828))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_830 = _roots.keep(local_t2p_l159_6525af1b89_828)
                            value_831 = value_830
                        _roots.operands[0].append(value_831)
                        return value_831
                    except (_Return, _Thrown) as _stmt_error:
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
                value_832 = local_t2p_l32_adacdc6612_0.get()
                value_833 = value_832 == "Set"
                if value_833:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_834 = 0.0
                                        value_835 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_834,))
                                        value_836 = -(1.0)
                                        value_837 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_835, "", value_836)
                                        local_t2p_l160_dba3228c45_837 = _roots.bind(_Cell(value_837))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_839 = _roots.keep(local_t2p_l160_dba3228c45_837)
                                    value_840 = value_839
                                value_841 = _Cell(value_840)
                                _stmt_stack[-1].append(value_841)
                                with _roots.heap.scope_context:
                                    try:
                                        value_842 = "Set"
                                        value_843 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_842,))
                                        value_844 = -(1.0)
                                        value_845 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_843, "", value_844)
                                        local_t2p_l161_56399994a4_845 = _roots.bind(_Cell(value_845))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_847 = _roots.keep(local_t2p_l161_56399994a4_845)
                                    value_848 = value_847
                                value_849 = _Cell(value_848)
                                _stmt_stack[-1].append(value_849)
                                with _roots.heap.scope_context:
                                    try:
                                        value_850 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_851 = -(1.0)
                                        value_852 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_850, "", value_851)
                                        local_t2p_l162_8080691cd2_852 = _roots.bind(_Cell(value_852))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_854 = _roots.keep(local_t2p_l162_8080691cd2_852)
                                    value_855 = value_854
                                value_856 = _Cell(value_855)
                                _stmt_stack[-1].append(value_856)
                                with _roots.heap.scope_context:
                                    try:
                                        value_857 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_858 = -(1.0)
                                        value_859 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_857, "", value_858)
                                        local_t2p_l163_2b47db7f96_859 = _roots.bind(_Cell(value_859))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_861 = _roots.keep(local_t2p_l163_2b47db7f96_859)
                                    value_862 = value_861
                                value_863 = _Cell(value_862)
                                _stmt_stack[-1].append(value_863)
                                value_864 = _roots.keep(_Vector([value_841, value_849, value_856, value_863], 4))
                                local_t2p_l164_eedf7b2887_864 = _roots.bind(_Cell(value_864))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_866 = _roots.keep(local_t2p_l164_eedf7b2887_864)
                            value_867 = value_866
                        _roots.operands[0].append(value_867)
                        return value_867
                    except (_Return, _Thrown) as _stmt_error:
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
                value_868 = local_t2p_l32_adacdc6612_0.get()
                value_869 = value_868 == "WeakMap"
                if value_869:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_870 = 0.0
                                        value_871 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_870,))
                                        value_872 = -(1.0)
                                        value_873 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_871, "", value_872)
                                        local_t2p_l165_e9f40e69ab_873 = _roots.bind(_Cell(value_873))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_875 = _roots.keep(local_t2p_l165_e9f40e69ab_873)
                                    value_876 = value_875
                                value_877 = _Cell(value_876)
                                _stmt_stack[-1].append(value_877)
                                with _roots.heap.scope_context:
                                    try:
                                        value_878 = "WeakMap"
                                        value_879 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_878,))
                                        value_880 = -(1.0)
                                        value_881 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_879, "", value_880)
                                        local_t2p_l166_17780fbaaa_881 = _roots.bind(_Cell(value_881))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_883 = _roots.keep(local_t2p_l166_17780fbaaa_881)
                                    value_884 = value_883
                                value_885 = _Cell(value_884)
                                _stmt_stack[-1].append(value_885)
                                with _roots.heap.scope_context:
                                    try:
                                        value_886 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_887 = -(1.0)
                                        value_888 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_886, "", value_887)
                                        local_t2p_l167_539316a31d_888 = _roots.bind(_Cell(value_888))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_890 = _roots.keep(local_t2p_l167_539316a31d_888)
                                    value_891 = value_890
                                value_892 = _Cell(value_891)
                                _stmt_stack[-1].append(value_892)
                                value_893 = _roots.keep(_Vector([value_877, value_885, value_892], 3))
                                local_t2p_l168_b0cb593167_893 = _roots.bind(_Cell(value_893))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_895 = _roots.keep(local_t2p_l168_b0cb593167_893)
                            value_896 = value_895
                        _roots.operands[0].append(value_896)
                        return value_896
                    except (_Return, _Thrown) as _stmt_error:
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
                value_897 = local_t2p_l32_adacdc6612_0.get()
                value_898 = value_897 == "WeakSet"
                if value_898:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_899 = 0.0
                                        value_900 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_899,))
                                        value_901 = -(1.0)
                                        value_902 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_900, "", value_901)
                                        local_t2p_l169_cfb1510321_902 = _roots.bind(_Cell(value_902))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_904 = _roots.keep(local_t2p_l169_cfb1510321_902)
                                    value_905 = value_904
                                value_906 = _Cell(value_905)
                                _stmt_stack[-1].append(value_906)
                                with _roots.heap.scope_context:
                                    try:
                                        value_907 = "WeakSet"
                                        value_908 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_907,))
                                        value_909 = -(1.0)
                                        value_910 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_908, "", value_909)
                                        local_t2p_l170_ee05324780_910 = _roots.bind(_Cell(value_910))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_912 = _roots.keep(local_t2p_l170_ee05324780_910)
                                    value_913 = value_912
                                value_914 = _Cell(value_913)
                                _stmt_stack[-1].append(value_914)
                                with _roots.heap.scope_context:
                                    try:
                                        value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_916 = -(1.0)
                                        value_917 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_915, "", value_916)
                                        local_t2p_l171_a234491217_917 = _roots.bind(_Cell(value_917))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_919 = _roots.keep(local_t2p_l171_a234491217_917)
                                    value_920 = value_919
                                value_921 = _Cell(value_920)
                                _stmt_stack[-1].append(value_921)
                                value_922 = _roots.keep(_Vector([value_906, value_914, value_921], 3))
                                local_t2p_l172_329f1406cf_922 = _roots.bind(_Cell(value_922))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_924 = _roots.keep(local_t2p_l172_329f1406cf_922)
                            value_925 = value_924
                        _roots.operands[0].append(value_925)
                        return value_925
                    except (_Return, _Thrown) as _stmt_error:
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
                value_926 = local_t2p_l32_adacdc6612_0.get()
                value_927 = value_926 == "JSON"
                if value_927:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_928 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_929 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parse", False, False, True, True, False, False, value_928, "parse", 2.0)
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
                                with _roots.heap.scope_context:
                                    try:
                                        value_934 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_935 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("stringify", False, False, True, True, False, False, value_934, "stringify", 3.0)
                                        local_t2p_l174_40543aba3e_935 = _roots.bind(_Cell(value_935))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_937 = _roots.keep(local_t2p_l174_40543aba3e_935)
                                    value_938 = value_937
                                value_939 = _Cell(value_938)
                                _stmt_stack[-1].append(value_939)
                                with _roots.heap.scope_context:
                                    try:
                                        value_940 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_941 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("rawJSON", False, False, True, True, False, False, value_940, "rawJSON", 1.0)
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
                                        value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_947 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isRawJSON", False, False, True, True, False, False, value_946, "isRawJSON", 1.0)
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
                                        value_952 = "JSON"
                                        value_953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_952,))
                                        value_954 = -(1.0)
                                        value_955 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_953, "", value_954)
                                        local_t2p_l177_6943ff4e80_955 = _roots.bind(_Cell(value_955))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_957 = _roots.keep(local_t2p_l177_6943ff4e80_955)
                                    value_958 = value_957
                                value_959 = _Cell(value_958)
                                _stmt_stack[-1].append(value_959)
                                value_960 = _roots.keep(_Vector([value_933, value_939, value_945, value_951, value_959], 5))
                                local_t2p_l178_3fae759af4_960 = _roots.bind(_Cell(value_960))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_962 = _roots.keep(local_t2p_l178_3fae759af4_960)
                            value_963 = value_962
                        _roots.operands[0].append(value_963)
                        return value_963
                    except (_Return, _Thrown) as _stmt_error:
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
                value_964 = local_t2p_l32_adacdc6612_0.get()
                value_965 = value_964 == "RegExp"
                if value_965:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_966 = 2.0
                                        value_967 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_966,))
                                        value_968 = -(1.0)
                                        value_969 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_967, "", value_968)
                                        local_t2p_l179_3f91bb9e57_969 = _roots.bind(_Cell(value_969))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_971 = _roots.keep(local_t2p_l179_3f91bb9e57_969)
                                    value_972 = value_971
                                value_973 = _Cell(value_972)
                                _stmt_stack[-1].append(value_973)
                                with _roots.heap.scope_context:
                                    try:
                                        value_974 = "RegExp"
                                        value_975 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_974,))
                                        value_976 = -(1.0)
                                        value_977 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_975, "", value_976)
                                        local_t2p_l180_1b5db7117d_977 = _roots.bind(_Cell(value_977))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_979 = _roots.keep(local_t2p_l180_1b5db7117d_977)
                                    value_980 = value_979
                                value_981 = _Cell(value_980)
                                _stmt_stack[-1].append(value_981)
                                with _roots.heap.scope_context:
                                    try:
                                        value_982 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_983 = -(1.0)
                                        value_984 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_982, "", value_983)
                                        local_t2p_l181_d33c509333_984 = _roots.bind(_Cell(value_984))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_986 = _roots.keep(local_t2p_l181_d33c509333_984)
                                    value_987 = value_986
                                value_988 = _Cell(value_987)
                                _stmt_stack[-1].append(value_988)
                                with _roots.heap.scope_context:
                                    try:
                                        value_989 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_990 = -(1.0)
                                        value_991 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("input", False, False, True, False, True, False, value_989, "", value_990)
                                        local_t2p_l182_cadb927072_991 = _roots.bind(_Cell(value_991))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_993 = _roots.keep(local_t2p_l182_cadb927072_991)
                                    value_994 = value_993
                                value_995 = _Cell(value_994)
                                _stmt_stack[-1].append(value_995)
                                with _roots.heap.scope_context:
                                    try:
                                        value_996 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_997 = -(1.0)
                                        value_998 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$_", False, False, True, False, True, False, value_996, "", value_997)
                                        local_t2p_l183_c8ce4b4dfb_998 = _roots.bind(_Cell(value_998))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1000 = _roots.keep(local_t2p_l183_c8ce4b4dfb_998)
                                    value_1001 = value_1000
                                value_1002 = _Cell(value_1001)
                                _stmt_stack[-1].append(value_1002)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1003 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1004 = -(1.0)
                                        value_1005 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastMatch", False, False, True, False, True, False, value_1003, "", value_1004)
                                        local_t2p_l184_b59a86a168_1005 = _roots.bind(_Cell(value_1005))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1007 = _roots.keep(local_t2p_l184_b59a86a168_1005)
                                    value_1008 = value_1007
                                value_1009 = _Cell(value_1008)
                                _stmt_stack[-1].append(value_1009)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1010 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1011 = -(1.0)
                                        value_1012 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$&", False, False, True, False, True, False, value_1010, "", value_1011)
                                        local_t2p_l185_cf50a3ed13_1012 = _roots.bind(_Cell(value_1012))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1014 = _roots.keep(local_t2p_l185_cf50a3ed13_1012)
                                    value_1015 = value_1014
                                value_1016 = _Cell(value_1015)
                                _stmt_stack[-1].append(value_1016)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1017 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1018 = -(1.0)
                                        value_1019 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastParen", False, False, True, False, True, False, value_1017, "", value_1018)
                                        local_t2p_l186_9ff616a9ae_1019 = _roots.bind(_Cell(value_1019))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1021 = _roots.keep(local_t2p_l186_9ff616a9ae_1019)
                                    value_1022 = value_1021
                                value_1023 = _Cell(value_1022)
                                _stmt_stack[-1].append(value_1023)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1025 = -(1.0)
                                        value_1026 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$+", False, False, True, False, True, False, value_1024, "", value_1025)
                                        local_t2p_l187_a8ac76b31e_1026 = _roots.bind(_Cell(value_1026))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1028 = _roots.keep(local_t2p_l187_a8ac76b31e_1026)
                                    value_1029 = value_1028
                                value_1030 = _Cell(value_1029)
                                _stmt_stack[-1].append(value_1030)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1031 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1032 = -(1.0)
                                        value_1033 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("leftContext", False, False, True, False, True, False, value_1031, "", value_1032)
                                        local_t2p_l188_42f5e9db0d_1033 = _roots.bind(_Cell(value_1033))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1035 = _roots.keep(local_t2p_l188_42f5e9db0d_1033)
                                    value_1036 = value_1035
                                value_1037 = _Cell(value_1036)
                                _stmt_stack[-1].append(value_1037)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1038 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1039 = -(1.0)
                                        value_1040 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$`", False, False, True, False, True, False, value_1038, "", value_1039)
                                        local_t2p_l189_8a5c294126_1040 = _roots.bind(_Cell(value_1040))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1042 = _roots.keep(local_t2p_l189_8a5c294126_1040)
                                    value_1043 = value_1042
                                value_1044 = _Cell(value_1043)
                                _stmt_stack[-1].append(value_1044)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1045 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1046 = -(1.0)
                                        value_1047 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("rightContext", False, False, True, False, True, False, value_1045, "", value_1046)
                                        local_t2p_l190_f685e4f0ec_1047 = _roots.bind(_Cell(value_1047))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1049 = _roots.keep(local_t2p_l190_f685e4f0ec_1047)
                                    value_1050 = value_1049
                                value_1051 = _Cell(value_1050)
                                _stmt_stack[-1].append(value_1051)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1052 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1053 = -(1.0)
                                        value_1054 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$'", False, False, True, False, True, False, value_1052, "", value_1053)
                                        local_t2p_l191_cb775d94fb_1054 = _roots.bind(_Cell(value_1054))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1056 = _roots.keep(local_t2p_l191_cb775d94fb_1054)
                                    value_1057 = value_1056
                                value_1058 = _Cell(value_1057)
                                _stmt_stack[-1].append(value_1058)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1059 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1060 = -(1.0)
                                        value_1061 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$1", False, False, True, False, True, False, value_1059, "", value_1060)
                                        local_t2p_l192_b4c235048b_1061 = _roots.bind(_Cell(value_1061))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1063 = _roots.keep(local_t2p_l192_b4c235048b_1061)
                                    value_1064 = value_1063
                                value_1065 = _Cell(value_1064)
                                _stmt_stack[-1].append(value_1065)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1066 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1067 = -(1.0)
                                        value_1068 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$2", False, False, True, False, True, False, value_1066, "", value_1067)
                                        local_t2p_l193_447a231ebb_1068 = _roots.bind(_Cell(value_1068))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1070 = _roots.keep(local_t2p_l193_447a231ebb_1068)
                                    value_1071 = value_1070
                                value_1072 = _Cell(value_1071)
                                _stmt_stack[-1].append(value_1072)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1073 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1074 = -(1.0)
                                        value_1075 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$3", False, False, True, False, True, False, value_1073, "", value_1074)
                                        local_t2p_l194_cfeac37c04_1075 = _roots.bind(_Cell(value_1075))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1077 = _roots.keep(local_t2p_l194_cfeac37c04_1075)
                                    value_1078 = value_1077
                                value_1079 = _Cell(value_1078)
                                _stmt_stack[-1].append(value_1079)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1080 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1081 = -(1.0)
                                        value_1082 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$4", False, False, True, False, True, False, value_1080, "", value_1081)
                                        local_t2p_l195_c327a541d6_1082 = _roots.bind(_Cell(value_1082))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1084 = _roots.keep(local_t2p_l195_c327a541d6_1082)
                                    value_1085 = value_1084
                                value_1086 = _Cell(value_1085)
                                _stmt_stack[-1].append(value_1086)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1087 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1088 = -(1.0)
                                        value_1089 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$5", False, False, True, False, True, False, value_1087, "", value_1088)
                                        local_t2p_l196_c7afb23433_1089 = _roots.bind(_Cell(value_1089))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1091 = _roots.keep(local_t2p_l196_c7afb23433_1089)
                                    value_1092 = value_1091
                                value_1093 = _Cell(value_1092)
                                _stmt_stack[-1].append(value_1093)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1094 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1095 = -(1.0)
                                        value_1096 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$6", False, False, True, False, True, False, value_1094, "", value_1095)
                                        local_t2p_l197_205f8a75d2_1096 = _roots.bind(_Cell(value_1096))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1098 = _roots.keep(local_t2p_l197_205f8a75d2_1096)
                                    value_1099 = value_1098
                                value_1100 = _Cell(value_1099)
                                _stmt_stack[-1].append(value_1100)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1102 = -(1.0)
                                        value_1103 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$7", False, False, True, False, True, False, value_1101, "", value_1102)
                                        local_t2p_l198_da5bf2b888_1103 = _roots.bind(_Cell(value_1103))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1105 = _roots.keep(local_t2p_l198_da5bf2b888_1103)
                                    value_1106 = value_1105
                                value_1107 = _Cell(value_1106)
                                _stmt_stack[-1].append(value_1107)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1109 = -(1.0)
                                        value_1110 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$8", False, False, True, False, True, False, value_1108, "", value_1109)
                                        local_t2p_l199_7c77063e68_1110 = _roots.bind(_Cell(value_1110))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1112 = _roots.keep(local_t2p_l199_7c77063e68_1110)
                                    value_1113 = value_1112
                                value_1114 = _Cell(value_1113)
                                _stmt_stack[-1].append(value_1114)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1116 = -(1.0)
                                        value_1117 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("$9", False, False, True, False, True, False, value_1115, "", value_1116)
                                        local_t2p_l200_41909c15b8_1117 = _roots.bind(_Cell(value_1117))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1119 = _roots.keep(local_t2p_l200_41909c15b8_1117)
                                    value_1120 = value_1119
                                value_1121 = _Cell(value_1120)
                                _stmt_stack[-1].append(value_1121)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1123 = -(1.0)
                                        value_1124 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_1122, "", value_1123)
                                        local_t2p_l201_6cec617665_1124 = _roots.bind(_Cell(value_1124))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1126 = _roots.keep(local_t2p_l201_6cec617665_1124)
                                    value_1127 = value_1126
                                value_1128 = _Cell(value_1127)
                                _stmt_stack[-1].append(value_1128)
                                value_1129 = _roots.keep(_Vector([value_973, value_981, value_988, value_995, value_1002, value_1009, value_1016, value_1023, value_1030, value_1037, value_1044, value_1051, value_1058, value_1065, value_1072, value_1079, value_1086, value_1093, value_1100, value_1107, value_1114, value_1121, value_1128], 23))
                                local_t2p_l202_29620d5fd4_1129 = _roots.bind(_Cell(value_1129))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1131 = _roots.keep(local_t2p_l202_29620d5fd4_1129)
                            value_1132 = value_1131
                        _roots.operands[0].append(value_1132)
                        return value_1132
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1133 = local_t2p_l32_adacdc6612_0.get()
                value_1134 = value_1133 == "Promise"
                if value_1134:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1135 = 1.0
                                        value_1136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1135,))
                                        value_1137 = -(1.0)
                                        value_1138 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1136, "", value_1137)
                                        local_t2p_l203_4e0e49947a_1138 = _roots.bind(_Cell(value_1138))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1140 = _roots.keep(local_t2p_l203_4e0e49947a_1138)
                                    value_1141 = value_1140
                                value_1142 = _Cell(value_1141)
                                _stmt_stack[-1].append(value_1142)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1143 = "Promise"
                                        value_1144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1143,))
                                        value_1145 = -(1.0)
                                        value_1146 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1144, "", value_1145)
                                        local_t2p_l204_5d2babe075_1146 = _roots.bind(_Cell(value_1146))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1148 = _roots.keep(local_t2p_l204_5d2babe075_1146)
                                    value_1149 = value_1148
                                value_1150 = _Cell(value_1149)
                                _stmt_stack[-1].append(value_1150)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1152 = -(1.0)
                                        value_1153 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1151, "", value_1152)
                                        local_t2p_l205_1523613f66_1153 = _roots.bind(_Cell(value_1153))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1155 = _roots.keep(local_t2p_l205_1523613f66_1153)
                                    value_1156 = value_1155
                                value_1157 = _Cell(value_1156)
                                _stmt_stack[-1].append(value_1157)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1159 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("all", False, False, True, True, False, False, value_1158, "all", 1.0)
                                        local_t2p_l206_5d7f623191_1159 = _roots.bind(_Cell(value_1159))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1161 = _roots.keep(local_t2p_l206_5d7f623191_1159)
                                    value_1162 = value_1161
                                value_1163 = _Cell(value_1162)
                                _stmt_stack[-1].append(value_1163)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1165 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("allSettled", False, False, True, True, False, False, value_1164, "allSettled", 1.0)
                                        local_t2p_l207_f203ca8f52_1165 = _roots.bind(_Cell(value_1165))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1167 = _roots.keep(local_t2p_l207_f203ca8f52_1165)
                                    value_1168 = value_1167
                                value_1169 = _Cell(value_1168)
                                _stmt_stack[-1].append(value_1169)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1171 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("any", False, False, True, True, False, False, value_1170, "any", 1.0)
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
                                        value_1176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1177 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("race", False, False, True, True, False, False, value_1176, "race", 1.0)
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
                                        value_1182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1183 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("resolve", False, False, True, True, False, False, value_1182, "resolve", 1.0)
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
                                        value_1188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1189 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reject", False, False, True, True, False, False, value_1188, "reject", 1.0)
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
                                        value_1194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1195 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("withResolvers", False, False, True, True, False, False, value_1194, "withResolvers", 0.0)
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
                                        value_1200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1201 = -(1.0)
                                        value_1202 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", True, False, True, False, True, False, value_1200, "", value_1201)
                                        local_t2p_l213_82c75efeee_1202 = _roots.bind(_Cell(value_1202))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1204 = _roots.keep(local_t2p_l213_82c75efeee_1202)
                                    value_1205 = value_1204
                                value_1206 = _Cell(value_1205)
                                _stmt_stack[-1].append(value_1206)
                                value_1207 = _roots.keep(_Vector([value_1142, value_1150, value_1157, value_1163, value_1169, value_1175, value_1181, value_1187, value_1193, value_1199, value_1206], 11))
                                local_t2p_l214_0cab2ba1c0_1207 = _roots.bind(_Cell(value_1207))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1209 = _roots.keep(local_t2p_l214_0cab2ba1c0_1207)
                            value_1210 = value_1209
                        _roots.operands[0].append(value_1210)
                        return value_1210
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1211 = local_t2p_l32_adacdc6612_0.get()
                value_1212 = value_1211 == "AggregateError"
                if value_1212:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1213 = 2.0
                                        value_1214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1213,))
                                        value_1215 = -(1.0)
                                        value_1216 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1214, "", value_1215)
                                        local_t2p_l215_d22d0faa12_1216 = _roots.bind(_Cell(value_1216))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1218 = _roots.keep(local_t2p_l215_d22d0faa12_1216)
                                    value_1219 = value_1218
                                value_1220 = _Cell(value_1219)
                                _stmt_stack[-1].append(value_1220)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1221 = "AggregateError"
                                        value_1222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1221,))
                                        value_1223 = -(1.0)
                                        value_1224 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1222, "", value_1223)
                                        local_t2p_l216_8c17a7d239_1224 = _roots.bind(_Cell(value_1224))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1226 = _roots.keep(local_t2p_l216_8c17a7d239_1224)
                                    value_1227 = value_1226
                                value_1228 = _Cell(value_1227)
                                _stmt_stack[-1].append(value_1228)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1230 = -(1.0)
                                        value_1231 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1229, "", value_1230)
                                        local_t2p_l217_b4ca42f6f8_1231 = _roots.bind(_Cell(value_1231))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1233 = _roots.keep(local_t2p_l217_b4ca42f6f8_1231)
                                    value_1234 = value_1233
                                value_1235 = _Cell(value_1234)
                                _stmt_stack[-1].append(value_1235)
                                value_1236 = _roots.keep(_Vector([value_1220, value_1228, value_1235], 3))
                                local_t2p_l218_d0778f7314_1236 = _roots.bind(_Cell(value_1236))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1238 = _roots.keep(local_t2p_l218_d0778f7314_1236)
                            value_1239 = value_1238
                        _roots.operands[0].append(value_1239)
                        return value_1239
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1240 = local_t2p_l32_adacdc6612_0.get()
                value_1241 = value_1240 == "Function"
                if value_1241:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1242 = 1.0
                                        value_1243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1242,))
                                        value_1244 = -(1.0)
                                        value_1245 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1243, "", value_1244)
                                        local_t2p_l219_02df5149c4_1245 = _roots.bind(_Cell(value_1245))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1247 = _roots.keep(local_t2p_l219_02df5149c4_1245)
                                    value_1248 = value_1247
                                value_1249 = _Cell(value_1248)
                                _stmt_stack[-1].append(value_1249)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1250 = "Function"
                                        value_1251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1250,))
                                        value_1252 = -(1.0)
                                        value_1253 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1251, "", value_1252)
                                        local_t2p_l220_e44eb8cb0e_1253 = _roots.bind(_Cell(value_1253))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1255 = _roots.keep(local_t2p_l220_e44eb8cb0e_1253)
                                    value_1256 = value_1255
                                value_1257 = _Cell(value_1256)
                                _stmt_stack[-1].append(value_1257)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1259 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1258, "", 0.0)
                                        local_t2p_l221_d6c300ab65_1259 = _roots.bind(_Cell(value_1259))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1261 = _roots.keep(local_t2p_l221_d6c300ab65_1259)
                                    value_1262 = value_1261
                                value_1263 = _Cell(value_1262)
                                _stmt_stack[-1].append(value_1263)
                                value_1264 = _roots.keep(_Vector([value_1249, value_1257, value_1263], 3))
                                local_t2p_l222_6f0d581dde_1264 = _roots.bind(_Cell(value_1264))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1266 = _roots.keep(local_t2p_l222_6f0d581dde_1264)
                            value_1267 = value_1266
                        _roots.operands[0].append(value_1267)
                        return value_1267
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1268 = local_t2p_l32_adacdc6612_0.get()
                value_1269 = value_1268 == "Symbol"
                if value_1269:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1270 = 0.0
                                        value_1271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1270,))
                                        value_1272 = -(1.0)
                                        value_1273 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1271, "", value_1272)
                                        local_t2p_l223_5ab93ccfa9_1273 = _roots.bind(_Cell(value_1273))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1275 = _roots.keep(local_t2p_l223_5ab93ccfa9_1273)
                                    value_1276 = value_1275
                                value_1277 = _Cell(value_1276)
                                _stmt_stack[-1].append(value_1277)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1278 = "Symbol"
                                        value_1279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1278,))
                                        value_1280 = -(1.0)
                                        value_1281 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1279, "", value_1280)
                                        local_t2p_l224_cf6aece5de_1281 = _roots.bind(_Cell(value_1281))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1283 = _roots.keep(local_t2p_l224_cf6aece5de_1281)
                                    value_1284 = value_1283
                                value_1285 = _Cell(value_1284)
                                _stmt_stack[-1].append(value_1285)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1287 = -(1.0)
                                        value_1288 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1286, "", value_1287)
                                        local_t2p_l225_a8efe57cb0_1288 = _roots.bind(_Cell(value_1288))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1290 = _roots.keep(local_t2p_l225_a8efe57cb0_1288)
                                    value_1291 = value_1290
                                value_1292 = _Cell(value_1291)
                                _stmt_stack[-1].append(value_1292)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1294 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("for", False, False, True, True, False, False, value_1293, "for", 1.0)
                                        local_t2p_l226_6c9e9c148d_1294 = _roots.bind(_Cell(value_1294))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1296 = _roots.keep(local_t2p_l226_6c9e9c148d_1294)
                                    value_1297 = value_1296
                                value_1298 = _Cell(value_1297)
                                _stmt_stack[-1].append(value_1298)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1300 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keyFor", False, False, True, True, False, False, value_1299, "keyFor", 1.0)
                                        local_t2p_l227_2d4d13c241_1300 = _roots.bind(_Cell(value_1300))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1302 = _roots.keep(local_t2p_l227_2d4d13c241_1300)
                                    value_1303 = value_1302
                                value_1304 = _Cell(value_1303)
                                _stmt_stack[-1].append(value_1304)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1306 = -(1.0)
                                        value_1307 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asyncIterator", False, False, False, False, False, False, value_1305, "", value_1306)
                                        local_t2p_l228_6a7fb1bc94_1307 = _roots.bind(_Cell(value_1307))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1309 = _roots.keep(local_t2p_l228_6a7fb1bc94_1307)
                                    value_1310 = value_1309
                                value_1311 = _Cell(value_1310)
                                _stmt_stack[-1].append(value_1311)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1313 = -(1.0)
                                        value_1314 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasInstance", False, False, False, False, False, False, value_1312, "", value_1313)
                                        local_t2p_l229_5aaa784563_1314 = _roots.bind(_Cell(value_1314))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1316 = _roots.keep(local_t2p_l229_5aaa784563_1314)
                                    value_1317 = value_1316
                                value_1318 = _Cell(value_1317)
                                _stmt_stack[-1].append(value_1318)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1320 = -(1.0)
                                        value_1321 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isConcatSpreadable", False, False, False, False, False, False, value_1319, "", value_1320)
                                        local_t2p_l230_8e22a7c75d_1321 = _roots.bind(_Cell(value_1321))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1323 = _roots.keep(local_t2p_l230_8e22a7c75d_1321)
                                    value_1324 = value_1323
                                value_1325 = _Cell(value_1324)
                                _stmt_stack[-1].append(value_1325)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1327 = -(1.0)
                                        value_1328 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", False, False, False, False, False, False, value_1326, "", value_1327)
                                        local_t2p_l231_a364d5672e_1328 = _roots.bind(_Cell(value_1328))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1330 = _roots.keep(local_t2p_l231_a364d5672e_1328)
                                    value_1331 = value_1330
                                value_1332 = _Cell(value_1331)
                                _stmt_stack[-1].append(value_1332)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1334 = -(1.0)
                                        value_1335 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("match", False, False, False, False, False, False, value_1333, "", value_1334)
                                        local_t2p_l232_30d45adcf1_1335 = _roots.bind(_Cell(value_1335))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1337 = _roots.keep(local_t2p_l232_30d45adcf1_1335)
                                    value_1338 = value_1337
                                value_1339 = _Cell(value_1338)
                                _stmt_stack[-1].append(value_1339)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1341 = -(1.0)
                                        value_1342 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("matchAll", False, False, False, False, False, False, value_1340, "", value_1341)
                                        local_t2p_l233_e0ea624ee3_1342 = _roots.bind(_Cell(value_1342))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1344 = _roots.keep(local_t2p_l233_e0ea624ee3_1342)
                                    value_1345 = value_1344
                                value_1346 = _Cell(value_1345)
                                _stmt_stack[-1].append(value_1346)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1348 = -(1.0)
                                        value_1349 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replace", False, False, False, False, False, False, value_1347, "", value_1348)
                                        local_t2p_l234_99f8724dff_1349 = _roots.bind(_Cell(value_1349))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1351 = _roots.keep(local_t2p_l234_99f8724dff_1349)
                                    value_1352 = value_1351
                                value_1353 = _Cell(value_1352)
                                _stmt_stack[-1].append(value_1353)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1355 = -(1.0)
                                        value_1356 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("search", False, False, False, False, False, False, value_1354, "", value_1355)
                                        local_t2p_l235_26c22d455c_1356 = _roots.bind(_Cell(value_1356))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1358 = _roots.keep(local_t2p_l235_26c22d455c_1356)
                                    value_1359 = value_1358
                                value_1360 = _Cell(value_1359)
                                _stmt_stack[-1].append(value_1360)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1362 = -(1.0)
                                        value_1363 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("species", False, False, False, False, False, False, value_1361, "", value_1362)
                                        local_t2p_l236_fe30b3e5b5_1363 = _roots.bind(_Cell(value_1363))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1365 = _roots.keep(local_t2p_l236_fe30b3e5b5_1363)
                                    value_1366 = value_1365
                                value_1367 = _Cell(value_1366)
                                _stmt_stack[-1].append(value_1367)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1369 = -(1.0)
                                        value_1370 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("split", False, False, False, False, False, False, value_1368, "", value_1369)
                                        local_t2p_l237_c486ecb3d7_1370 = _roots.bind(_Cell(value_1370))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1372 = _roots.keep(local_t2p_l237_c486ecb3d7_1370)
                                    value_1373 = value_1372
                                value_1374 = _Cell(value_1373)
                                _stmt_stack[-1].append(value_1374)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1376 = -(1.0)
                                        value_1377 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrimitive", False, False, False, False, False, False, value_1375, "", value_1376)
                                        local_t2p_l238_82cc8a8f4f_1377 = _roots.bind(_Cell(value_1377))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1379 = _roots.keep(local_t2p_l238_82cc8a8f4f_1377)
                                    value_1380 = value_1379
                                value_1381 = _Cell(value_1380)
                                _stmt_stack[-1].append(value_1381)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1383 = -(1.0)
                                        value_1384 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", False, False, False, False, False, False, value_1382, "", value_1383)
                                        local_t2p_l239_4a1fc9c484_1384 = _roots.bind(_Cell(value_1384))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1386 = _roots.keep(local_t2p_l239_4a1fc9c484_1384)
                                    value_1387 = value_1386
                                value_1388 = _Cell(value_1387)
                                _stmt_stack[-1].append(value_1388)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1390 = -(1.0)
                                        value_1391 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unscopables", False, False, False, False, False, False, value_1389, "", value_1390)
                                        local_t2p_l240_b2de68daa3_1391 = _roots.bind(_Cell(value_1391))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1393 = _roots.keep(local_t2p_l240_b2de68daa3_1391)
                                    value_1394 = value_1393
                                value_1395 = _Cell(value_1394)
                                _stmt_stack[-1].append(value_1395)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1397 = -(1.0)
                                        value_1398 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("dispose", False, False, False, False, False, False, value_1396, "", value_1397)
                                        local_t2p_l241_ea025e53d8_1398 = _roots.bind(_Cell(value_1398))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1400 = _roots.keep(local_t2p_l241_ea025e53d8_1398)
                                    value_1401 = value_1400
                                value_1402 = _Cell(value_1401)
                                _stmt_stack[-1].append(value_1402)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1404 = -(1.0)
                                        value_1405 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("asyncDispose", False, False, False, False, False, False, value_1403, "", value_1404)
                                        local_t2p_l242_b6edf2537f_1405 = _roots.bind(_Cell(value_1405))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1407 = _roots.keep(local_t2p_l242_b6edf2537f_1405)
                                    value_1408 = value_1407
                                value_1409 = _Cell(value_1408)
                                _stmt_stack[-1].append(value_1409)
                                value_1410 = _roots.keep(_Vector([value_1277, value_1285, value_1292, value_1298, value_1304, value_1311, value_1318, value_1325, value_1332, value_1339, value_1346, value_1353, value_1360, value_1367, value_1374, value_1381, value_1388, value_1395, value_1402, value_1409], 20))
                                local_t2p_l243_ca8ea9adc4_1410 = _roots.bind(_Cell(value_1410))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1412 = _roots.keep(local_t2p_l243_ca8ea9adc4_1410)
                            value_1413 = value_1412
                        _roots.operands[0].append(value_1413)
                        return value_1413
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1414 = local_t2p_l32_adacdc6612_0.get()
                value_1415 = value_1414 == "Date"
                if value_1415:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1416 = 7.0
                                        value_1417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1416,))
                                        value_1418 = -(1.0)
                                        value_1419 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1417, "", value_1418)
                                        local_t2p_l244_a1c0e986e2_1419 = _roots.bind(_Cell(value_1419))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1421 = _roots.keep(local_t2p_l244_a1c0e986e2_1419)
                                    value_1422 = value_1421
                                value_1423 = _Cell(value_1422)
                                _stmt_stack[-1].append(value_1423)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1424 = "Date"
                                        value_1425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1424,))
                                        value_1426 = -(1.0)
                                        value_1427 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1425, "", value_1426)
                                        local_t2p_l245_2dbae27358_1427 = _roots.bind(_Cell(value_1427))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1429 = _roots.keep(local_t2p_l245_2dbae27358_1427)
                                    value_1430 = value_1429
                                value_1431 = _Cell(value_1430)
                                _stmt_stack[-1].append(value_1431)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1433 = -(1.0)
                                        value_1434 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1432, "", value_1433)
                                        local_t2p_l246_0cb76d6b74_1434 = _roots.bind(_Cell(value_1434))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1436 = _roots.keep(local_t2p_l246_0cb76d6b74_1434)
                                    value_1437 = value_1436
                                value_1438 = _Cell(value_1437)
                                _stmt_stack[-1].append(value_1438)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1440 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("now", False, False, True, True, False, False, value_1439, "now", 0.0)
                                        local_t2p_l247_8ba40fafca_1440 = _roots.bind(_Cell(value_1440))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1442 = _roots.keep(local_t2p_l247_8ba40fafca_1440)
                                    value_1443 = value_1442
                                value_1444 = _Cell(value_1443)
                                _stmt_stack[-1].append(value_1444)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1446 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("parse", False, False, True, True, False, False, value_1445, "parse", 1.0)
                                        local_t2p_l248_babe08786a_1446 = _roots.bind(_Cell(value_1446))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1448 = _roots.keep(local_t2p_l248_babe08786a_1446)
                                    value_1449 = value_1448
                                value_1450 = _Cell(value_1449)
                                _stmt_stack[-1].append(value_1450)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1452 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("UTC", False, False, True, True, False, False, value_1451, "UTC", 7.0)
                                        local_t2p_l249_fdaedc4341_1452 = _roots.bind(_Cell(value_1452))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1454 = _roots.keep(local_t2p_l249_fdaedc4341_1452)
                                    value_1455 = value_1454
                                value_1456 = _Cell(value_1455)
                                _stmt_stack[-1].append(value_1456)
                                value_1457 = _roots.keep(_Vector([value_1423, value_1431, value_1438, value_1444, value_1450, value_1456], 6))
                                local_t2p_l250_56655f14ae_1457 = _roots.bind(_Cell(value_1457))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1459 = _roots.keep(local_t2p_l250_56655f14ae_1457)
                            value_1460 = value_1459
                        _roots.operands[0].append(value_1460)
                        return value_1460
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1461 = local_t2p_l32_adacdc6612_0.get()
                value_1462 = value_1461 == "Proxy"
                if value_1462:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1463 = 2.0
                                        value_1464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1463,))
                                        value_1465 = -(1.0)
                                        value_1466 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1464, "", value_1465)
                                        local_t2p_l251_ee109d0e5e_1466 = _roots.bind(_Cell(value_1466))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1468 = _roots.keep(local_t2p_l251_ee109d0e5e_1466)
                                    value_1469 = value_1468
                                value_1470 = _Cell(value_1469)
                                _stmt_stack[-1].append(value_1470)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1471 = "Proxy"
                                        value_1472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1471,))
                                        value_1473 = -(1.0)
                                        value_1474 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1472, "", value_1473)
                                        local_t2p_l252_8ef0626be3_1474 = _roots.bind(_Cell(value_1474))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1476 = _roots.keep(local_t2p_l252_8ef0626be3_1474)
                                    value_1477 = value_1476
                                value_1478 = _Cell(value_1477)
                                _stmt_stack[-1].append(value_1478)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1480 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("revocable", False, False, True, True, False, False, value_1479, "revocable", 2.0)
                                        local_t2p_l253_976a7ba71d_1480 = _roots.bind(_Cell(value_1480))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1482 = _roots.keep(local_t2p_l253_976a7ba71d_1480)
                                    value_1483 = value_1482
                                value_1484 = _Cell(value_1483)
                                _stmt_stack[-1].append(value_1484)
                                value_1485 = _roots.keep(_Vector([value_1470, value_1478, value_1484], 3))
                                local_t2p_l254_9eb1c5a67d_1485 = _roots.bind(_Cell(value_1485))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1487 = _roots.keep(local_t2p_l254_9eb1c5a67d_1485)
                            value_1488 = value_1487
                        _roots.operands[0].append(value_1488)
                        return value_1488
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1489 = local_t2p_l32_adacdc6612_0.get()
                value_1490 = value_1489 == "Error"
                if value_1490:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1491 = 1.0
                                        value_1492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1491,))
                                        value_1493 = -(1.0)
                                        value_1494 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1492, "", value_1493)
                                        local_t2p_l255_f3b5395029_1494 = _roots.bind(_Cell(value_1494))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1496 = _roots.keep(local_t2p_l255_f3b5395029_1494)
                                    value_1497 = value_1496
                                value_1498 = _Cell(value_1497)
                                _stmt_stack[-1].append(value_1498)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1499 = "Error"
                                        value_1500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1499,))
                                        value_1501 = -(1.0)
                                        value_1502 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1500, "", value_1501)
                                        local_t2p_l256_f6bd75e590_1502 = _roots.bind(_Cell(value_1502))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1504 = _roots.keep(local_t2p_l256_f6bd75e590_1502)
                                    value_1505 = value_1504
                                value_1506 = _Cell(value_1505)
                                _stmt_stack[-1].append(value_1506)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1508 = -(1.0)
                                        value_1509 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1507, "", value_1508)
                                        local_t2p_l257_5f50f1db47_1509 = _roots.bind(_Cell(value_1509))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1511 = _roots.keep(local_t2p_l257_5f50f1db47_1509)
                                    value_1512 = value_1511
                                value_1513 = _Cell(value_1512)
                                _stmt_stack[-1].append(value_1513)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1515 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("captureStackTrace", False, False, True, True, False, False, value_1514, "captureStackTrace", 2.0)
                                        local_t2p_l258_e93f55970c_1515 = _roots.bind(_Cell(value_1515))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1517 = _roots.keep(local_t2p_l258_e93f55970c_1515)
                                    value_1518 = value_1517
                                value_1519 = _Cell(value_1518)
                                _stmt_stack[-1].append(value_1519)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1521 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prepareStackTrace", False, False, True, True, False, False, value_1520, "ErrorPrepareStackTrace", 2.0)
                                        local_t2p_l259_a965fa378c_1521 = _roots.bind(_Cell(value_1521))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1523 = _roots.keep(local_t2p_l259_a965fa378c_1521)
                                    value_1524 = value_1523
                                value_1525 = _Cell(value_1524)
                                _stmt_stack[-1].append(value_1525)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1527 = -(1.0)
                                        value_1528 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("stackTraceLimit", False, True, True, True, False, False, value_1526, "", value_1527)
                                        local_t2p_l260_14554628c3_1528 = _roots.bind(_Cell(value_1528))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1530 = _roots.keep(local_t2p_l260_14554628c3_1528)
                                    value_1531 = value_1530
                                value_1532 = _Cell(value_1531)
                                _stmt_stack[-1].append(value_1532)
                                value_1533 = _roots.keep(_Vector([value_1498, value_1506, value_1513, value_1519, value_1525, value_1532], 6))
                                local_t2p_l261_2cf8e99793_1533 = _roots.bind(_Cell(value_1533))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1535 = _roots.keep(local_t2p_l261_2cf8e99793_1533)
                            value_1536 = value_1535
                        _roots.operands[0].append(value_1536)
                        return value_1536
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1537 = local_t2p_l32_adacdc6612_0.get()
                value_1538 = value_1537 == "TypeError"
                if value_1538:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1539 = 1.0
                                        value_1540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1539,))
                                        value_1541 = -(1.0)
                                        value_1542 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1540, "", value_1541)
                                        local_t2p_l262_1a84a42345_1542 = _roots.bind(_Cell(value_1542))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1544 = _roots.keep(local_t2p_l262_1a84a42345_1542)
                                    value_1545 = value_1544
                                value_1546 = _Cell(value_1545)
                                _stmt_stack[-1].append(value_1546)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1547 = "TypeError"
                                        value_1548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1547,))
                                        value_1549 = -(1.0)
                                        value_1550 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1548, "", value_1549)
                                        local_t2p_l263_8a9df07565_1550 = _roots.bind(_Cell(value_1550))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1552 = _roots.keep(local_t2p_l263_8a9df07565_1550)
                                    value_1553 = value_1552
                                value_1554 = _Cell(value_1553)
                                _stmt_stack[-1].append(value_1554)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1556 = -(1.0)
                                        value_1557 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1555, "", value_1556)
                                        local_t2p_l264_f5e4a8caf5_1557 = _roots.bind(_Cell(value_1557))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1559 = _roots.keep(local_t2p_l264_f5e4a8caf5_1557)
                                    value_1560 = value_1559
                                value_1561 = _Cell(value_1560)
                                _stmt_stack[-1].append(value_1561)
                                value_1562 = _roots.keep(_Vector([value_1546, value_1554, value_1561], 3))
                                local_t2p_l265_b22032509d_1562 = _roots.bind(_Cell(value_1562))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1564 = _roots.keep(local_t2p_l265_b22032509d_1562)
                            value_1565 = value_1564
                        _roots.operands[0].append(value_1565)
                        return value_1565
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1566 = local_t2p_l32_adacdc6612_0.get()
                value_1567 = value_1566 == "RangeError"
                if value_1567:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1568 = 1.0
                                        value_1569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1568,))
                                        value_1570 = -(1.0)
                                        value_1571 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1569, "", value_1570)
                                        local_t2p_l266_fee92970db_1571 = _roots.bind(_Cell(value_1571))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1573 = _roots.keep(local_t2p_l266_fee92970db_1571)
                                    value_1574 = value_1573
                                value_1575 = _Cell(value_1574)
                                _stmt_stack[-1].append(value_1575)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1576 = "RangeError"
                                        value_1577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1576,))
                                        value_1578 = -(1.0)
                                        value_1579 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1577, "", value_1578)
                                        local_t2p_l267_652bd99482_1579 = _roots.bind(_Cell(value_1579))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1581 = _roots.keep(local_t2p_l267_652bd99482_1579)
                                    value_1582 = value_1581
                                value_1583 = _Cell(value_1582)
                                _stmt_stack[-1].append(value_1583)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1585 = -(1.0)
                                        value_1586 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1584, "", value_1585)
                                        local_t2p_l268_7121389634_1586 = _roots.bind(_Cell(value_1586))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1588 = _roots.keep(local_t2p_l268_7121389634_1586)
                                    value_1589 = value_1588
                                value_1590 = _Cell(value_1589)
                                _stmt_stack[-1].append(value_1590)
                                value_1591 = _roots.keep(_Vector([value_1575, value_1583, value_1590], 3))
                                local_t2p_l269_2fffba3d24_1591 = _roots.bind(_Cell(value_1591))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1593 = _roots.keep(local_t2p_l269_2fffba3d24_1591)
                            value_1594 = value_1593
                        _roots.operands[0].append(value_1594)
                        return value_1594
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1595 = local_t2p_l32_adacdc6612_0.get()
                value_1596 = value_1595 == "SyntaxError"
                if value_1596:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1597 = 1.0
                                        value_1598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1597,))
                                        value_1599 = -(1.0)
                                        value_1600 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1598, "", value_1599)
                                        local_t2p_l270_e75ef8568a_1600 = _roots.bind(_Cell(value_1600))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1602 = _roots.keep(local_t2p_l270_e75ef8568a_1600)
                                    value_1603 = value_1602
                                value_1604 = _Cell(value_1603)
                                _stmt_stack[-1].append(value_1604)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1605 = "SyntaxError"
                                        value_1606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1605,))
                                        value_1607 = -(1.0)
                                        value_1608 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1606, "", value_1607)
                                        local_t2p_l271_bf8de92c10_1608 = _roots.bind(_Cell(value_1608))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1610 = _roots.keep(local_t2p_l271_bf8de92c10_1608)
                                    value_1611 = value_1610
                                value_1612 = _Cell(value_1611)
                                _stmt_stack[-1].append(value_1612)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1614 = -(1.0)
                                        value_1615 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1613, "", value_1614)
                                        local_t2p_l272_de3e04135b_1615 = _roots.bind(_Cell(value_1615))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1617 = _roots.keep(local_t2p_l272_de3e04135b_1615)
                                    value_1618 = value_1617
                                value_1619 = _Cell(value_1618)
                                _stmt_stack[-1].append(value_1619)
                                value_1620 = _roots.keep(_Vector([value_1604, value_1612, value_1619], 3))
                                local_t2p_l273_599ca134c8_1620 = _roots.bind(_Cell(value_1620))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1622 = _roots.keep(local_t2p_l273_599ca134c8_1620)
                            value_1623 = value_1622
                        _roots.operands[0].append(value_1623)
                        return value_1623
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1624 = local_t2p_l32_adacdc6612_0.get()
                value_1625 = value_1624 == "ReferenceError"
                if value_1625:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1626 = 1.0
                                        value_1627 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1626,))
                                        value_1628 = -(1.0)
                                        value_1629 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_1627, "", value_1628)
                                        local_t2p_l274_814c01004e_1629 = _roots.bind(_Cell(value_1629))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1631 = _roots.keep(local_t2p_l274_814c01004e_1629)
                                    value_1632 = value_1631
                                value_1633 = _Cell(value_1632)
                                _stmt_stack[-1].append(value_1633)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1634 = "ReferenceError"
                                        value_1635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1634,))
                                        value_1636 = -(1.0)
                                        value_1637 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_1635, "", value_1636)
                                        local_t2p_l275_13f950b6f8_1637 = _roots.bind(_Cell(value_1637))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1639 = _roots.keep(local_t2p_l275_13f950b6f8_1637)
                                    value_1640 = value_1639
                                value_1641 = _Cell(value_1640)
                                _stmt_stack[-1].append(value_1641)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1643 = -(1.0)
                                        value_1644 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_1642, "", value_1643)
                                        local_t2p_l276_55f02fefb6_1644 = _roots.bind(_Cell(value_1644))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1646 = _roots.keep(local_t2p_l276_55f02fefb6_1644)
                                    value_1647 = value_1646
                                value_1648 = _Cell(value_1647)
                                _stmt_stack[-1].append(value_1648)
                                value_1649 = _roots.keep(_Vector([value_1633, value_1641, value_1648], 3))
                                local_t2p_l277_0aa4415d08_1649 = _roots.bind(_Cell(value_1649))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1651 = _roots.keep(local_t2p_l277_0aa4415d08_1649)
                            value_1652 = value_1651
                        _roots.operands[0].append(value_1652)
                        return value_1652
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1653 = local_t2p_l32_adacdc6612_0.get()
                value_1654 = value_1653 == "Object.prototype"
                if value_1654:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1656 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_1655, "Object", 1.0)
                                        local_t2p_l278_ed361bf816_1656 = _roots.bind(_Cell(value_1656))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1658 = _roots.keep(local_t2p_l278_ed361bf816_1656)
                                    value_1659 = value_1658
                                value_1660 = _Cell(value_1659)
                                _stmt_stack[-1].append(value_1660)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1662 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__defineGetter__", False, False, True, True, False, False, value_1661, "__defineGetter__", 2.0)
                                        local_t2p_l279_6d31a1df08_1662 = _roots.bind(_Cell(value_1662))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1664 = _roots.keep(local_t2p_l279_6d31a1df08_1662)
                                    value_1665 = value_1664
                                value_1666 = _Cell(value_1665)
                                _stmt_stack[-1].append(value_1666)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1668 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__defineSetter__", False, False, True, True, False, False, value_1667, "__defineSetter__", 2.0)
                                        local_t2p_l280_ccb2842d97_1668 = _roots.bind(_Cell(value_1668))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1670 = _roots.keep(local_t2p_l280_ccb2842d97_1668)
                                    value_1671 = value_1670
                                value_1672 = _Cell(value_1671)
                                _stmt_stack[-1].append(value_1672)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1674 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasOwnProperty", False, False, True, True, False, False, value_1673, "hasOwnProperty", 1.0)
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
                                with _roots.heap.scope_context:
                                    try:
                                        value_1679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1680 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__lookupGetter__", False, False, True, True, False, False, value_1679, "__lookupGetter__", 1.0)
                                        local_t2p_l282_eccd916f33_1680 = _roots.bind(_Cell(value_1680))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1682 = _roots.keep(local_t2p_l282_eccd916f33_1680)
                                    value_1683 = value_1682
                                value_1684 = _Cell(value_1683)
                                _stmt_stack[-1].append(value_1684)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1686 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__lookupSetter__", False, False, True, True, False, False, value_1685, "__lookupSetter__", 1.0)
                                        local_t2p_l283_a60f7df81f_1686 = _roots.bind(_Cell(value_1686))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1688 = _roots.keep(local_t2p_l283_a60f7df81f_1686)
                                    value_1689 = value_1688
                                value_1690 = _Cell(value_1689)
                                _stmt_stack[-1].append(value_1690)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1692 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isPrototypeOf", False, False, True, True, False, False, value_1691, "isPrototypeOf", 1.0)
                                        local_t2p_l284_dfa7d30a39_1692 = _roots.bind(_Cell(value_1692))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1694 = _roots.keep(local_t2p_l284_dfa7d30a39_1692)
                                    value_1695 = value_1694
                                value_1696 = _Cell(value_1695)
                                _stmt_stack[-1].append(value_1696)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1698 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("propertyIsEnumerable", False, False, True, True, False, False, value_1697, "propertyIsEnumerable", 1.0)
                                        local_t2p_l285_2425caa580_1698 = _roots.bind(_Cell(value_1698))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1700 = _roots.keep(local_t2p_l285_2425caa580_1698)
                                    value_1701 = value_1700
                                value_1702 = _Cell(value_1701)
                                _stmt_stack[-1].append(value_1702)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1703 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1704 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_1703, "toString", 0.0)
                                        local_t2p_l286_8dc26dbca8_1704 = _roots.bind(_Cell(value_1704))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1706 = _roots.keep(local_t2p_l286_8dc26dbca8_1704)
                                    value_1707 = value_1706
                                value_1708 = _Cell(value_1707)
                                _stmt_stack[-1].append(value_1708)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1710 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_1709, "valueOf", 0.0)
                                        local_t2p_l287_01dde00aec_1710 = _roots.bind(_Cell(value_1710))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1712 = _roots.keep(local_t2p_l287_01dde00aec_1710)
                                    value_1713 = value_1712
                                value_1714 = _Cell(value_1713)
                                _stmt_stack[-1].append(value_1714)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1716 = -(1.0)
                                        value_1717 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("__proto__", False, False, True, False, True, False, value_1715, "", value_1716)
                                        local_t2p_l288_8122bdc4d3_1717 = _roots.bind(_Cell(value_1717))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1719 = _roots.keep(local_t2p_l288_8122bdc4d3_1717)
                                    value_1720 = value_1719
                                value_1721 = _Cell(value_1720)
                                _stmt_stack[-1].append(value_1721)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1722 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1723 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_1722, "toLocaleString", 0.0)
                                        local_t2p_l289_4cb4af9464_1723 = _roots.bind(_Cell(value_1723))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1725 = _roots.keep(local_t2p_l289_4cb4af9464_1723)
                                    value_1726 = value_1725
                                value_1727 = _Cell(value_1726)
                                _stmt_stack[-1].append(value_1727)
                                value_1728 = _roots.keep(_Vector([value_1660, value_1666, value_1672, value_1678, value_1684, value_1690, value_1696, value_1702, value_1708, value_1714, value_1721, value_1727], 12))
                                local_t2p_l290_3751000242_1728 = _roots.bind(_Cell(value_1728))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1730 = _roots.keep(local_t2p_l290_3751000242_1728)
                            value_1731 = value_1730
                        _roots.operands[0].append(value_1731)
                        return value_1731
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1732 = local_t2p_l32_adacdc6612_0.get()
                value_1733 = value_1732 == "Array.prototype"
                if value_1733:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1735 = -(1.0)
                                        value_1736 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, False, True, False, False, value_1734, "", value_1735)
                                        local_t2p_l291_5809a249c8_1736 = _roots.bind(_Cell(value_1736))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1738 = _roots.keep(local_t2p_l291_5809a249c8_1736)
                                    value_1739 = value_1738
                                value_1740 = _Cell(value_1739)
                                _stmt_stack[-1].append(value_1740)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1741 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1742 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_1741, "Array", 1.0)
                                        local_t2p_l292_88a9b18506_1742 = _roots.bind(_Cell(value_1742))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1744 = _roots.keep(local_t2p_l292_88a9b18506_1742)
                                    value_1745 = value_1744
                                value_1746 = _Cell(value_1745)
                                _stmt_stack[-1].append(value_1746)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1748 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("at", False, False, True, True, False, False, value_1747, "at", 1.0)
                                        local_t2p_l293_f687b2b006_1748 = _roots.bind(_Cell(value_1748))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1750 = _roots.keep(local_t2p_l293_f687b2b006_1748)
                                    value_1751 = value_1750
                                value_1752 = _Cell(value_1751)
                                _stmt_stack[-1].append(value_1752)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1753 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1754 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("concat", False, False, True, True, False, False, value_1753, "concat", 1.0)
                                        local_t2p_l294_45012bf809_1754 = _roots.bind(_Cell(value_1754))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1756 = _roots.keep(local_t2p_l294_45012bf809_1754)
                                    value_1757 = value_1756
                                value_1758 = _Cell(value_1757)
                                _stmt_stack[-1].append(value_1758)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1759 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1760 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("copyWithin", False, False, True, True, False, False, value_1759, "copyWithin", 2.0)
                                        local_t2p_l295_2000fa4f39_1760 = _roots.bind(_Cell(value_1760))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1762 = _roots.keep(local_t2p_l295_2000fa4f39_1760)
                                    value_1763 = value_1762
                                value_1764 = _Cell(value_1763)
                                _stmt_stack[-1].append(value_1764)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1766 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fill", False, False, True, True, False, False, value_1765, "fill", 1.0)
                                        local_t2p_l296_e9b6d1fa5b_1766 = _roots.bind(_Cell(value_1766))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1768 = _roots.keep(local_t2p_l296_e9b6d1fa5b_1766)
                                    value_1769 = value_1768
                                value_1770 = _Cell(value_1769)
                                _stmt_stack[-1].append(value_1770)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1771 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1772 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("find", False, False, True, True, False, False, value_1771, "find", 1.0)
                                        local_t2p_l297_2848b409cc_1772 = _roots.bind(_Cell(value_1772))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1774 = _roots.keep(local_t2p_l297_2848b409cc_1772)
                                    value_1775 = value_1774
                                value_1776 = _Cell(value_1775)
                                _stmt_stack[-1].append(value_1776)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1777 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1778 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("findIndex", False, False, True, True, False, False, value_1777, "findIndex", 1.0)
                                        local_t2p_l298_485020c907_1778 = _roots.bind(_Cell(value_1778))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1780 = _roots.keep(local_t2p_l298_485020c907_1778)
                                    value_1781 = value_1780
                                value_1782 = _Cell(value_1781)
                                _stmt_stack[-1].append(value_1782)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1784 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("findLast", False, False, True, True, False, False, value_1783, "findLast", 1.0)
                                        local_t2p_l299_75376850f1_1784 = _roots.bind(_Cell(value_1784))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1786 = _roots.keep(local_t2p_l299_75376850f1_1784)
                                    value_1787 = value_1786
                                value_1788 = _Cell(value_1787)
                                _stmt_stack[-1].append(value_1788)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1790 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("findLastIndex", False, False, True, True, False, False, value_1789, "findLastIndex", 1.0)
                                        local_t2p_l300_5837fcac6d_1790 = _roots.bind(_Cell(value_1790))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1792 = _roots.keep(local_t2p_l300_5837fcac6d_1790)
                                    value_1793 = value_1792
                                value_1794 = _Cell(value_1793)
                                _stmt_stack[-1].append(value_1794)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1795 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1796 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastIndexOf", False, False, True, True, False, False, value_1795, "lastIndexOf", 1.0)
                                        local_t2p_l301_ffbfeb1fe0_1796 = _roots.bind(_Cell(value_1796))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1798 = _roots.keep(local_t2p_l301_ffbfeb1fe0_1796)
                                    value_1799 = value_1798
                                value_1800 = _Cell(value_1799)
                                _stmt_stack[-1].append(value_1800)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1801 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1802 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("pop", False, False, True, True, False, False, value_1801, "pop", 0.0)
                                        local_t2p_l302_10e8864d93_1802 = _roots.bind(_Cell(value_1802))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1804 = _roots.keep(local_t2p_l302_10e8864d93_1802)
                                    value_1805 = value_1804
                                value_1806 = _Cell(value_1805)
                                _stmt_stack[-1].append(value_1806)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1808 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("push", False, False, True, True, False, False, value_1807, "push", 1.0)
                                        local_t2p_l303_3e82642130_1808 = _roots.bind(_Cell(value_1808))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1810 = _roots.keep(local_t2p_l303_3e82642130_1808)
                                    value_1811 = value_1810
                                value_1812 = _Cell(value_1811)
                                _stmt_stack[-1].append(value_1812)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1813 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1814 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reverse", False, False, True, True, False, False, value_1813, "reverse", 0.0)
                                        local_t2p_l304_f7bf752b09_1814 = _roots.bind(_Cell(value_1814))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1816 = _roots.keep(local_t2p_l304_f7bf752b09_1814)
                                    value_1817 = value_1816
                                value_1818 = _Cell(value_1817)
                                _stmt_stack[-1].append(value_1818)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1820 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("shift", False, False, True, True, False, False, value_1819, "shift", 0.0)
                                        local_t2p_l305_b60955803d_1820 = _roots.bind(_Cell(value_1820))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1822 = _roots.keep(local_t2p_l305_b60955803d_1820)
                                    value_1823 = value_1822
                                value_1824 = _Cell(value_1823)
                                _stmt_stack[-1].append(value_1824)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1826 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unshift", False, False, True, True, False, False, value_1825, "unshift", 1.0)
                                        local_t2p_l306_e215249c92_1826 = _roots.bind(_Cell(value_1826))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1828 = _roots.keep(local_t2p_l306_e215249c92_1826)
                                    value_1829 = value_1828
                                value_1830 = _Cell(value_1829)
                                _stmt_stack[-1].append(value_1830)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1832 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("slice", False, False, True, True, False, False, value_1831, "slice", 2.0)
                                        local_t2p_l307_165bfd6498_1832 = _roots.bind(_Cell(value_1832))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1834 = _roots.keep(local_t2p_l307_165bfd6498_1832)
                                    value_1835 = value_1834
                                value_1836 = _Cell(value_1835)
                                _stmt_stack[-1].append(value_1836)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1838 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sort", False, False, True, True, False, False, value_1837, "sort", 1.0)
                                        local_t2p_l308_3e54626ab3_1838 = _roots.bind(_Cell(value_1838))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1840 = _roots.keep(local_t2p_l308_3e54626ab3_1838)
                                    value_1841 = value_1840
                                value_1842 = _Cell(value_1841)
                                _stmt_stack[-1].append(value_1842)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1843 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1844 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("splice", False, False, True, True, False, False, value_1843, "splice", 2.0)
                                        local_t2p_l309_1a90556cb8_1844 = _roots.bind(_Cell(value_1844))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1846 = _roots.keep(local_t2p_l309_1a90556cb8_1844)
                                    value_1847 = value_1846
                                value_1848 = _Cell(value_1847)
                                _stmt_stack[-1].append(value_1848)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1849 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1850 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("includes", False, False, True, True, False, False, value_1849, "includes", 1.0)
                                        local_t2p_l310_3975a271aa_1850 = _roots.bind(_Cell(value_1850))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1852 = _roots.keep(local_t2p_l310_3975a271aa_1850)
                                    value_1853 = value_1852
                                value_1854 = _Cell(value_1853)
                                _stmt_stack[-1].append(value_1854)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1856 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("indexOf", False, False, True, True, False, False, value_1855, "indexOf", 1.0)
                                        local_t2p_l311_53ad2dc0e0_1856 = _roots.bind(_Cell(value_1856))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1858 = _roots.keep(local_t2p_l311_53ad2dc0e0_1856)
                                    value_1859 = value_1858
                                value_1860 = _Cell(value_1859)
                                _stmt_stack[-1].append(value_1860)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1862 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("join", False, False, True, True, False, False, value_1861, "join", 1.0)
                                        local_t2p_l312_ab6f8b126c_1862 = _roots.bind(_Cell(value_1862))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1864 = _roots.keep(local_t2p_l312_ab6f8b126c_1862)
                                    value_1865 = value_1864
                                value_1866 = _Cell(value_1865)
                                _stmt_stack[-1].append(value_1866)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1867 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1868 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keys", False, False, True, True, False, False, value_1867, "keys", 0.0)
                                        local_t2p_l313_f74b5ddcdd_1868 = _roots.bind(_Cell(value_1868))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1870 = _roots.keep(local_t2p_l313_f74b5ddcdd_1868)
                                    value_1871 = value_1870
                                value_1872 = _Cell(value_1871)
                                _stmt_stack[-1].append(value_1872)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1873 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1874 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("entries", False, False, True, True, False, False, value_1873, "entries", 0.0)
                                        local_t2p_l314_1c638b37ab_1874 = _roots.bind(_Cell(value_1874))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1876 = _roots.keep(local_t2p_l314_1c638b37ab_1874)
                                    value_1877 = value_1876
                                value_1878 = _Cell(value_1877)
                                _stmt_stack[-1].append(value_1878)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1879 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1880 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("values", False, False, True, True, False, False, value_1879, "values", 0.0)
                                        local_t2p_l315_124c45f2b1_1880 = _roots.bind(_Cell(value_1880))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1882 = _roots.keep(local_t2p_l315_124c45f2b1_1880)
                                    value_1883 = value_1882
                                value_1884 = _Cell(value_1883)
                                _stmt_stack[-1].append(value_1884)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1885 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1886 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_1885, "forEach", 1.0)
                                        local_t2p_l316_152145f1e3_1886 = _roots.bind(_Cell(value_1886))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1888 = _roots.keep(local_t2p_l316_152145f1e3_1886)
                                    value_1889 = value_1888
                                value_1890 = _Cell(value_1889)
                                _stmt_stack[-1].append(value_1890)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1892 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("filter", False, False, True, True, False, False, value_1891, "filter", 1.0)
                                        local_t2p_l317_421895d534_1892 = _roots.bind(_Cell(value_1892))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1894 = _roots.keep(local_t2p_l317_421895d534_1892)
                                    value_1895 = value_1894
                                value_1896 = _Cell(value_1895)
                                _stmt_stack[-1].append(value_1896)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1897 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1898 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flat", False, False, True, True, False, False, value_1897, "flat", 0.0)
                                        local_t2p_l318_9016ab678c_1898 = _roots.bind(_Cell(value_1898))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1900 = _roots.keep(local_t2p_l318_9016ab678c_1898)
                                    value_1901 = value_1900
                                value_1902 = _Cell(value_1901)
                                _stmt_stack[-1].append(value_1902)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1903 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1904 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flatMap", False, False, True, True, False, False, value_1903, "flatMap", 1.0)
                                        local_t2p_l319_55f9447d0a_1904 = _roots.bind(_Cell(value_1904))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1906 = _roots.keep(local_t2p_l319_55f9447d0a_1904)
                                    value_1907 = value_1906
                                value_1908 = _Cell(value_1907)
                                _stmt_stack[-1].append(value_1908)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1909 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1910 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("map", False, False, True, True, False, False, value_1909, "map", 1.0)
                                        local_t2p_l320_011cf9de93_1910 = _roots.bind(_Cell(value_1910))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1912 = _roots.keep(local_t2p_l320_011cf9de93_1910)
                                    value_1913 = value_1912
                                value_1914 = _Cell(value_1913)
                                _stmt_stack[-1].append(value_1914)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1916 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("every", False, False, True, True, False, False, value_1915, "every", 1.0)
                                        local_t2p_l321_fbd27d887b_1916 = _roots.bind(_Cell(value_1916))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1918 = _roots.keep(local_t2p_l321_fbd27d887b_1916)
                                    value_1919 = value_1918
                                value_1920 = _Cell(value_1919)
                                _stmt_stack[-1].append(value_1920)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1921 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1922 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("some", False, False, True, True, False, False, value_1921, "some", 1.0)
                                        local_t2p_l322_de35ee4485_1922 = _roots.bind(_Cell(value_1922))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1924 = _roots.keep(local_t2p_l322_de35ee4485_1922)
                                    value_1925 = value_1924
                                value_1926 = _Cell(value_1925)
                                _stmt_stack[-1].append(value_1926)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1927 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1928 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reduce", False, False, True, True, False, False, value_1927, "reduce", 1.0)
                                        local_t2p_l323_ed570822ba_1928 = _roots.bind(_Cell(value_1928))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1930 = _roots.keep(local_t2p_l323_ed570822ba_1928)
                                    value_1931 = value_1930
                                value_1932 = _Cell(value_1931)
                                _stmt_stack[-1].append(value_1932)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1933 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1934 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reduceRight", False, False, True, True, False, False, value_1933, "reduceRight", 1.0)
                                        local_t2p_l324_b4cf9a5979_1934 = _roots.bind(_Cell(value_1934))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1936 = _roots.keep(local_t2p_l324_b4cf9a5979_1934)
                                    value_1937 = value_1936
                                value_1938 = _Cell(value_1937)
                                _stmt_stack[-1].append(value_1938)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1939 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1940 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toReversed", False, False, True, True, False, False, value_1939, "toReversed", 0.0)
                                        local_t2p_l325_70cef00322_1940 = _roots.bind(_Cell(value_1940))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1942 = _roots.keep(local_t2p_l325_70cef00322_1940)
                                    value_1943 = value_1942
                                value_1944 = _Cell(value_1943)
                                _stmt_stack[-1].append(value_1944)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1945 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1946 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toSorted", False, False, True, True, False, False, value_1945, "toSorted", 1.0)
                                        local_t2p_l326_c078a6d1d4_1946 = _roots.bind(_Cell(value_1946))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1948 = _roots.keep(local_t2p_l326_c078a6d1d4_1946)
                                    value_1949 = value_1948
                                value_1950 = _Cell(value_1949)
                                _stmt_stack[-1].append(value_1950)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1951 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1952 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toSpliced", False, False, True, True, False, False, value_1951, "toSpliced", 2.0)
                                        local_t2p_l327_e6eb69a503_1952 = _roots.bind(_Cell(value_1952))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1954 = _roots.keep(local_t2p_l327_e6eb69a503_1952)
                                    value_1955 = value_1954
                                value_1956 = _Cell(value_1955)
                                _stmt_stack[-1].append(value_1956)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1957 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1958 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("with", False, False, True, True, False, False, value_1957, "with", 2.0)
                                        local_t2p_l328_670452ffce_1958 = _roots.bind(_Cell(value_1958))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1960 = _roots.keep(local_t2p_l328_670452ffce_1958)
                                    value_1961 = value_1960
                                value_1962 = _Cell(value_1961)
                                _stmt_stack[-1].append(value_1962)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1963 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1964 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_1963, "toLocaleString", 0.0)
                                        local_t2p_l329_66e44cccec_1964 = _roots.bind(_Cell(value_1964))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1966 = _roots.keep(local_t2p_l329_66e44cccec_1964)
                                    value_1967 = value_1966
                                value_1968 = _Cell(value_1967)
                                _stmt_stack[-1].append(value_1968)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1969 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1970 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_1969, "toString", 0.0)
                                        local_t2p_l330_a7a556d2e6_1970 = _roots.bind(_Cell(value_1970))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1972 = _roots.keep(local_t2p_l330_a7a556d2e6_1970)
                                    value_1973 = value_1972
                                value_1974 = _Cell(value_1973)
                                _stmt_stack[-1].append(value_1974)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1975 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1976 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_1975, "values", 0.0)
                                        local_t2p_l331_04a0b96ad3_1976 = _roots.bind(_Cell(value_1976))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1978 = _roots.keep(local_t2p_l331_04a0b96ad3_1976)
                                    value_1979 = value_1978
                                value_1980 = _Cell(value_1979)
                                _stmt_stack[-1].append(value_1980)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1981 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1982 = -(1.0)
                                        value_1983 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unscopables", True, False, True, False, False, False, value_1981, "", value_1982)
                                        local_t2p_l332_2e8e5cea2c_1983 = _roots.bind(_Cell(value_1983))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1985 = _roots.keep(local_t2p_l332_2e8e5cea2c_1983)
                                    value_1986 = value_1985
                                value_1987 = _Cell(value_1986)
                                _stmt_stack[-1].append(value_1987)
                                value_1988 = _roots.keep(_Vector([value_1740, value_1746, value_1752, value_1758, value_1764, value_1770, value_1776, value_1782, value_1788, value_1794, value_1800, value_1806, value_1812, value_1818, value_1824, value_1830, value_1836, value_1842, value_1848, value_1854, value_1860, value_1866, value_1872, value_1878, value_1884, value_1890, value_1896, value_1902, value_1908, value_1914, value_1920, value_1926, value_1932, value_1938, value_1944, value_1950, value_1956, value_1962, value_1968, value_1974, value_1980, value_1987], 42))
                                local_t2p_l333_c4a0bbdee7_1988 = _roots.bind(_Cell(value_1988))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1990 = _roots.keep(local_t2p_l333_c4a0bbdee7_1988)
                            value_1991 = value_1990
                        _roots.operands[0].append(value_1991)
                        return value_1991
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1992 = local_t2p_l32_adacdc6612_0.get()
                value_1993 = value_1992 == "Number.prototype"
                if value_1993:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1994 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1995 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_1994, "Number", 1.0)
                                        local_t2p_l334_b526001ead_1995 = _roots.bind(_Cell(value_1995))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1997 = _roots.keep(local_t2p_l334_b526001ead_1995)
                                    value_1998 = value_1997
                                value_1999 = _Cell(value_1998)
                                _stmt_stack[-1].append(value_1999)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2000 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2001 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toExponential", False, False, True, True, False, False, value_2000, "toExponential", 1.0)
                                        local_t2p_l335_a902c26e78_2001 = _roots.bind(_Cell(value_2001))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2003 = _roots.keep(local_t2p_l335_a902c26e78_2001)
                                    value_2004 = value_2003
                                value_2005 = _Cell(value_2004)
                                _stmt_stack[-1].append(value_2005)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2006 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2007 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toFixed", False, False, True, True, False, False, value_2006, "toFixed", 1.0)
                                        local_t2p_l336_38fbb941ca_2007 = _roots.bind(_Cell(value_2007))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2009 = _roots.keep(local_t2p_l336_38fbb941ca_2007)
                                    value_2010 = value_2009
                                value_2011 = _Cell(value_2010)
                                _stmt_stack[-1].append(value_2011)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2012 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2013 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrecision", False, False, True, True, False, False, value_2012, "toPrecision", 1.0)
                                        local_t2p_l337_e2a8cb9c5b_2013 = _roots.bind(_Cell(value_2013))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2015 = _roots.keep(local_t2p_l337_e2a8cb9c5b_2013)
                                    value_2016 = value_2015
                                value_2017 = _Cell(value_2016)
                                _stmt_stack[-1].append(value_2017)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2018 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2019 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2018, "toString", 1.0)
                                        local_t2p_l338_73e917c1d2_2019 = _roots.bind(_Cell(value_2019))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2021 = _roots.keep(local_t2p_l338_73e917c1d2_2019)
                                    value_2022 = value_2021
                                value_2023 = _Cell(value_2022)
                                _stmt_stack[-1].append(value_2023)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2025 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_2024, "valueOf", 0.0)
                                        local_t2p_l339_697156627f_2025 = _roots.bind(_Cell(value_2025))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2027 = _roots.keep(local_t2p_l339_697156627f_2025)
                                    value_2028 = value_2027
                                value_2029 = _Cell(value_2028)
                                _stmt_stack[-1].append(value_2029)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2030 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2031 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_2030, "toLocaleString", 0.0)
                                        local_t2p_l340_8671252379_2031 = _roots.bind(_Cell(value_2031))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2033 = _roots.keep(local_t2p_l340_8671252379_2031)
                                    value_2034 = value_2033
                                value_2035 = _Cell(value_2034)
                                _stmt_stack[-1].append(value_2035)
                                value_2036 = _roots.keep(_Vector([value_1999, value_2005, value_2011, value_2017, value_2023, value_2029, value_2035], 7))
                                local_t2p_l341_e05c5baa67_2036 = _roots.bind(_Cell(value_2036))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2038 = _roots.keep(local_t2p_l341_e05c5baa67_2036)
                            value_2039 = value_2038
                        _roots.operands[0].append(value_2039)
                        return value_2039
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2040 = local_t2p_l32_adacdc6612_0.get()
                value_2041 = value_2040 == "String.prototype"
                if value_2041:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2042 = 0.0
                                        value_2043 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_2042,))
                                        value_2044 = -(1.0)
                                        value_2045 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, False, False, False, True, value_2043, "", value_2044)
                                        local_t2p_l342_b343c6b969_2045 = _roots.bind(_Cell(value_2045))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2047 = _roots.keep(local_t2p_l342_b343c6b969_2045)
                                    value_2048 = value_2047
                                value_2049 = _Cell(value_2048)
                                _stmt_stack[-1].append(value_2049)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2051 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2050, "String", 1.0)
                                        local_t2p_l343_a5205c3b57_2051 = _roots.bind(_Cell(value_2051))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2053 = _roots.keep(local_t2p_l343_a5205c3b57_2051)
                                    value_2054 = value_2053
                                value_2055 = _Cell(value_2054)
                                _stmt_stack[-1].append(value_2055)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2056 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2057 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("anchor", False, False, True, True, False, False, value_2056, "anchor", 1.0)
                                        local_t2p_l344_14dfc5db96_2057 = _roots.bind(_Cell(value_2057))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2059 = _roots.keep(local_t2p_l344_14dfc5db96_2057)
                                    value_2060 = value_2059
                                value_2061 = _Cell(value_2060)
                                _stmt_stack[-1].append(value_2061)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2062 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2063 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("at", False, False, True, True, False, False, value_2062, "at", 1.0)
                                        local_t2p_l345_3f7dd99a61_2063 = _roots.bind(_Cell(value_2063))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2065 = _roots.keep(local_t2p_l345_3f7dd99a61_2063)
                                    value_2066 = value_2065
                                value_2067 = _Cell(value_2066)
                                _stmt_stack[-1].append(value_2067)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2068 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2069 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("big", False, False, True, True, False, False, value_2068, "big", 0.0)
                                        local_t2p_l346_6915abd1f2_2069 = _roots.bind(_Cell(value_2069))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2071 = _roots.keep(local_t2p_l346_6915abd1f2_2069)
                                    value_2072 = value_2071
                                value_2073 = _Cell(value_2072)
                                _stmt_stack[-1].append(value_2073)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2074 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2075 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("blink", False, False, True, True, False, False, value_2074, "blink", 0.0)
                                        local_t2p_l347_8684e3be51_2075 = _roots.bind(_Cell(value_2075))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2077 = _roots.keep(local_t2p_l347_8684e3be51_2075)
                                    value_2078 = value_2077
                                value_2079 = _Cell(value_2078)
                                _stmt_stack[-1].append(value_2079)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2080 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2081 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("bold", False, False, True, True, False, False, value_2080, "bold", 0.0)
                                        local_t2p_l348_5ae7dcd2e8_2081 = _roots.bind(_Cell(value_2081))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2083 = _roots.keep(local_t2p_l348_5ae7dcd2e8_2081)
                                    value_2084 = value_2083
                                value_2085 = _Cell(value_2084)
                                _stmt_stack[-1].append(value_2085)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2086 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2087 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("charAt", False, False, True, True, False, False, value_2086, "charAt", 1.0)
                                        local_t2p_l349_5e2d6d5316_2087 = _roots.bind(_Cell(value_2087))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2089 = _roots.keep(local_t2p_l349_5e2d6d5316_2087)
                                    value_2090 = value_2089
                                value_2091 = _Cell(value_2090)
                                _stmt_stack[-1].append(value_2091)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2092 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2093 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("charCodeAt", False, False, True, True, False, False, value_2092, "charCodeAt", 1.0)
                                        local_t2p_l350_8dda48208b_2093 = _roots.bind(_Cell(value_2093))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2095 = _roots.keep(local_t2p_l350_8dda48208b_2093)
                                    value_2096 = value_2095
                                value_2097 = _Cell(value_2096)
                                _stmt_stack[-1].append(value_2097)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2098 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2099 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("codePointAt", False, False, True, True, False, False, value_2098, "codePointAt", 1.0)
                                        local_t2p_l351_b2d5fd1391_2099 = _roots.bind(_Cell(value_2099))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2101 = _roots.keep(local_t2p_l351_b2d5fd1391_2099)
                                    value_2102 = value_2101
                                value_2103 = _Cell(value_2102)
                                _stmt_stack[-1].append(value_2103)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2105 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("concat", False, False, True, True, False, False, value_2104, "concat", 1.0)
                                        local_t2p_l352_a99d0414e6_2105 = _roots.bind(_Cell(value_2105))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2107 = _roots.keep(local_t2p_l352_a99d0414e6_2105)
                                    value_2108 = value_2107
                                value_2109 = _Cell(value_2108)
                                _stmt_stack[-1].append(value_2109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2111 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("endsWith", False, False, True, True, False, False, value_2110, "endsWith", 1.0)
                                        local_t2p_l353_e7ab0aad91_2111 = _roots.bind(_Cell(value_2111))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2113 = _roots.keep(local_t2p_l353_e7ab0aad91_2111)
                                    value_2114 = value_2113
                                value_2115 = _Cell(value_2114)
                                _stmt_stack[-1].append(value_2115)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2117 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fontcolor", False, False, True, True, False, False, value_2116, "fontcolor", 1.0)
                                        local_t2p_l354_3cc7795cc5_2117 = _roots.bind(_Cell(value_2117))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2119 = _roots.keep(local_t2p_l354_3cc7795cc5_2117)
                                    value_2120 = value_2119
                                value_2121 = _Cell(value_2120)
                                _stmt_stack[-1].append(value_2121)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2123 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fontsize", False, False, True, True, False, False, value_2122, "fontsize", 1.0)
                                        local_t2p_l355_f589554cb5_2123 = _roots.bind(_Cell(value_2123))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2125 = _roots.keep(local_t2p_l355_f589554cb5_2123)
                                    value_2126 = value_2125
                                value_2127 = _Cell(value_2126)
                                _stmt_stack[-1].append(value_2127)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2129 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("fixed", False, False, True, True, False, False, value_2128, "fixed", 0.0)
                                        local_t2p_l356_bd67c8ae33_2129 = _roots.bind(_Cell(value_2129))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2131 = _roots.keep(local_t2p_l356_bd67c8ae33_2129)
                                    value_2132 = value_2131
                                value_2133 = _Cell(value_2132)
                                _stmt_stack[-1].append(value_2133)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2135 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("includes", False, False, True, True, False, False, value_2134, "includes", 1.0)
                                        local_t2p_l357_942e417ea2_2135 = _roots.bind(_Cell(value_2135))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2137 = _roots.keep(local_t2p_l357_942e417ea2_2135)
                                    value_2138 = value_2137
                                value_2139 = _Cell(value_2138)
                                _stmt_stack[-1].append(value_2139)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2141 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("indexOf", False, False, True, True, False, False, value_2140, "indexOf", 1.0)
                                        local_t2p_l358_0a0b7adb78_2141 = _roots.bind(_Cell(value_2141))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2143 = _roots.keep(local_t2p_l358_0a0b7adb78_2141)
                                    value_2144 = value_2143
                                value_2145 = _Cell(value_2144)
                                _stmt_stack[-1].append(value_2145)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2147 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isWellFormed", False, False, True, True, False, False, value_2146, "isWellFormed", 0.0)
                                        local_t2p_l359_4d42653e51_2147 = _roots.bind(_Cell(value_2147))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2149 = _roots.keep(local_t2p_l359_4d42653e51_2147)
                                    value_2150 = value_2149
                                value_2151 = _Cell(value_2150)
                                _stmt_stack[-1].append(value_2151)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2153 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("italics", False, False, True, True, False, False, value_2152, "italics", 0.0)
                                        local_t2p_l360_0fb3d2e78f_2153 = _roots.bind(_Cell(value_2153))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2155 = _roots.keep(local_t2p_l360_0fb3d2e78f_2153)
                                    value_2156 = value_2155
                                value_2157 = _Cell(value_2156)
                                _stmt_stack[-1].append(value_2157)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2159 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("lastIndexOf", False, False, True, True, False, False, value_2158, "lastIndexOf", 1.0)
                                        local_t2p_l361_5f6d7b4964_2159 = _roots.bind(_Cell(value_2159))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2161 = _roots.keep(local_t2p_l361_5f6d7b4964_2159)
                                    value_2162 = value_2161
                                value_2163 = _Cell(value_2162)
                                _stmt_stack[-1].append(value_2163)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2165 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("link", False, False, True, True, False, False, value_2164, "link", 1.0)
                                        local_t2p_l362_879b73cb89_2165 = _roots.bind(_Cell(value_2165))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2167 = _roots.keep(local_t2p_l362_879b73cb89_2165)
                                    value_2168 = value_2167
                                value_2169 = _Cell(value_2168)
                                _stmt_stack[-1].append(value_2169)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2171 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("localeCompare", False, False, True, True, False, False, value_2170, "localeCompare", 1.0)
                                        local_t2p_l363_609a962c3d_2171 = _roots.bind(_Cell(value_2171))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2173 = _roots.keep(local_t2p_l363_609a962c3d_2171)
                                    value_2174 = value_2173
                                value_2175 = _Cell(value_2174)
                                _stmt_stack[-1].append(value_2175)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2177 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("match", False, False, True, True, False, False, value_2176, "match", 1.0)
                                        local_t2p_l364_986e6144f4_2177 = _roots.bind(_Cell(value_2177))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2179 = _roots.keep(local_t2p_l364_986e6144f4_2177)
                                    value_2180 = value_2179
                                value_2181 = _Cell(value_2180)
                                _stmt_stack[-1].append(value_2181)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2183 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("matchAll", False, False, True, True, False, False, value_2182, "matchAll", 1.0)
                                        local_t2p_l365_dc11485d25_2183 = _roots.bind(_Cell(value_2183))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2185 = _roots.keep(local_t2p_l365_dc11485d25_2183)
                                    value_2186 = value_2185
                                value_2187 = _Cell(value_2186)
                                _stmt_stack[-1].append(value_2187)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2189 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("normalize", False, False, True, True, False, False, value_2188, "normalize", 0.0)
                                        local_t2p_l366_a68c10f84e_2189 = _roots.bind(_Cell(value_2189))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2191 = _roots.keep(local_t2p_l366_a68c10f84e_2189)
                                    value_2192 = value_2191
                                value_2193 = _Cell(value_2192)
                                _stmt_stack[-1].append(value_2193)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2195 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("padEnd", False, False, True, True, False, False, value_2194, "padEnd", 1.0)
                                        local_t2p_l367_14d9630820_2195 = _roots.bind(_Cell(value_2195))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2197 = _roots.keep(local_t2p_l367_14d9630820_2195)
                                    value_2198 = value_2197
                                value_2199 = _Cell(value_2198)
                                _stmt_stack[-1].append(value_2199)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2201 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("padStart", False, False, True, True, False, False, value_2200, "padStart", 1.0)
                                        local_t2p_l368_362cc58a57_2201 = _roots.bind(_Cell(value_2201))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2203 = _roots.keep(local_t2p_l368_362cc58a57_2201)
                                    value_2204 = value_2203
                                value_2205 = _Cell(value_2204)
                                _stmt_stack[-1].append(value_2205)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2207 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("repeat", False, False, True, True, False, False, value_2206, "repeat", 1.0)
                                        local_t2p_l369_94f30f14f9_2207 = _roots.bind(_Cell(value_2207))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2209 = _roots.keep(local_t2p_l369_94f30f14f9_2207)
                                    value_2210 = value_2209
                                value_2211 = _Cell(value_2210)
                                _stmt_stack[-1].append(value_2211)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2213 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replace", False, False, True, True, False, False, value_2212, "replace", 2.0)
                                        local_t2p_l370_2b87c65c33_2213 = _roots.bind(_Cell(value_2213))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2215 = _roots.keep(local_t2p_l370_2b87c65c33_2213)
                                    value_2216 = value_2215
                                value_2217 = _Cell(value_2216)
                                _stmt_stack[-1].append(value_2217)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2219 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replaceAll", False, False, True, True, False, False, value_2218, "replaceAll", 2.0)
                                        local_t2p_l371_6ecd3c440e_2219 = _roots.bind(_Cell(value_2219))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2221 = _roots.keep(local_t2p_l371_6ecd3c440e_2219)
                                    value_2222 = value_2221
                                value_2223 = _Cell(value_2222)
                                _stmt_stack[-1].append(value_2223)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2225 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("search", False, False, True, True, False, False, value_2224, "search", 1.0)
                                        local_t2p_l372_e9c71ca793_2225 = _roots.bind(_Cell(value_2225))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2227 = _roots.keep(local_t2p_l372_e9c71ca793_2225)
                                    value_2228 = value_2227
                                value_2229 = _Cell(value_2228)
                                _stmt_stack[-1].append(value_2229)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2231 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("slice", False, False, True, True, False, False, value_2230, "slice", 2.0)
                                        local_t2p_l373_fd1ef3ff75_2231 = _roots.bind(_Cell(value_2231))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2233 = _roots.keep(local_t2p_l373_fd1ef3ff75_2231)
                                    value_2234 = value_2233
                                value_2235 = _Cell(value_2234)
                                _stmt_stack[-1].append(value_2235)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2237 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("small", False, False, True, True, False, False, value_2236, "small", 0.0)
                                        local_t2p_l374_9ec5c4477e_2237 = _roots.bind(_Cell(value_2237))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2239 = _roots.keep(local_t2p_l374_9ec5c4477e_2237)
                                    value_2240 = value_2239
                                value_2241 = _Cell(value_2240)
                                _stmt_stack[-1].append(value_2241)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2243 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("split", False, False, True, True, False, False, value_2242, "split", 2.0)
                                        local_t2p_l375_d66d67585e_2243 = _roots.bind(_Cell(value_2243))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2245 = _roots.keep(local_t2p_l375_d66d67585e_2243)
                                    value_2246 = value_2245
                                value_2247 = _Cell(value_2246)
                                _stmt_stack[-1].append(value_2247)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2249 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("strike", False, False, True, True, False, False, value_2248, "strike", 0.0)
                                        local_t2p_l376_fb16f85676_2249 = _roots.bind(_Cell(value_2249))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2251 = _roots.keep(local_t2p_l376_fb16f85676_2249)
                                    value_2252 = value_2251
                                value_2253 = _Cell(value_2252)
                                _stmt_stack[-1].append(value_2253)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2255 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sub", False, False, True, True, False, False, value_2254, "sub", 0.0)
                                        local_t2p_l377_3c3776ac74_2255 = _roots.bind(_Cell(value_2255))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2257 = _roots.keep(local_t2p_l377_3c3776ac74_2255)
                                    value_2258 = value_2257
                                value_2259 = _Cell(value_2258)
                                _stmt_stack[-1].append(value_2259)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2261 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("substr", False, False, True, True, False, False, value_2260, "substr", 2.0)
                                        local_t2p_l378_4cbf8bf8ea_2261 = _roots.bind(_Cell(value_2261))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2263 = _roots.keep(local_t2p_l378_4cbf8bf8ea_2261)
                                    value_2264 = value_2263
                                value_2265 = _Cell(value_2264)
                                _stmt_stack[-1].append(value_2265)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2267 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("substring", False, False, True, True, False, False, value_2266, "substring", 2.0)
                                        local_t2p_l379_bc5cb47596_2267 = _roots.bind(_Cell(value_2267))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2269 = _roots.keep(local_t2p_l379_bc5cb47596_2267)
                                    value_2270 = value_2269
                                value_2271 = _Cell(value_2270)
                                _stmt_stack[-1].append(value_2271)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2273 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sup", False, False, True, True, False, False, value_2272, "sup", 0.0)
                                        local_t2p_l380_2a14d53fa9_2273 = _roots.bind(_Cell(value_2273))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2275 = _roots.keep(local_t2p_l380_2a14d53fa9_2273)
                                    value_2276 = value_2275
                                value_2277 = _Cell(value_2276)
                                _stmt_stack[-1].append(value_2277)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2279 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("startsWith", False, False, True, True, False, False, value_2278, "startsWith", 1.0)
                                        local_t2p_l381_1f63369ed3_2279 = _roots.bind(_Cell(value_2279))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2281 = _roots.keep(local_t2p_l381_1f63369ed3_2279)
                                    value_2282 = value_2281
                                value_2283 = _Cell(value_2282)
                                _stmt_stack[-1].append(value_2283)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2285 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2284, "toString", 0.0)
                                        local_t2p_l382_eec980ca0d_2285 = _roots.bind(_Cell(value_2285))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2287 = _roots.keep(local_t2p_l382_eec980ca0d_2285)
                                    value_2288 = value_2287
                                value_2289 = _Cell(value_2288)
                                _stmt_stack[-1].append(value_2289)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2291 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toWellFormed", False, False, True, True, False, False, value_2290, "toWellFormed", 0.0)
                                        local_t2p_l383_c3ad26a57c_2291 = _roots.bind(_Cell(value_2291))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2293 = _roots.keep(local_t2p_l383_c3ad26a57c_2291)
                                    value_2294 = value_2293
                                value_2295 = _Cell(value_2294)
                                _stmt_stack[-1].append(value_2295)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2297 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trim", False, False, True, True, False, False, value_2296, "trim", 0.0)
                                        local_t2p_l384_0b8bfe78f7_2297 = _roots.bind(_Cell(value_2297))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2299 = _roots.keep(local_t2p_l384_0b8bfe78f7_2297)
                                    value_2300 = value_2299
                                value_2301 = _Cell(value_2300)
                                _stmt_stack[-1].append(value_2301)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2303 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimStart", False, False, True, True, False, False, value_2302, "trimStart", 0.0)
                                        local_t2p_l385_56d5c46ce1_2303 = _roots.bind(_Cell(value_2303))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2305 = _roots.keep(local_t2p_l385_56d5c46ce1_2303)
                                    value_2306 = value_2305
                                value_2307 = _Cell(value_2306)
                                _stmt_stack[-1].append(value_2307)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2309 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimLeft", False, False, True, True, False, False, value_2308, "trimStart", 0.0)
                                        local_t2p_l386_24bcf44e94_2309 = _roots.bind(_Cell(value_2309))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2311 = _roots.keep(local_t2p_l386_24bcf44e94_2309)
                                    value_2312 = value_2311
                                value_2313 = _Cell(value_2312)
                                _stmt_stack[-1].append(value_2313)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2315 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimEnd", False, False, True, True, False, False, value_2314, "trimEnd", 0.0)
                                        local_t2p_l387_4172b1a838_2315 = _roots.bind(_Cell(value_2315))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2317 = _roots.keep(local_t2p_l387_4172b1a838_2315)
                                    value_2318 = value_2317
                                value_2319 = _Cell(value_2318)
                                _stmt_stack[-1].append(value_2319)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2321 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("trimRight", False, False, True, True, False, False, value_2320, "trimEnd", 0.0)
                                        local_t2p_l388_6f31287587_2321 = _roots.bind(_Cell(value_2321))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2323 = _roots.keep(local_t2p_l388_6f31287587_2321)
                                    value_2324 = value_2323
                                value_2325 = _Cell(value_2324)
                                _stmt_stack[-1].append(value_2325)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2327 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleLowerCase", False, False, True, True, False, False, value_2326, "toLocaleLowerCase", 0.0)
                                        local_t2p_l389_3da7494dc8_2327 = _roots.bind(_Cell(value_2327))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2329 = _roots.keep(local_t2p_l389_3da7494dc8_2327)
                                    value_2330 = value_2329
                                value_2331 = _Cell(value_2330)
                                _stmt_stack[-1].append(value_2331)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2333 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleUpperCase", False, False, True, True, False, False, value_2332, "toLocaleUpperCase", 0.0)
                                        local_t2p_l390_a7b6cdc305_2333 = _roots.bind(_Cell(value_2333))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2335 = _roots.keep(local_t2p_l390_a7b6cdc305_2333)
                                    value_2336 = value_2335
                                value_2337 = _Cell(value_2336)
                                _stmt_stack[-1].append(value_2337)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2339 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLowerCase", False, False, True, True, False, False, value_2338, "toLowerCase", 0.0)
                                        local_t2p_l391_0a6d4143c5_2339 = _roots.bind(_Cell(value_2339))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2341 = _roots.keep(local_t2p_l391_0a6d4143c5_2339)
                                    value_2342 = value_2341
                                value_2343 = _Cell(value_2342)
                                _stmt_stack[-1].append(value_2343)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2345 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toUpperCase", False, False, True, True, False, False, value_2344, "toUpperCase", 0.0)
                                        local_t2p_l392_0156687b58_2345 = _roots.bind(_Cell(value_2345))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2347 = _roots.keep(local_t2p_l392_0156687b58_2345)
                                    value_2348 = value_2347
                                value_2349 = _Cell(value_2348)
                                _stmt_stack[-1].append(value_2349)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2351 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_2350, "valueOf", 0.0)
                                        local_t2p_l393_684f42a4bb_2351 = _roots.bind(_Cell(value_2351))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2353 = _roots.keep(local_t2p_l393_684f42a4bb_2351)
                                    value_2354 = value_2353
                                value_2355 = _Cell(value_2354)
                                _stmt_stack[-1].append(value_2355)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2357 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_2356, "[Symbol.iterator]", 0.0)
                                        local_t2p_l394_ee865972b1_2357 = _roots.bind(_Cell(value_2357))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2359 = _roots.keep(local_t2p_l394_ee865972b1_2357)
                                    value_2360 = value_2359
                                value_2361 = _Cell(value_2360)
                                _stmt_stack[-1].append(value_2361)
                                value_2362 = _roots.keep(_Vector([value_2049, value_2055, value_2061, value_2067, value_2073, value_2079, value_2085, value_2091, value_2097, value_2103, value_2109, value_2115, value_2121, value_2127, value_2133, value_2139, value_2145, value_2151, value_2157, value_2163, value_2169, value_2175, value_2181, value_2187, value_2193, value_2199, value_2205, value_2211, value_2217, value_2223, value_2229, value_2235, value_2241, value_2247, value_2253, value_2259, value_2265, value_2271, value_2277, value_2283, value_2289, value_2295, value_2301, value_2307, value_2313, value_2319, value_2325, value_2331, value_2337, value_2343, value_2349, value_2355, value_2361], 53))
                                local_t2p_l395_a63f6b0a08_2362 = _roots.bind(_Cell(value_2362))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2364 = _roots.keep(local_t2p_l395_a63f6b0a08_2362)
                            value_2365 = value_2364
                        _roots.operands[0].append(value_2365)
                        return value_2365
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2366 = local_t2p_l32_adacdc6612_0.get()
                value_2367 = value_2366 == "Map.prototype"
                if value_2367:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2369 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2368, "Map", 0.0)
                                        local_t2p_l396_9ca710b6bd_2369 = _roots.bind(_Cell(value_2369))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2371 = _roots.keep(local_t2p_l396_9ca710b6bd_2369)
                                    value_2372 = value_2371
                                value_2373 = _Cell(value_2372)
                                _stmt_stack[-1].append(value_2373)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2375 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("get", False, False, True, True, False, False, value_2374, "get", 1.0)
                                        local_t2p_l397_42544d1d8d_2375 = _roots.bind(_Cell(value_2375))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2377 = _roots.keep(local_t2p_l397_42544d1d8d_2375)
                                    value_2378 = value_2377
                                value_2379 = _Cell(value_2378)
                                _stmt_stack[-1].append(value_2379)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2381 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("set", False, False, True, True, False, False, value_2380, "set", 2.0)
                                        local_t2p_l398_6356d2a8f4_2381 = _roots.bind(_Cell(value_2381))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2383 = _roots.keep(local_t2p_l398_6356d2a8f4_2381)
                                    value_2384 = value_2383
                                value_2385 = _Cell(value_2384)
                                _stmt_stack[-1].append(value_2385)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2387 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2386, "has", 1.0)
                                        local_t2p_l399_3667e9a70a_2387 = _roots.bind(_Cell(value_2387))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2389 = _roots.keep(local_t2p_l399_3667e9a70a_2387)
                                    value_2390 = value_2389
                                value_2391 = _Cell(value_2390)
                                _stmt_stack[-1].append(value_2391)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2393 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2392, "delete", 1.0)
                                        local_t2p_l400_502dc902b0_2393 = _roots.bind(_Cell(value_2393))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2395 = _roots.keep(local_t2p_l400_502dc902b0_2393)
                                    value_2396 = value_2395
                                value_2397 = _Cell(value_2396)
                                _stmt_stack[-1].append(value_2397)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2399 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("clear", False, False, True, True, False, False, value_2398, "clear", 0.0)
                                        local_t2p_l401_708029a851_2399 = _roots.bind(_Cell(value_2399))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2401 = _roots.keep(local_t2p_l401_708029a851_2399)
                                    value_2402 = value_2401
                                value_2403 = _Cell(value_2402)
                                _stmt_stack[-1].append(value_2403)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2405 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("entries", False, False, True, True, False, False, value_2404, "entries", 0.0)
                                        local_t2p_l402_f15f260e94_2405 = _roots.bind(_Cell(value_2405))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2407 = _roots.keep(local_t2p_l402_f15f260e94_2405)
                                    value_2408 = value_2407
                                value_2409 = _Cell(value_2408)
                                _stmt_stack[-1].append(value_2409)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2411 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_2410, "forEach", 1.0)
                                        local_t2p_l403_6b35d8057f_2411 = _roots.bind(_Cell(value_2411))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2413 = _roots.keep(local_t2p_l403_6b35d8057f_2411)
                                    value_2414 = value_2413
                                value_2415 = _Cell(value_2414)
                                _stmt_stack[-1].append(value_2415)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2417 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keys", False, False, True, True, False, False, value_2416, "keys", 0.0)
                                        local_t2p_l404_5f22ac6c13_2417 = _roots.bind(_Cell(value_2417))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2419 = _roots.keep(local_t2p_l404_5f22ac6c13_2417)
                                    value_2420 = value_2419
                                value_2421 = _Cell(value_2420)
                                _stmt_stack[-1].append(value_2421)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2423 = -(1.0)
                                        value_2424 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("size", False, False, True, False, True, False, value_2422, "", value_2423)
                                        local_t2p_l405_1e5446f27f_2424 = _roots.bind(_Cell(value_2424))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2426 = _roots.keep(local_t2p_l405_1e5446f27f_2424)
                                    value_2427 = value_2426
                                value_2428 = _Cell(value_2427)
                                _stmt_stack[-1].append(value_2428)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2430 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("values", False, False, True, True, False, False, value_2429, "values", 0.0)
                                        local_t2p_l406_d8306e591d_2430 = _roots.bind(_Cell(value_2430))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2432 = _roots.keep(local_t2p_l406_d8306e591d_2430)
                                    value_2433 = value_2432
                                value_2434 = _Cell(value_2433)
                                _stmt_stack[-1].append(value_2434)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2435 = "Map"
                                        value_2436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2435,))
                                        value_2437 = -(1.0)
                                        value_2438 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2436, "", value_2437)
                                        local_t2p_l407_abe4c55afc_2438 = _roots.bind(_Cell(value_2438))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2440 = _roots.keep(local_t2p_l407_abe4c55afc_2438)
                                    value_2441 = value_2440
                                value_2442 = _Cell(value_2441)
                                _stmt_stack[-1].append(value_2442)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2444 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_2443, "entries", 0.0)
                                        local_t2p_l408_0278637f05_2444 = _roots.bind(_Cell(value_2444))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2446 = _roots.keep(local_t2p_l408_0278637f05_2444)
                                    value_2447 = value_2446
                                value_2448 = _Cell(value_2447)
                                _stmt_stack[-1].append(value_2448)
                                value_2449 = _roots.keep(_Vector([value_2373, value_2379, value_2385, value_2391, value_2397, value_2403, value_2409, value_2415, value_2421, value_2428, value_2434, value_2442, value_2448], 13))
                                local_t2p_l409_9f61996219_2449 = _roots.bind(_Cell(value_2449))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2451 = _roots.keep(local_t2p_l409_9f61996219_2449)
                            value_2452 = value_2451
                        _roots.operands[0].append(value_2452)
                        return value_2452
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2453 = local_t2p_l32_adacdc6612_0.get()
                value_2454 = value_2453 == "Set.prototype"
                if value_2454:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2456 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2455, "Set", 0.0)
                                        local_t2p_l410_988862de5b_2456 = _roots.bind(_Cell(value_2456))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2458 = _roots.keep(local_t2p_l410_988862de5b_2456)
                                    value_2459 = value_2458
                                value_2460 = _Cell(value_2459)
                                _stmt_stack[-1].append(value_2460)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2462 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2461, "has", 1.0)
                                        local_t2p_l411_d1da75cbbd_2462 = _roots.bind(_Cell(value_2462))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2464 = _roots.keep(local_t2p_l411_d1da75cbbd_2462)
                                    value_2465 = value_2464
                                value_2466 = _Cell(value_2465)
                                _stmt_stack[-1].append(value_2466)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2468 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("add", False, False, True, True, False, False, value_2467, "add", 1.0)
                                        local_t2p_l412_d6f2a82f83_2468 = _roots.bind(_Cell(value_2468))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2470 = _roots.keep(local_t2p_l412_d6f2a82f83_2468)
                                    value_2471 = value_2470
                                value_2472 = _Cell(value_2471)
                                _stmt_stack[-1].append(value_2472)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2474 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2473, "delete", 1.0)
                                        local_t2p_l413_db0194291d_2474 = _roots.bind(_Cell(value_2474))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2476 = _roots.keep(local_t2p_l413_db0194291d_2474)
                                    value_2477 = value_2476
                                value_2478 = _Cell(value_2477)
                                _stmt_stack[-1].append(value_2478)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2480 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("clear", False, False, True, True, False, False, value_2479, "clear", 0.0)
                                        local_t2p_l414_2e85eb511f_2480 = _roots.bind(_Cell(value_2480))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2482 = _roots.keep(local_t2p_l414_2e85eb511f_2480)
                                    value_2483 = value_2482
                                value_2484 = _Cell(value_2483)
                                _stmt_stack[-1].append(value_2484)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2486 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("entries", False, False, True, True, False, False, value_2485, "entries", 0.0)
                                        local_t2p_l415_301f0c8f2d_2486 = _roots.bind(_Cell(value_2486))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2488 = _roots.keep(local_t2p_l415_301f0c8f2d_2486)
                                    value_2489 = value_2488
                                value_2490 = _Cell(value_2489)
                                _stmt_stack[-1].append(value_2490)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2492 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_2491, "forEach", 1.0)
                                        local_t2p_l416_80449e707c_2492 = _roots.bind(_Cell(value_2492))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2494 = _roots.keep(local_t2p_l416_80449e707c_2492)
                                    value_2495 = value_2494
                                value_2496 = _Cell(value_2495)
                                _stmt_stack[-1].append(value_2496)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2498 = -(1.0)
                                        value_2499 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("size", False, False, True, False, True, False, value_2497, "", value_2498)
                                        local_t2p_l417_d86c330bbb_2499 = _roots.bind(_Cell(value_2499))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2501 = _roots.keep(local_t2p_l417_d86c330bbb_2499)
                                    value_2502 = value_2501
                                value_2503 = _Cell(value_2502)
                                _stmt_stack[-1].append(value_2503)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2505 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("values", False, False, True, True, False, False, value_2504, "values", 0.0)
                                        local_t2p_l418_86f5d81ddc_2505 = _roots.bind(_Cell(value_2505))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2507 = _roots.keep(local_t2p_l418_86f5d81ddc_2505)
                                    value_2508 = value_2507
                                value_2509 = _Cell(value_2508)
                                _stmt_stack[-1].append(value_2509)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2511 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("keys", False, False, True, True, False, False, value_2510, "values", 0.0)
                                        local_t2p_l419_2e543eb58d_2511 = _roots.bind(_Cell(value_2511))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2513 = _roots.keep(local_t2p_l419_2e543eb58d_2511)
                                    value_2514 = value_2513
                                value_2515 = _Cell(value_2514)
                                _stmt_stack[-1].append(value_2515)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2517 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("union", False, False, True, True, False, False, value_2516, "union", 1.0)
                                        local_t2p_l420_2323411c5e_2517 = _roots.bind(_Cell(value_2517))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2519 = _roots.keep(local_t2p_l420_2323411c5e_2517)
                                    value_2520 = value_2519
                                value_2521 = _Cell(value_2520)
                                _stmt_stack[-1].append(value_2521)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2523 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("intersection", False, False, True, True, False, False, value_2522, "intersection", 1.0)
                                        local_t2p_l421_8683cd7679_2523 = _roots.bind(_Cell(value_2523))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2525 = _roots.keep(local_t2p_l421_8683cd7679_2523)
                                    value_2526 = value_2525
                                value_2527 = _Cell(value_2526)
                                _stmt_stack[-1].append(value_2527)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2529 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("difference", False, False, True, True, False, False, value_2528, "difference", 1.0)
                                        local_t2p_l422_e0d8907585_2529 = _roots.bind(_Cell(value_2529))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2531 = _roots.keep(local_t2p_l422_e0d8907585_2529)
                                    value_2532 = value_2531
                                value_2533 = _Cell(value_2532)
                                _stmt_stack[-1].append(value_2533)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2535 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("symmetricDifference", False, False, True, True, False, False, value_2534, "symmetricDifference", 1.0)
                                        local_t2p_l423_fc274b76e1_2535 = _roots.bind(_Cell(value_2535))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2537 = _roots.keep(local_t2p_l423_fc274b76e1_2535)
                                    value_2538 = value_2537
                                value_2539 = _Cell(value_2538)
                                _stmt_stack[-1].append(value_2539)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2541 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isSubsetOf", False, False, True, True, False, False, value_2540, "isSubsetOf", 1.0)
                                        local_t2p_l424_7b20a309d4_2541 = _roots.bind(_Cell(value_2541))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2543 = _roots.keep(local_t2p_l424_7b20a309d4_2541)
                                    value_2544 = value_2543
                                value_2545 = _Cell(value_2544)
                                _stmt_stack[-1].append(value_2545)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2547 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isSupersetOf", False, False, True, True, False, False, value_2546, "isSupersetOf", 1.0)
                                        local_t2p_l425_ecf64a3b95_2547 = _roots.bind(_Cell(value_2547))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2549 = _roots.keep(local_t2p_l425_ecf64a3b95_2547)
                                    value_2550 = value_2549
                                value_2551 = _Cell(value_2550)
                                _stmt_stack[-1].append(value_2551)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2553 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("isDisjointFrom", False, False, True, True, False, False, value_2552, "isDisjointFrom", 1.0)
                                        local_t2p_l426_7af04a8f4d_2553 = _roots.bind(_Cell(value_2553))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2555 = _roots.keep(local_t2p_l426_7af04a8f4d_2553)
                                    value_2556 = value_2555
                                value_2557 = _Cell(value_2556)
                                _stmt_stack[-1].append(value_2557)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2558 = "Set"
                                        value_2559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2558,))
                                        value_2560 = -(1.0)
                                        value_2561 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2559, "", value_2560)
                                        local_t2p_l427_7597dba74e_2561 = _roots.bind(_Cell(value_2561))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2563 = _roots.keep(local_t2p_l427_7597dba74e_2561)
                                    value_2564 = value_2563
                                value_2565 = _Cell(value_2564)
                                _stmt_stack[-1].append(value_2565)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2567 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_2566, "values", 0.0)
                                        local_t2p_l428_bb839307d8_2567 = _roots.bind(_Cell(value_2567))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2569 = _roots.keep(local_t2p_l428_bb839307d8_2567)
                                    value_2570 = value_2569
                                value_2571 = _Cell(value_2570)
                                _stmt_stack[-1].append(value_2571)
                                value_2572 = _roots.keep(_Vector([value_2460, value_2466, value_2472, value_2478, value_2484, value_2490, value_2496, value_2503, value_2509, value_2515, value_2521, value_2527, value_2533, value_2539, value_2545, value_2551, value_2557, value_2565, value_2571], 19))
                                local_t2p_l429_566fb868c4_2572 = _roots.bind(_Cell(value_2572))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2574 = _roots.keep(local_t2p_l429_566fb868c4_2572)
                            value_2575 = value_2574
                        _roots.operands[0].append(value_2575)
                        return value_2575
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2576 = local_t2p_l32_adacdc6612_0.get()
                value_2577 = value_2576 == "WeakMap.prototype"
                if value_2577:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2579 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2578, "WeakMap", 0.0)
                                        local_t2p_l430_688a88d892_2579 = _roots.bind(_Cell(value_2579))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2581 = _roots.keep(local_t2p_l430_688a88d892_2579)
                                    value_2582 = value_2581
                                value_2583 = _Cell(value_2582)
                                _stmt_stack[-1].append(value_2583)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2585 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2584, "delete", 1.0)
                                        local_t2p_l431_a3c7a6ae7b_2585 = _roots.bind(_Cell(value_2585))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2587 = _roots.keep(local_t2p_l431_a3c7a6ae7b_2585)
                                    value_2588 = value_2587
                                value_2589 = _Cell(value_2588)
                                _stmt_stack[-1].append(value_2589)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2591 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("get", False, False, True, True, False, False, value_2590, "get", 1.0)
                                        local_t2p_l432_a407c87dff_2591 = _roots.bind(_Cell(value_2591))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2593 = _roots.keep(local_t2p_l432_a407c87dff_2591)
                                    value_2594 = value_2593
                                value_2595 = _Cell(value_2594)
                                _stmt_stack[-1].append(value_2595)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2597 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("set", False, False, True, True, False, False, value_2596, "set", 2.0)
                                        local_t2p_l433_9754cc4ce1_2597 = _roots.bind(_Cell(value_2597))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2599 = _roots.keep(local_t2p_l433_9754cc4ce1_2597)
                                    value_2600 = value_2599
                                value_2601 = _Cell(value_2600)
                                _stmt_stack[-1].append(value_2601)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2603 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2602, "has", 1.0)
                                        local_t2p_l434_82ee72bd7a_2603 = _roots.bind(_Cell(value_2603))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2605 = _roots.keep(local_t2p_l434_82ee72bd7a_2603)
                                    value_2606 = value_2605
                                value_2607 = _Cell(value_2606)
                                _stmt_stack[-1].append(value_2607)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2608 = "WeakMap"
                                        value_2609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2608,))
                                        value_2610 = -(1.0)
                                        value_2611 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2609, "", value_2610)
                                        local_t2p_l435_db9aa165d2_2611 = _roots.bind(_Cell(value_2611))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2613 = _roots.keep(local_t2p_l435_db9aa165d2_2611)
                                    value_2614 = value_2613
                                value_2615 = _Cell(value_2614)
                                _stmt_stack[-1].append(value_2615)
                                value_2616 = _roots.keep(_Vector([value_2583, value_2589, value_2595, value_2601, value_2607, value_2615], 6))
                                local_t2p_l436_f9299e6a57_2616 = _roots.bind(_Cell(value_2616))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2618 = _roots.keep(local_t2p_l436_f9299e6a57_2616)
                            value_2619 = value_2618
                        _roots.operands[0].append(value_2619)
                        return value_2619
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2620 = local_t2p_l32_adacdc6612_0.get()
                value_2621 = value_2620 == "WeakSet.prototype"
                if value_2621:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2623 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2622, "WeakSet", 0.0)
                                        local_t2p_l437_889804e607_2623 = _roots.bind(_Cell(value_2623))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2625 = _roots.keep(local_t2p_l437_889804e607_2623)
                                    value_2626 = value_2625
                                value_2627 = _Cell(value_2626)
                                _stmt_stack[-1].append(value_2627)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2629 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("delete", False, False, True, True, False, False, value_2628, "delete", 1.0)
                                        local_t2p_l438_aa2616c465_2629 = _roots.bind(_Cell(value_2629))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2631 = _roots.keep(local_t2p_l438_aa2616c465_2629)
                                    value_2632 = value_2631
                                value_2633 = _Cell(value_2632)
                                _stmt_stack[-1].append(value_2633)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2635 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("has", False, False, True, True, False, False, value_2634, "has", 1.0)
                                        local_t2p_l439_3c123da189_2635 = _roots.bind(_Cell(value_2635))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2637 = _roots.keep(local_t2p_l439_3c123da189_2635)
                                    value_2638 = value_2637
                                value_2639 = _Cell(value_2638)
                                _stmt_stack[-1].append(value_2639)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2641 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("add", False, False, True, True, False, False, value_2640, "add", 1.0)
                                        local_t2p_l440_8d797c0d3a_2641 = _roots.bind(_Cell(value_2641))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2643 = _roots.keep(local_t2p_l440_8d797c0d3a_2641)
                                    value_2644 = value_2643
                                value_2645 = _Cell(value_2644)
                                _stmt_stack[-1].append(value_2645)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2646 = "WeakSet"
                                        value_2647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2646,))
                                        value_2648 = -(1.0)
                                        value_2649 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2647, "", value_2648)
                                        local_t2p_l441_8510a59661_2649 = _roots.bind(_Cell(value_2649))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2651 = _roots.keep(local_t2p_l441_8510a59661_2649)
                                    value_2652 = value_2651
                                value_2653 = _Cell(value_2652)
                                _stmt_stack[-1].append(value_2653)
                                value_2654 = _roots.keep(_Vector([value_2627, value_2633, value_2639, value_2645, value_2653], 5))
                                local_t2p_l442_981916214f_2654 = _roots.bind(_Cell(value_2654))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2656 = _roots.keep(local_t2p_l442_981916214f_2654)
                            value_2657 = value_2656
                        _roots.operands[0].append(value_2657)
                        return value_2657
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2658 = local_t2p_l32_adacdc6612_0.get()
                value_2659 = value_2658 == "RegExp.prototype"
                if value_2659:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2661 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2660, "RegExp", 2.0)
                                        local_t2p_l443_7cdff1acde_2661 = _roots.bind(_Cell(value_2661))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2663 = _roots.keep(local_t2p_l443_7cdff1acde_2661)
                                    value_2664 = value_2663
                                value_2665 = _Cell(value_2664)
                                _stmt_stack[-1].append(value_2665)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2667 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("exec", False, False, True, True, False, False, value_2666, "exec", 1.0)
                                        local_t2p_l444_0c7325cf67_2667 = _roots.bind(_Cell(value_2667))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2669 = _roots.keep(local_t2p_l444_0c7325cf67_2667)
                                    value_2670 = value_2669
                                value_2671 = _Cell(value_2670)
                                _stmt_stack[-1].append(value_2671)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2673 = -(1.0)
                                        value_2674 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("dotAll", False, False, True, False, True, False, value_2672, "", value_2673)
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
                                        value_2679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2680 = -(1.0)
                                        value_2681 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flags", False, False, True, False, True, False, value_2679, "", value_2680)
                                        local_t2p_l446_a340583acc_2681 = _roots.bind(_Cell(value_2681))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2683 = _roots.keep(local_t2p_l446_a340583acc_2681)
                                    value_2684 = value_2683
                                value_2685 = _Cell(value_2684)
                                _stmt_stack[-1].append(value_2685)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2687 = -(1.0)
                                        value_2688 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("global", False, False, True, False, True, False, value_2686, "", value_2687)
                                        local_t2p_l447_55e12650b7_2688 = _roots.bind(_Cell(value_2688))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2690 = _roots.keep(local_t2p_l447_55e12650b7_2688)
                                    value_2691 = value_2690
                                value_2692 = _Cell(value_2691)
                                _stmt_stack[-1].append(value_2692)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2693 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2694 = -(1.0)
                                        value_2695 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasIndices", False, False, True, False, True, False, value_2693, "", value_2694)
                                        local_t2p_l448_5962b1b3fa_2695 = _roots.bind(_Cell(value_2695))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2697 = _roots.keep(local_t2p_l448_5962b1b3fa_2695)
                                    value_2698 = value_2697
                                value_2699 = _Cell(value_2698)
                                _stmt_stack[-1].append(value_2699)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2701 = -(1.0)
                                        value_2702 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("ignoreCase", False, False, True, False, True, False, value_2700, "", value_2701)
                                        local_t2p_l449_a4336b834a_2702 = _roots.bind(_Cell(value_2702))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2704 = _roots.keep(local_t2p_l449_a4336b834a_2702)
                                    value_2705 = value_2704
                                value_2706 = _Cell(value_2705)
                                _stmt_stack[-1].append(value_2706)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2708 = -(1.0)
                                        value_2709 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("multiline", False, False, True, False, True, False, value_2707, "", value_2708)
                                        local_t2p_l450_ac16e4845a_2709 = _roots.bind(_Cell(value_2709))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2711 = _roots.keep(local_t2p_l450_ac16e4845a_2709)
                                    value_2712 = value_2711
                                value_2713 = _Cell(value_2712)
                                _stmt_stack[-1].append(value_2713)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2714 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2715 = -(1.0)
                                        value_2716 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("source", False, False, True, False, True, False, value_2714, "", value_2715)
                                        local_t2p_l451_be64301109_2716 = _roots.bind(_Cell(value_2716))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2718 = _roots.keep(local_t2p_l451_be64301109_2716)
                                    value_2719 = value_2718
                                value_2720 = _Cell(value_2719)
                                _stmt_stack[-1].append(value_2720)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2722 = -(1.0)
                                        value_2723 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("sticky", False, False, True, False, True, False, value_2721, "", value_2722)
                                        local_t2p_l452_bb5b1c697e_2723 = _roots.bind(_Cell(value_2723))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2725 = _roots.keep(local_t2p_l452_bb5b1c697e_2723)
                                    value_2726 = value_2725
                                value_2727 = _Cell(value_2726)
                                _stmt_stack[-1].append(value_2727)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2729 = -(1.0)
                                        value_2730 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unicode", False, False, True, False, True, False, value_2728, "", value_2729)
                                        local_t2p_l453_89415d9cf4_2730 = _roots.bind(_Cell(value_2730))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2732 = _roots.keep(local_t2p_l453_89415d9cf4_2730)
                                    value_2733 = value_2732
                                value_2734 = _Cell(value_2733)
                                _stmt_stack[-1].append(value_2734)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2735 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2736 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("compile", False, False, True, True, False, False, value_2735, "compile", 2.0)
                                        local_t2p_l454_5c168e2a85_2736 = _roots.bind(_Cell(value_2736))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2738 = _roots.keep(local_t2p_l454_5c168e2a85_2736)
                                    value_2739 = value_2738
                                value_2740 = _Cell(value_2739)
                                _stmt_stack[-1].append(value_2740)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2741 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2742 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2741, "toString", 0.0)
                                        local_t2p_l455_0676711305_2742 = _roots.bind(_Cell(value_2742))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2744 = _roots.keep(local_t2p_l455_0676711305_2742)
                                    value_2745 = value_2744
                                value_2746 = _Cell(value_2745)
                                _stmt_stack[-1].append(value_2746)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2748 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("test", False, False, True, True, False, False, value_2747, "test", 1.0)
                                        local_t2p_l456_b9221b7e47_2748 = _roots.bind(_Cell(value_2748))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2750 = _roots.keep(local_t2p_l456_b9221b7e47_2748)
                                    value_2751 = value_2750
                                value_2752 = _Cell(value_2751)
                                _stmt_stack[-1].append(value_2752)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2753 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2754 = -(1.0)
                                        value_2755 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("unicodeSets", False, False, True, False, True, False, value_2753, "", value_2754)
                                        local_t2p_l457_5c93c63624_2755 = _roots.bind(_Cell(value_2755))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2757 = _roots.keep(local_t2p_l457_5c93c63624_2755)
                                    value_2758 = value_2757
                                value_2759 = _Cell(value_2758)
                                _stmt_stack[-1].append(value_2759)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2761 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("match", True, False, True, True, False, False, value_2760, "[Symbol.match]", 1.0)
                                        local_t2p_l458_738c2d6f83_2761 = _roots.bind(_Cell(value_2761))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2763 = _roots.keep(local_t2p_l458_738c2d6f83_2761)
                                    value_2764 = value_2763
                                value_2765 = _Cell(value_2764)
                                _stmt_stack[-1].append(value_2765)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2767 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("matchAll", True, False, True, True, False, False, value_2766, "[Symbol.matchAll]", 1.0)
                                        local_t2p_l459_f025a8fe43_2767 = _roots.bind(_Cell(value_2767))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2769 = _roots.keep(local_t2p_l459_f025a8fe43_2767)
                                    value_2770 = value_2769
                                value_2771 = _Cell(value_2770)
                                _stmt_stack[-1].append(value_2771)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2772 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2773 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("replace", True, False, True, True, False, False, value_2772, "[Symbol.replace]", 2.0)
                                        local_t2p_l460_9b507ad7c4_2773 = _roots.bind(_Cell(value_2773))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2775 = _roots.keep(local_t2p_l460_9b507ad7c4_2773)
                                    value_2776 = value_2775
                                value_2777 = _Cell(value_2776)
                                _stmt_stack[-1].append(value_2777)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2779 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("search", True, False, True, True, False, False, value_2778, "[Symbol.search]", 1.0)
                                        local_t2p_l461_2459c399db_2779 = _roots.bind(_Cell(value_2779))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2781 = _roots.keep(local_t2p_l461_2459c399db_2779)
                                    value_2782 = value_2781
                                value_2783 = _Cell(value_2782)
                                _stmt_stack[-1].append(value_2783)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2784 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2785 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("split", True, False, True, True, False, False, value_2784, "[Symbol.split]", 2.0)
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
                                value_2790 = _roots.keep(_Vector([value_2665, value_2671, value_2678, value_2685, value_2692, value_2699, value_2706, value_2713, value_2720, value_2727, value_2734, value_2740, value_2746, value_2752, value_2759, value_2765, value_2771, value_2777, value_2783, value_2789], 20))
                                local_t2p_l463_04970c883d_2790 = _roots.bind(_Cell(value_2790))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2792 = _roots.keep(local_t2p_l463_04970c883d_2790)
                            value_2793 = value_2792
                        _roots.operands[0].append(value_2793)
                        return value_2793
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2794 = local_t2p_l32_adacdc6612_0.get()
                value_2795 = value_2794 == "Promise.prototype"
                if value_2795:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2796 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2797 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2796, "Promise", 1.0)
                                        local_t2p_l464_06b95a23fa_2797 = _roots.bind(_Cell(value_2797))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2799 = _roots.keep(local_t2p_l464_06b95a23fa_2797)
                                    value_2800 = value_2799
                                value_2801 = _Cell(value_2800)
                                _stmt_stack[-1].append(value_2801)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2803 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("then", False, False, True, True, False, False, value_2802, "then", 2.0)
                                        local_t2p_l465_674f3ec0aa_2803 = _roots.bind(_Cell(value_2803))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2805 = _roots.keep(local_t2p_l465_674f3ec0aa_2803)
                                    value_2806 = value_2805
                                value_2807 = _Cell(value_2806)
                                _stmt_stack[-1].append(value_2807)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2809 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("catch", False, False, True, True, False, False, value_2808, "catch", 1.0)
                                        local_t2p_l466_b2a921a891_2809 = _roots.bind(_Cell(value_2809))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2811 = _roots.keep(local_t2p_l466_b2a921a891_2809)
                                    value_2812 = value_2811
                                value_2813 = _Cell(value_2812)
                                _stmt_stack[-1].append(value_2813)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2815 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("finally", False, False, True, True, False, False, value_2814, "finally", 1.0)
                                        local_t2p_l467_77efe3b9a4_2815 = _roots.bind(_Cell(value_2815))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2817 = _roots.keep(local_t2p_l467_77efe3b9a4_2815)
                                    value_2818 = value_2817
                                value_2819 = _Cell(value_2818)
                                _stmt_stack[-1].append(value_2819)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2820 = "Promise"
                                        value_2821 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2820,))
                                        value_2822 = -(1.0)
                                        value_2823 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2821, "", value_2822)
                                        local_t2p_l468_2160f67ed6_2823 = _roots.bind(_Cell(value_2823))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2825 = _roots.keep(local_t2p_l468_2160f67ed6_2823)
                                    value_2826 = value_2825
                                value_2827 = _Cell(value_2826)
                                _stmt_stack[-1].append(value_2827)
                                value_2828 = _roots.keep(_Vector([value_2801, value_2807, value_2813, value_2819, value_2827], 5))
                                local_t2p_l469_aa49a37ac2_2828 = _roots.bind(_Cell(value_2828))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2830 = _roots.keep(local_t2p_l469_aa49a37ac2_2828)
                            value_2831 = value_2830
                        _roots.operands[0].append(value_2831)
                        return value_2831
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2832 = local_t2p_l32_adacdc6612_0.get()
                value_2833 = value_2832 == "AggregateError.prototype"
                if value_2833:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2834 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2835 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2834, "AggregateError", 2.0)
                                        local_t2p_l470_0dc2b312c2_2835 = _roots.bind(_Cell(value_2835))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2837 = _roots.keep(local_t2p_l470_0dc2b312c2_2835)
                                    value_2838 = value_2837
                                value_2839 = _Cell(value_2838)
                                _stmt_stack[-1].append(value_2839)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2840 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2841 = -(1.0)
                                        value_2842 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_2840, "", value_2841)
                                        local_t2p_l471_c83676c4ec_2842 = _roots.bind(_Cell(value_2842))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2844 = _roots.keep(local_t2p_l471_c83676c4ec_2842)
                                    value_2845 = value_2844
                                value_2846 = _Cell(value_2845)
                                _stmt_stack[-1].append(value_2846)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2848 = -(1.0)
                                        value_2849 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_2847, "", value_2848)
                                        local_t2p_l472_0e053d156a_2849 = _roots.bind(_Cell(value_2849))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2851 = _roots.keep(local_t2p_l472_0e053d156a_2849)
                                    value_2852 = value_2851
                                value_2853 = _Cell(value_2852)
                                _stmt_stack[-1].append(value_2853)
                                value_2854 = _roots.keep(_Vector([value_2839, value_2846, value_2853], 3))
                                local_t2p_l473_c953517ffb_2854 = _roots.bind(_Cell(value_2854))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2856 = _roots.keep(local_t2p_l473_c953517ffb_2854)
                            value_2857 = value_2856
                        _roots.operands[0].append(value_2857)
                        return value_2857
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2858 = local_t2p_l32_adacdc6612_0.get()
                value_2859 = value_2858 == "Function.prototype"
                if value_2859:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2860 = 0.0
                                        value_2861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_2860,))
                                        value_2862 = -(1.0)
                                        value_2863 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_2861, "", value_2862)
                                        local_t2p_l474_1c07885d0b_2863 = _roots.bind(_Cell(value_2863))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2865 = _roots.keep(local_t2p_l474_1c07885d0b_2863)
                                    value_2866 = value_2865
                                value_2867 = _Cell(value_2866)
                                _stmt_stack[-1].append(value_2867)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2868 = ""
                                        value_2869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2868,))
                                        value_2870 = -(1.0)
                                        value_2871 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_2869, "", value_2870)
                                        local_t2p_l475_7e914a0058_2871 = _roots.bind(_Cell(value_2871))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2873 = _roots.keep(local_t2p_l475_7e914a0058_2871)
                                    value_2874 = value_2873
                                value_2875 = _Cell(value_2874)
                                _stmt_stack[-1].append(value_2875)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2877 = -(1.0)
                                        value_2878 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("arguments", False, False, True, False, True, False, value_2876, "", value_2877)
                                        local_t2p_l476_ffeb3cef7b_2878 = _roots.bind(_Cell(value_2878))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2880 = _roots.keep(local_t2p_l476_ffeb3cef7b_2878)
                                    value_2881 = value_2880
                                value_2882 = _Cell(value_2881)
                                _stmt_stack[-1].append(value_2882)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2883 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2884 = -(1.0)
                                        value_2885 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("caller", False, False, True, False, True, False, value_2883, "", value_2884)
                                        local_t2p_l477_c38470c0d3_2885 = _roots.bind(_Cell(value_2885))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2887 = _roots.keep(local_t2p_l477_c38470c0d3_2885)
                                    value_2888 = value_2887
                                value_2889 = _Cell(value_2888)
                                _stmt_stack[-1].append(value_2889)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2890 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2891 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2890, "Function", 1.0)
                                        local_t2p_l478_ae37251f97_2891 = _roots.bind(_Cell(value_2891))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2893 = _roots.keep(local_t2p_l478_ae37251f97_2891)
                                    value_2894 = value_2893
                                value_2895 = _Cell(value_2894)
                                _stmt_stack[-1].append(value_2895)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2897 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("apply", False, False, True, True, False, False, value_2896, "apply", 2.0)
                                        local_t2p_l479_05409d6a8c_2897 = _roots.bind(_Cell(value_2897))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2899 = _roots.keep(local_t2p_l479_05409d6a8c_2897)
                                    value_2900 = value_2899
                                value_2901 = _Cell(value_2900)
                                _stmt_stack[-1].append(value_2901)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2902 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2903 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("bind", False, False, True, True, False, False, value_2902, "bind", 1.0)
                                        local_t2p_l480_3616a0eccc_2903 = _roots.bind(_Cell(value_2903))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2905 = _roots.keep(local_t2p_l480_3616a0eccc_2903)
                                    value_2906 = value_2905
                                value_2907 = _Cell(value_2906)
                                _stmt_stack[-1].append(value_2907)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2908 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2909 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("call", False, False, True, True, False, False, value_2908, "call", 1.0)
                                        local_t2p_l481_b96326ab50_2909 = _roots.bind(_Cell(value_2909))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2911 = _roots.keep(local_t2p_l481_b96326ab50_2909)
                                    value_2912 = value_2911
                                value_2913 = _Cell(value_2912)
                                _stmt_stack[-1].append(value_2913)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2914 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2915 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2914, "toString", 0.0)
                                        local_t2p_l482_951451dd01_2915 = _roots.bind(_Cell(value_2915))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2917 = _roots.keep(local_t2p_l482_951451dd01_2915)
                                    value_2918 = value_2917
                                value_2919 = _Cell(value_2918)
                                _stmt_stack[-1].append(value_2919)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2920 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2921 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("hasInstance", True, False, False, False, False, False, value_2920, "[Symbol.hasInstance]", 1.0)
                                        local_t2p_l483_22f2ebc3d5_2921 = _roots.bind(_Cell(value_2921))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2923 = _roots.keep(local_t2p_l483_22f2ebc3d5_2921)
                                    value_2924 = value_2923
                                value_2925 = _Cell(value_2924)
                                _stmt_stack[-1].append(value_2925)
                                value_2926 = _roots.keep(_Vector([value_2867, value_2875, value_2882, value_2889, value_2895, value_2901, value_2907, value_2913, value_2919, value_2925], 10))
                                local_t2p_l484_6f79ce13b2_2926 = _roots.bind(_Cell(value_2926))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2928 = _roots.keep(local_t2p_l484_6f79ce13b2_2926)
                            value_2929 = value_2928
                        _roots.operands[0].append(value_2929)
                        return value_2929
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2930 = local_t2p_l32_adacdc6612_0.get()
                value_2931 = value_2930 == "Symbol.prototype"
                if value_2931:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2933 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2932, "Symbol", 0.0)
                                        local_t2p_l485_5c45851d91_2933 = _roots.bind(_Cell(value_2933))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2935 = _roots.keep(local_t2p_l485_5c45851d91_2933)
                                    value_2936 = value_2935
                                value_2937 = _Cell(value_2936)
                                _stmt_stack[-1].append(value_2937)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2939 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_2938, "toString", 0.0)
                                        local_t2p_l486_cac44bebe9_2939 = _roots.bind(_Cell(value_2939))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2941 = _roots.keep(local_t2p_l486_cac44bebe9_2939)
                                    value_2942 = value_2941
                                value_2943 = _Cell(value_2942)
                                _stmt_stack[-1].append(value_2943)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2944 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2945 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_2944, "valueOf", 0.0)
                                        local_t2p_l487_b0a398fc1c_2945 = _roots.bind(_Cell(value_2945))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2947 = _roots.keep(local_t2p_l487_b0a398fc1c_2945)
                                    value_2948 = value_2947
                                value_2949 = _Cell(value_2948)
                                _stmt_stack[-1].append(value_2949)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2950 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2951 = -(1.0)
                                        value_2952 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("description", False, False, True, False, True, False, value_2950, "", value_2951)
                                        local_t2p_l488_78b76163f2_2952 = _roots.bind(_Cell(value_2952))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2954 = _roots.keep(local_t2p_l488_78b76163f2_2952)
                                    value_2955 = value_2954
                                value_2956 = _Cell(value_2955)
                                _stmt_stack[-1].append(value_2956)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2957 = "Symbol"
                                        value_2958 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2957,))
                                        value_2959 = -(1.0)
                                        value_2960 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_2958, "", value_2959)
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
                                        value_2965 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2966 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrimitive", True, False, True, False, False, False, value_2965, "[Symbol.toPrimitive]", 1.0)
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
                                value_2971 = _roots.keep(_Vector([value_2937, value_2943, value_2949, value_2956, value_2964, value_2970], 6))
                                local_t2p_l491_126243e8fb_2971 = _roots.bind(_Cell(value_2971))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_2973 = _roots.keep(local_t2p_l491_126243e8fb_2971)
                            value_2974 = value_2973
                        _roots.operands[0].append(value_2974)
                        return value_2974
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2975 = local_t2p_l32_adacdc6612_0.get()
                value_2976 = value_2975 == "Date.prototype"
                if value_2976:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_2977 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2978 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_2977, "Date", 7.0)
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
                                        value_2983 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                        value_2989 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2990 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toDateString", False, False, True, True, False, False, value_2989, "toDateString", 0.0)
                                        local_t2p_l494_ab787e6efb_2990 = _roots.bind(_Cell(value_2990))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2992 = _roots.keep(local_t2p_l494_ab787e6efb_2990)
                                    value_2993 = value_2992
                                value_2994 = _Cell(value_2993)
                                _stmt_stack[-1].append(value_2994)
                                with _roots.heap.scope_context:
                                    try:
                                        value_2995 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_2996 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toTimeString", False, False, True, True, False, False, value_2995, "toTimeString", 0.0)
                                        local_t2p_l495_67f356c5ec_2996 = _roots.bind(_Cell(value_2996))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_2998 = _roots.keep(local_t2p_l495_67f356c5ec_2996)
                                    value_2999 = value_2998
                                value_3000 = _Cell(value_2999)
                                _stmt_stack[-1].append(value_3000)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3001 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3002 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toISOString", False, False, True, True, False, False, value_3001, "toISOString", 0.0)
                                        local_t2p_l496_5b2a6fdfe1_3002 = _roots.bind(_Cell(value_3002))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3004 = _roots.keep(local_t2p_l496_5b2a6fdfe1_3002)
                                    value_3005 = value_3004
                                value_3006 = _Cell(value_3005)
                                _stmt_stack[-1].append(value_3006)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3008 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toUTCString", False, False, True, True, False, False, value_3007, "toUTCString", 0.0)
                                        local_t2p_l497_ae6655a79d_3008 = _roots.bind(_Cell(value_3008))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3010 = _roots.keep(local_t2p_l497_ae6655a79d_3008)
                                    value_3011 = value_3010
                                value_3012 = _Cell(value_3011)
                                _stmt_stack[-1].append(value_3012)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3013 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3014 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toGMTString", False, False, True, True, False, False, value_3013, "toUTCString", 0.0)
                                        local_t2p_l498_469f77a78e_3014 = _roots.bind(_Cell(value_3014))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3016 = _roots.keep(local_t2p_l498_469f77a78e_3014)
                                    value_3017 = value_3016
                                value_3018 = _Cell(value_3017)
                                _stmt_stack[-1].append(value_3018)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3019 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3020 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getDate", False, False, True, True, False, False, value_3019, "getDate", 0.0)
                                        local_t2p_l499_e1383f4d52_3020 = _roots.bind(_Cell(value_3020))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3022 = _roots.keep(local_t2p_l499_e1383f4d52_3020)
                                    value_3023 = value_3022
                                value_3024 = _Cell(value_3023)
                                _stmt_stack[-1].append(value_3024)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3025 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3026 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setDate", False, False, True, True, False, False, value_3025, "setDate", 1.0)
                                        local_t2p_l500_93817ce5d7_3026 = _roots.bind(_Cell(value_3026))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3028 = _roots.keep(local_t2p_l500_93817ce5d7_3026)
                                    value_3029 = value_3028
                                value_3030 = _Cell(value_3029)
                                _stmt_stack[-1].append(value_3030)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3031 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3032 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getDay", False, False, True, True, False, False, value_3031, "getDay", 0.0)
                                        local_t2p_l501_1fb8749e80_3032 = _roots.bind(_Cell(value_3032))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3034 = _roots.keep(local_t2p_l501_1fb8749e80_3032)
                                    value_3035 = value_3034
                                value_3036 = _Cell(value_3035)
                                _stmt_stack[-1].append(value_3036)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3037 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3038 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getFullYear", False, False, True, True, False, False, value_3037, "getFullYear", 0.0)
                                        local_t2p_l502_99e128b1e4_3038 = _roots.bind(_Cell(value_3038))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3040 = _roots.keep(local_t2p_l502_99e128b1e4_3038)
                                    value_3041 = value_3040
                                value_3042 = _Cell(value_3041)
                                _stmt_stack[-1].append(value_3042)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3043 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3044 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setFullYear", False, False, True, True, False, False, value_3043, "setFullYear", 3.0)
                                        local_t2p_l503_ed16e6bea3_3044 = _roots.bind(_Cell(value_3044))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3046 = _roots.keep(local_t2p_l503_ed16e6bea3_3044)
                                    value_3047 = value_3046
                                value_3048 = _Cell(value_3047)
                                _stmt_stack[-1].append(value_3048)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3049 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3050 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getHours", False, False, True, True, False, False, value_3049, "getHours", 0.0)
                                        local_t2p_l504_6040cb87d3_3050 = _roots.bind(_Cell(value_3050))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3052 = _roots.keep(local_t2p_l504_6040cb87d3_3050)
                                    value_3053 = value_3052
                                value_3054 = _Cell(value_3053)
                                _stmt_stack[-1].append(value_3054)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3056 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setHours", False, False, True, True, False, False, value_3055, "setHours", 4.0)
                                        local_t2p_l505_c54c4e8bce_3056 = _roots.bind(_Cell(value_3056))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3058 = _roots.keep(local_t2p_l505_c54c4e8bce_3056)
                                    value_3059 = value_3058
                                value_3060 = _Cell(value_3059)
                                _stmt_stack[-1].append(value_3060)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3061 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3062 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getMilliseconds", False, False, True, True, False, False, value_3061, "getMilliseconds", 0.0)
                                        local_t2p_l506_edb8dfdf9f_3062 = _roots.bind(_Cell(value_3062))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3064 = _roots.keep(local_t2p_l506_edb8dfdf9f_3062)
                                    value_3065 = value_3064
                                value_3066 = _Cell(value_3065)
                                _stmt_stack[-1].append(value_3066)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3067 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3068 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setMilliseconds", False, False, True, True, False, False, value_3067, "setMilliseconds", 1.0)
                                        local_t2p_l507_974132fc1e_3068 = _roots.bind(_Cell(value_3068))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3070 = _roots.keep(local_t2p_l507_974132fc1e_3068)
                                    value_3071 = value_3070
                                value_3072 = _Cell(value_3071)
                                _stmt_stack[-1].append(value_3072)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3073 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3074 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getMinutes", False, False, True, True, False, False, value_3073, "getMinutes", 0.0)
                                        local_t2p_l508_c00033ee7a_3074 = _roots.bind(_Cell(value_3074))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3076 = _roots.keep(local_t2p_l508_c00033ee7a_3074)
                                    value_3077 = value_3076
                                value_3078 = _Cell(value_3077)
                                _stmt_stack[-1].append(value_3078)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3079 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3080 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setMinutes", False, False, True, True, False, False, value_3079, "setMinutes", 3.0)
                                        local_t2p_l509_30ff9f5cf5_3080 = _roots.bind(_Cell(value_3080))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3082 = _roots.keep(local_t2p_l509_30ff9f5cf5_3080)
                                    value_3083 = value_3082
                                value_3084 = _Cell(value_3083)
                                _stmt_stack[-1].append(value_3084)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3085 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3086 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getMonth", False, False, True, True, False, False, value_3085, "getMonth", 0.0)
                                        local_t2p_l510_f728cb540b_3086 = _roots.bind(_Cell(value_3086))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3088 = _roots.keep(local_t2p_l510_f728cb540b_3086)
                                    value_3089 = value_3088
                                value_3090 = _Cell(value_3089)
                                _stmt_stack[-1].append(value_3090)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3091 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3092 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setMonth", False, False, True, True, False, False, value_3091, "setMonth", 2.0)
                                        local_t2p_l511_fda375da5f_3092 = _roots.bind(_Cell(value_3092))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3094 = _roots.keep(local_t2p_l511_fda375da5f_3092)
                                    value_3095 = value_3094
                                value_3096 = _Cell(value_3095)
                                _stmt_stack[-1].append(value_3096)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3097 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3098 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getSeconds", False, False, True, True, False, False, value_3097, "getSeconds", 0.0)
                                        local_t2p_l512_06d1e42187_3098 = _roots.bind(_Cell(value_3098))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3100 = _roots.keep(local_t2p_l512_06d1e42187_3098)
                                    value_3101 = value_3100
                                value_3102 = _Cell(value_3101)
                                _stmt_stack[-1].append(value_3102)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3104 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setSeconds", False, False, True, True, False, False, value_3103, "setSeconds", 2.0)
                                        local_t2p_l513_e75f8ec5d5_3104 = _roots.bind(_Cell(value_3104))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3106 = _roots.keep(local_t2p_l513_e75f8ec5d5_3104)
                                    value_3107 = value_3106
                                value_3108 = _Cell(value_3107)
                                _stmt_stack[-1].append(value_3108)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3110 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getTime", False, False, True, True, False, False, value_3109, "getTime", 0.0)
                                        local_t2p_l514_a1b60fd3d9_3110 = _roots.bind(_Cell(value_3110))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3112 = _roots.keep(local_t2p_l514_a1b60fd3d9_3110)
                                    value_3113 = value_3112
                                value_3114 = _Cell(value_3113)
                                _stmt_stack[-1].append(value_3114)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3116 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setTime", False, False, True, True, False, False, value_3115, "setTime", 1.0)
                                        local_t2p_l515_5a7553e71f_3116 = _roots.bind(_Cell(value_3116))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3118 = _roots.keep(local_t2p_l515_5a7553e71f_3116)
                                    value_3119 = value_3118
                                value_3120 = _Cell(value_3119)
                                _stmt_stack[-1].append(value_3120)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3122 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getTimezoneOffset", False, False, True, True, False, False, value_3121, "getTimezoneOffset", 0.0)
                                        local_t2p_l516_ae30b01bc5_3122 = _roots.bind(_Cell(value_3122))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3124 = _roots.keep(local_t2p_l516_ae30b01bc5_3122)
                                    value_3125 = value_3124
                                value_3126 = _Cell(value_3125)
                                _stmt_stack[-1].append(value_3126)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3128 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCDate", False, False, True, True, False, False, value_3127, "getUTCDate", 0.0)
                                        local_t2p_l517_0d317d136f_3128 = _roots.bind(_Cell(value_3128))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3130 = _roots.keep(local_t2p_l517_0d317d136f_3128)
                                    value_3131 = value_3130
                                value_3132 = _Cell(value_3131)
                                _stmt_stack[-1].append(value_3132)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3134 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCDate", False, False, True, True, False, False, value_3133, "setUTCDate", 1.0)
                                        local_t2p_l518_0660c091ee_3134 = _roots.bind(_Cell(value_3134))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3136 = _roots.keep(local_t2p_l518_0660c091ee_3134)
                                    value_3137 = value_3136
                                value_3138 = _Cell(value_3137)
                                _stmt_stack[-1].append(value_3138)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3140 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCDay", False, False, True, True, False, False, value_3139, "getUTCDay", 0.0)
                                        local_t2p_l519_8cffd8b1b1_3140 = _roots.bind(_Cell(value_3140))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3142 = _roots.keep(local_t2p_l519_8cffd8b1b1_3140)
                                    value_3143 = value_3142
                                value_3144 = _Cell(value_3143)
                                _stmt_stack[-1].append(value_3144)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3146 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCFullYear", False, False, True, True, False, False, value_3145, "getUTCFullYear", 0.0)
                                        local_t2p_l520_24a0ed1c81_3146 = _roots.bind(_Cell(value_3146))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3148 = _roots.keep(local_t2p_l520_24a0ed1c81_3146)
                                    value_3149 = value_3148
                                value_3150 = _Cell(value_3149)
                                _stmt_stack[-1].append(value_3150)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3152 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCFullYear", False, False, True, True, False, False, value_3151, "setUTCFullYear", 3.0)
                                        local_t2p_l521_fb7dbd9e24_3152 = _roots.bind(_Cell(value_3152))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3154 = _roots.keep(local_t2p_l521_fb7dbd9e24_3152)
                                    value_3155 = value_3154
                                value_3156 = _Cell(value_3155)
                                _stmt_stack[-1].append(value_3156)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3158 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCHours", False, False, True, True, False, False, value_3157, "getUTCHours", 0.0)
                                        local_t2p_l522_60f1e343f3_3158 = _roots.bind(_Cell(value_3158))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3160 = _roots.keep(local_t2p_l522_60f1e343f3_3158)
                                    value_3161 = value_3160
                                value_3162 = _Cell(value_3161)
                                _stmt_stack[-1].append(value_3162)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3164 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCHours", False, False, True, True, False, False, value_3163, "setUTCHours", 4.0)
                                        local_t2p_l523_dc52ff6926_3164 = _roots.bind(_Cell(value_3164))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3166 = _roots.keep(local_t2p_l523_dc52ff6926_3164)
                                    value_3167 = value_3166
                                value_3168 = _Cell(value_3167)
                                _stmt_stack[-1].append(value_3168)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3170 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCMilliseconds", False, False, True, True, False, False, value_3169, "getUTCMilliseconds", 0.0)
                                        local_t2p_l524_fe15ee999e_3170 = _roots.bind(_Cell(value_3170))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3172 = _roots.keep(local_t2p_l524_fe15ee999e_3170)
                                    value_3173 = value_3172
                                value_3174 = _Cell(value_3173)
                                _stmt_stack[-1].append(value_3174)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3176 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCMilliseconds", False, False, True, True, False, False, value_3175, "setUTCMilliseconds", 1.0)
                                        local_t2p_l525_a3d70e171d_3176 = _roots.bind(_Cell(value_3176))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3178 = _roots.keep(local_t2p_l525_a3d70e171d_3176)
                                    value_3179 = value_3178
                                value_3180 = _Cell(value_3179)
                                _stmt_stack[-1].append(value_3180)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3182 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCMinutes", False, False, True, True, False, False, value_3181, "getUTCMinutes", 0.0)
                                        local_t2p_l526_573d1a5220_3182 = _roots.bind(_Cell(value_3182))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3184 = _roots.keep(local_t2p_l526_573d1a5220_3182)
                                    value_3185 = value_3184
                                value_3186 = _Cell(value_3185)
                                _stmt_stack[-1].append(value_3186)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3188 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCMinutes", False, False, True, True, False, False, value_3187, "setUTCMinutes", 3.0)
                                        local_t2p_l527_e0c5459c24_3188 = _roots.bind(_Cell(value_3188))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3190 = _roots.keep(local_t2p_l527_e0c5459c24_3188)
                                    value_3191 = value_3190
                                value_3192 = _Cell(value_3191)
                                _stmt_stack[-1].append(value_3192)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3194 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCMonth", False, False, True, True, False, False, value_3193, "getUTCMonth", 0.0)
                                        local_t2p_l528_c499f3437c_3194 = _roots.bind(_Cell(value_3194))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3196 = _roots.keep(local_t2p_l528_c499f3437c_3194)
                                    value_3197 = value_3196
                                value_3198 = _Cell(value_3197)
                                _stmt_stack[-1].append(value_3198)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3200 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCMonth", False, False, True, True, False, False, value_3199, "setUTCMonth", 2.0)
                                        local_t2p_l529_e1ecbfe862_3200 = _roots.bind(_Cell(value_3200))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3202 = _roots.keep(local_t2p_l529_e1ecbfe862_3200)
                                    value_3203 = value_3202
                                value_3204 = _Cell(value_3203)
                                _stmt_stack[-1].append(value_3204)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3206 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getUTCSeconds", False, False, True, True, False, False, value_3205, "getUTCSeconds", 0.0)
                                        local_t2p_l530_ba9203539e_3206 = _roots.bind(_Cell(value_3206))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3208 = _roots.keep(local_t2p_l530_ba9203539e_3206)
                                    value_3209 = value_3208
                                value_3210 = _Cell(value_3209)
                                _stmt_stack[-1].append(value_3210)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3212 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setUTCSeconds", False, False, True, True, False, False, value_3211, "setUTCSeconds", 2.0)
                                        local_t2p_l531_fc838e851f_3212 = _roots.bind(_Cell(value_3212))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3214 = _roots.keep(local_t2p_l531_fc838e851f_3212)
                                    value_3215 = value_3214
                                value_3216 = _Cell(value_3215)
                                _stmt_stack[-1].append(value_3216)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3218 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_3217, "valueOf", 0.0)
                                        local_t2p_l532_691e756ac2_3218 = _roots.bind(_Cell(value_3218))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3220 = _roots.keep(local_t2p_l532_691e756ac2_3218)
                                    value_3221 = value_3220
                                value_3222 = _Cell(value_3221)
                                _stmt_stack[-1].append(value_3222)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3224 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("getYear", False, False, True, True, False, False, value_3223, "getYear", 0.0)
                                        local_t2p_l533_ecda6dd5e5_3224 = _roots.bind(_Cell(value_3224))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3226 = _roots.keep(local_t2p_l533_ecda6dd5e5_3224)
                                    value_3227 = value_3226
                                value_3228 = _Cell(value_3227)
                                _stmt_stack[-1].append(value_3228)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3230 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("setYear", False, False, True, True, False, False, value_3229, "setYear", 1.0)
                                        local_t2p_l534_4bfc2a95c8_3230 = _roots.bind(_Cell(value_3230))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3232 = _roots.keep(local_t2p_l534_4bfc2a95c8_3230)
                                    value_3233 = value_3232
                                value_3234 = _Cell(value_3233)
                                _stmt_stack[-1].append(value_3234)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3236 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toJSON", False, False, True, True, False, False, value_3235, "toJSON", 1.0)
                                        local_t2p_l535_ce7ac7303c_3236 = _roots.bind(_Cell(value_3236))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3238 = _roots.keep(local_t2p_l535_ce7ac7303c_3236)
                                    value_3239 = value_3238
                                value_3240 = _Cell(value_3239)
                                _stmt_stack[-1].append(value_3240)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3242 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleString", False, False, True, True, False, False, value_3241, "toLocaleString", 0.0)
                                        local_t2p_l536_9efe786c56_3242 = _roots.bind(_Cell(value_3242))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3244 = _roots.keep(local_t2p_l536_9efe786c56_3242)
                                    value_3245 = value_3244
                                value_3246 = _Cell(value_3245)
                                _stmt_stack[-1].append(value_3246)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3248 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleDateString", False, False, True, True, False, False, value_3247, "toLocaleDateString", 0.0)
                                        local_t2p_l537_b6bbef3564_3248 = _roots.bind(_Cell(value_3248))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3250 = _roots.keep(local_t2p_l537_b6bbef3564_3248)
                                    value_3251 = value_3250
                                value_3252 = _Cell(value_3251)
                                _stmt_stack[-1].append(value_3252)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3254 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toLocaleTimeString", False, False, True, True, False, False, value_3253, "toLocaleTimeString", 0.0)
                                        local_t2p_l538_5b7157ca52_3254 = _roots.bind(_Cell(value_3254))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3256 = _roots.keep(local_t2p_l538_5b7157ca52_3254)
                                    value_3257 = value_3256
                                value_3258 = _Cell(value_3257)
                                _stmt_stack[-1].append(value_3258)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3260 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toPrimitive", True, False, True, False, False, False, value_3259, "[Symbol.toPrimitive]", 1.0)
                                        local_t2p_l539_8d81df9e6d_3260 = _roots.bind(_Cell(value_3260))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3262 = _roots.keep(local_t2p_l539_8d81df9e6d_3260)
                                    value_3263 = value_3262
                                value_3264 = _Cell(value_3263)
                                _stmt_stack[-1].append(value_3264)
                                value_3265 = _roots.keep(_Vector([value_2982, value_2988, value_2994, value_3000, value_3006, value_3012, value_3018, value_3024, value_3030, value_3036, value_3042, value_3048, value_3054, value_3060, value_3066, value_3072, value_3078, value_3084, value_3090, value_3096, value_3102, value_3108, value_3114, value_3120, value_3126, value_3132, value_3138, value_3144, value_3150, value_3156, value_3162, value_3168, value_3174, value_3180, value_3186, value_3192, value_3198, value_3204, value_3210, value_3216, value_3222, value_3228, value_3234, value_3240, value_3246, value_3252, value_3258, value_3264], 48))
                                local_t2p_l540_bee0969299_3265 = _roots.bind(_Cell(value_3265))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3267 = _roots.keep(local_t2p_l540_bee0969299_3265)
                            value_3268 = value_3267
                        _roots.operands[0].append(value_3268)
                        return value_3268
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3269 = local_t2p_l32_adacdc6612_0.get()
                value_3270 = value_3269 == "Error.prototype"
                if value_3270:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3272 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3271, "Error", 1.0)
                                        local_t2p_l541_21c83f85b0_3272 = _roots.bind(_Cell(value_3272))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3274 = _roots.keep(local_t2p_l541_21c83f85b0_3272)
                                    value_3275 = value_3274
                                value_3276 = _Cell(value_3275)
                                _stmt_stack[-1].append(value_3276)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3278 = -(1.0)
                                        value_3279 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3277, "", value_3278)
                                        local_t2p_l542_38d677de85_3279 = _roots.bind(_Cell(value_3279))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3281 = _roots.keep(local_t2p_l542_38d677de85_3279)
                                    value_3282 = value_3281
                                value_3283 = _Cell(value_3282)
                                _stmt_stack[-1].append(value_3283)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3285 = -(1.0)
                                        value_3286 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3284, "", value_3285)
                                        local_t2p_l543_2f6cc98940_3286 = _roots.bind(_Cell(value_3286))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3288 = _roots.keep(local_t2p_l543_2f6cc98940_3286)
                                    value_3289 = value_3288
                                value_3290 = _Cell(value_3289)
                                _stmt_stack[-1].append(value_3290)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3292 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_3291, "toString", 0.0)
                                        local_t2p_l544_4bfd037262_3292 = _roots.bind(_Cell(value_3292))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3294 = _roots.keep(local_t2p_l544_4bfd037262_3292)
                                    value_3295 = value_3294
                                value_3296 = _Cell(value_3295)
                                _stmt_stack[-1].append(value_3296)
                                value_3297 = _roots.keep(_Vector([value_3276, value_3283, value_3290, value_3296], 4))
                                local_t2p_l545_923cc8f8e1_3297 = _roots.bind(_Cell(value_3297))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3299 = _roots.keep(local_t2p_l545_923cc8f8e1_3297)
                            value_3300 = value_3299
                        _roots.operands[0].append(value_3300)
                        return value_3300
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3301 = local_t2p_l32_adacdc6612_0.get()
                value_3302 = value_3301 == "TypeError.prototype"
                if value_3302:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3304 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3303, "TypeError", 1.0)
                                        local_t2p_l546_a6850d7b55_3304 = _roots.bind(_Cell(value_3304))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3306 = _roots.keep(local_t2p_l546_a6850d7b55_3304)
                                    value_3307 = value_3306
                                value_3308 = _Cell(value_3307)
                                _stmt_stack[-1].append(value_3308)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3310 = -(1.0)
                                        value_3311 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3309, "", value_3310)
                                        local_t2p_l547_9596fa1b52_3311 = _roots.bind(_Cell(value_3311))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3313 = _roots.keep(local_t2p_l547_9596fa1b52_3311)
                                    value_3314 = value_3313
                                value_3315 = _Cell(value_3314)
                                _stmt_stack[-1].append(value_3315)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3317 = -(1.0)
                                        value_3318 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3316, "", value_3317)
                                        local_t2p_l548_ea772ff224_3318 = _roots.bind(_Cell(value_3318))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3320 = _roots.keep(local_t2p_l548_ea772ff224_3318)
                                    value_3321 = value_3320
                                value_3322 = _Cell(value_3321)
                                _stmt_stack[-1].append(value_3322)
                                value_3323 = _roots.keep(_Vector([value_3308, value_3315, value_3322], 3))
                                local_t2p_l549_ee579b0f4e_3323 = _roots.bind(_Cell(value_3323))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3325 = _roots.keep(local_t2p_l549_ee579b0f4e_3323)
                            value_3326 = value_3325
                        _roots.operands[0].append(value_3326)
                        return value_3326
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3327 = local_t2p_l32_adacdc6612_0.get()
                value_3328 = value_3327 == "RangeError.prototype"
                if value_3328:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3330 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3329, "RangeError", 1.0)
                                        local_t2p_l550_f2642d36b1_3330 = _roots.bind(_Cell(value_3330))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3332 = _roots.keep(local_t2p_l550_f2642d36b1_3330)
                                    value_3333 = value_3332
                                value_3334 = _Cell(value_3333)
                                _stmt_stack[-1].append(value_3334)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3336 = -(1.0)
                                        value_3337 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3335, "", value_3336)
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
                                        value_3342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3343 = -(1.0)
                                        value_3344 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3342, "", value_3343)
                                        local_t2p_l552_26016538c9_3344 = _roots.bind(_Cell(value_3344))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3346 = _roots.keep(local_t2p_l552_26016538c9_3344)
                                    value_3347 = value_3346
                                value_3348 = _Cell(value_3347)
                                _stmt_stack[-1].append(value_3348)
                                value_3349 = _roots.keep(_Vector([value_3334, value_3341, value_3348], 3))
                                local_t2p_l553_2a47907632_3349 = _roots.bind(_Cell(value_3349))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3351 = _roots.keep(local_t2p_l553_2a47907632_3349)
                            value_3352 = value_3351
                        _roots.operands[0].append(value_3352)
                        return value_3352
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3353 = local_t2p_l32_adacdc6612_0.get()
                value_3354 = value_3353 == "SyntaxError.prototype"
                if value_3354:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3356 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3355, "SyntaxError", 1.0)
                                        local_t2p_l554_0f472eb6b2_3356 = _roots.bind(_Cell(value_3356))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3358 = _roots.keep(local_t2p_l554_0f472eb6b2_3356)
                                    value_3359 = value_3358
                                value_3360 = _Cell(value_3359)
                                _stmt_stack[-1].append(value_3360)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3362 = -(1.0)
                                        value_3363 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3361, "", value_3362)
                                        local_t2p_l555_dfdcbc3755_3363 = _roots.bind(_Cell(value_3363))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3365 = _roots.keep(local_t2p_l555_dfdcbc3755_3363)
                                    value_3366 = value_3365
                                value_3367 = _Cell(value_3366)
                                _stmt_stack[-1].append(value_3367)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3369 = -(1.0)
                                        value_3370 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3368, "", value_3369)
                                        local_t2p_l556_15b400df29_3370 = _roots.bind(_Cell(value_3370))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3372 = _roots.keep(local_t2p_l556_15b400df29_3370)
                                    value_3373 = value_3372
                                value_3374 = _Cell(value_3373)
                                _stmt_stack[-1].append(value_3374)
                                value_3375 = _roots.keep(_Vector([value_3360, value_3367, value_3374], 3))
                                local_t2p_l557_e2803761bd_3375 = _roots.bind(_Cell(value_3375))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3377 = _roots.keep(local_t2p_l557_e2803761bd_3375)
                            value_3378 = value_3377
                        _roots.operands[0].append(value_3378)
                        return value_3378
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3379 = local_t2p_l32_adacdc6612_0.get()
                value_3380 = value_3379 == "ReferenceError.prototype"
                if value_3380:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3382 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3381, "ReferenceError", 1.0)
                                        local_t2p_l558_a50ee4c0e6_3382 = _roots.bind(_Cell(value_3382))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3384 = _roots.keep(local_t2p_l558_a50ee4c0e6_3382)
                                    value_3385 = value_3384
                                value_3386 = _Cell(value_3385)
                                _stmt_stack[-1].append(value_3386)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3388 = -(1.0)
                                        value_3389 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, True, False, False, value_3387, "", value_3388)
                                        local_t2p_l559_2c535902bc_3389 = _roots.bind(_Cell(value_3389))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3391 = _roots.keep(local_t2p_l559_2c535902bc_3389)
                                    value_3392 = value_3391
                                value_3393 = _Cell(value_3392)
                                _stmt_stack[-1].append(value_3393)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3395 = -(1.0)
                                        value_3396 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("message", False, False, True, True, False, False, value_3394, "", value_3395)
                                        local_t2p_l560_5d6fc149fa_3396 = _roots.bind(_Cell(value_3396))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3398 = _roots.keep(local_t2p_l560_5d6fc149fa_3396)
                                    value_3399 = value_3398
                                value_3400 = _Cell(value_3399)
                                _stmt_stack[-1].append(value_3400)
                                value_3401 = _roots.keep(_Vector([value_3386, value_3393, value_3400], 3))
                                local_t2p_l561_b018810c9d_3401 = _roots.bind(_Cell(value_3401))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3403 = _roots.keep(local_t2p_l561_b018810c9d_3401)
                            value_3404 = value_3403
                        _roots.operands[0].append(value_3404)
                        return value_3404
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3405 = local_t2p_l32_adacdc6612_0.get()
                value_3406 = value_3405 == "Boolean.prototype"
                if value_3406:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3408 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, True, False, False, value_3407, "Boolean", 1.0)
                                        local_t2p_l562_5ff29ab6b7_3408 = _roots.bind(_Cell(value_3408))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3410 = _roots.keep(local_t2p_l562_5ff29ab6b7_3408)
                                    value_3411 = value_3410
                                value_3412 = _Cell(value_3411)
                                _stmt_stack[-1].append(value_3412)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3414 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toString", False, False, True, True, False, False, value_3413, "toString", 0.0)
                                        local_t2p_l563_4270d02cdb_3414 = _roots.bind(_Cell(value_3414))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3416 = _roots.keep(local_t2p_l563_4270d02cdb_3414)
                                    value_3417 = value_3416
                                value_3418 = _Cell(value_3417)
                                _stmt_stack[-1].append(value_3418)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3420 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("valueOf", False, False, True, True, False, False, value_3419, "valueOf", 0.0)
                                        local_t2p_l564_efa1141083_3420 = _roots.bind(_Cell(value_3420))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3422 = _roots.keep(local_t2p_l564_efa1141083_3420)
                                    value_3423 = value_3422
                                value_3424 = _Cell(value_3423)
                                _stmt_stack[-1].append(value_3424)
                                value_3425 = _roots.keep(_Vector([value_3412, value_3418, value_3424], 3))
                                local_t2p_l565_579a05e406_3425 = _roots.bind(_Cell(value_3425))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3427 = _roots.keep(local_t2p_l565_579a05e406_3425)
                            value_3428 = value_3427
                        _roots.operands[0].append(value_3428)
                        return value_3428
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3429 = local_t2p_l32_adacdc6612_0.get()
                value_3430 = value_3429 == "Error.instance"
                if value_3430:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3432 = -(1.0)
                                        value_3433 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("stack", False, False, True, False, True, False, value_3431, "", value_3432)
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
                                value_3438 = _roots.keep(_Vector([value_3437], 1))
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
                value_3443 = value_3442 == "ArrayIterator.prototype"
                if value_3443:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3445 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3444, "next", 0.0)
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
                                        value_3450 = "Array Iterator"
                                        value_3451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3450,))
                                        value_3452 = -(1.0)
                                        value_3453 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3451, "", value_3452)
                                        local_t2p_l569_e4066fede4_3453 = _roots.bind(_Cell(value_3453))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3455 = _roots.keep(local_t2p_l569_e4066fede4_3453)
                                    value_3456 = value_3455
                                value_3457 = _Cell(value_3456)
                                _stmt_stack[-1].append(value_3457)
                                value_3458 = _roots.keep(_Vector([value_3449, value_3457], 2))
                                local_t2p_l570_031a6232cd_3458 = _roots.bind(_Cell(value_3458))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3460 = _roots.keep(local_t2p_l570_031a6232cd_3458)
                            value_3461 = value_3460
                        _roots.operands[0].append(value_3461)
                        return value_3461
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3462 = local_t2p_l32_adacdc6612_0.get()
                value_3463 = value_3462 == "StringIterator.prototype"
                if value_3463:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3465 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3464, "next", 0.0)
                                        local_t2p_l571_1d9b267f7c_3465 = _roots.bind(_Cell(value_3465))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3467 = _roots.keep(local_t2p_l571_1d9b267f7c_3465)
                                    value_3468 = value_3467
                                value_3469 = _Cell(value_3468)
                                _stmt_stack[-1].append(value_3469)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3470 = "String Iterator"
                                        value_3471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3470,))
                                        value_3472 = -(1.0)
                                        value_3473 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3471, "", value_3472)
                                        local_t2p_l572_9c6a68fa26_3473 = _roots.bind(_Cell(value_3473))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3475 = _roots.keep(local_t2p_l572_9c6a68fa26_3473)
                                    value_3476 = value_3475
                                value_3477 = _Cell(value_3476)
                                _stmt_stack[-1].append(value_3477)
                                value_3478 = _roots.keep(_Vector([value_3469, value_3477], 2))
                                local_t2p_l573_faea95a5e7_3478 = _roots.bind(_Cell(value_3478))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3480 = _roots.keep(local_t2p_l573_faea95a5e7_3478)
                            value_3481 = value_3480
                        _roots.operands[0].append(value_3481)
                        return value_3481
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3482 = local_t2p_l32_adacdc6612_0.get()
                value_3483 = value_3482 == "MapIterator.prototype"
                if value_3483:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3485 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3484, "next", 0.0)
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
                                with _roots.heap.scope_context:
                                    try:
                                        value_3490 = "Map Iterator"
                                        value_3491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3490,))
                                        value_3492 = -(1.0)
                                        value_3493 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3491, "", value_3492)
                                        local_t2p_l575_47f4bb310b_3493 = _roots.bind(_Cell(value_3493))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3495 = _roots.keep(local_t2p_l575_47f4bb310b_3493)
                                    value_3496 = value_3495
                                value_3497 = _Cell(value_3496)
                                _stmt_stack[-1].append(value_3497)
                                value_3498 = _roots.keep(_Vector([value_3489, value_3497], 2))
                                local_t2p_l576_40d0b7954d_3498 = _roots.bind(_Cell(value_3498))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3500 = _roots.keep(local_t2p_l576_40d0b7954d_3498)
                            value_3501 = value_3500
                        _roots.operands[0].append(value_3501)
                        return value_3501
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3502 = local_t2p_l32_adacdc6612_0.get()
                value_3503 = value_3502 == "SetIterator.prototype"
                if value_3503:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3505 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3504, "next", 0.0)
                                        local_t2p_l577_ad277bd12b_3505 = _roots.bind(_Cell(value_3505))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3507 = _roots.keep(local_t2p_l577_ad277bd12b_3505)
                                    value_3508 = value_3507
                                value_3509 = _Cell(value_3508)
                                _stmt_stack[-1].append(value_3509)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3510 = "Set Iterator"
                                        value_3511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3510,))
                                        value_3512 = -(1.0)
                                        value_3513 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3511, "", value_3512)
                                        local_t2p_l578_3cf192e1e4_3513 = _roots.bind(_Cell(value_3513))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3515 = _roots.keep(local_t2p_l578_3cf192e1e4_3513)
                                    value_3516 = value_3515
                                value_3517 = _Cell(value_3516)
                                _stmt_stack[-1].append(value_3517)
                                value_3518 = _roots.keep(_Vector([value_3509, value_3517], 2))
                                local_t2p_l579_5663c96628_3518 = _roots.bind(_Cell(value_3518))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3520 = _roots.keep(local_t2p_l579_5663c96628_3518)
                            value_3521 = value_3520
                        _roots.operands[0].append(value_3521)
                        return value_3521
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3522 = local_t2p_l32_adacdc6612_0.get()
                value_3523 = value_3522 == "Iterator.prototype"
                if value_3523:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3525 = -(1.0)
                                        value_3526 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, True, False, value_3524, "", value_3525)
                                        local_t2p_l580_2e3b90f1e5_3526 = _roots.bind(_Cell(value_3526))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3528 = _roots.keep(local_t2p_l580_2e3b90f1e5_3526)
                                    value_3529 = value_3528
                                value_3530 = _Cell(value_3529)
                                _stmt_stack[-1].append(value_3530)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3532 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("reduce", False, False, True, True, False, False, value_3531, "reduce", 1.0)
                                        local_t2p_l581_a21ccbd132_3532 = _roots.bind(_Cell(value_3532))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3534 = _roots.keep(local_t2p_l581_a21ccbd132_3532)
                                    value_3535 = value_3534
                                value_3536 = _Cell(value_3535)
                                _stmt_stack[-1].append(value_3536)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3537 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3538 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toArray", False, False, True, True, False, False, value_3537, "toArray", 0.0)
                                        local_t2p_l582_9d7e92cd4c_3538 = _roots.bind(_Cell(value_3538))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3540 = _roots.keep(local_t2p_l582_9d7e92cd4c_3538)
                                    value_3541 = value_3540
                                value_3542 = _Cell(value_3541)
                                _stmt_stack[-1].append(value_3542)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3544 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("forEach", False, False, True, True, False, False, value_3543, "forEach", 1.0)
                                        local_t2p_l583_86a49d153c_3544 = _roots.bind(_Cell(value_3544))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3546 = _roots.keep(local_t2p_l583_86a49d153c_3544)
                                    value_3547 = value_3546
                                value_3548 = _Cell(value_3547)
                                _stmt_stack[-1].append(value_3548)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3550 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("some", False, False, True, True, False, False, value_3549, "some", 1.0)
                                        local_t2p_l584_57f02854f9_3550 = _roots.bind(_Cell(value_3550))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3552 = _roots.keep(local_t2p_l584_57f02854f9_3550)
                                    value_3553 = value_3552
                                value_3554 = _Cell(value_3553)
                                _stmt_stack[-1].append(value_3554)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3556 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("every", False, False, True, True, False, False, value_3555, "every", 1.0)
                                        local_t2p_l585_ac66cdd81c_3556 = _roots.bind(_Cell(value_3556))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3558 = _roots.keep(local_t2p_l585_ac66cdd81c_3556)
                                    value_3559 = value_3558
                                value_3560 = _Cell(value_3559)
                                _stmt_stack[-1].append(value_3560)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3562 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("find", False, False, True, True, False, False, value_3561, "find", 1.0)
                                        local_t2p_l586_d888c7611e_3562 = _roots.bind(_Cell(value_3562))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3564 = _roots.keep(local_t2p_l586_d888c7611e_3562)
                                    value_3565 = value_3564
                                value_3566 = _Cell(value_3565)
                                _stmt_stack[-1].append(value_3566)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3567 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3568 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("map", False, False, True, True, False, False, value_3567, "map", 1.0)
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
                                with _roots.heap.scope_context:
                                    try:
                                        value_3573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3574 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("filter", False, False, True, True, False, False, value_3573, "filter", 1.0)
                                        local_t2p_l588_bc059e6636_3574 = _roots.bind(_Cell(value_3574))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3576 = _roots.keep(local_t2p_l588_bc059e6636_3574)
                                    value_3577 = value_3576
                                value_3578 = _Cell(value_3577)
                                _stmt_stack[-1].append(value_3578)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3580 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("take", False, False, True, True, False, False, value_3579, "take", 1.0)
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
                                        value_3585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3586 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("drop", False, False, True, True, False, False, value_3585, "drop", 1.0)
                                        local_t2p_l590_c8a82b8591_3586 = _roots.bind(_Cell(value_3586))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3588 = _roots.keep(local_t2p_l590_c8a82b8591_3586)
                                    value_3589 = value_3588
                                value_3590 = _Cell(value_3589)
                                _stmt_stack[-1].append(value_3590)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3592 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("flatMap", False, False, True, True, False, False, value_3591, "flatMap", 1.0)
                                        local_t2p_l591_f4ccb114d8_3592 = _roots.bind(_Cell(value_3592))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3594 = _roots.keep(local_t2p_l591_f4ccb114d8_3592)
                                    value_3595 = value_3594
                                value_3596 = _Cell(value_3595)
                                _stmt_stack[-1].append(value_3596)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3598 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("iterator", True, False, True, True, False, False, value_3597, "[Symbol.iterator]", 0.0)
                                        local_t2p_l592_8741627745_3598 = _roots.bind(_Cell(value_3598))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3600 = _roots.keep(local_t2p_l592_8741627745_3598)
                                    value_3601 = value_3600
                                value_3602 = _Cell(value_3601)
                                _stmt_stack[-1].append(value_3602)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3604 = -(1.0)
                                        value_3605 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, True, False, value_3603, "", value_3604)
                                        local_t2p_l593_49880a0aff_3605 = _roots.bind(_Cell(value_3605))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3607 = _roots.keep(local_t2p_l593_49880a0aff_3605)
                                    value_3608 = value_3607
                                value_3609 = _Cell(value_3608)
                                _stmt_stack[-1].append(value_3609)
                                value_3610 = _roots.keep(_Vector([value_3530, value_3536, value_3542, value_3548, value_3554, value_3560, value_3566, value_3572, value_3578, value_3584, value_3590, value_3596, value_3602, value_3609], 14))
                                local_t2p_l594_2eb9e74e20_3610 = _roots.bind(_Cell(value_3610))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3612 = _roots.keep(local_t2p_l594_2eb9e74e20_3610)
                            value_3613 = value_3612
                        _roots.operands[0].append(value_3613)
                        return value_3613
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3614 = local_t2p_l32_adacdc6612_0.get()
                value_3615 = value_3614 == "AsyncFunction.prototype"
                if value_3615:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3617 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3616, "AsyncFunction", 1.0)
                                        local_t2p_l595_702cd2a90c_3617 = _roots.bind(_Cell(value_3617))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3619 = _roots.keep(local_t2p_l595_702cd2a90c_3617)
                                    value_3620 = value_3619
                                value_3621 = _Cell(value_3620)
                                _stmt_stack[-1].append(value_3621)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3622 = "AsyncFunction"
                                        value_3623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3622,))
                                        value_3624 = -(1.0)
                                        value_3625 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3623, "", value_3624)
                                        local_t2p_l596_a29b823e1a_3625 = _roots.bind(_Cell(value_3625))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3627 = _roots.keep(local_t2p_l596_a29b823e1a_3625)
                                    value_3628 = value_3627
                                value_3629 = _Cell(value_3628)
                                _stmt_stack[-1].append(value_3629)
                                value_3630 = _roots.keep(_Vector([value_3621, value_3629], 2))
                                local_t2p_l597_1c17ea01e4_3630 = _roots.bind(_Cell(value_3630))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3632 = _roots.keep(local_t2p_l597_1c17ea01e4_3630)
                            value_3633 = value_3632
                        _roots.operands[0].append(value_3633)
                        return value_3633
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3634 = local_t2p_l32_adacdc6612_0.get()
                value_3635 = value_3634 == "RegExpStringIterator.prototype"
                if value_3635:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3636 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3637 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3636, "next", 0.0)
                                        local_t2p_l598_9c43c683aa_3637 = _roots.bind(_Cell(value_3637))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3639 = _roots.keep(local_t2p_l598_9c43c683aa_3637)
                                    value_3640 = value_3639
                                value_3641 = _Cell(value_3640)
                                _stmt_stack[-1].append(value_3641)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3642 = "RegExp String Iterator"
                                        value_3643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3642,))
                                        value_3644 = -(1.0)
                                        value_3645 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3643, "", value_3644)
                                        local_t2p_l599_5709d435a3_3645 = _roots.bind(_Cell(value_3645))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3647 = _roots.keep(local_t2p_l599_5709d435a3_3645)
                                    value_3648 = value_3647
                                value_3649 = _Cell(value_3648)
                                _stmt_stack[-1].append(value_3649)
                                value_3650 = _roots.keep(_Vector([value_3641, value_3649], 2))
                                local_t2p_l600_fe6a3b0fe8_3650 = _roots.bind(_Cell(value_3650))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3652 = _roots.keep(local_t2p_l600_fe6a3b0fe8_3650)
                            value_3653 = value_3652
                        _roots.operands[0].append(value_3653)
                        return value_3653
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3654 = local_t2p_l32_adacdc6612_0.get()
                value_3655 = value_3654 == "GeneratorFunction.instance"
                if value_3655:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3656 = 0.0
                                        value_3657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3656,))
                                        value_3658 = -(1.0)
                                        value_3659 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_3657, "", value_3658)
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
                                        value_3664 = ""
                                        value_3665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3664,))
                                        value_3666 = -(1.0)
                                        value_3667 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_3665, "", value_3666)
                                        local_t2p_l602_35ad8f350d_3667 = _roots.bind(_Cell(value_3667))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3669 = _roots.keep(local_t2p_l602_35ad8f350d_3667)
                                    value_3670 = value_3669
                                value_3671 = _Cell(value_3670)
                                _stmt_stack[-1].append(value_3671)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3673 = -(1.0)
                                        value_3674 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, True, False, False, value_3672, "", value_3673)
                                        local_t2p_l603_659002e41b_3674 = _roots.bind(_Cell(value_3674))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3676 = _roots.keep(local_t2p_l603_659002e41b_3674)
                                    value_3677 = value_3676
                                value_3678 = _Cell(value_3677)
                                _stmt_stack[-1].append(value_3678)
                                value_3679 = _roots.keep(_Vector([value_3663, value_3671, value_3678], 3))
                                local_t2p_l604_5c73495b6a_3679 = _roots.bind(_Cell(value_3679))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3681 = _roots.keep(local_t2p_l604_5c73495b6a_3679)
                            value_3682 = value_3681
                        _roots.operands[0].append(value_3682)
                        return value_3682
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3683 = local_t2p_l32_adacdc6612_0.get()
                value_3684 = value_3683 == "AsyncGeneratorFunction.instance"
                if value_3684:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3685 = 0.0
                                        value_3686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3685,))
                                        value_3687 = -(1.0)
                                        value_3688 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_3686, "", value_3687)
                                        local_t2p_l605_f3210bc4db_3688 = _roots.bind(_Cell(value_3688))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3690 = _roots.keep(local_t2p_l605_f3210bc4db_3688)
                                    value_3691 = value_3690
                                value_3692 = _Cell(value_3691)
                                _stmt_stack[-1].append(value_3692)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3693 = ""
                                        value_3694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3693,))
                                        value_3695 = -(1.0)
                                        value_3696 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_3694, "", value_3695)
                                        local_t2p_l606_548bfca67e_3696 = _roots.bind(_Cell(value_3696))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3698 = _roots.keep(local_t2p_l606_548bfca67e_3696)
                                    value_3699 = value_3698
                                value_3700 = _Cell(value_3699)
                                _stmt_stack[-1].append(value_3700)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3702 = -(1.0)
                                        value_3703 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, True, False, False, value_3701, "", value_3702)
                                        local_t2p_l607_d1388aeabe_3703 = _roots.bind(_Cell(value_3703))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3705 = _roots.keep(local_t2p_l607_d1388aeabe_3703)
                                    value_3706 = value_3705
                                value_3707 = _Cell(value_3706)
                                _stmt_stack[-1].append(value_3707)
                                value_3708 = _roots.keep(_Vector([value_3692, value_3700, value_3707], 3))
                                local_t2p_l608_0813a5c274_3708 = _roots.bind(_Cell(value_3708))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3710 = _roots.keep(local_t2p_l608_0813a5c274_3708)
                            value_3711 = value_3710
                        _roots.operands[0].append(value_3711)
                        return value_3711
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3712 = local_t2p_l32_adacdc6612_0.get()
                value_3713 = value_3712 == "Generator.prototype"
                if value_3713:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3714 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3715 = -(1.0)
                                        value_3716 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3714, "", value_3715)
                                        local_t2p_l609_8eb6f84026_3716 = _roots.bind(_Cell(value_3716))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3718 = _roots.keep(local_t2p_l609_8eb6f84026_3716)
                                    value_3719 = value_3718
                                value_3720 = _Cell(value_3719)
                                _stmt_stack[-1].append(value_3720)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3722 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("next", False, False, True, True, False, False, value_3721, "next", 1.0)
                                        local_t2p_l610_8fcb7e5587_3722 = _roots.bind(_Cell(value_3722))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3724 = _roots.keep(local_t2p_l610_8fcb7e5587_3722)
                                    value_3725 = value_3724
                                value_3726 = _Cell(value_3725)
                                _stmt_stack[-1].append(value_3726)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3728 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("return", False, False, True, True, False, False, value_3727, "return", 1.0)
                                        local_t2p_l611_023b6f0a0f_3728 = _roots.bind(_Cell(value_3728))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3730 = _roots.keep(local_t2p_l611_023b6f0a0f_3728)
                                    value_3731 = value_3730
                                value_3732 = _Cell(value_3731)
                                _stmt_stack[-1].append(value_3732)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3734 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("throw", False, False, True, True, False, False, value_3733, "throw", 1.0)
                                        local_t2p_l612_762577214f_3734 = _roots.bind(_Cell(value_3734))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3736 = _roots.keep(local_t2p_l612_762577214f_3734)
                                    value_3737 = value_3736
                                value_3738 = _Cell(value_3737)
                                _stmt_stack[-1].append(value_3738)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3739 = "Generator"
                                        value_3740 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3739,))
                                        value_3741 = -(1.0)
                                        value_3742 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3740, "", value_3741)
                                        local_t2p_l613_d8b1291d46_3742 = _roots.bind(_Cell(value_3742))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3744 = _roots.keep(local_t2p_l613_d8b1291d46_3742)
                                    value_3745 = value_3744
                                value_3746 = _Cell(value_3745)
                                _stmt_stack[-1].append(value_3746)
                                value_3747 = _roots.keep(_Vector([value_3720, value_3726, value_3732, value_3738, value_3746], 5))
                                local_t2p_l614_a15f3c9119_3747 = _roots.bind(_Cell(value_3747))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3749 = _roots.keep(local_t2p_l614_a15f3c9119_3747)
                            value_3750 = value_3749
                        _roots.operands[0].append(value_3750)
                        return value_3750
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3751 = local_t2p_l32_adacdc6612_0.get()
                value_3752 = value_3751 == "GeneratorFunction.prototype"
                if value_3752:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3753 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3754 = -(1.0)
                                        value_3755 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, True, False, False, False, value_3753, "", value_3754)
                                        local_t2p_l615_35d3ad9da5_3755 = _roots.bind(_Cell(value_3755))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3757 = _roots.keep(local_t2p_l615_35d3ad9da5_3755)
                                    value_3758 = value_3757
                                value_3759 = _Cell(value_3758)
                                _stmt_stack[-1].append(value_3759)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3761 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3760, "GeneratorFunction", 1.0)
                                        local_t2p_l616_95e6760c10_3761 = _roots.bind(_Cell(value_3761))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3763 = _roots.keep(local_t2p_l616_95e6760c10_3761)
                                    value_3764 = value_3763
                                value_3765 = _Cell(value_3764)
                                _stmt_stack[-1].append(value_3765)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3766 = "GeneratorFunction"
                                        value_3767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3766,))
                                        value_3768 = -(1.0)
                                        value_3769 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3767, "", value_3768)
                                        local_t2p_l617_d121c3d9aa_3769 = _roots.bind(_Cell(value_3769))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3771 = _roots.keep(local_t2p_l617_d121c3d9aa_3769)
                                    value_3772 = value_3771
                                value_3773 = _Cell(value_3772)
                                _stmt_stack[-1].append(value_3773)
                                value_3774 = _roots.keep(_Vector([value_3759, value_3765, value_3773], 3))
                                local_t2p_l618_d76d2823e2_3774 = _roots.bind(_Cell(value_3774))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3776 = _roots.keep(local_t2p_l618_d76d2823e2_3774)
                            value_3777 = value_3776
                        _roots.operands[0].append(value_3777)
                        return value_3777
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3778 = local_t2p_l32_adacdc6612_0.get()
                value_3779 = value_3778 == "GeneratorFunction"
                if value_3779:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3780 = 1.0
                                        value_3781 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3780,))
                                        value_3782 = -(1.0)
                                        value_3783 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_3781, "", value_3782)
                                        local_t2p_l619_1075a75d17_3783 = _roots.bind(_Cell(value_3783))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3785 = _roots.keep(local_t2p_l619_1075a75d17_3783)
                                    value_3786 = value_3785
                                value_3787 = _Cell(value_3786)
                                _stmt_stack[-1].append(value_3787)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3788 = "GeneratorFunction"
                                        value_3789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3788,))
                                        value_3790 = -(1.0)
                                        value_3791 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_3789, "", value_3790)
                                        local_t2p_l620_e3a4465859_3791 = _roots.bind(_Cell(value_3791))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3793 = _roots.keep(local_t2p_l620_e3a4465859_3791)
                                    value_3794 = value_3793
                                value_3795 = _Cell(value_3794)
                                _stmt_stack[-1].append(value_3795)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3796 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3797 = -(1.0)
                                        value_3798 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_3796, "", value_3797)
                                        local_t2p_l621_978a7447ec_3798 = _roots.bind(_Cell(value_3798))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3800 = _roots.keep(local_t2p_l621_978a7447ec_3798)
                                    value_3801 = value_3800
                                value_3802 = _Cell(value_3801)
                                _stmt_stack[-1].append(value_3802)
                                value_3803 = _roots.keep(_Vector([value_3787, value_3795, value_3802], 3))
                                local_t2p_l622_45ac3b43a3_3803 = _roots.bind(_Cell(value_3803))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3805 = _roots.keep(local_t2p_l622_45ac3b43a3_3803)
                            value_3806 = value_3805
                        _roots.operands[0].append(value_3806)
                        return value_3806
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3807 = local_t2p_l32_adacdc6612_0.get()
                value_3808 = value_3807 == "AsyncGeneratorFunction.prototype"
                if value_3808:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3809 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3810 = -(1.0)
                                        value_3811 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, True, False, False, False, value_3809, "", value_3810)
                                        local_t2p_l623_9ee99d117b_3811 = _roots.bind(_Cell(value_3811))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3813 = _roots.keep(local_t2p_l623_9ee99d117b_3811)
                                    value_3814 = value_3813
                                value_3815 = _Cell(value_3814)
                                _stmt_stack[-1].append(value_3815)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3816 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3817 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("constructor", False, False, True, False, False, False, value_3816, "AsyncGeneratorFunction", 1.0)
                                        local_t2p_l624_a8286437f2_3817 = _roots.bind(_Cell(value_3817))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3819 = _roots.keep(local_t2p_l624_a8286437f2_3817)
                                    value_3820 = value_3819
                                value_3821 = _Cell(value_3820)
                                _stmt_stack[-1].append(value_3821)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3822 = "AsyncGeneratorFunction"
                                        value_3823 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3822,))
                                        value_3824 = -(1.0)
                                        value_3825 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("toStringTag", True, False, True, False, False, True, value_3823, "", value_3824)
                                        local_t2p_l625_0c37b66775_3825 = _roots.bind(_Cell(value_3825))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3827 = _roots.keep(local_t2p_l625_0c37b66775_3825)
                                    value_3828 = value_3827
                                value_3829 = _Cell(value_3828)
                                _stmt_stack[-1].append(value_3829)
                                value_3830 = _roots.keep(_Vector([value_3815, value_3821, value_3829], 3))
                                local_t2p_l626_61cc1c48af_3830 = _roots.bind(_Cell(value_3830))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3832 = _roots.keep(local_t2p_l626_61cc1c48af_3830)
                            value_3833 = value_3832
                        _roots.operands[0].append(value_3833)
                        return value_3833
                    except (_Return, _Thrown) as _stmt_error:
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
                value_3834 = local_t2p_l32_adacdc6612_0.get()
                value_3835 = value_3834 == "AsyncGeneratorFunction"
                if value_3835:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3836 = 1.0
                                        value_3837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_3836,))
                                        value_3838 = -(1.0)
                                        value_3839 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("length", False, False, True, False, False, True, value_3837, "", value_3838)
                                        local_t2p_l627_ec02110cf1_3839 = _roots.bind(_Cell(value_3839))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3841 = _roots.keep(local_t2p_l627_ec02110cf1_3839)
                                    value_3842 = value_3841
                                value_3843 = _Cell(value_3842)
                                _stmt_stack[-1].append(value_3843)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3844 = "AsyncGeneratorFunction"
                                        value_3845 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3844,))
                                        value_3846 = -(1.0)
                                        value_3847 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("name", False, False, True, False, False, True, value_3845, "", value_3846)
                                        local_t2p_l628_7e537a3793_3847 = _roots.bind(_Cell(value_3847))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3849 = _roots.keep(local_t2p_l628_7e537a3793_3847)
                                    value_3850 = value_3849
                                value_3851 = _Cell(value_3850)
                                _stmt_stack[-1].append(value_3851)
                                with _roots.heap.scope_context:
                                    try:
                                        value_3852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_3853 = -(1.0)
                                        value_3854 = Type_t2p_rt_native_properties_ts_NativeProper_c81247816b("prototype", False, False, False, False, False, False, value_3852, "", value_3853)
                                        local_t2p_l629_84820646ce_3854 = _roots.bind(_Cell(value_3854))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_3856 = _roots.keep(local_t2p_l629_84820646ce_3854)
                                    value_3857 = value_3856
                                value_3858 = _Cell(value_3857)
                                _stmt_stack[-1].append(value_3858)
                                value_3859 = _roots.keep(_Vector([value_3843, value_3851, value_3858], 3))
                                local_t2p_l630_3cf3c6f06c_3859 = _roots.bind(_Cell(value_3859))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3861 = _roots.keep(local_t2p_l630_3cf3c6f06c_3859)
                            value_3862 = value_3861
                        _roots.operands[0].append(value_3862)
                        return value_3862
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3863 = _Vector([], 0)
                        local_t2p_l631_a651988f89_3863 = _roots.bind(_Cell(value_3863))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3865 = _roots.keep(local_t2p_l631_a651988f89_3863)
                    value_3866 = value_3865
                _roots.operands[0].append(value_3866)
                return value_3866
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
