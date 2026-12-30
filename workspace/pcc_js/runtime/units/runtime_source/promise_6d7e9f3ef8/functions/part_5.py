# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad = False
def fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad, unit_10a897eda7c4, unit_276a81d31fb4, unit_3709fadcad49, unit_4f0fc2f83cfb, unit_51fda80c043a, unit_894a00b7c76c, unit_ac73ed8aef22, unit_b8709d0b44bc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad = True
    try:
        value_3 = local_t2p_l70_df915044d4_0
        value_4 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_3, True)
        local_t2p_l72_8a8b358134_4 = value_4
        value_6 = local_t2p_l70_df915044d4_0
        value_7 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a(state, value_6, True)
        value_8 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_7, True)
        local_t2p_l73_0c46b7f83c_8 = value_8
        value_10 = local_t2p_l71_410ee583b3_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        local_t2p_l74_dfd2936577_11 = value_11
        value_13 = local_t2p_l71_410ee583b3_1
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        local_t2p_l75_8904cfc5f1_14 = value_14
        value_16 = local_t2p_l72_8a8b358134_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l73_0c46b7f83c_8
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l74_dfd2936577_11
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2):
            def invoke():
                return unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1(state, capture0, capture1, capture2)
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                value_25 = capture1._value if not capture1._state else capture1.get()
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_22(value_24, value_26, value_29)
            return _Function(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1, invoke, clone, state._function_code(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1), (state, capture0, capture1, capture2,))
        value_30 = value_22(value_17, value_19, value_21)
        value_31 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_30, True)
        local_t2p_l76_7abea40ec6_31 = value_31
        value_33 = local_t2p_l72_8a8b358134_4
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l73_0c46b7f83c_8
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l75_8904cfc5f1_14
        value_38 = _Cell(value_37)
        def value_39(capture0, capture1, capture2):
            def invoke():
                return unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e(state, capture0, capture1, capture2)
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                value_42 = capture1._value if not capture1._state else capture1.get()
                value_43 = _Cell(value_42)
                value_44 = capture2._value if not capture2._state else capture2.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                return value_39(value_41, value_43, value_46)
            return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e), (state, capture0, capture1, capture2,))
        value_47 = value_39(value_34, value_36, value_38)
        value_48 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_47, True)
        local_t2p_l77_93acd82ba8_48 = value_48
        value_50 = None
        try:
            value_52 = local_t2p_l72_8a8b358134_4
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_51 = value_53
        except PortableFault as value_54:
            value_50 = value_54
            value_51 = None
        if value_50 is not None:
            raise value_50
        value_51._cell(4).value = True
        value_55 = local_t2p_l72_8a8b358134_4
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[5].get() if value_56._addressed & (1 << 5) else value_56._fields[5])
        value_58 = value_57 >= 0.0
        if value_58:
            value_59 = None
            try:
                value_61 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b
                value_61 = value_61._value if not value_61._state else value_61.get()
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_60 = value_62
            except PortableFault as value_63:
                value_59 = value_63
                value_60 = None
            value_64 = local_t2p_l72_8a8b358134_4
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = (value_65._fields[5].get() if value_65._addressed & (1 << 5) else value_65._fields[5])
            value_67 = value_66
            if math.isnan(value_67):
                value_67 = 0
            elif math.isinf(value_67):
                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
            else:
                value_67 = int(value_67)
            value_68 = int(value_67) & ((1 << 64) - 1)
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            if value_59 is not None:
                raise value_59
            if value_68 < 0 or value_68 >= len(value_60.cells):
                raise PortableFault(1, None)
            value_60.cells[value_68].value = value_69
            value_70 = None
            try:
                value_72 = local_t2p_l72_8a8b358134_4
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_71 = value_73
            except PortableFault as value_74:
                value_70 = value_74
                value_71 = None
            value_75 = -(1.0)
            if value_70 is not None:
                raise value_70
            value_71._cell(5).value = value_75
        else:
            pass
        value_76 = local_t2p_l72_8a8b358134_4
        if value_76 is None:
            raise PortableFault(1, None)
        value_77 = value_76._value if not value_76._state else value_76.get()
        value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
        value_79 = value_78 == 0.0
        if value_79:
            value_80 = local_t2p_l72_8a8b358134_4
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = (value_81._fields[2].get() if value_81._addressed & (1 << 2) else value_81._fields[2])
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = local_t2p_l76_7abea40ec6_31
            value_85 = value_83.capacity
            try:
                value_83.cells.append(_Cell(value_84))
                value_86 = len(value_83.cells)
                value_83.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                if value_83.capacity != value_85:
                    value_83.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_87 = local_t2p_l72_8a8b358134_4
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = (value_88._fields[3].get() if value_88._addressed & (1 << 3) else value_88._fields[3])
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = local_t2p_l77_93acd82ba8_48
            value_92 = value_90.capacity
            try:
                value_90.cells.append(_Cell(value_91))
                value_93 = len(value_90.cells)
                value_90.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                if value_90.capacity != value_92:
                    value_90.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_94 = local_t2p_l72_8a8b358134_4
            if value_94 is None:
                raise PortableFault(1, None)
            value_95 = value_94._value if not value_94._state else value_94.get()
            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
            value_97 = value_96 == 1.0
            if value_97:
                value_99 = local_t2p_l76_7abea40ec6_31
                value_98 = value_99
            else:
                value_100 = local_t2p_l77_93acd82ba8_48
                value_98 = value_100
            value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_98, True)
        value_102 = local_t2p_l73_0c46b7f83c_8
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
        return value_104
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245 = False
def fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245 = True
    try:
        value_3 = local_t2p_l188_42f5e9db0d_0
        value_4 = local_t2p_l189_8a5c294126_1
        value_5 = unit_13172fe69da3.fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, value_3, value_4, 2.0, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074 = False
def fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074, unit_10a897eda7c4, unit_3d0c4d3b503e, unit_4f0fc2f83cfb, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074 = True
    try:
        value_1 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
        value_2 = [_Cell(item) for item in ("then", "encoding", "flag", "mode", "flush", "signal", "buffer",)]
        value_3 = _Vector(value_2, 7)
        local_t2p_l211_804722c2e7_3 = _Cell(value_3)
        value_5 = local_t2p_l211_804722c2e7_3
        value_6 = value_5
        local_t2p_l212_c44a312e45_6 = value_6
        local_t2p_l213_82c75efeee_7 = 0.0
        while True:
            value_9 = local_t2p_l213_82c75efeee_7
            value_10 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
            value_10 = value_10._value if not value_10._state else value_10.get()
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                local_t2p_l214_0cab2ba1c0_18 = 0.0
                while True:
                    value_20 = local_t2p_l214_0cab2ba1c0_18
                    value_21 = local_t2p_l212_c44a312e45_6
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = len(value_22.cells)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = value_20 < value_25
                    value_27 = value_26
                    if not value_27:
                        break
                    try:
                        value_28 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                        value_28 = value_28._value if not value_28._state else value_28.get()
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28._value if not value_28._state else value_28.get()
                        value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = local_t2p_l213_82c75efeee_7
                        value_33 = value_32
                        if math.isnan(value_33):
                            value_33 = 0
                        elif math.isinf(value_33):
                            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                        else:
                            value_33 = int(value_33)
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        if value_34 < 0 or value_34 >= len(value_31.cells):
                            raise PortableFault(1, None)
                        value_35 = value_31.cells[value_34]
                        value_35 = value_35._value if not value_35._state else value_35.get()
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                        value_38 = local_t2p_l212_c44a312e45_6
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = local_t2p_l214_0cab2ba1c0_18
                        value_41 = value_40
                        if math.isnan(value_41):
                            value_41 = 0
                        elif math.isinf(value_41):
                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                        else:
                            value_41 = int(value_41)
                        value_42 = int(value_41) & ((1 << 64) - 1)
                        if value_42 < 0 or value_42 >= len(value_39.cells):
                            raise PortableFault(1, None)
                        value_43 = value_39.cells[value_42]
                        value_43 = value_43._value if not value_43._state else value_43.get()
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_37, value_43, True)
                        if value_44:
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native filesystem option/thenable prototype hooks are not admitted", True)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_46 = local_t2p_l214_0cab2ba1c0_18
                        value_47 = value_46 + 1.0
                        local_t2p_l214_0cab2ba1c0_18 = value_47
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_48 = local_t2p_l213_82c75efeee_7
                value_49 = value_48 + 1.0
                local_t2p_l213_82c75efeee_7 = value_49
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l215_d22d0faa12_49 = 0.0
        while True:
            value_51 = local_t2p_l215_d22d0faa12_49
            value_52 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804
            value_52 = value_52._value if not value_52._state else value_52.get()
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = len(value_53.cells)
            value_55 = int(value_54) & ((1 << 64) - 1)
            value_56 = float(value_55)
            value_57 = value_51 < value_56
            value_58 = value_57
            if not value_58:
                break
            try:
                value_59 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804
                value_59 = value_59._value if not value_59._state else value_59.get()
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = local_t2p_l215_d22d0faa12_49
                value_62 = value_61
                if math.isnan(value_62):
                    value_62 = 0
                elif math.isinf(value_62):
                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                else:
                    value_62 = int(value_62)
                value_63 = int(value_62) & ((1 << 64) - 1)
                if value_63 < 0 or value_63 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_64 = value_60.cells[value_63]
                value_64 = value_64._value if not value_64._state else value_64.get()
                local_t2p_l216_8c17a7d239_64 = value_64
                local_t2p_l217_b4ca42f6f8_65 = False
                local_t2p_l218_d0778f7314_66 = 0.0
                while True:
                    value_68 = local_t2p_l218_d0778f7314_66
                    value_69 = local_t2p_l216_8c17a7d239_64
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71._value if not value_71._state else value_71.get()
                    value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = len(value_74.cells)
                    value_76 = int(value_75) & ((1 << 64) - 1)
                    value_77 = float(value_76)
                    value_78 = value_68 < value_77
                    value_79 = value_78
                    if not value_79:
                        break
                    try:
                        value_80 = local_t2p_l216_8c17a7d239_64
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80._value if not value_80._state else value_80.get()
                        value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82._value if not value_82._state else value_82.get()
                        value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84._value if not value_84._state else value_84.get()
                        value_86 = local_t2p_l218_d0778f7314_66
                        value_87 = value_86
                        if math.isnan(value_87):
                            value_87 = 0
                        elif math.isinf(value_87):
                            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                        else:
                            value_87 = int(value_87)
                        value_88 = int(value_87) & ((1 << 64) - 1)
                        if value_88 < 0 or value_88 >= len(value_85.cells):
                            raise PortableFault(1, None)
                        value_89 = value_85.cells[value_88]
                        value_89 = value_89._value if not value_89._state else value_89.get()
                        local_t2p_l219_02df5149c4_89 = value_89
                        value_91 = local_t2p_l219_02df5149c4_89
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91._value if not value_91._state else value_91.get()
                        value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                        value_94 = local_t2p_l216_8c17a7d239_64
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94._value if not value_94._state else value_94.get()
                        value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                        value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_93, value_96, True)
                        if value_97:
                            value_98 = local_t2p_l219_02df5149c4_89
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_100 = (value_99._fields[4].get() if value_99._addressed & (1 << 4) else value_99._fields[4])
                            value_101 = local_t2p_l216_8c17a7d239_64
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101._value if not value_101._state else value_101.get()
                            value_103 = (value_102._fields[5].get() if value_102._addressed & (1 << 5) else value_102._fields[5])
                            value_104 = value_100 != value_103
                            value_105 = value_104
                            if not value_104:
                                value_106 = local_t2p_l219_02df5149c4_89
                                if value_106 is None:
                                    raise PortableFault(1, None)
                                value_107 = value_106._value if not value_106._state else value_106.get()
                                value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                value_109 = local_t2p_l216_8c17a7d239_64
                                if value_109 is None:
                                    raise PortableFault(1, None)
                                value_110 = value_109._value if not value_109._state else value_109.get()
                                value_111 = (value_110._fields[2].get() if value_110._addressed & (1 << 2) else value_110._fields[2])
                                value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_108, value_111, True)
                                value_113 = not (value_112)
                                value_105 = value_113
                            value_114 = value_105
                            if not value_105:
                                value_115 = local_t2p_l219_02df5149c4_89
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115._value if not value_115._state else value_115.get()
                                value_117 = (value_116._fields[2].get() if value_116._addressed & (1 << 2) else value_116._fields[2])
                                value_118 = local_t2p_l216_8c17a7d239_64
                                if value_118 is None:
                                    raise PortableFault(1, None)
                                value_119 = value_118._value if not value_118._state else value_118.get()
                                value_120 = (value_119._fields[3].get() if value_119._addressed & (1 << 3) else value_119._fields[3])
                                value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_117, value_120, True)
                                value_122 = not (value_121)
                                value_114 = value_122
                            value_123 = value_114
                            if not value_114:
                                value_124 = local_t2p_l219_02df5149c4_89
                                if value_124 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_124._value if not value_124._state else value_124.get()
                                value_126 = (value_125._fields[3].get() if value_125._addressed & (1 << 3) else value_125._fields[3])
                                value_127 = local_t2p_l216_8c17a7d239_64
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127._value if not value_127._state else value_127.get()
                                value_129 = (value_128._fields[4].get() if value_128._addressed & (1 << 4) else value_128._fields[4])
                                value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_126, value_129, True)
                                value_131 = not (value_130)
                                value_123 = value_131
                            if value_123:
                                def value_132():
                                    nonlocal local_t2p_l215_d22d0faa12_49, local_t2p_l217_b4ca42f6f8_65, local_t2p_l218_d0778f7314_66
                                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native filesystem Promise prototype hooks are not admitted", True)
                                value_132()
                            else:
                                pass
                            local_t2p_l217_b4ca42f6f8_65 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_134 = local_t2p_l218_d0778f7314_66
                        value_135 = value_134 + 1.0
                        local_t2p_l218_d0778f7314_66 = value_135
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_136 = local_t2p_l217_b4ca42f6f8_65
                value_137 = not (value_136)
                if value_137:
                    value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native filesystem Promise prototype hooks are not admitted", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_139 = local_t2p_l215_d22d0faa12_49
                value_140 = value_139 + 1.0
                local_t2p_l215_d22d0faa12_49 = value_140
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value
