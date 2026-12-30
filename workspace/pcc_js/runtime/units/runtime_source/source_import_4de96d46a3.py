# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_RecordFields):
    "Source record: t2p_u7432705f72745f696d706f72745f7473_s4a73496d706f72744174747269627574655f353938"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(_RecordFields):
    "Source record: t2p_u7432705f72745f696d706f72745f7473_s4a73496d706f7274526571756573745f363635"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_specifier_f439053fce(self):
        return self._cell(0)

    @property
    def _slot_attributes_f1b4db36f9(self):
        return self._cell(1)

_linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5 = False
def fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_import_ts_reject_986____75b11b9ae5"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5 = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l1_135d58562b_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l2_2f5406a576_9 = _Cell(value_9)
        value_11 = local_t2p_l2_2f5406a576_9
        value_12 = value_11
        value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_6, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7 = False
def fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_import_ts_invalid_1103____14f801bbb7"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
    global _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7 = True
    try:
        value_3 = local_t2p_l3_4724bf89c3_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
        value_5 = local_t2p_l4_683efe3e44_1
        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_4, value_5, True)
        value_7 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_3, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4 = False
def fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, _by_value=False):
    "Generated function: fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
        local_t2p_l7_cf2c831fd4_2 = local_t2p_l7_cf2c831fd4_2._value if not local_t2p_l7_cf2c831fd4_2._state else local_t2p_l7_cf2c831fd4_2.get()
    global _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4, unit_276a81d31fb4, unit_51fda80c043a, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4 = True
    try:
        value_4 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l8_73d7c64049_4 = value_4
        local_t2p_l9_48b1474cb7_5 = ""
        value_7 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_7 = _Cell(value_7)
        value_9 = local_t2p_l10_bfb1783f2d_7
        value_10 = value_9
        local_t2p_l11_3de17e38ad_10 = value_10
        value_12 = None
        try:
            try:
                value_14 = local_t2p_l5_b0cb50bf84_0
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14, True)
                local_t2p_l9_48b1474cb7_5 = value_15
                value_16 = local_t2p_l6_67104717c4_1
                value_17 = value_16.tag
                value_18 = value_17 != 0
                if value_18:
                    value_19 = local_t2p_l6_67104717c4_1
                    value_20 = value_19.tag
                    value_21 = value_20 != 7
                    if value_21:
                        def value_22():
                            nonlocal local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, local_t2p_l9_48b1474cb7_5
                            value_23 = local_t2p_l8_73d7c64049_4
                            value_24 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_23, "The second argument to import() must be an object", True)
                            value_25 = local_t2p_l8_73d7c64049_4
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25._value if not value_25._state else value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            raise _Return(value_27)
                        value_22()
                    else:
                        pass
                    value_28 = local_t2p_l6_67104717c4_1
                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "with", True)
                    local_t2p_l12_ce5cecb714_29 = value_29
                    value_31 = local_t2p_l12_ce5cecb714_29
                    value_32 = value_31.tag
                    value_33 = value_32 != 0
                    if value_33:
                        def value_34():
                            nonlocal local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, local_t2p_l9_48b1474cb7_5
                            value_35 = local_t2p_l12_ce5cecb714_29
                            value_36 = value_35.tag
                            value_37 = value_36 != 7
                            if value_37:
                                value_38 = local_t2p_l8_73d7c64049_4
                                value_39 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_38, "The 'assert' option must be an object", True)
                                value_40 = local_t2p_l8_73d7c64049_4
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40._value if not value_40._state else value_40.get()
                                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                raise _Return(value_42)
                            else:
                                pass
                            value_43 = local_t2p_l12_ce5cecb714_29
                            value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72(state, value_43, True)
                            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf(state, value_44, True)
                            local_t2p_l13_7c5e0b83ce_45 = value_45
                            local_t2p_l14_1e0578a88a_46 = 0.0
                            while True:
                                value_48 = local_t2p_l14_1e0578a88a_46
                                value_49 = local_t2p_l13_7c5e0b83ce_45
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49._value if not value_49._state else value_49.get()
                                value_51 = len(value_50.cells)
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                value_53 = float(value_52)
                                value_54 = value_48 < value_53
                                value_55 = value_54
                                if not value_55:
                                    break
                                try:
                                    value_56 = local_t2p_l13_7c5e0b83ce_45
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56._value if not value_56._state else value_56.get()
                                    value_58 = local_t2p_l14_1e0578a88a_46
                                    value_59 = value_58
                                    if math.isnan(value_59):
                                        value_59 = 0
                                    elif math.isinf(value_59):
                                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                    else:
                                        value_59 = int(value_59)
                                    value_60 = int(value_59) & ((1 << 64) - 1)
                                    if value_60 < 0 or value_60 >= len(value_57.cells):
                                        raise PortableFault(1, None)
                                    value_61 = value_57.cells[value_60]
                                    value_61 = value_61._value if not value_61._state else value_61.get()
                                    value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf(state, value_61, True)
                                    local_t2p_l15_c11a0aeb31_62 = value_62
                                    value_64 = local_t2p_l15_c11a0aeb31_62
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64._value if not value_64._state else value_64.get()
                                    value_66 = 0.0
                                    if math.isnan(value_66):
                                        value_66 = 0
                                    elif math.isinf(value_66):
                                        value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                    else:
                                        value_66 = int(value_66)
                                    value_67 = int(value_66) & ((1 << 64) - 1)
                                    if value_67 < 0 or value_67 >= len(value_65.cells):
                                        raise PortableFault(1, None)
                                    value_68 = value_65.cells[value_67]
                                    value_68 = value_68._value if not value_68._state else value_68.get()
                                    local_t2p_l16_0ee134e0ea_68 = value_68
                                    value_70 = local_t2p_l15_c11a0aeb31_62
                                    if value_70 is None:
                                        raise PortableFault(1, None)
                                    value_71 = value_70._value if not value_70._state else value_70.get()
                                    value_72 = 1.0
                                    if math.isnan(value_72):
                                        value_72 = 0
                                    elif math.isinf(value_72):
                                        value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                    else:
                                        value_72 = int(value_72)
                                    value_73 = int(value_72) & ((1 << 64) - 1)
                                    if value_73 < 0 or value_73 >= len(value_71.cells):
                                        raise PortableFault(1, None)
                                    value_74 = value_71.cells[value_73]
                                    value_74 = value_74._value if not value_74._state else value_74.get()
                                    local_t2p_l17_abcbcd630c_74 = value_74
                                    value_76 = local_t2p_l17_abcbcd630c_74
                                    value_77 = value_76.tag
                                    value_78 = value_77 != 4
                                    if value_78:
                                        value_79 = local_t2p_l8_73d7c64049_4
                                        value_80 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_79, "Import assertion value must be a string", True)
                                        value_81 = local_t2p_l8_73d7c64049_4
                                        if value_81 is None:
                                            raise PortableFault(1, None)
                                        value_82 = value_81._value if not value_81._state else value_81.get()
                                        value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                                        raise _Return(value_83)
                                    else:
                                        pass
                                    value_84 = local_t2p_l16_0ee134e0ea_68
                                    value_85 = value_84.tag
                                    value_86 = value_85 == 4
                                    if value_86:
                                        value_87 = local_t2p_l11_3de17e38ad_10
                                        if value_87 is None:
                                            raise PortableFault(1, None)
                                        value_88 = value_87._value if not value_87._state else value_87.get()
                                        value_89 = local_t2p_l16_0ee134e0ea_68
                                        if value_89.tag != 4:
                                            raise PortableFault(1, None)
                                        value_90 = (value_89._payload[0] if type(value_89._payload) is tuple else value_89._payload[0].get())
                                        value_91 = local_t2p_l17_abcbcd630c_74
                                        if value_91.tag != 4:
                                            raise PortableFault(1, None)
                                        value_92 = (value_91._payload[0] if type(value_91._payload) is tuple else value_91._payload[0].get())
                                        value_93 = Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(value_90, value_92)
                                        local_t2p_l18_8601e4b9fd_93 = _Cell(value_93)
                                        value_95 = local_t2p_l18_8601e4b9fd_93
                                        value_96 = value_95
                                        value_97 = value_88.capacity
                                        try:
                                            value_88.cells.append(_Cell(value_96))
                                            value_98 = len(value_88.cells)
                                            value_88.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                                            if value_88.capacity != value_97:
                                                value_88.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    else:
                                        pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_99 = local_t2p_l14_1e0578a88a_46
                                    value_100 = value_99 + 1.0
                                    local_t2p_l14_1e0578a88a_46 = value_100
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_34()
                    else:
                        pass
                else:
                    pass
            except _Thrown as value_13:
                if value_13.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l19_4c1a73dcb3_100 = _Cell(value_13.value)
                    value_102 = local_t2p_l8_73d7c64049_4
                    value_103 = local_t2p_l19_4c1a73dcb3_100._value if not local_t2p_l19_4c1a73dcb3_100._state else local_t2p_l19_4c1a73dcb3_100.get()
                    value_104 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_102, value_103, True)
                    value_105 = local_t2p_l8_73d7c64049_4
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                    raise _Return(value_107)
                else:
                    raise
        except BaseException as value_13:
            value_12 = value_13
        if not isinstance(value_12, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_12):
                    pass
            except BaseException as value_13:
                value_12 = value_13
        if value_12 is not None:
            raise value_12
        value_108 = local_t2p_l7_cf2c831fd4_2
        value_109 = local_t2p_l9_48b1474cb7_5
        value_110 = local_t2p_l11_3de17e38ad_10
        value_111 = Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(value_109, value_110)
        local_t2p_l20_414de710bd_111 = _Cell(value_111)
        value_113 = local_t2p_l20_414de710bd_111
        value_114 = value_113
        value_115 = local_t2p_l8_73d7c64049_4
        if value_108 is None:
            raise PortableFault(1, None)
        value_116 = value_108.invoke(value_114, value_115)
        value_117 = local_t2p_l8_73d7c64049_4
        if value_117 is None:
            raise PortableFault(1, None)
        value_118 = value_117._value if not value_117._state else value_117.get()
        value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
        raise _Return(value_119)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7 = False
def fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
    global _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7, unit_5f1acd6a945c, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7 = True
    try:
        value_3 = None
        try:
            try:
                value_5 = local_t2p_l22_ac72df1520_1
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5, True)
                value_7 = local_t2p_l22_ac72df1520_1
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50(state, value_7, True)
                value_9 = local_t2p_l22_ac72df1520_1
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9, True)
                local_t2p_l23_70c7383ef8_10 = value_10
                value_12 = local_t2p_l21_5df930dc86_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_16 = local_t2p_l23_70c7383ef8_10
                value_17 = _Cell(value_16)
                value_18 = _Vector([value_17], 1)
                local_t2p_l24_80c640f929_18 = _Cell(value_18)
                value_20 = local_t2p_l24_80c640f929_18
                value_21 = value_20
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_14, value_15, value_21, True)
            except _Thrown as value_4:
                if value_4.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l25_e68f9c066f_22 = _Cell(value_4.value)
                    value_24 = local_t2p_l21_5df930dc86_0
                    value_25 = local_t2p_l25_e68f9c066f_22._value if not local_t2p_l25_e68f9c066f_22._state else local_t2p_l25_e68f9c066f_22.get()
                    value_26 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_24, value_25, True)
                else:
                    raise
        except BaseException as value_4:
            value_3 = value_4
        if not isinstance(value_3, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_3):
                    pass
            except BaseException as value_4:
                value_3 = value_4
        if value_3 is not None:
            raise value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_import_ts_jsImportFail_3148____01c2c3a453(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_import_ts_jsImportFail_3148____01c2c3a453"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    try:
        value_3 = local_t2p_l26_3953cfda15_0
        value_4 = local_t2p_l27_bbe1d21ecf_1
        value_5 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value
