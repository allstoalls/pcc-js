# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf = False
def fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf"
    global _linked_fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf = True
    with state._heap.frame(state, (local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l184_b59a86a168_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_1ace6f09ebc9cd(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l184_b59a86a168_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[10].get() if value_10._addressed & (1 << 10) else value_10._fields[10])
                    value_12 = value_11 == ""
                    value_8 = value_12
                value_13 = value_8
                if value_8:
                    value_14 = local_t2p_l185_cf50a3ed13_1.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = value_14.tag
                    value_16 = value_15 == 4
                    value_17 = value_16
                    if not value_16:
                        value_18 = local_t2p_l185_cf50a3ed13_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = value_18.tag
                        value_20 = value_19 == 6
                        value_17 = value_20
                    value_13 = value_17
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l184_b59a86a168_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l185_cf50a3ed13_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff(state, value_22, value_24)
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
            try:
                value_26 = local_t2p_l184_b59a86a168_0.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[5].get() if value_27._addressed & (1 << 5) else value_27._fields[5])
                value_29 = _storage._copy_1ace6f09ebc9cd(value_28, False)
                local_t2p_l186_9ff616a9ae_29 = _roots.bind(_Cell(value_29))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l186_9ff616a9ae_29.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._read_tag_1ace6f09ebc9cd(value_31, _roots.operands[-1])
                value_33 = value_32 == 16
                if value_33:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l186_9ff616a9ae_29.get()
                            _stmt_stack[-1].append(value_34)
                            if value_34.tag != 16:
                                raise PortableFault(1, None)
                            value_35 = value_34.cells[0].get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l185_cf50a3ed13_1.get()
                            _stmt_stack[-1].append(value_36)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_37 = value_35.invoke(value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l187_a8ac76b31e_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l187_a8ac76b31e_37
                            value_40 = value_39.tag
                            value_41 = value_40 == 0
                            if value_41:
                                _stmt_stack.append([])
                                try:
                                    value_42 = None
                                    try:
                                        value_44 = local_t2p_l184_b59a86a168_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_43 = value_45
                                    except PortableFault as value_46:
                                        value_42 = value_46
                                        value_43 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_47 = _Vector([], 0)
                                            local_t2p_l188_42f5e9db0d_47 = _roots.bind(_Cell(value_47))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_49 = _roots.keep(local_t2p_l188_42f5e9db0d_47)
                                        value_50 = value_49
                                    if value_42 is not None:
                                        raise value_42
                                    value_43._cell(3).value = value_50
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_51 = -(1.0)
                                    return value_51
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
                            value_52 = state.global_t2p_rt_core_ts_indexedCollections_27959__587770f557.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l184_b59a86a168_0.get()
                            _stmt_stack[-1].append(value_53)
                            if not isinstance(value_52, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_52.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
                            value_54 = _roots.keep(value_52.entries.get(id(value_53)))
                            if value_54 is None:
                                value_55 = False
                            else:
                                value_55 = value_54[1]
                            value_56 = _roots.keep(value_55)
                            local_t2p_l189_8a5c294126_56 = value_56
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l189_8a5c294126_56
                            value_59 = not (value_58)
                            value_60 = value_59
                            if not value_59:
                                value_61 = local_t2p_l185_cf50a3ed13_1.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = value_61.tag
                                value_63 = value_62 == 4
                                value_64 = value_63
                                if value_63:
                                    value_65 = local_t2p_l185_cf50a3ed13_1.get()
                                    _stmt_stack[-1].append(value_65)
                                    if value_65.tag != 4:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_67)
                                    value_69 = value_68 >= 0.0
                                    value_64 = value_69
                                value_60 = value_64
                            local_t2p_l190_f685e4f0ec_69 = value_60
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_71 = local_t2p_l185_cf50a3ed13_1.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l187_a8ac76b31e_37
                                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_73)
                                    state._heap.poll()
                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_74)
                                    state._heap.poll()
                                    value_75 = local_t2p_l190_f685e4f0ec_69
                                    value_76 = local_t2p_l189_8a5c294126_56
                                    value_77 = not (value_76)
                                    value_78 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_71, value_72, value_73, value_74, False, value_75, value_77, True, ""))
                                    local_t2p_l191_cb775d94fb_78 = _roots.bind(_Cell(value_78))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_80 = _roots.keep(local_t2p_l191_cb775d94fb_78)
                                value_81 = value_80
                            local_t2p_l192_b4c235048b_81 = value_81
                            _roots.scopes[-1].append(local_t2p_l192_b4c235048b_81)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_83 = None
                            try:
                                value_85 = local_t2p_l184_b59a86a168_0.get()
                                _stmt_stack[-1].append(value_85)
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                _stmt_stack[-1].append(value_86)
                                value_84 = value_86
                            except PortableFault as value_87:
                                value_83 = value_87
                                value_84 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_88 = local_t2p_l192_b4c235048b_81
                                    value_89 = _Cell(value_88)
                                    value_90 = _Vector([value_89], 1)
                                    local_t2p_l193_447a231ebb_90 = _roots.bind(_Cell(value_90))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_92 = _roots.keep(local_t2p_l193_447a231ebb_90)
                                value_93 = value_92
                            if value_83 is not None:
                                raise value_83
                            value_84._cell(3).value = value_93
                        except (_Return, _Thrown) as _stmt_error:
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
                            return 0.0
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
                value_94 = local_t2p_l185_cf50a3ed13_1.get()
                _stmt_stack[-1].append(value_94)
                value_95 = value_94.tag
                value_96 = value_95 != 4
                value_97 = value_96
                if value_96:
                    value_98 = local_t2p_l185_cf50a3ed13_1.get()
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98.tag
                    value_100 = value_99 != 6
                    value_97 = value_100
                if value_97:
                    _stmt_stack.append([])
                    try:
                        value_101 = _Cell("t2p: property key must be String or Symbol")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_101)
                        _stmt_stack[-1].append(value_102)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_103 = -(1.0)
                        return value_103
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
            with _roots.heap.statement_context:
                value_104 = local_t2p_l184_b59a86a168_0.get()
                _stmt_stack[-1].append(value_104)
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104.get()
                _stmt_stack[-1].append(value_105)
                value_106 = (value_105._fields[10].get() if value_105._addressed & (1 << 10) else value_105._fields[10])
                value_107 = value_106 != ""
                if value_107:
                    with _roots.heap.statement_context:
                        value_108 = local_t2p_l185_cf50a3ed13_1.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = value_108.tag
                        value_110 = value_109 == 6
                        if value_110:
                            _stmt_stack.append([])
                            try:
                                value_111 = local_t2p_l184_b59a86a168_0.get()
                                _stmt_stack[-1].append(value_111)
                                if value_111 is None:
                                    raise PortableFault(1, None)
                                value_112 = value_111.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = (value_112._fields[12].get() if value_112._addressed & (1 << 12) else value_112._fields[12])
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l185_cf50a3ed13_1.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e(state, value_114, value_116)
                                value_118 = not (value_117)
                                if value_118:
                                    _stmt_stack.append([])
                                    try:
                                        value_119 = local_t2p_l184_b59a86a168_0.get()
                                        _stmt_stack[-1].append(value_119)
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = (value_120._fields[10].get() if value_120._addressed & (1 << 10) else value_120._fields[10])
                                        value_122 = value_121 + " symbol properties are not translated yet"
                                        value_123 = "t2p: " + value_122
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_124)
                                        _stmt_stack[-1].append(value_125)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_126 = -(1.0)
                                        return value_126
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
                        else:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l194_cfeac37c04_126 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_128 = local_t2p_l194_cfeac37c04_126
                                            value_129 = local_t2p_l184_b59a86a168_0.get()
                                            if value_129 is None:
                                                raise PortableFault(1, None)
                                            value_130 = value_129.get()
                                            value_131 = (value_130._fields[11].get() if value_130._addressed & (1 << 11) else value_130._fields[11])
                                            if value_131 is None:
                                                raise PortableFault(1, None)
                                            value_132 = value_131.get()
                                            value_133 = len(value_132.cells)
                                            value_134 = int(value_133) & ((1 << 64) - 1)
                                            value_135 = float(value_134)
                                            value_136 = value_128 < value_135
                                            value_137 = value_136
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_137:
                                            break
                                        try:
                                            def value_138():
                                                nonlocal local_t2p_l194_cfeac37c04_126
                                                with _roots.heap.statement_context:
                                                    value_139 = local_t2p_l184_b59a86a168_0.get()
                                                    _stmt_stack[-1].append(value_139)
                                                    if value_139 is None:
                                                        raise PortableFault(1, None)
                                                    value_140 = value_139.get()
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = (value_140._fields[11].get() if value_140._addressed & (1 << 11) else value_140._fields[11])
                                                    _stmt_stack[-1].append(value_141)
                                                    if value_141 is None:
                                                        raise PortableFault(1, None)
                                                    value_142 = value_141.get()
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = local_t2p_l194_cfeac37c04_126
                                                    value_144 = value_143
                                                    if math.isnan(value_144):
                                                        value_144 = 0
                                                    elif math.isinf(value_144):
                                                        value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                                                    else:
                                                        value_144 = int(value_144)
                                                    value_145 = int(value_144) & ((1 << 64) - 1)
                                                    if value_145 < 0 or value_145 >= len(value_142.cells):
                                                        raise PortableFault(1, None)
                                                    value_146 = value_142.cells[value_145].get()
                                                    value_147 = local_t2p_l185_cf50a3ed13_1.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    if value_147.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147._read(0)
                                                    value_149 = value_146 == value_148
                                                    if value_149:
                                                        with _roots.heap.statement_context:
                                                            value_150 = local_t2p_l184_b59a86a168_0.get()
                                                            _stmt_stack[-1].append(value_150)
                                                            if value_150 is None:
                                                                raise PortableFault(1, None)
                                                            value_151 = value_150.get()
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = (value_151._fields[10].get() if value_151._addressed & (1 << 10) else value_151._fields[10])
                                                            value_153 = "t2p: " + value_152
                                                            value_154 = local_t2p_l185_cf50a3ed13_1.get()
                                                            _stmt_stack[-1].append(value_154)
                                                            if value_154.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_155 = value_154._read(0)
                                                            value_156 = value_155 + " is not translated yet"
                                                            value_157 = "." + value_156
                                                            value_158 = value_153 + value_157
                                                            value_159 = _Cell(value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                        with _roots.heap.statement_context:
                                                            value_161 = -(1.0)
                                                            return (value_161,)
                                                    else:
                                                        pass
                                            _forwarded = value_138()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_162():
                                                nonlocal local_t2p_l194_cfeac37c04_126
                                                try:
                                                    value_163 = local_t2p_l194_cfeac37c04_126
                                                    value_164 = value_163 + 1.0
                                                    local_t2p_l194_cfeac37c04_126 = value_164
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_162()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                else:
                    pass
            with _roots.heap.statement_context:
                value_165 = local_t2p_l186_9ff616a9ae_29.get()
                _stmt_stack[-1].append(value_165)
                value_166 = _storage._read_tag_1ace6f09ebc9cd(value_165, _roots.operands[-1])
                value_167 = value_166 == 32
                if value_167:
                    with _roots.heap.statement_context:
                        value_168 = local_t2p_l185_cf50a3ed13_1.get()
                        _stmt_stack[-1].append(value_168)
                        value_169 = value_168.tag
                        value_170 = value_169 == 6
                        if value_170:
                            _stmt_stack.append([])
                            try:
                                value_171 = local_t2p_l186_9ff616a9ae_29.get()
                                _stmt_stack[-1].append(value_171)
                                if value_171.tag != 32:
                                    raise PortableFault(1, None)
                                value_172 = value_171.cells[5].get()
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = local_t2p_l185_cf50a3ed13_1.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e(state, value_173, value_175)
                                value_177 = not (value_176)
                                if value_177:
                                    _stmt_stack.append([])
                                    try:
                                        value_178 = local_t2p_l186_9ff616a9ae_29.get()
                                        _stmt_stack[-1].append(value_178)
                                        if value_178.tag != 32:
                                            raise PortableFault(1, None)
                                        value_179 = value_178.cells[0].get()
                                        value_180 = value_179 + " symbol properties are not translated yet"
                                        value_181 = "t2p: " + value_180
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_182)
                                        _stmt_stack[-1].append(value_183)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_184 = -(1.0)
                                        return value_184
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
                        else:
                            try:
                                value_185 = local_t2p_l186_9ff616a9ae_29.get()
                                if value_185.tag != 32:
                                    raise PortableFault(1, None)
                                value_186 = value_185.cells[3].get()
                                local_t2p_l195_c327a541d6_186 = value_186
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l196_c7afb23433_187 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_189 = local_t2p_l196_c7afb23433_187
                                            value_190 = local_t2p_l186_9ff616a9ae_29.get()
                                            if value_190.tag != 32:
                                                raise PortableFault(1, None)
                                            value_191 = value_190.cells[1].get()
                                            if value_191 is None:
                                                raise PortableFault(1, None)
                                            value_192 = value_191.get()
                                            value_193 = len(value_192.cells)
                                            value_194 = int(value_193) & ((1 << 64) - 1)
                                            value_195 = float(value_194)
                                            value_196 = value_189 < value_195
                                            value_197 = value_196
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_197:
                                            break
                                        try:
                                            def value_198():
                                                nonlocal local_t2p_l195_c327a541d6_186, local_t2p_l196_c7afb23433_187
                                                with _roots.heap.statement_context:
                                                    value_199 = local_t2p_l186_9ff616a9ae_29.get()
                                                    _stmt_stack[-1].append(value_199)
                                                    if value_199.tag != 32:
                                                        raise PortableFault(1, None)
                                                    value_200 = value_199.cells[1].get()
                                                    _stmt_stack[-1].append(value_200)
                                                    if value_200 is None:
                                                        raise PortableFault(1, None)
                                                    value_201 = value_200.get()
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = local_t2p_l196_c7afb23433_187
                                                    value_203 = value_202
                                                    if math.isnan(value_203):
                                                        value_203 = 0
                                                    elif math.isinf(value_203):
                                                        value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
                                                    else:
                                                        value_203 = int(value_203)
                                                    value_204 = int(value_203) & ((1 << 64) - 1)
                                                    if value_204 < 0 or value_204 >= len(value_201.cells):
                                                        raise PortableFault(1, None)
                                                    value_205 = value_201.cells[value_204].get()
                                                    value_206 = local_t2p_l185_cf50a3ed13_1.get()
                                                    _stmt_stack[-1].append(value_206)
                                                    if value_206.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_207 = value_206._read(0)
                                                    value_208 = value_205 == value_207
                                                    if value_208:
                                                        try:
                                                            local_t2p_l195_c327a541d6_186 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_198()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_209():
                                                nonlocal local_t2p_l195_c327a541d6_186, local_t2p_l196_c7afb23433_187
                                                try:
                                                    value_210 = local_t2p_l196_c7afb23433_187
                                                    value_211 = value_210 + 1.0
                                                    local_t2p_l196_c7afb23433_187 = value_211
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_209()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l197_205f8a75d2_211 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_213 = local_t2p_l197_205f8a75d2_211
                                            value_214 = local_t2p_l186_9ff616a9ae_29.get()
                                            if value_214.tag != 32:
                                                raise PortableFault(1, None)
                                            value_215 = value_214.cells[4].get()
                                            if value_215 is None:
                                                raise PortableFault(1, None)
                                            value_216 = value_215.get()
                                            value_217 = len(value_216.cells)
                                            value_218 = int(value_217) & ((1 << 64) - 1)
                                            value_219 = float(value_218)
                                            value_220 = value_213 < value_219
                                            value_221 = value_220
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_221:
                                            break
                                        try:
                                            def value_222():
                                                nonlocal local_t2p_l195_c327a541d6_186, local_t2p_l197_205f8a75d2_211
                                                with _roots.heap.statement_context:
                                                    value_223 = local_t2p_l186_9ff616a9ae_29.get()
                                                    _stmt_stack[-1].append(value_223)
                                                    if value_223.tag != 32:
                                                        raise PortableFault(1, None)
                                                    value_224 = value_223.cells[4].get()
                                                    _stmt_stack[-1].append(value_224)
                                                    if value_224 is None:
                                                        raise PortableFault(1, None)
                                                    value_225 = value_224.get()
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = local_t2p_l197_205f8a75d2_211
                                                    value_227 = value_226
                                                    if math.isnan(value_227):
                                                        value_227 = 0
                                                    elif math.isinf(value_227):
                                                        value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                                                    else:
                                                        value_227 = int(value_227)
                                                    value_228 = int(value_227) & ((1 << 64) - 1)
                                                    if value_228 < 0 or value_228 >= len(value_225.cells):
                                                        raise PortableFault(1, None)
                                                    value_229 = value_225.cells[value_228].get()
                                                    value_230 = local_t2p_l185_cf50a3ed13_1.get()
                                                    _stmt_stack[-1].append(value_230)
                                                    if value_230.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_231 = value_230._read(0)
                                                    value_232 = value_229 == value_231
                                                    if value_232:
                                                        try:
                                                            local_t2p_l195_c327a541d6_186 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_222()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_233():
                                                nonlocal local_t2p_l195_c327a541d6_186, local_t2p_l197_205f8a75d2_211
                                                try:
                                                    value_234 = local_t2p_l197_205f8a75d2_211
                                                    value_235 = value_234 + 1.0
                                                    local_t2p_l197_205f8a75d2_211 = value_235
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_233()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_236 = local_t2p_l195_c327a541d6_186
                                value_237 = not (value_236)
                                if value_237:
                                    _stmt_stack.append([])
                                    try:
                                        value_238 = local_t2p_l186_9ff616a9ae_29.get()
                                        _stmt_stack[-1].append(value_238)
                                        if value_238.tag != 32:
                                            raise PortableFault(1, None)
                                        value_239 = value_238.cells[0].get()
                                        value_240 = "t2p: " + value_239
                                        value_241 = local_t2p_l185_cf50a3ed13_1.get()
                                        _stmt_stack[-1].append(value_241)
                                        if value_241.tag != 4:
                                            raise PortableFault(1, None)
                                        value_242 = value_241._read(0)
                                        value_243 = value_242 + " is not translated yet"
                                        value_244 = "." + value_243
                                        value_245 = value_240 + value_244
                                        value_246 = _Cell(value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_246)
                                        _stmt_stack[-1].append(value_247)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_248 = -(1.0)
                                        return value_248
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_249 = local_t2p_l184_b59a86a168_0.get()
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = local_t2p_l185_cf50a3ed13_1.get()
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff(state, value_250, value_252)
                return value_253
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8 = False
def fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, local_t2p_l251_ee109d0e5e_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8"
    global _linked_fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8, unit_232313f05355, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8 = True
    with state._heap.frame(state, (local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, local_t2p_l251_ee109d0e5e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l247_8ba40fafca_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                local_t2p_l252_8ef0626be3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l252_8ef0626be3_9
                value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                value_13 = value_12 == 36
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l248_babe08786a_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = value_15.tag
                    value_17 = value_16 == 4
                    value_14 = value_17
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: Window named-property accessor definition needs its document protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
                        _stmt_stack[-1].append(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l252_8ef0626be3_9
                value_21 = _storage._read_tag_1ace6f09ebc9cd(value_20, _roots.operands[-1])
                value_22 = value_21 == 16
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l252_8ef0626be3_9
                        if value_23.tag != 16:
                            raise PortableFault(1, None)
                        value_24 = value_23.cells[4].get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l248_babe08786a_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        state._heap.poll()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_27 = value_24.invoke(value_25, value_26, False, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l252_8ef0626be3_9
                value_29 = _storage._read_tag_1ace6f09ebc9cd(value_28, _roots.operands[-1])
                value_30 = value_29 == 30
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l248_babe08786a_1.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32.tag
                    value_34 = value_33 == 4
                    value_31 = value_34
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l252_8ef0626be3_9
                        if value_35.tag != 30:
                            raise PortableFault(1, None)
                        value_36 = value_35.cells[1].get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l248_babe08786a_1.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38.tag != 4:
                            raise PortableFault(1, None)
                        value_39 = value_38._read(0)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_37, value_40)
                        local_t2p_l253_976a7ba71d_41 = value_41
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l253_976a7ba71d_41
                        value_44 = value_43 >= 0.0
                        if value_44:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l252_8ef0626be3_9
                                if value_45.tag != 30:
                                    raise PortableFault(1, None)
                                value_46 = value_45.cells[0].get()
                                _stmt_stack[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l253_976a7ba71d_41
                                value_49 = value_48
                                if math.isnan(value_49):
                                    value_49 = 0
                                elif math.isinf(value_49):
                                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                else:
                                    value_49 = int(value_49)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                if value_50 < 0 or value_50 >= len(value_47.cells):
                                    raise PortableFault(1, None)
                                value_51 = value_47.cells[value_50].get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(True)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_52, value_53)
                                _stmt_stack[-1].append(value_54)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l248_babe08786a_1.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_56)
                        value_58 = value_57 + ""
                        value_59 = "Cannot redefine property: " + value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_60)
                        _stmt_stack[-1].append(value_61)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l247_8ba40fafca_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l248_babe08786a_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_63, value_65)
                local_t2p_l254_9eb1c5a67d_66 = value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l254_9eb1c5a67d_66
                value_69 = value_68 < 0.0
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l247_8ba40fafca_0.get()
                    _stmt_stack[-1].append(value_71)
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = (value_72._fields[8].get() if value_72._addressed & (1 << 8) else value_72._fields[8])
                    value_74 = not (value_73)
                    value_70 = value_74
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l248_babe08786a_1.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_76)
                        value_78 = value_77 + ", object is not extensible"
                        value_79 = "Cannot add property " + value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_80)
                        _stmt_stack[-1].append(value_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l254_9eb1c5a67d_66
                value_83 = value_82 >= 0.0
                if value_83:
                    with _roots.heap.scope_context:
                        try:
                            value_84 = local_t2p_l247_8ba40fafca_0.get()
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            value_86 = (value_85._fields[3].get() if value_85._addressed & (1 << 3) else value_85._fields[3])
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_88 = local_t2p_l254_9eb1c5a67d_66
                            value_89 = value_88
                            if math.isnan(value_89):
                                value_89 = 0
                            elif math.isinf(value_89):
                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                            else:
                                value_89 = int(value_89)
                            value_90 = int(value_89) & ((1 << 64) - 1)
                            if value_90 < 0 or value_90 >= len(value_87.cells):
                                raise PortableFault(1, None)
                            value_91 = value_87.cells[value_90].get()
                            local_t2p_l255_f3b5395029_91 = value_91
                            _roots.scopes[-1].append(local_t2p_l255_f3b5395029_91)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_93 = local_t2p_l255_f3b5395029_91
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = (value_94._fields[4].get() if value_94._addressed & (1 << 4) else value_94._fields[4])
                            if value_95:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = local_t2p_l249_fdaedc4341_2.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = value_96.tag
                                        value_98 = value_97 == 0
                                        if value_98:
                                            value_100 = local_t2p_l255_f3b5395029_91
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                                            _stmt_stack[-1].append(value_102)
                                            value_99 = value_102
                                        else:
                                            value_103 = local_t2p_l249_fdaedc4341_2.get()
                                            _stmt_stack[-1].append(value_103)
                                            value_99 = value_103
                                        local_t2p_l256_f6bd75e590_103 = _roots.bind(_Cell(value_99))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_105 = local_t2p_l250_56655f14ae_3.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = value_105.tag
                                        value_107 = value_106 == 0
                                        if value_107:
                                            value_109 = local_t2p_l255_f3b5395029_91
                                            if value_109 is None:
                                                raise PortableFault(1, None)
                                            value_110 = value_109.get()
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = (value_110._fields[3].get() if value_110._addressed & (1 << 3) else value_110._fields[3])
                                            _stmt_stack[-1].append(value_111)
                                            value_108 = value_111
                                        else:
                                            value_112 = local_t2p_l250_56655f14ae_3.get()
                                            _stmt_stack[-1].append(value_112)
                                            value_108 = value_112
                                        local_t2p_l257_5f50f1db47_112 = _roots.bind(_Cell(value_108))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_114 = None
                                        try:
                                            value_116 = local_t2p_l247_8ba40fafca_0.get()
                                            _stmt_stack[-1].append(value_116)
                                            if value_116 is None:
                                                raise PortableFault(1, None)
                                            value_117 = value_116.get()
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = (value_117._fields[3].get() if value_117._addressed & (1 << 3) else value_117._fields[3])
                                            _stmt_stack[-1].append(value_118)
                                            if value_118 is None:
                                                raise PortableFault(1, None)
                                            value_119 = value_118.get()
                                            _stmt_stack[-1].append(value_119)
                                            value_115 = value_119
                                        except PortableFault as value_120:
                                            value_114 = value_120
                                            value_115 = None
                                        value_121 = local_t2p_l254_9eb1c5a67d_66
                                        value_122 = value_121
                                        if math.isnan(value_122):
                                            value_122 = 0
                                        elif math.isinf(value_122):
                                            value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                        else:
                                            value_122 = int(value_122)
                                        value_123 = int(value_122) & ((1 << 64) - 1)
                                        def value_124():
                                            nonlocal local_t2p_l254_9eb1c5a67d_66
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_125 = local_t2p_l248_babe08786a_1.get()
                                                    value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    value_127 = local_t2p_l256_f6bd75e590_103.get()
                                                    value_128 = local_t2p_l257_5f50f1db47_112.get()
                                                    value_129 = local_t2p_l251_ee109d0e5e_4.get()
                                                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_125, value_126, value_127, value_128, True, value_129, False, True, "")
                                                    local_t2p_l258_e93f55970c_130 = _roots.bind(_Cell(value_130))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_132 = _roots.keep(local_t2p_l258_e93f55970c_130)
                                                value_133 = value_132
                                            return value_133
                                        value_134 = _roots.keep(value_124())
                                        if value_114 is not None:
                                            raise value_114
                                        if value_123 < 0 or value_123 >= len(value_115.cells):
                                            raise PortableFault(1, None)
                                        value_115.cells[value_123].value = value_134
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_135 = None
                            try:
                                value_137 = local_t2p_l247_8ba40fafca_0.get()
                                _stmt_stack[-1].append(value_137)
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137.get()
                                _stmt_stack[-1].append(value_138)
                                value_139 = (value_138._fields[3].get() if value_138._addressed & (1 << 3) else value_138._fields[3])
                                _stmt_stack[-1].append(value_139)
                                if value_139 is None:
                                    raise PortableFault(1, None)
                                value_140 = value_139.get()
                                _stmt_stack[-1].append(value_140)
                                value_136 = value_140
                            except PortableFault as value_141:
                                value_135 = value_141
                                value_136 = None
                            value_142 = local_t2p_l254_9eb1c5a67d_66
                            value_143 = value_142
                            if math.isnan(value_143):
                                value_143 = 0
                            elif math.isinf(value_143):
                                value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                            else:
                                value_143 = int(value_143)
                            value_144 = int(value_143) & ((1 << 64) - 1)
                            with _roots.heap.scope_context:
                                try:
                                    value_145 = local_t2p_l248_babe08786a_1.get()
                                    value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_147 = local_t2p_l249_fdaedc4341_2.get()
                                    value_148 = local_t2p_l250_56655f14ae_3.get()
                                    value_149 = local_t2p_l251_ee109d0e5e_4.get()
                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_145, value_146, value_147, value_148, True, value_149, False, True, "")
                                    local_t2p_l259_a965fa378c_150 = _roots.bind(_Cell(value_150))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_152 = _roots.keep(local_t2p_l259_a965fa378c_150)
                                value_153 = value_152
                            if value_135 is not None:
                                raise value_135
                            if value_144 < 0 or value_144 >= len(value_136.cells):
                                raise PortableFault(1, None)
                            value_136.cells[value_144].value = value_153
                        except (_Return, _Thrown) as _stmt_error:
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
                value_154 = local_t2p_l247_8ba40fafca_0.get()
                _stmt_stack[-1].append(value_154)
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154.get()
                _stmt_stack[-1].append(value_155)
                value_156 = (value_155._fields[3].get() if value_155._addressed & (1 << 3) else value_155._fields[3])
                _stmt_stack[-1].append(value_156)
                if value_156 is None:
                    raise PortableFault(1, None)
                value_157 = value_156.get()
                _stmt_stack[-1].append(value_157)
                with _roots.heap.scope_context:
                    try:
                        value_158 = local_t2p_l248_babe08786a_1.get()
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_160 = local_t2p_l249_fdaedc4341_2.get()
                        value_161 = local_t2p_l250_56655f14ae_3.get()
                        value_162 = local_t2p_l251_ee109d0e5e_4.get()
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_158, value_159, value_160, value_161, True, value_162, False, True, "")
                        local_t2p_l260_14554628c3_163 = _roots.bind(_Cell(value_163))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = _roots.keep(local_t2p_l260_14554628c3_163)
                    value_166 = value_165
                value_167 = value_157.capacity
                try:
                    value_157.cells.append(_Cell(value_166))
                    value_168 = len(value_157.cells)
                    value_157.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                    if value_157.capacity != value_167:
                        value_157.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e = False
def fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e"
    global _linked_fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e = True
    with state._heap.frame(state, (local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l261_2cf8e99793_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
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
                value_7 = local_t2p_l261_2cf8e99793_0.get()
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                value_11 = _storage._copy_1ace6f09ebc9cd(value_10, False)
                local_t2p_l264_f5e4a8caf5_11 = value_11
                _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l264_f5e4a8caf5_11
                value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                value_15 = value_14 == 3
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l262_1a84a42345_1.get()
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_17)
                        local_t2p_l265_b22032509d_18 = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l265_b22032509d_18
                        value_21 = value_20 >= 0.0
                        if value_21:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l261_2cf8e99793_0.get()
                                _stmt_stack[-1].append(value_22)
                                if value_22.tag != 7:
                                    raise PortableFault(1, None)
                                value_23 = value_22._read(0)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l265_b22032509d_18
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l263_8a9df07565_2.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayDefineData_56493____6161f39eb6(state, value_24, value_26, value_28)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l261_2cf8e99793_0.get()
                _stmt_stack[-1].append(value_30)
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l262_1a84a42345_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l263_8a9df07565_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_32, value_34, value_36, value_37, value_38, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd = False
def fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd"
    global _linked_fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd = True
    with state._heap.frame(state, (local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l277_0aa4415d08_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l278_ed361bf816_1.get()
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l279_6d31a1df08_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_5, value_9, value_11)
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

_linked_fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504 = False
def fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, local_t2p_l295_2000fa4f39_0, local_t2p_l296_e9b6d1fa5b_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504"
    global _linked_fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504 = True
    with state._heap.frame(state, (local_t2p_l295_2000fa4f39_0, local_t2p_l296_e9b6d1fa5b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = value_6.tag
                        value_8 = value_7 == 4
                        if value_8:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l296_e9b6d1fa5b_1.get()
                                _stmt_stack[-1].append(value_9)
                                if value_9.tag != 4:
                                    raise PortableFault(1, None)
                                value_10 = value_9._read(0)
                                value_11 = value_10 == "length"
                                if value_11:
                                    with _roots.heap.statement_context:
                                        value_12 = local_t2p_l295_2000fa4f39_0.get()
                                        _stmt_stack[-1].append(value_12)
                                        if value_12.tag != 5:
                                            raise PortableFault(1, None)
                                        value_13 = value_12._read(0)
                                        value_14 = _roots.keep(len(value_13.encode('utf-16-le')) // 2)
                                        value_15 = int(value_14) & ((1 << 64) - 1)
                                        value_16 = float(value_15)
                                        if 4.0 == 0.0:
                                            value_17 = float('nan') if value_16 == 0.0 or math.isnan(value_16) else math.copysign(float('inf'), value_16 * math.copysign(1.0, 4.0))
                                        else:
                                            value_17 = value_16 / 4.0
                                        value_18 = value_17
                                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                                        _stmt_stack[-1].append(value_19)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_19)
                                        return value_19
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
                                value_20 = local_t2p_l296_e9b6d1fa5b_1.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20.tag != 4:
                                    raise PortableFault(1, None)
                                value_21 = value_20._read(0)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_22)
                                local_t2p_l297_2848b409cc_23 = value_23
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l297_2848b409cc_23
                                value_26 = value_25 >= 0.0
                                value_27 = value_26
                                if value_26:
                                    value_28 = local_t2p_l297_2848b409cc_23
                                    value_29 = local_t2p_l295_2000fa4f39_0.get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29.tag != 5:
                                        raise PortableFault(1, None)
                                    value_30 = value_29._read(0)
                                    value_31 = _roots.keep(len(value_30.encode('utf-16-le')) // 2)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    value_33 = float(value_32)
                                    if 4.0 == 0.0:
                                        value_34 = float('nan') if value_33 == 0.0 or math.isnan(value_33) else math.copysign(float('inf'), value_33 * math.copysign(1.0, 4.0))
                                    else:
                                        value_34 = value_33 / 4.0
                                    value_35 = value_28 < value_34
                                    value_27 = value_35
                                if value_27:
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l295_2000fa4f39_0.get()
                                        _stmt_stack[-1].append(value_36)
                                        if value_36.tag != 5:
                                            raise PortableFault(1, None)
                                        value_37 = value_36._read(0)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469(state, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = local_t2p_l297_2848b409cc_23
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l297_2848b409cc_23
                                        value_44 = value_43 + 1.0
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_40, value_42, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        _roots.operands[0].append(value_46)
                                        return value_46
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
                        value_47 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l295_2000fa4f39_0.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_50, value_52, value_54)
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
                value_56 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = value_56.tag
                value_58 = value_57 == 4
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = value_59.tag
                        value_61 = value_60 == 4
                        if value_61:
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l295_2000fa4f39_0.get()
                                _stmt_stack[-1].append(value_62)
                                if value_62.tag != 4:
                                    raise PortableFault(1, None)
                                value_63 = value_62._read(0)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l296_e9b6d1fa5b_1.get()
                                _stmt_stack[-1].append(value_65)
                                if value_65.tag != 4:
                                    raise PortableFault(1, None)
                                value_66 = value_65._read(0)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringMember_157552____925ab19c78(state, value_64, value_67)
                                _stmt_stack[-1].append(value_68)
                                _roots.operands[0].append(value_68)
                                return value_68
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l295_2000fa4f39_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_72, value_74, value_76)
                        _stmt_stack[-1].append(value_77)
                        _roots.operands[0].append(value_77)
                        return value_77
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = value_78.tag
                value_80 = value_79 == 6
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l295_2000fa4f39_0.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_84, value_86, value_88)
                        _stmt_stack[-1].append(value_89)
                        _roots.operands[0].append(value_89)
                        return value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = value_90.tag
                value_92 = value_91 == 8
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBigIntGlobal_147245____8a72e60499(state)
                        _stmt_stack[-1].append(value_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = state.global_t2p_rt_core_ts_bigintPrototype_138411____d538bd48ea.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l295_2000fa4f39_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_97, value_99, value_101)
                        _stmt_stack[-1].append(value_102)
                        _roots.operands[0].append(value_102)
                        return value_102
                    except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_103)
                value_104 = value_103.tag
                value_105 = value_104 == 3
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l295_2000fa4f39_0.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_109, value_111, value_113)
                        _stmt_stack[-1].append(value_114)
                        _roots.operands[0].append(value_114)
                        return value_114
                    except (_Return, _Thrown) as _stmt_error:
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
                value_115 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_115)
                value_116 = value_115.tag
                value_117 = value_116 == 2
                if value_117:
                    _stmt_stack.append([])
                    try:
                        value_118 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l295_2000fa4f39_0.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_121, value_123, value_125)
                        _stmt_stack[-1].append(value_126)
                        _roots.operands[0].append(value_126)
                        return value_126
                    except (_Return, _Thrown) as _stmt_error:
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
                value_127 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_127)
                value_128 = value_127.tag
                value_129 = value_128 == 0
                value_130 = value_129
                if not value_129:
                    value_131 = local_t2p_l295_2000fa4f39_0.get()
                    _stmt_stack[-1].append(value_131)
                    value_132 = value_131.tag
                    value_133 = value_132 == 1
                    value_130 = value_133
                if value_130:
                    _stmt_stack.append([])
                    try:
                        value_134 = local_t2p_l295_2000fa4f39_0.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l296_e9b6d1fa5b_1.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(True)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c(state, value_135, value_137, value_138)
                        _stmt_stack[-1].append(value_139)
                        _roots.operands[0].append(value_139)
                        return value_139
                    except (_Return, _Thrown) as _stmt_error:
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
                value_140 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = local_t2p_l296_e9b6d1fa5b_1.get()
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l295_2000fa4f39_0.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_141, value_143, value_145)
                _stmt_stack[-1].append(value_146)
                _roots.operands[0].append(value_146)
                return value_146
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026 = False
def fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026(state, local_t2p_l468_2160f67ed6_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026"
    global _linked_fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026 = True
    with state._heap.frame(state, (local_t2p_l468_2160f67ed6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l468_2160f67ed6_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_isIntegral_51546____332b4b8dbb(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l468_2160f67ed6_0.get()
                    value_8 = value_7 < 0.0
                    value_6 = value_8
                value_9 = value_6
                if not value_6:
                    value_10 = local_t2p_l468_2160f67ed6_0.get()
                    value_11 = value_10 > 4294967295.0
                    value_9 = value_11
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l469_aa49a37ac2_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l469_aa49a37ac2_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = _Vector([], 0)
                        local_t2p_l470_0dc2b312c2_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l470_0dc2b312c2_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l468_2160f67ed6_0.get()
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9200____337aa4a3ba(value_32, False, False, False, True)
                        local_t2p_l471_c83676c4ec_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l471_c83676c4ec_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(3, [value_26, value_31, value_37])
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_21, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335 = False
def fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1, local_t2p_l509_30ff9f5cf5_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335"
    global _linked_fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335 = True
    with state._heap.frame(state, (local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1, local_t2p_l509_30ff9f5cf5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l507_974132fc1e_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l509_30ff9f5cf5_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l510_f728cb540b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l510_f728cb540b_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l510_f728cb540b_8
                value_11 = value_10.tag
                value_12 = value_11 == 7
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l510_f728cb540b_8
                        if value_13.tag != 7:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("length")
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l508_c00033ee7a_1.get()
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_15, value_16, value_20, value_21, value_22, value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l510_f728cb540b_8
                _roots.operands[0].append(value_25)
                return value_25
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

_linked_fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2 = False
def fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1):
    "Generated function: fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2"
    global _linked_fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2 = True
    with state._heap.frame(state, (local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l717_52e2ccf3b4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l718_7619bdef54_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l717_52e2ccf3b4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d(state, value_4, value_6, value_8)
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

_linked_fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d = False
def fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d(state, local_t2p_l734_5594816b35_0, local_t2p_l735_f2e3b34d93_1):
    "Generated function: fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d"
    global _linked_fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d = True
    with state._heap.frame(state, (local_t2p_l734_5594816b35_0, local_t2p_l735_f2e3b34d93_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l734_5594816b35_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("prototype")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l736_ceda6febf0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l736_ceda6febf0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l736_ceda6febf0_6
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l736_ceda6febf0_6
                    value_11 = value_12
                else:
                    value_13 = local_t2p_l735_f2e3b34d93_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_11 = value_13
                value_14 = _Cell(value_11)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = value_17
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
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

def fn_t2p_rt_core_ts_frameText_105985____423175a234(state, local_t2p_l806_16615175a1_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_frameText_105985____423175a234"
    with state._heap.frame(state, (local_t2p_l806_16615175a1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l806_16615175a1_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = value_4 == ""
                if value_5:
                    value_6 = "<anonymous>"
                else:
                    value_7 = local_t2p_l806_16615175a1_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    value_6 = value_9
                local_t2p_l807_11a7516021_9 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l806_16615175a1_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                if value_13:
                    value_15 = local_t2p_l807_11a7516021_9
                    value_16 = "new " + value_15
                    value_14 = value_16
                else:
                    value_17 = local_t2p_l807_11a7516021_9
                    value_14 = value_17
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

_linked_fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd = False
def fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1):
    "Generated function: fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd"
    global _linked_fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorStackSet_107249____7f54b059dd = True
    with state._heap.frame(state, (local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l818_9c61db4393_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = state.global_t2p_rt_core_ts_errorStacks_105293____0c4141415e.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l818_9c61db4393_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_6 = value_10
                if value_6:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l819_ac1b72ef0e_1.get()
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell(value_11)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_15)
                                    state._heap.poll()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_16 = _Vector([], 0)
                                            local_t2p_l820_155c17c366_16 = _roots.bind(_Cell(value_16))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_18 = _roots.keep(local_t2p_l820_155c17c366_16)
                                        value_19 = value_18
                                    value_20 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105194____15ea6e2a21(False, value_14, value_15, value_19))
                                    local_t2p_l821_1fd1a58e33_20 = _roots.bind(_Cell(value_20))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_22 = _roots.keep(local_t2p_l821_1fd1a58e33_20)
                                value_23 = value_22
                            local_t2p_l822_2e65f76d5d_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = state.global_t2p_rt_core_ts_errorStacks_105293____0c4141415e.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l818_9c61db4393_0.get()
                            _stmt_stack[-1].append(value_26)
                            if value_26.tag != 7:
                                raise PortableFault(1, None)
                            value_27 = value_26._read(0)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l822_2e65f76d5d_23
                            if not isinstance(value_25, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
                            value_25.set_entry(value_27, value_28)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403 = False
def fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403(state, local_t2p_l835_11a38ffe53_0, local_t2p_l836_70b0063153_1):
    "Generated function: fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403"
    global _linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403, unit_232313f05355, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403 = True
    with state._heap.frame(state, (local_t2p_l835_11a38ffe53_0, local_t2p_l836_70b0063153_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l836_70b0063153_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l837_b176fe1916_6 = value_6
                _roots.scopes[-1].append(local_t2p_l837_b176fe1916_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l837_b176fe1916_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l837_b176fe1916_6
                    if value_12.tag != 7:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._read_tag_1ace6f09ebc9cd(value_15, _roots.operands[-1])
                    value_17 = value_16 == 1
                    value_11 = value_17
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("invalid_argument")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_18)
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
            try:
                value_20 = local_t2p_l837_b176fe1916_6
                if value_20.tag != 7:
                    raise PortableFault(1, None)
                value_21 = value_20._read(0)
                local_t2p_l838_d87e7a1018_21 = value_21
                _roots.scopes[-1].append(local_t2p_l838_d87e7a1018_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l838_d87e7a1018_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_1ace6f09ebc9cd(value_25, _roots.operands[-1])
                value_27 = value_26 != 0
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l838_d87e7a1018_21
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                    _stmt_stack[-1].append(value_31)
                    value_32 = _storage._read_tag_1ace6f09ebc9cd(value_31, _roots.operands[-1])
                    value_33 = value_32 != 12
                    value_28 = value_33
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("t2p: capturing a stack on this exotic target needs its native object protocol")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        _roots.operands[0].append(value_35)
                        return value_35
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l838_d87e7a1018_21
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[8].get() if value_37._addressed & (1 << 8) else value_37._fields[8])
                value_39 = not (value_38)
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = _Cell("Cannot define property stack, object is not extensible")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_40)
                        _stmt_stack[-1].append(value_41)
                        _roots.operands[0].append(value_41)
                        return value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l838_d87e7a1018_21
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("stack")
                _stmt_stack[-1].append(value_44)
                value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_43, value_44)
                local_t2p_l839_a396722b54_45 = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l839_a396722b54_45
                value_48 = value_47 >= 0.0
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l838_d87e7a1018_21
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                    _stmt_stack[-1].append(value_52)
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l839_a396722b54_45
                    value_55 = value_54
                    if math.isnan(value_55):
                        value_55 = 0
                    elif math.isinf(value_55):
                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                    else:
                        value_55 = int(value_55)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    if value_56 < 0 or value_56 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_57 = value_53.cells[value_56].get()
                    _stmt_stack[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
                    value_60 = not (value_59)
                    value_49 = value_60
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_61 = _Cell("Cannot redefine property: stack")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_61)
                        _stmt_stack[-1].append(value_62)
                        _roots.operands[0].append(value_62)
                        return value_62
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l840_306f836722_62 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l841_64d3f155f0_63 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l835_11a38ffe53_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = value_65.tag
                value_67 = value_66 == 7
                if value_67:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l835_11a38ffe53_0.get()
                        _stmt_stack[-1].append(value_68)
                        if value_68.tag != 7:
                            raise PortableFault(1, None)
                        value_69 = value_68._read(0)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("stackTraceLimit")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_70, value_71)
                        local_t2p_l842_6642327029_72 = value_72
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l842_6642327029_72
                        value_75 = value_74 >= 0.0
                        if value_75:
                            with _roots.heap.scope_context:
                                try:
                                    value_76 = local_t2p_l835_11a38ffe53_0.get()
                                    if value_76.tag != 7:
                                        raise PortableFault(1, None)
                                    value_77 = value_76._read(0)
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    value_79 = (value_78._fields[3].get() if value_78._addressed & (1 << 3) else value_78._fields[3])
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    value_81 = local_t2p_l842_6642327029_72
                                    value_82 = value_81
                                    if math.isnan(value_82):
                                        value_82 = 0
                                    elif math.isinf(value_82):
                                        value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                    else:
                                        value_82 = int(value_82)
                                    value_83 = int(value_82) & ((1 << 64) - 1)
                                    if value_83 < 0 or value_83 >= len(value_80.cells):
                                        raise PortableFault(1, None)
                                    value_84 = value_80.cells[value_83].get()
                                    local_t2p_l843_fa5e63dcb0_84 = _roots.bind(_Cell(value_84))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l843_fa5e63dcb0_84.get()
                                    _stmt_stack[-1].append(value_86)
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = (value_87._fields[4].get() if value_87._addressed & (1 << 4) else value_87._fields[4])
                                    value_89 = not (value_88)
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l843_fa5e63dcb0_84.get()
                                        _stmt_stack[-1].append(value_91)
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = value_93.tag
                                        value_95 = value_94 == 3
                                        value_90 = value_95
                                    if value_90:
                                        def value_96():
                                            nonlocal local_t2p_l839_a396722b54_45, local_t2p_l840_306f836722_62, local_t2p_l841_64d3f155f0_63, local_t2p_l842_6642327029_72
                                            try:
                                                local_t2p_l840_306f836722_62 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_97 = local_t2p_l843_fa5e63dcb0_84.get()
                                                if value_97 is None:
                                                    raise PortableFault(1, None)
                                                value_98 = value_97.get()
                                                value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                                                if value_99.tag != 3:
                                                    raise PortableFault(1, None)
                                                value_100 = value_99._read(0)
                                                local_t2p_l841_64d3f155f0_63 = value_100
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_96()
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
                value_101 = local_t2p_l838_d87e7a1018_21
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l840_306f836722_62
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_105)
                state._heap.poll()
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l835_11a38ffe53_0.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l836_70b0063153_1.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(1.0)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_110, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l841_64d3f155f0_63
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_captureFrames_105492____0df46caabd(state, value_113, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e(state, value_102, value_104, value_106, value_108, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_119)
                state._heap.poll()
                _roots.operands[0].append(value_119)
                return value_119
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_113_79f5082dae = False
def fn_t2p_rt_core_ts_jsReferenceErrorClass_113_79f5082dae(state):
    "Generated function: fn_t2p_rt_core_ts_jsReferenceErrorClass_113_79f5082dae"
    global _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_113_79f5082dae, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_113_79f5082dae:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_113_79f5082dae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 1
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4.tag != 1:
                            raise PortableFault(1, None)
                        value_5 = value_4._read(0)
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.invoke("ReferenceError")
                        _stmt_stack[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("ReferenceError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be.get()
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_core_ts_jsSymbolDescribed_119952__2e4e50506f = False
def fn_t2p_rt_core_ts_jsSymbolDescribed_119952__2e4e50506f(state, local_t2p_l895_a5e669fba9_0):
    "Generated function: fn_t2p_rt_core_ts_jsSymbolDescribed_119952__2e4e50506f"
    global _linked_fn_t2p_rt_core_ts_jsSymbolDescribed_119952__2e4e50506f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsSymbolDescribed_119952__2e4e50506f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsSymbolDescribed_119952__2e4e50506f = True
    with state._heap.frame(state, (local_t2p_l895_a5e669fba9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell(True)
                _stmt_stack[-1].append(value_2)
                value_3 = local_t2p_l895_a5e669fba9_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolCreate_118699____761284696e(state, value_2, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_methodNotCallable_124341__b1ec5b2755 = False
def fn_t2p_rt_core_ts_methodNotCallable_124341__b1ec5b2755(state, local_t2p_l926_b296909323_0):
    "Generated function: fn_t2p_rt_core_ts_methodNotCallable_124341__b1ec5b2755"
    global _linked_fn_t2p_rt_core_ts_methodNotCallable_124341__b1ec5b2755, unit_232313f05355, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_methodNotCallable_124341__b1ec5b2755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_methodNotCallable_124341__b1ec5b2755 = True
    with state._heap.frame(state, (local_t2p_l926_b296909323_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l926_b296909323_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd(state, value_3)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187 = False
def fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, local_t2p_l1035_96afe2a29e_0, local_t2p_l1036_fc230e2556_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187"
    global _linked_fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187 = True
    with state._heap.frame(state, (local_t2p_l1035_96afe2a29e_0, local_t2p_l1036_fc230e2556_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1035_96afe2a29e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1036_fc230e2556_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 3
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1035_96afe2a29e_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 3:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = local_t2p_l1035_96afe2a29e_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 3:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        value_14 = value_11 != value_13
                        if value_14:
                            try:
                                value_15 = local_t2p_l1036_fc230e2556_1.get()
                                if value_15.tag != 3:
                                    raise PortableFault(1, None)
                                value_16 = value_15._read(0)
                                value_17 = local_t2p_l1036_fc230e2556_1.get()
                                if value_17.tag != 3:
                                    raise PortableFault(1, None)
                                value_18 = value_17._read(0)
                                value_19 = value_16 != value_18
                                return value_19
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
                        value_20 = local_t2p_l1035_96afe2a29e_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20.tag != 3:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        value_22 = value_21 == 0.0
                        value_23 = value_22
                        if value_22:
                            value_24 = local_t2p_l1036_fc230e2556_1.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24.tag != 3:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            value_26 = value_25 == 0.0
                            value_23 = value_26
                        if value_23:
                            try:
                                value_27 = local_t2p_l1035_96afe2a29e_0.get()
                                if value_27.tag != 3:
                                    raise PortableFault(1, None)
                                value_28 = value_27._read(0)
                                if value_28 == 0.0:
                                    value_29 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_28))
                                else:
                                    value_29 = 1.0 / value_28
                                value_30 = local_t2p_l1036_fc230e2556_1.get()
                                if value_30.tag != 3:
                                    raise PortableFault(1, None)
                                value_31 = value_30._read(0)
                                if value_31 == 0.0:
                                    value_32 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_31))
                                else:
                                    value_32 = 1.0 / value_31
                                value_33 = value_29 == value_32
                                return value_33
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
                value_34 = local_t2p_l1035_96afe2a29e_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1036_fc230e2556_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116214___487cb519f6(state, value_35, value_37)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7 = False
def fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7(state, local_t2p_l1104_b2e9ccb814_0, local_t2p_l1105_9b84fb5548_1):
    "Generated function: fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7"
    global _linked_fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_bigintCall_145136____453da49ca7 = True
    with state._heap.frame(state, (local_t2p_l1104_b2e9ccb814_0, local_t2p_l1105_9b84fb5548_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1105_9b84fb5548_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("number")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1106_9c8d00aa3c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1106_9c8d00aa3c_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1106_9c8d00aa3c_9
                value_12 = value_11.tag
                value_13 = value_12 == 3
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1106_9c8d00aa3c_9
                        if value_14.tag != 3:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_numberToBigInt_143786____ff7c674b3f(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l1106_9c8d00aa3c_9
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_primitiveToBigInt_144495__f05d7fc192(state, value_19)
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

_linked_fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf = False
def fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf(state):
    "Generated function: fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf"
    global _linked_fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = "0"
            value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_1,))
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f = False
def fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f(state, local_t2p_l1182_251035fd7c_0, local_t2p_l1183_8fe28f77ba_1, local_t2p_l1184_b10d0301a2_2):
    "Generated function: fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f"
    global _linked_fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_524762336638, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f = True
    with state._heap.frame(state, (local_t2p_l1182_251035fd7c_0, local_t2p_l1183_8fe28f77ba_1, local_t2p_l1184_b10d0301a2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1183_8fe28f77ba_1.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1185_7b73861719_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1185_7b73861719_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1184_b10d0301a2_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1186_950a6d2e5f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1186_950a6d2e5f_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1182_251035fd7c_0.get()
                value_13 = value_12 == "Add"
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1185_7b73861719_6
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1185_7b73861719_6
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1186_950a6d2e5f_10
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1186_950a6d2e5f_10
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba(state, value_17, value_21, value_25, value_29)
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
                value_31 = local_t2p_l1182_251035fd7c_0.get()
                value_32 = value_31 == "Sub"
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1185_7b73861719_6
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l1185_7b73861719_6
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1186_950a6d2e5f_10
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                        value_44 = not (value_43)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l1186_950a6d2e5f_10
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintAddSigned_149488____de99200dba(state, value_36, value_40, value_45, value_49)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l1182_251035fd7c_0.get()
                value_52 = value_51 == "Mul"
                if value_52:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l1185_7b73861719_6
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l1186_950a6d2e5f_10
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_73e301235121.fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160(state, value_54, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l1187_2a81d63ded_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l1187_2a81d63ded_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l1187_2a81d63ded_57
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l1187_2a81d63ded_57
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_62, value_66)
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
                value_68 = local_t2p_l1182_251035fd7c_0.get()
                value_69 = value_68 == "Div"
                value_70 = value_69
                if not value_69:
                    value_71 = local_t2p_l1182_251035fd7c_0.get()
                    value_72 = value_71 == "Rem"
                    value_70 = value_72
                if value_70:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l1186_950a6d2e5f_10
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                            _stmt_stack[-1].append(value_75)
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = len(value_76.cells)
                            value_78 = int(value_77) & ((1 << 64) - 1)
                            value_79 = float(value_78)
                            value_80 = value_79 == 0.0
                            if value_80:
                                _stmt_stack.append([])
                                try:
                                    value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("Division by zero")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_82, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    _roots.operands[0].append(value_86)
                                    return value_86
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_87 = local_t2p_l1185_7b73861719_6
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = (value_88._fields[1].get() if value_88._addressed & (1 << 1) else value_88._fields[1])
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l1186_950a6d2e5f_10
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_90, value_94)
                            value_96 = value_95 < 0.0
                            if value_96:
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l1182_251035fd7c_0.get()
                                    value_98 = value_97 == "Div"
                                    if value_98:
                                        value_100 = fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf(state)
                                        _stmt_stack[-1].append(value_100)
                                        value_99 = value_100
                                    else:
                                        value_101 = local_t2p_l1185_7b73861719_6
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l1185_7b73861719_6
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_104, value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_99 = value_109
                                    _roots.operands[0].append(value_99)
                                    return value_99
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_110 = local_t2p_l1185_7b73861719_6
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110.get()
                            _stmt_stack[-1].append(value_111)
                            value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l1186_950a6d2e5f_10
                            if value_114 is None:
                                raise PortableFault(1, None)
                            value_115 = value_114.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magDivMod_4951___33c8fc6d46(state, value_113, value_117)
                            _stmt_stack[-1].append(value_118)
                            local_t2p_l1188_6e0034f751_118 = value_118
                            _roots.scopes[-1].append(local_t2p_l1188_6e0034f751_118)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_120 = local_t2p_l1182_251035fd7c_0.get()
                            value_121 = value_120 == "Div"
                            if value_121:
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l1185_7b73861719_6
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
                                    value_125 = local_t2p_l1186_950a6d2e5f_10
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
                                    value_128 = value_124 != value_127
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l1188_6e0034f751_118
                                    if value_130 is None:
                                        raise PortableFault(1, None)
                                    value_131 = value_130.get()
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_129, value_133)
                                    _stmt_stack[-1].append(value_134)
                                    _roots.operands[0].append(value_134)
                                    return value_134
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_135 = local_t2p_l1185_7b73861719_6
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135.get()
                            _stmt_stack[-1].append(value_136)
                            value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = local_t2p_l1188_6e0034f751_118
                            if value_139 is None:
                                raise PortableFault(1, None)
                            value_140 = value_139.get()
                            _stmt_stack[-1].append(value_140)
                            value_141 = (value_140._fields[1].get() if value_140._addressed & (1 << 1) else value_140._fields[1])
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_138, value_142)
                            _stmt_stack[-1].append(value_143)
                            _roots.operands[0].append(value_143)
                            return value_143
                        except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l1182_251035fd7c_0.get()
                value_145 = value_144 == "Exp"
                if value_145:
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l1185_7b73861719_6
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l1186_950a6d2e5f_10
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_bigintExponentiate_151506_96614a486a(state, value_147, value_149)
                        _stmt_stack[-1].append(value_150)
                        _roots.operands[0].append(value_150)
                        return value_150
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l1182_251035fd7c_0.get()
                value_152 = value_151 == "Shl"
                value_153 = value_152
                if not value_152:
                    value_154 = local_t2p_l1182_251035fd7c_0.get()
                    value_155 = value_154 == "Sar"
                    value_153 = value_155
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l1186_950a6d2e5f_10
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = (value_157._fields[1].get() if value_157._addressed & (1 << 1) else value_157._fields[1])
                        _stmt_stack[-1].append(value_158)
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = len(value_159.cells)
                        value_161 = int(value_160) & ((1 << 64) - 1)
                        value_162 = float(value_161)
                        value_163 = value_162 == 0.0
                        value_164 = value_163
                        if not value_163:
                            value_165 = local_t2p_l1185_7b73861719_6
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            _stmt_stack[-1].append(value_166)
                            value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
                            _stmt_stack[-1].append(value_167)
                            if value_167 is None:
                                raise PortableFault(1, None)
                            value_168 = value_167.get()
                            _stmt_stack[-1].append(value_168)
                            value_169 = len(value_168.cells)
                            value_170 = int(value_169) & ((1 << 64) - 1)
                            value_171 = float(value_170)
                            value_172 = value_171 == 0.0
                            value_164 = value_172
                        if value_164:
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l1185_7b73861719_6
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = (value_174._fields[0].get() if value_174._addressed & (1 << 0) else value_174._fields[0])
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = local_t2p_l1185_7b73861719_6
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_176, value_180)
                                _stmt_stack[-1].append(value_181)
                                _roots.operands[0].append(value_181)
                                return value_181
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_182 = local_t2p_l1182_251035fd7c_0.get()
                        value_183 = value_182 == "Shl"
                        value_184 = local_t2p_l1186_950a6d2e5f_10
                        if value_184 is None:
                            raise PortableFault(1, None)
                        value_185 = value_184.get()
                        value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                        value_187 = value_183 != value_186
                        local_t2p_l1189_3bb59b895a_187 = value_187
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l1189_3bb59b895a_187
                        if value_189:
                            value_191 = local_t2p_l1185_7b73861719_6
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = local_t2p_l1186_950a6d2e5f_10
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193.get()
                            _stmt_stack[-1].append(value_194)
                            value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintLeftByAbsolute_1506_1294959307(state, value_192, value_196)
                            _stmt_stack[-1].append(value_197)
                            value_190 = value_197
                        else:
                            value_198 = local_t2p_l1185_7b73861719_6
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = local_t2p_l1186_950a6d2e5f_10
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200.get()
                            _stmt_stack[-1].append(value_201)
                            value_202 = (value_201._fields[1].get() if value_201._addressed & (1 << 1) else value_201._fields[1])
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintRightByAbsolute_151_7d5a7cc4b2(state, value_199, value_203)
                            _stmt_stack[-1].append(value_204)
                            value_190 = value_204
                        _roots.operands[0].append(value_190)
                        return value_190
                    except (_Return, _Thrown) as _stmt_error:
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
                value_205 = local_t2p_l1182_251035fd7c_0.get()
                value_206 = value_205 == "Shr"
                if value_206:
                    _stmt_stack.append([])
                    try:
                        value_207 = _Cell("BigInts have no unsigned right shift, use >> instead")
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_207)
                        _stmt_stack[-1].append(value_208)
                        _roots.operands[0].append(value_208)
                        return value_208
                    except (_Return, _Thrown) as _stmt_error:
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
                value_209 = local_t2p_l1182_251035fd7c_0.get()
                value_210 = value_209 == "And"
                value_211 = value_210
                if not value_210:
                    value_212 = local_t2p_l1182_251035fd7c_0.get()
                    value_213 = value_212 == "Or"
                    value_211 = value_213
                value_214 = value_211
                if not value_211:
                    value_215 = local_t2p_l1182_251035fd7c_0.get()
                    value_216 = value_215 == "Xor"
                    value_214 = value_216
                if value_214:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_217 = local_t2p_l1182_251035fd7c_0.get()
                            value_218 = value_217 == "And"
                            value_219 = value_218
                            if value_218:
                                value_220 = local_t2p_l1185_7b73861719_6
                                if value_220 is None:
                                    raise PortableFault(1, None)
                                value_221 = value_220.get()
                                _stmt_stack[-1].append(value_221)
                                value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
                                value_219 = value_222
                            value_223 = value_219
                            if value_219:
                                value_224 = local_t2p_l1186_950a6d2e5f_10
                                if value_224 is None:
                                    raise PortableFault(1, None)
                                value_225 = value_224.get()
                                _stmt_stack[-1].append(value_225)
                                value_226 = (value_225._fields[0].get() if value_225._addressed & (1 << 0) else value_225._fields[0])
                                value_223 = value_226
                            value_227 = value_223
                            if not value_223:
                                value_228 = local_t2p_l1182_251035fd7c_0.get()
                                value_229 = value_228 == "Xor"
                                value_230 = value_229
                                if value_229:
                                    value_231 = local_t2p_l1185_7b73861719_6
                                    if value_231 is None:
                                        raise PortableFault(1, None)
                                    value_232 = value_231.get()
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                                    value_234 = local_t2p_l1186_950a6d2e5f_10
                                    if value_234 is None:
                                        raise PortableFault(1, None)
                                    value_235 = value_234.get()
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = (value_235._fields[0].get() if value_235._addressed & (1 << 0) else value_235._fields[0])
                                    value_237 = value_233 != value_236
                                    value_230 = value_237
                                value_227 = value_230
                            if value_227:
                                _stmt_stack.append([])
                                try:
                                    value_238 = local_t2p_l1185_7b73861719_6
                                    if value_238 is None:
                                        raise PortableFault(1, None)
                                    value_239 = value_238.get()
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = (value_239._fields[1].get() if value_239._addressed & (1 << 1) else value_239._fields[1])
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, value_241)
                                    local_t2p_l1190_7168b3a1f4_242 = value_242
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l1186_950a6d2e5f_10
                                    if value_244 is None:
                                        raise PortableFault(1, None)
                                    value_245 = value_244.get()
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, value_247)
                                    local_t2p_l1191_f17017950f_248 = value_248
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_250 = local_t2p_l1190_7168b3a1f4_242
                                    value_251 = local_t2p_l1191_f17017950f_248
                                    value_252 = value_250 > value_251
                                    if value_252:
                                        value_254 = local_t2p_l1190_7168b3a1f4_242
                                        value_253 = value_254
                                    else:
                                        value_255 = local_t2p_l1191_f17017950f_248
                                        value_253 = value_255
                                    value_256 = value_253 + 1.0
                                    value_257 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f.get()
                                    value_258 = value_256 > value_257
                                    if value_258:
                                        def value_259():
                                            nonlocal local_t2p_l1190_7168b3a1f4_242, local_t2p_l1191_f17017950f_248
                                            with _roots.heap.statement_context:
                                                value_260 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
                                                _stmt_stack[-1].append(value_260)
                                                _roots.operands[0].append(value_260)
                                                return (value_260,)
                                        _forwarded = value_259()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                            value_261 = local_t2p_l1182_251035fd7c_0.get()
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = local_t2p_l1185_7b73861719_6
                            if value_263 is None:
                                raise PortableFault(1, None)
                            value_264 = value_263.get()
                            _stmt_stack[-1].append(value_264)
                            value_265 = (value_264._fields[0].get() if value_264._addressed & (1 << 0) else value_264._fields[0])
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = local_t2p_l1185_7b73861719_6
                            if value_267 is None:
                                raise PortableFault(1, None)
                            value_268 = value_267.get()
                            _stmt_stack[-1].append(value_268)
                            value_269 = (value_268._fields[1].get() if value_268._addressed & (1 << 1) else value_268._fields[1])
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = local_t2p_l1186_950a6d2e5f_10
                            if value_271 is None:
                                raise PortableFault(1, None)
                            value_272 = value_271.get()
                            _stmt_stack[-1].append(value_272)
                            value_273 = (value_272._fields[0].get() if value_272._addressed & (1 << 0) else value_272._fields[0])
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = local_t2p_l1186_950a6d2e5f_10
                            if value_275 is None:
                                raise PortableFault(1, None)
                            value_276 = value_275.get()
                            _stmt_stack[-1].append(value_276)
                            value_277 = (value_276._fields[1].get() if value_276._addressed & (1 << 1) else value_276._fields[1])
                            _stmt_stack[-1].append(value_277)
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitwise_7590__60a9057bfc(state, value_262, value_266, value_270, value_274, value_278)
                            _stmt_stack[-1].append(value_279)
                            local_t2p_l1192_c7aab0fa79_279 = value_279
                            _roots.scopes[-1].append(local_t2p_l1192_c7aab0fa79_279)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_281 = local_t2p_l1192_c7aab0fa79_279
                            if value_281 is None:
                                raise PortableFault(1, None)
                            value_282 = value_281.get()
                            _stmt_stack[-1].append(value_282)
                            value_283 = (value_282._fields[0].get() if value_282._addressed & (1 << 0) else value_282._fields[0])
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = local_t2p_l1192_c7aab0fa79_279
                            if value_285 is None:
                                raise PortableFault(1, None)
                            value_286 = value_285.get()
                            _stmt_stack[-1].append(value_286)
                            value_287 = (value_286._fields[1].get() if value_286._addressed & (1 << 1) else value_286._fields[1])
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_284, value_288)
                            _stmt_stack[-1].append(value_289)
                            _roots.operands[0].append(value_289)
                            return value_289
                        except (_Return, _Thrown) as _stmt_error:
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
                value_290 = local_t2p_l1182_251035fd7c_0.get()
                value_291 = "t2p: unknown BigInt operation " + value_290
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_292)
                _stmt_stack[-1].append(value_293)
                _roots.operands[0].append(value_293)
                return value_293
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933 = False
def fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933(state, local_t2p_l1280_d765974cf1_0, local_t2p_l1281_1d37910f04_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933"
    global _linked_fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933, unit_232313f05355, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933 = True
    with state._heap.frame(state, (local_t2p_l1280_d765974cf1_0, local_t2p_l1281_1d37910f04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1280_d765974cf1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b(state, value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1281_1d37910f04_1.get()
                        value_7 = value_6 + " must not be a regular expression"
                        value_8 = "First argument to String.prototype." + value_7
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94 = False
def fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94(state, local_t2p_l1357_64ca0be185_0, local_t2p_l1358_38189c236d_1):
    "Generated function: fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94"
    global _linked_fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94 = True
    with state._heap.frame(state, (local_t2p_l1357_64ca0be185_0, local_t2p_l1358_38189c236d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1357_64ca0be185_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("substr")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1359_dba9e304f4_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1359_dba9e304f4_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1358_38189c236d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1359_dba9e304f4_6
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_12, value_18, value_19)
                local_t2p_l1360_d60e91241d_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1358_38189c236d_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1361_81e2d0bbaa_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1361_81e2d0bbaa_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1361_81e2d0bbaa_25
                value_28 = value_27.tag
                value_29 = value_28 == 0
                if value_29:
                    value_31 = local_t2p_l1359_dba9e304f4_6
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = len(value_32.cells)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    value_35 = float(value_34)
                    value_30 = value_35
                else:
                    value_36 = local_t2p_l1361_81e2d0bbaa_25
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_37)
                    value_30 = value_38
                local_t2p_l1362_19ec6714a5_38 = value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l1360_d60e91241d_20
                value_41 = local_t2p_l1362_19ec6714a5_38
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1359_dba9e304f4_6
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = len(value_45.cells)
                value_47 = int(value_46) & ((1 << 64) - 1)
                value_48 = float(value_47)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_42, value_43, value_49)
                value_51 = value_40 + value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l1360_d60e91241d_20
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l1359_dba9e304f4_6
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = len(value_56.cells)
                value_58 = int(value_57) & ((1 << 64) - 1)
                value_59 = float(value_58)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_52, value_54, value_60)
                local_t2p_l1363_a1cdd80621_61 = value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1359_dba9e304f4_6
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l1360_d60e91241d_20
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l1363_a1cdd80621_61
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_64, value_66, value_68)
                _stmt_stack[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_upperOf_183689____00364d481f = False
def fn_t2p_rt_core_ts_upperOf_183689____00364d481f(state, local_t2p_l1552_aea2c7e525_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_upperOf_183689____00364d481f"
    global _linked_fn_t2p_rt_core_ts_upperOf_183689____00364d481f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_upperOf_183689____00364d481f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_upperOf_183689____00364d481f = True
    with state._heap.frame(state, (local_t2p_l1552_aea2c7e525_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1552_aea2c7e525_0.get()
                value_3 = value_2 < 128.0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1552_aea2c7e525_0.get()
                        value_5 = value_4 >= 97.0
                        value_6 = value_5
                        if value_5:
                            value_7 = local_t2p_l1552_aea2c7e525_0.get()
                            value_8 = value_7 <= 122.0
                            value_6 = value_8
                        if value_6:
                            value_10 = local_t2p_l1552_aea2c7e525_0.get()
                            value_11 = value_10 - 32.0
                            value_9 = value_11
                        else:
                            value_12 = local_t2p_l1552_aea2c7e525_0.get()
                            value_9 = value_12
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
                value_13 = local_t2p_l1552_aea2c7e525_0.get()
                value_14 = value_13 < 256.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1552_aea2c7e525_0.get()
                        value_16 = value_15 == 181.0
                        if value_16:
                            try:
                                return 924.0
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
                        value_17 = local_t2p_l1552_aea2c7e525_0.get()
                        value_18 = value_17 == 255.0
                        if value_18:
                            try:
                                return 376.0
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
                        value_19 = local_t2p_l1552_aea2c7e525_0.get()
                        value_20 = value_19 >= 224.0
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l1552_aea2c7e525_0.get()
                            value_23 = value_22 <= 254.0
                            value_21 = value_23
                        value_24 = value_21
                        if value_21:
                            value_25 = local_t2p_l1552_aea2c7e525_0.get()
                            value_26 = value_25 != 247.0
                            value_24 = value_26
                        if value_24:
                            try:
                                value_27 = local_t2p_l1552_aea2c7e525_0.get()
                                value_28 = value_27 - 32.0
                                return value_28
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
                        value_29 = local_t2p_l1552_aea2c7e525_0.get()
                        return value_29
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
                value_30 = local_t2p_l1552_aea2c7e525_0.get()
                value_31 = value_30 < 384.0
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l1552_aea2c7e525_0.get()
                        value_33 = value_32 == 305.0
                        if value_33:
                            try:
                                return 73.0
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
                        value_34 = local_t2p_l1552_aea2c7e525_0.get()
                        value_35 = value_34 == 383.0
                        if value_35:
                            try:
                                return 83.0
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
                        value_36 = local_t2p_l1552_aea2c7e525_0.get()
                        value_37 = value_36 >= 256.0
                        value_38 = value_37
                        if value_37:
                            value_39 = local_t2p_l1552_aea2c7e525_0.get()
                            value_40 = value_39 <= 311.0
                            value_38 = value_40
                        value_41 = value_38
                        if not value_38:
                            value_42 = local_t2p_l1552_aea2c7e525_0.get()
                            value_43 = value_42 >= 330.0
                            value_44 = value_43
                            if value_43:
                                value_45 = local_t2p_l1552_aea2c7e525_0.get()
                                value_46 = value_45 <= 375.0
                                value_44 = value_46
                            value_41 = value_44
                        if value_41:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l1552_aea2c7e525_0.get()
                                if 2.0 == 0.0:
                                    value_48 = float('nan')
                                else:
                                    try:
                                        value_48 = math.fmod(value_47, 2.0)
                                    except ValueError:
                                        value_48 = float('nan')
                                value_49 = value_48 == 1.0
                                if value_49:
                                    value_51 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_52 = value_51 - 1.0
                                    value_50 = value_52
                                else:
                                    value_53 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_50 = value_53
                                return value_50
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l1552_aea2c7e525_0.get()
                        value_55 = value_54 >= 313.0
                        value_56 = value_55
                        if value_55:
                            value_57 = local_t2p_l1552_aea2c7e525_0.get()
                            value_58 = value_57 <= 328.0
                            value_56 = value_58
                        value_59 = value_56
                        if not value_56:
                            value_60 = local_t2p_l1552_aea2c7e525_0.get()
                            value_61 = value_60 >= 377.0
                            value_62 = value_61
                            if value_61:
                                value_63 = local_t2p_l1552_aea2c7e525_0.get()
                                value_64 = value_63 <= 382.0
                                value_62 = value_64
                            value_59 = value_62
                        if value_59:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l1552_aea2c7e525_0.get()
                                if 2.0 == 0.0:
                                    value_66 = float('nan')
                                else:
                                    try:
                                        value_66 = math.fmod(value_65, 2.0)
                                    except ValueError:
                                        value_66 = float('nan')
                                value_67 = value_66 == 0.0
                                if value_67:
                                    value_69 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_70 = value_69 - 1.0
                                    value_68 = value_70
                                else:
                                    value_71 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_68 = value_71
                                return value_68
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = local_t2p_l1552_aea2c7e525_0.get()
                        return value_72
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
                value_73 = local_t2p_l1552_aea2c7e525_0.get()
                value_74 = value_73 >= 902.0
                value_75 = value_74
                if value_74:
                    value_76 = local_t2p_l1552_aea2c7e525_0.get()
                    value_77 = value_76 <= 974.0
                    value_75 = value_77
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l1552_aea2c7e525_0.get()
                        value_79 = value_78 >= 945.0
                        value_80 = value_79
                        if value_79:
                            value_81 = local_t2p_l1552_aea2c7e525_0.get()
                            value_82 = value_81 <= 969.0
                            value_80 = value_82
                        value_83 = value_80
                        if value_80:
                            value_84 = local_t2p_l1552_aea2c7e525_0.get()
                            value_85 = value_84 != 962.0
                            value_83 = value_85
                        if value_83:
                            try:
                                value_86 = local_t2p_l1552_aea2c7e525_0.get()
                                value_87 = value_86 - 32.0
                                return value_87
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
                        value_88 = local_t2p_l1552_aea2c7e525_0.get()
                        value_89 = value_88 == 962.0
                        if value_89:
                            try:
                                return 931.0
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
                        value_90 = local_t2p_l1552_aea2c7e525_0.get()
                        value_91 = value_90 == 940.0
                        if value_91:
                            try:
                                return 902.0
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
                        value_92 = local_t2p_l1552_aea2c7e525_0.get()
                        value_93 = value_92 >= 941.0
                        value_94 = value_93
                        if value_93:
                            value_95 = local_t2p_l1552_aea2c7e525_0.get()
                            value_96 = value_95 <= 943.0
                            value_94 = value_96
                        if value_94:
                            try:
                                value_97 = local_t2p_l1552_aea2c7e525_0.get()
                                value_98 = value_97 - 37.0
                                return value_98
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
                        value_99 = local_t2p_l1552_aea2c7e525_0.get()
                        value_100 = value_99 == 972.0
                        if value_100:
                            try:
                                return 908.0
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
                        value_101 = local_t2p_l1552_aea2c7e525_0.get()
                        value_102 = value_101 == 973.0
                        value_103 = value_102
                        if not value_102:
                            value_104 = local_t2p_l1552_aea2c7e525_0.get()
                            value_105 = value_104 == 974.0
                            value_103 = value_105
                        if value_103:
                            try:
                                value_106 = local_t2p_l1552_aea2c7e525_0.get()
                                value_107 = value_106 - 63.0
                                return value_107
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
                        value_108 = local_t2p_l1552_aea2c7e525_0.get()
                        value_109 = value_108 == 970.0
                        value_110 = value_109
                        if not value_109:
                            value_111 = local_t2p_l1552_aea2c7e525_0.get()
                            value_112 = value_111 == 971.0
                            value_110 = value_112
                        if value_110:
                            try:
                                value_113 = local_t2p_l1552_aea2c7e525_0.get()
                                value_114 = value_113 - 32.0
                                return value_114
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
                        value_115 = local_t2p_l1552_aea2c7e525_0.get()
                        value_116 = value_115 == 912.0
                        value_117 = value_116
                        if not value_116:
                            value_118 = local_t2p_l1552_aea2c7e525_0.get()
                            value_119 = value_118 == 944.0
                            value_117 = value_119
                        if value_117:
                            try:
                                value_120 = -(1.0)
                                return value_120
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
                        value_121 = local_t2p_l1552_aea2c7e525_0.get()
                        return value_121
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
                value_122 = local_t2p_l1552_aea2c7e525_0.get()
                value_123 = value_122 >= 1024.0
                value_124 = value_123
                if value_123:
                    value_125 = local_t2p_l1552_aea2c7e525_0.get()
                    value_126 = value_125 <= 1327.0
                    value_124 = value_126
                if value_124:
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l1552_aea2c7e525_0.get()
                        value_128 = value_127 >= 1072.0
                        value_129 = value_128
                        if value_128:
                            value_130 = local_t2p_l1552_aea2c7e525_0.get()
                            value_131 = value_130 <= 1103.0
                            value_129 = value_131
                        if value_129:
                            try:
                                value_132 = local_t2p_l1552_aea2c7e525_0.get()
                                value_133 = value_132 - 32.0
                                return value_133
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
                        value_134 = local_t2p_l1552_aea2c7e525_0.get()
                        value_135 = value_134 >= 1104.0
                        value_136 = value_135
                        if value_135:
                            value_137 = local_t2p_l1552_aea2c7e525_0.get()
                            value_138 = value_137 <= 1119.0
                            value_136 = value_138
                        if value_136:
                            try:
                                value_139 = local_t2p_l1552_aea2c7e525_0.get()
                                value_140 = value_139 - 80.0
                                return value_140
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
                        value_141 = local_t2p_l1552_aea2c7e525_0.get()
                        value_142 = value_141 == 1231.0
                        if value_142:
                            try:
                                return 1216.0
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
                        value_143 = local_t2p_l1552_aea2c7e525_0.get()
                        value_144 = value_143 >= 1120.0
                        value_145 = value_144
                        if value_144:
                            value_146 = local_t2p_l1552_aea2c7e525_0.get()
                            value_147 = value_146 <= 1153.0
                            value_145 = value_147
                        value_148 = value_145
                        if not value_145:
                            value_149 = local_t2p_l1552_aea2c7e525_0.get()
                            value_150 = value_149 >= 1162.0
                            value_151 = value_150
                            if value_150:
                                value_152 = local_t2p_l1552_aea2c7e525_0.get()
                                value_153 = value_152 <= 1215.0
                                value_151 = value_153
                            value_148 = value_151
                        value_154 = value_148
                        if not value_148:
                            value_155 = local_t2p_l1552_aea2c7e525_0.get()
                            value_156 = value_155 >= 1232.0
                            value_157 = value_156
                            if value_156:
                                value_158 = local_t2p_l1552_aea2c7e525_0.get()
                                value_159 = value_158 <= 1327.0
                                value_157 = value_159
                            value_154 = value_157
                        if value_154:
                            _stmt_stack.append([])
                            try:
                                value_160 = local_t2p_l1552_aea2c7e525_0.get()
                                if 2.0 == 0.0:
                                    value_161 = float('nan')
                                else:
                                    try:
                                        value_161 = math.fmod(value_160, 2.0)
                                    except ValueError:
                                        value_161 = float('nan')
                                value_162 = value_161 == 1.0
                                if value_162:
                                    value_164 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_165 = value_164 - 1.0
                                    value_163 = value_165
                                else:
                                    value_166 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_163 = value_166
                                return value_163
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_167 = local_t2p_l1552_aea2c7e525_0.get()
                        value_168 = value_167 >= 1217.0
                        value_169 = value_168
                        if value_168:
                            value_170 = local_t2p_l1552_aea2c7e525_0.get()
                            value_171 = value_170 <= 1230.0
                            value_169 = value_171
                        if value_169:
                            _stmt_stack.append([])
                            try:
                                value_172 = local_t2p_l1552_aea2c7e525_0.get()
                                if 2.0 == 0.0:
                                    value_173 = float('nan')
                                else:
                                    try:
                                        value_173 = math.fmod(value_172, 2.0)
                                    except ValueError:
                                        value_173 = float('nan')
                                value_174 = value_173 == 0.0
                                if value_174:
                                    value_176 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_177 = value_176 - 1.0
                                    value_175 = value_177
                                else:
                                    value_178 = local_t2p_l1552_aea2c7e525_0.get()
                                    value_175 = value_178
                                return value_175
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_179 = local_t2p_l1552_aea2c7e525_0.get()
                        return value_179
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
                value_180 = local_t2p_l1552_aea2c7e525_0.get()
                value_181 = value_180 >= 65345.0
                value_182 = value_181
                if value_181:
                    value_183 = local_t2p_l1552_aea2c7e525_0.get()
                    value_184 = value_183 <= 65370.0
                    value_182 = value_184
                if value_182:
                    try:
                        value_185 = local_t2p_l1552_aea2c7e525_0.get()
                        value_186 = value_185 - 32.0
                        return value_186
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
                value_187 = local_t2p_l1552_aea2c7e525_0.get()
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_caseNotYet_182430____ac83b28bd0(state, value_188)
                if value_189:
                    value_191 = -(1.0)
                    value_190 = value_191
                else:
                    value_192 = local_t2p_l1552_aea2c7e525_0.get()
                    value_190 = value_192
                return value_190
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe = False
def fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe(state):
    "Generated function: fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe"
    global _linked_fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringGlobalCache_15051___4d2a06d934.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("String")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_4, value_7)
                            _stmt_stack[-1].append(value_8)
                            local_t2p_l1642_fac0e2f49c_8 = value_8
                            _roots.scopes[-1].append(local_t2p_l1642_fac0e2f49c_8)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l1642_fac0e2f49c_8
                            value_11 = value_10.tag
                            value_12 = value_11 == 7
                            if value_12:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l1642_fac0e2f49c_8
                                    if value_13.tag != 7:
                                        raise PortableFault(1, None)
                                    value_14 = value_13._read(0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = value_17
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(False)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(False)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(False)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_15, value_16, value_20, value_21, value_22, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l1642_fac0e2f49c_8
                                    if value_25.tag != 7:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("raw")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell("raw")
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_30)
                                    def value_31():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRaw_192114____f08b5a5a61(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_31()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRaw_192114____f08b5a5a61, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringRaw_192114____f08b5a5a61), (state, ))
                                    value_32 = _roots.keep(value_31())
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_29, value_30, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(False)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(True)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_27, value_28, value_35, value_36, value_37, value_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l1642_fac0e2f49c_8
                                    if value_40.tag != 7:
                                        raise PortableFault(1, None)
                                    value_41 = value_40._read(0)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("fromCharCode")
                                    _stmt_stack[-1].append(value_43)
                                    def value_44():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_44()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc), (state, ))
                                    value_45 = _roots.keep(value_44())
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_42, value_43, value_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1642_fac0e2f49c_8
                                    if value_48.tag != 7:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("fromCodePoint")
                                    _stmt_stack[-1].append(value_51)
                                    def value_52():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringFromCodePoint_19166_290b7dd6d1(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_52()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringFromCodePoint_19166_290b7dd6d1, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringFromCodePoint_19166_290b7dd6d1), (state, ))
                                    value_53 = _roots.keep(value_52())
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_50, value_51, value_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l1642_fac0e2f49c_8
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(True)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(True)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_57, value_58, value_60, value_61, value_62, value_63)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_65 = local_t2p_l1642_fac0e2f49c_8
                            value_66 = value_65.tag
                            value_67 = value_66 == 7
                            if value_67:
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l1642_fac0e2f49c_8
                                    if value_68.tag != 7:
                                        raise PortableFault(1, None)
                                    value_69 = value_68._read(0)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("String")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_70, value_71)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_73 = local_t2p_l1642_fac0e2f49c_8
                            state.global_t2p_rt_core_ts_stringGlobalCache_15051___4d2a06d934.value = value_73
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
                value_74 = state.global_t2p_rt_core_ts_stringGlobalCache_15051___4d2a06d934.get()
                _roots.operands[0].append(value_74)
                return value_74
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

def fn_t2p_rt_core_ts_sortPower_226112____962594e777(state, local_t2p_l2030_58e210c312_0, local_t2p_l2031_33834f0902_1, local_t2p_l2032_92ed1c5f80_2, local_t2p_l2033_b77441ff6e_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortPower_226112____962594e777"
    with state._heap.frame(state, (local_t2p_l2030_58e210c312_0, local_t2p_l2031_33834f0902_1, local_t2p_l2032_92ed1c5f80_2, local_t2p_l2033_b77441ff6e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l2030_58e210c312_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                local_t2p_l2034_c298b8b38f_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2035_adac0e9c46_8 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l2031_33834f0902_1.get()
                value_11 = 2.0 * value_10
                value_12 = local_t2p_l2032_92ed1c5f80_2.get()
                value_13 = value_11 + value_12
                local_t2p_l2036_27cc9f395a_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l2036_27cc9f395a_13
                value_16 = local_t2p_l2032_92ed1c5f80_2.get()
                value_17 = value_15 + value_16
                value_18 = local_t2p_l2033_b77441ff6e_3.get()
                value_19 = value_17 + value_18
                local_t2p_l2037_9cbfb3c1ef_19 = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l2035_adac0e9c46_8
                                value_23 = value_22 + 1.0
                                local_t2p_l2035_adac0e9c46_8 = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l2036_27cc9f395a_13
                                value_25 = local_t2p_l2034_c298b8b38f_7
                                value_26 = value_24 >= value_25
                                if value_26:
                                    try:
                                        value_27 = local_t2p_l2036_27cc9f395a_13
                                        value_28 = local_t2p_l2034_c298b8b38f_7
                                        value_29 = value_27 - value_28
                                        local_t2p_l2036_27cc9f395a_13 = value_29
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_30 = local_t2p_l2037_9cbfb3c1ef_19
                                        value_31 = local_t2p_l2034_c298b8b38f_7
                                        value_32 = value_30 - value_31
                                        local_t2p_l2037_9cbfb3c1ef_19 = value_32
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l2037_9cbfb3c1ef_19
                                        value_34 = local_t2p_l2034_c298b8b38f_7
                                        value_35 = value_33 >= value_34
                                        if value_35:
                                            def value_36():
                                                nonlocal local_t2p_l2034_c298b8b38f_7, local_t2p_l2035_adac0e9c46_8, local_t2p_l2036_27cc9f395a_13, local_t2p_l2037_9cbfb3c1ef_19
                                                with _roots.heap.statement_context:
                                                    raise _Break()
                                            value_36()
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
                                value_37 = local_t2p_l2036_27cc9f395a_13
                                value_38 = value_37 * 2.0
                                local_t2p_l2036_27cc9f395a_13 = value_38
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_39 = local_t2p_l2037_9cbfb3c1ef_19
                                value_40 = value_39 * 2.0
                                local_t2p_l2037_9cbfb3c1ef_19 = value_40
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
                            pass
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
                value_41 = local_t2p_l2035_adac0e9c46_8
                return value_41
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

_linked_fn_t2p_rt_core_ts_functionCall_231828____69d020e753 = False
def fn_t2p_rt_core_ts_functionCall_231828____69d020e753(state, local_t2p_l2107_a0cbf44aea_0, local_t2p_l2108_9e66f3446d_1):
    "Generated function: fn_t2p_rt_core_ts_functionCall_231828____69d020e753"
    global _linked_fn_t2p_rt_core_ts_functionCall_231828____69d020e753, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_functionCall_231828____69d020e753:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_functionCall_231828____69d020e753 = True
    with state._heap.frame(state, (local_t2p_l2107_a0cbf44aea_0, local_t2p_l2108_9e66f3446d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2109_5d405c40ec_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2109_5d405c40ec_3)
                    value_6 = value_5
                local_t2p_l2110_cc7109ba0f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2110_cc7109ba0f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2111_6ade49251f_7 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l2111_6ade49251f_7
                            value_10 = local_t2p_l2108_9e66f3446d_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l2110_cc7109ba0f_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l2108_9e66f3446d_1.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l2111_6ade49251f_7
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_24))
                                    value_26 = len(value_18.cells)
                                    value_18.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                    if value_18.capacity != value_25:
                                        value_18.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l2111_6ade49251f_7
                                value_28 = value_27 + 1.0
                                local_t2p_l2111_6ade49251f_7 = value_28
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
                value_29 = local_t2p_l2107_a0cbf44aea_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2108_9e66f3446d_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l2110_cc7109ba0f_6
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_30, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_setWithReceiver_241023____4736c19113 = False
def fn_t2p_rt_core_ts_setWithReceiver_241023____4736c19113(state, local_t2p_l2180_de97ee5f90_0, local_t2p_l2181_74553be107_1, local_t2p_l2182_0f3b409b9e_2, local_t2p_l2183_8bc93859a1_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiver_241023____4736c19113"
    global _linked_fn_t2p_rt_core_ts_setWithReceiver_241023____4736c19113, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_setWithReceiver_241023____4736c19113:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_setWithReceiver_241023____4736c19113 = True
    with state._heap.frame(state, (local_t2p_l2180_de97ee5f90_0, local_t2p_l2181_74553be107_1, local_t2p_l2182_0f3b409b9e_2, local_t2p_l2183_8bc93859a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2180_de97ee5f90_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2181_74553be107_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2182_0f3b409b9e_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2183_8bc93859a1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8(state, value_6, value_8, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64 = False
def fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64(state, local_t2p_l2218_286f39190c_0, local_t2p_l2219_71a3c29293_1):
    "Generated function: fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64"
    global _linked_fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64, unit_232313f05355, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_reflectPrototype_245064___8b8122dd64 = True
    with state._heap.frame(state, (local_t2p_l2218_286f39190c_0, local_t2p_l2219_71a3c29293_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2219_71a3c29293_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Reflect.getPrototypeOf called on non-object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_9)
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
                value_11 = local_t2p_l2218_286f39190c_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2219_71a3c29293_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxyCall_250707____26029b7ea1 = False
def fn_t2p_rt_core_ts_proxyCall_250707____26029b7ea1(state, local_t2p_l2275_b868aa19b7_0, local_t2p_l2276_d5d6ecaea4_1, local_t2p_l2277_ea4ee45495_2):
    "Generated function: fn_t2p_rt_core_ts_proxyCall_250707____26029b7ea1"
    global _linked_fn_t2p_rt_core_ts_proxyCall_250707____26029b7ea1, unit_73e301235121, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_proxyCall_250707____26029b7ea1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_proxyCall_250707____26029b7ea1 = True
    with state._heap.frame(state, (local_t2p_l2275_b868aa19b7_0, local_t2p_l2276_d5d6ecaea4_1, local_t2p_l2277_ea4ee45495_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2275_b868aa19b7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("apply")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2278_1ac2de322d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2278_1ac2de322d_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l2278_1ac2de322d_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l2279_cf686790b4_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2279_cf686790b4_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l2278_1ac2de322d_7
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                local_t2p_l2280_3e4f9a1b51_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2280_3e4f9a1b51_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2280_3e4f9a1b51_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("apply")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2281_1e151c0f9a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2281_1e151c0f9a_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2281_1e151c0f9a_20
                value_23 = value_22.tag
                value_24 = value_23 == 0
                if value_24:
                    value_26 = local_t2p_l2279_cf686790b4_11
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2276_d5d6ecaea4_1.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2277_ea4ee45495_2.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_27, value_29, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_25 = value_32
                else:
                    value_33 = local_t2p_l2281_1e151c0f9a_20
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l2280_3e4f9a1b51_15
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l2279_cf686790b4_11
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l2276_d5d6ecaea4_1.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l2277_ea4ee45495_2.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_73e301235121.fn_t2p_rt_core_ts_proxyArgumentArray_250539_c3972141f3(state, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_38, value_40, value_44], 3))
                            local_t2p_l2282_669bd9c4bd_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l2282_669bd9c4bd_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_34, value_36, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_25 = value_50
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

_linked_fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c = False
def fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c(state, local_t2p_l2332_e339670bfa_0):
    "Generated function: fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c"
    global _linked_fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c = True
    with state._heap.frame(state, (local_t2p_l2332_e339670bfa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2332_e339670bfa_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("ownKeys")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2333_92c1e304d8_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2333_92c1e304d8_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l2333_92c1e304d8_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l2334_7c5c646add_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2334_7c5c646add_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l2333_92c1e304d8_5
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                local_t2p_l2335_208d976d6f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2335_208d976d6f_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2335_208d976d6f_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("ownKeys")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2336_749f3353a0_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2336_749f3353a0_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2336_749f3353a0_18
                value_21 = value_20.tag
                value_22 = value_21 == 0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l2334_7c5c646add_9
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_24)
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
                value_26 = local_t2p_l2336_749f3353a0_18
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2335_208d976d6f_13
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l2334_7c5c646add_9
                        value_31 = _Cell(value_30)
                        value_32 = _Vector([value_31], 1)
                        local_t2p_l2337_9ad04fbb3f_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l2337_9ad04fbb3f_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_27, value_29, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l2338_8fc45c7d22_37 = value_37
                _roots.scopes[-1].append(local_t2p_l2338_8fc45c7d22_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_39 = _Vector([], 0)
                        local_t2p_l2339_171167be62_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l2339_171167be62_39)
                    value_42 = value_41
                local_t2p_l2340_8fa05b7b78_42 = _roots.bind(_Cell(value_42))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l2338_8fc45c7d22_37
                value_45 = value_44.tag
                value_46 = value_45 != 7
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = _Cell("CreateListFromArrayLike called on non-object")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_47)
                        _stmt_stack[-1].append(value_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_49 = local_t2p_l2340_8fa05b7b78_42.get()
                        _roots.operands[0].append(value_49)
                        return value_49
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
                value_50 = local_t2p_l2338_8fc45c7d22_37
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("length")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_54)
                local_t2p_l2341_083491e715_55 = value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l2341_083491e715_55
                value_58 = value_57 > 0.0
                if value_58:
                    value_60 = local_t2p_l2341_083491e715_55
                    value_61 = local_t2p_l2341_083491e715_55
                    if 1.0 == 0.0:
                        value_62 = float('nan')
                    else:
                        try:
                            value_62 = math.fmod(value_61, 1.0)
                        except ValueError:
                            value_62 = float('nan')
                    value_63 = value_60 - value_62
                    value_59 = value_63
                else:
                    value_59 = 0.0
                local_t2p_l2342_2f737e7ace_63 = value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l2341_083491e715_55
                if 0.0 == 0.0:
                    value_66 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_66 = 1.0 / 0.0
                value_67 = value_65 == value_66
                value_68 = value_67
                if not value_67:
                    value_69 = local_t2p_l2342_2f737e7ace_63
                    value_70 = value_69 > 65536.0
                    value_68 = value_70
                if value_68:
                    _stmt_stack.append([])
                    try:
                        value_71 = _Cell("t2p: Proxy ownKeys exceeds the admitted 65536-element resource bound")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_71)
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
                        value_73 = local_t2p_l2340_8fa05b7b78_42.get()
                        _roots.operands[0].append(value_73)
                        return value_73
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
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_74)
                state._heap.poll()
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_75, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l2343_dd5209a7e6_78 = _roots.bind(_Cell(value_78))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2344_70d877a1d5_79 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2345_cd29fafb41_80 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_82 = local_t2p_l2345_cd29fafb41_80
                            value_83 = local_t2p_l2342_2f737e7ace_63
                            value_84 = value_82 < value_83
                            value_85 = value_84
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_85:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l2338_8fc45c7d22_37
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_88 = local_t2p_l2345_cd29fafb41_80
                                            local_t2p_l2346_a1a331084c_88 = value_88
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_90 = local_t2p_l2346_a1a331084c_88
                                        value_91 = value_90 == 0.0
                                        if value_91:
                                            value_92 = "0"
                                        else:
                                            value_93 = local_t2p_l2346_a1a331084c_88
                                            value_94 = _roots.keep(_t2p_float_text(value_93, 64, "Decimal"))
                                            value_92 = value_94
                                        value_95 = _roots.keep(value_92)
                                    value_96 = value_95 + ""
                                    value_97 = "" + value_96
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    local_t2p_l2347_7bbaf5969e_99 = _roots.bind(_Cell(value_99))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l2347_7bbaf5969e_99.get()
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = value_101.tag
                                    value_103 = value_102 != 4
                                    value_104 = value_103
                                    if value_103:
                                        value_105 = local_t2p_l2347_7bbaf5969e_99.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = value_105.tag
                                        value_107 = value_106 != 6
                                        value_104 = value_107
                                    if value_104:
                                        def value_108():
                                            nonlocal local_t2p_l2341_083491e715_55, local_t2p_l2342_2f737e7ace_63, local_t2p_l2344_70d877a1d5_79, local_t2p_l2345_cd29fafb41_80
                                            with _roots.heap.statement_context:
                                                value_109 = local_t2p_l2347_7bbaf5969e_99.get()
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_110)
                                                value_112 = value_111 + " is not a valid property name"
                                                value_113 = _Cell(value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_113)
                                                _stmt_stack[-1].append(value_114)
                                            with _roots.heap.statement_context:
                                                value_115 = local_t2p_l2340_8fa05b7b78_42.get()
                                                _stmt_stack[-1].append(value_115)
                                                _roots.operands[0].append(value_115)
                                                return (value_115,)
                                        _forwarded = value_108()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_116 = local_t2p_l2343_dd5209a7e6_78.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l2347_7bbaf5969e_99.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_117, value_119)
                                    value_121 = value_120 >= 0.0
                                    if value_121:
                                        def value_122():
                                            nonlocal local_t2p_l2341_083491e715_55, local_t2p_l2342_2f737e7ace_63, local_t2p_l2344_70d877a1d5_79, local_t2p_l2345_cd29fafb41_80
                                            try:
                                                local_t2p_l2344_70d877a1d5_79 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_122()
                                    else:
                                        def value_123():
                                            nonlocal local_t2p_l2341_083491e715_55, local_t2p_l2342_2f737e7ace_63, local_t2p_l2344_70d877a1d5_79, local_t2p_l2345_cd29fafb41_80
                                            with _roots.heap.statement_context:
                                                value_124 = local_t2p_l2343_dd5209a7e6_78.get()
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = _Cell(value_124)
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = local_t2p_l2347_7bbaf5969e_99.get()
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = _Cell(value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_128)
                                                state._heap.poll()
                                                value_129 = _Cell(value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(False)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = _Cell(True)
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = _Cell(True)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_125, value_127, value_129, value_130, value_131, value_132)
                                        value_123()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l2340_8fa05b7b78_42.get()
                                    _stmt_stack[-1].append(value_134)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l2347_7bbaf5969e_99.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = value_135.capacity
                                    try:
                                        value_135.cells.append(_Cell(value_136))
                                        value_138 = len(value_135.cells)
                                        value_135.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                        if value_135.capacity != value_137:
                                            value_135.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_139 = local_t2p_l2345_cd29fafb41_80
                                value_140 = value_139 + 1.0
                                local_t2p_l2345_cd29fafb41_80 = value_140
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
                value_141 = local_t2p_l2344_70d877a1d5_79
                if value_141:
                    _stmt_stack.append([])
                    try:
                        value_142 = _Cell("'ownKeys' on proxy: trap returned duplicate entries")
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_142)
                        _stmt_stack[-1].append(value_143)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_144 = local_t2p_l2340_8fa05b7b78_42.get()
                        _roots.operands[0].append(value_144)
                        return value_144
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
                value_145 = local_t2p_l2334_7c5c646add_9
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_146)
                local_t2p_l2348_bc727b0b5f_147 = value_147
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_149 = local_t2p_l2334_7c5c646add_9
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_150)
                _stmt_stack[-1].append(value_151)
                local_t2p_l2349_f13839ddf0_151 = value_151
                _roots.scopes[-1].append(local_t2p_l2349_f13839ddf0_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_153 = _Vector([], 0)
                        local_t2p_l2350_da6fda5d85_153 = _roots.bind(_Cell(value_153))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_155 = _roots.keep(local_t2p_l2350_da6fda5d85_153)
                    value_156 = value_155
                local_t2p_l2351_6554d40a5d_156 = _roots.bind(_Cell(value_156))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_158 = _Vector([], 0)
                        local_t2p_l2352_17d3714f0e_158 = _roots.bind(_Cell(value_158))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_160 = _roots.keep(local_t2p_l2352_17d3714f0e_158)
                    value_161 = value_160
                local_t2p_l2353_543e622721_161 = _roots.bind(_Cell(value_161))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2354_660a0812e7_162 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_164 = local_t2p_l2354_660a0812e7_162
                            value_165 = local_t2p_l2349_f13839ddf0_151
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            value_167 = len(value_166.cells)
                            value_168 = int(value_167) & ((1 << 64) - 1)
                            value_169 = float(value_168)
                            value_170 = value_164 < value_169
                            value_171 = value_170
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_171:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_172 = local_t2p_l2349_f13839ddf0_151
                                    if value_172 is None:
                                        raise PortableFault(1, None)
                                    value_173 = value_172.get()
                                    value_174 = local_t2p_l2354_660a0812e7_162
                                    value_175 = value_174
                                    if math.isnan(value_175):
                                        value_175 = 0
                                    elif math.isinf(value_175):
                                        value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                                    else:
                                        value_175 = int(value_175)
                                    value_176 = int(value_175) & ((1 << 64) - 1)
                                    if value_176 < 0 or value_176 >= len(value_173.cells):
                                        raise PortableFault(1, None)
                                    value_177 = value_173.cells[value_176].get()
                                    local_t2p_l2355_3bb19a01d8_177 = _roots.bind(_Cell(value_177))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_179)
                                    state._heap.poll()
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_181 = local_t2p_l2334_7c5c646add_9
                                            value_182 = _Cell(value_181)
                                            value_183 = local_t2p_l2355_3bb19a01d8_177.get()
                                            value_184 = _Cell(value_183)
                                            value_185 = _Vector([value_182, value_184], 2)
                                            local_t2p_l2356_53befdf30a_185 = _roots.bind(_Cell(value_185))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_187 = _roots.keep(local_t2p_l2356_53befdf30a_185)
                                        value_188 = value_187
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_180, value_189)
                                    _stmt_stack[-1].append(value_190)
                                    local_t2p_l2357_9b19cb3a78_190 = value_190
                                    _roots.scopes[-1].append(local_t2p_l2357_9b19cb3a78_190)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_192 = local_t2p_l2357_9b19cb3a78_190
                                    value_193 = value_192.tag
                                    value_194 = value_193 == 7
                                    value_195 = value_194
                                    if value_194:
                                        value_196 = local_t2p_l2357_9b19cb3a78_190
                                        value_197 = _Cell(value_196)
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = _Cell("configurable")
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = _Cell(value_199)
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                                        value_202 = not (value_201)
                                        value_195 = value_202
                                    if value_195:
                                        def value_203():
                                            nonlocal local_t2p_l2341_083491e715_55, local_t2p_l2342_2f737e7ace_63, local_t2p_l2344_70d877a1d5_79, local_t2p_l2348_bc727b0b5f_147, local_t2p_l2354_660a0812e7_162
                                            with _roots.heap.statement_context:
                                                value_204 = local_t2p_l2351_6554d40a5d_156.get()
                                                _stmt_stack[-1].append(value_204)
                                                if value_204 is None:
                                                    raise PortableFault(1, None)
                                                value_205 = value_204.get()
                                                _stmt_stack[-1].append(value_205)
                                                value_206 = local_t2p_l2355_3bb19a01d8_177.get()
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = value_205.capacity
                                                try:
                                                    value_205.cells.append(_Cell(value_206))
                                                    value_208 = len(value_205.cells)
                                                    value_205.capacity = value_207 if value_208 <= value_207 else max(value_208, max(1, value_207 * 2))
                                                    if value_205.capacity != value_207:
                                                        value_205.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_203()
                                    else:
                                        def value_209():
                                            nonlocal local_t2p_l2341_083491e715_55, local_t2p_l2342_2f737e7ace_63, local_t2p_l2344_70d877a1d5_79, local_t2p_l2348_bc727b0b5f_147, local_t2p_l2354_660a0812e7_162
                                            with _roots.heap.statement_context:
                                                value_210 = local_t2p_l2353_543e622721_161.get()
                                                _stmt_stack[-1].append(value_210)
                                                if value_210 is None:
                                                    raise PortableFault(1, None)
                                                value_211 = value_210.get()
                                                _stmt_stack[-1].append(value_211)
                                                value_212 = local_t2p_l2355_3bb19a01d8_177.get()
                                                _stmt_stack[-1].append(value_212)
                                                value_213 = value_211.capacity
                                                try:
                                                    value_211.cells.append(_Cell(value_212))
                                                    value_214 = len(value_211.cells)
                                                    value_211.capacity = value_213 if value_214 <= value_213 else max(value_214, max(1, value_213 * 2))
                                                    if value_211.capacity != value_213:
                                                        value_211.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_209()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_215 = local_t2p_l2354_660a0812e7_162
                                value_216 = value_215 + 1.0
                                local_t2p_l2354_660a0812e7_162 = value_216
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2358_8bcb59057d_216 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_218 = local_t2p_l2358_8bcb59057d_216
                            value_219 = local_t2p_l2351_6554d40a5d_156.get()
                            if value_219 is None:
                                raise PortableFault(1, None)
                            value_220 = value_219.get()
                            value_221 = len(value_220.cells)
                            value_222 = int(value_221) & ((1 << 64) - 1)
                            value_223 = float(value_222)
                            value_224 = value_218 < value_223
                            value_225 = value_224
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_225:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_226 = local_t2p_l2343_dd5209a7e6_78.get()
                                _stmt_stack[-1].append(value_226)
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                value_228 = local_t2p_l2351_6554d40a5d_156.get()
                                _stmt_stack[-1].append(value_228)
                                if value_228 is None:
                                    raise PortableFault(1, None)
                                value_229 = value_228.get()
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l2358_8bcb59057d_216
                                value_231 = value_230
                                if math.isnan(value_231):
                                    value_231 = 0
                                elif math.isinf(value_231):
                                    value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                                else:
                                    value_231 = int(value_231)
                                value_232 = int(value_231) & ((1 << 64) - 1)
                                if value_232 < 0 or value_232 >= len(value_229.cells):
                                    raise PortableFault(1, None)
                                value_233 = value_229.cells[value_232].get()
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireProxyKey_258902____4d0efdca51(state, value_227, value_234)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_236 = local_t2p_l2358_8bcb59057d_216
                                value_237 = value_236 + 1.0
                                local_t2p_l2358_8bcb59057d_216 = value_237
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
                value_238 = local_t2p_l2348_bc727b0b5f_147
                value_239 = not (value_238)
                if value_239:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l2359_55f99c0315_239 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_241 = local_t2p_l2359_55f99c0315_239
                                    value_242 = local_t2p_l2353_543e622721_161.get()
                                    if value_242 is None:
                                        raise PortableFault(1, None)
                                    value_243 = value_242.get()
                                    value_244 = len(value_243.cells)
                                    value_245 = int(value_244) & ((1 << 64) - 1)
                                    value_246 = float(value_245)
                                    value_247 = value_241 < value_246
                                    value_248 = value_247
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_248:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_249 = local_t2p_l2343_dd5209a7e6_78.get()
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = local_t2p_l2353_543e622721_161.get()
                                        _stmt_stack[-1].append(value_251)
                                        if value_251 is None:
                                            raise PortableFault(1, None)
                                        value_252 = value_251.get()
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = local_t2p_l2359_55f99c0315_239
                                        value_254 = value_253
                                        if math.isnan(value_254):
                                            value_254 = 0
                                        elif math.isinf(value_254):
                                            value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                                        else:
                                            value_254 = int(value_254)
                                        value_255 = int(value_254) & ((1 << 64) - 1)
                                        if value_255 < 0 or value_255 >= len(value_252.cells):
                                            raise PortableFault(1, None)
                                        value_256 = value_252.cells[value_255].get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireProxyKey_258902____4d0efdca51(state, value_250, value_257)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_259 = local_t2p_l2359_55f99c0315_239
                                        value_260 = value_259 + 1.0
                                        local_t2p_l2359_55f99c0315_239 = value_260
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
                        value_261 = local_t2p_l2340_8fa05b7b78_42.get()
                        _stmt_stack[-1].append(value_261)
                        if value_261 is None:
                            raise PortableFault(1, None)
                        value_262 = value_261.get()
                        _stmt_stack[-1].append(value_262)
                        value_263 = len(value_262.cells)
                        value_264 = int(value_263) & ((1 << 64) - 1)
                        value_265 = float(value_264)
                        value_266 = local_t2p_l2349_f13839ddf0_151
                        if value_266 is None:
                            raise PortableFault(1, None)
                        value_267 = value_266.get()
                        _stmt_stack[-1].append(value_267)
                        value_268 = len(value_267.cells)
                        value_269 = int(value_268) & ((1 << 64) - 1)
                        value_270 = float(value_269)
                        value_271 = value_265 != value_270
                        if value_271:
                            _stmt_stack.append([])
                            try:
                                value_272 = _Cell("'ownKeys' on proxy: trap returned extra keys but proxy target is non-extensible")
                                _stmt_stack[-1].append(value_272)
                                value_273 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_272)
                                _stmt_stack[-1].append(value_273)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_274 = local_t2p_l2340_8fa05b7b78_42.get()
                _roots.operands[0].append(value_274)
                return value_274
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

_linked_fn_t2p_rt_core_ts_jsProxyGlobal_263189____5f43769c47 = False
def fn_t2p_rt_core_ts_jsProxyGlobal_263189____5f43769c47(state):
    "Generated function: fn_t2p_rt_core_ts_jsProxyGlobal_263189____5f43769c47"
    global _linked_fn_t2p_rt_core_ts_jsProxyGlobal_263189____5f43769c47, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsProxyGlobal_263189____5f43769c47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsProxyGlobal_263189____5f43769c47 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_proxyGlobalCache_263128___d67386fb3c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_core_ts_proxyGlobalCache_263128___d67386fb3c.get()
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
                value_5 = _Cell("Proxy")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(2.0)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_proxyCallWithoutNew_26289_8d35c18bc9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_proxyCallWithoutNew_26289_8d35c18bc9, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_proxyCallWithoutNew_26289_8d35c18bc9), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyCreateWithTarget_263_f2ac754fb7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_10()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyCreateWithTarget_263_f2ac754fb7, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyCreateWithTarget_263_f2ac754fb7), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7(state, value_5, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2406_fa14c38769_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2406_fa14c38769_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2406_fa14c38769_13
                value_16 = value_15.tag
                value_17 = value_16 == 7
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2406_fa14c38769_13
                        if value_18.tag != 7:
                            raise PortableFault(1, None)
                        value_19 = value_18._read(0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("revocable")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("revocable")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(2.0)
                        _stmt_stack[-1].append(value_23)
                        def value_24():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_24()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_proxyRevocable_262267____3f03125595), (state, ))
                        value_25 = _roots.keep(value_24())
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_22, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_20, value_21, value_28, value_29, value_30, value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l2406_fa14c38769_13
                        if value_33.tag != 7:
                            raise PortableFault(1, None)
                        value_34 = value_33._read(0)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("Proxy")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_35, value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l2406_fa14c38769_13
                state.global_t2p_rt_core_ts_proxyGlobalCache_263128___d67386fb3c.value = value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_39 = local_t2p_l2406_fa14c38769_13
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_t2p_rt_core_ts_jsArgumentsObject_268409__92d1f89636 = False
def fn_t2p_rt_core_ts_jsArgumentsObject_268409__92d1f89636(state, local_t2p_l2414_3b0b36a685_0, local_t2p_l2415_94af04defd_1, local_t2p_l2416_b193d931da_2, local_t2p_l2417_81cac4db57_3):
    "Generated function: fn_t2p_rt_core_ts_jsArgumentsObject_268409__92d1f89636"
    global _linked_fn_t2p_rt_core_ts_jsArgumentsObject_268409__92d1f89636, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArgumentsObject_268409__92d1f89636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArgumentsObject_268409__92d1f89636 = True
    with state._heap.frame(state, (local_t2p_l2414_3b0b36a685_0, local_t2p_l2415_94af04defd_1, local_t2p_l2416_b193d931da_2, local_t2p_l2417_81cac4db57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2415_94af04defd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(31, [value_10])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_8, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2418_b1236133c1_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2418_b1236133c1_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l2418_b1236133c1_13
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(7).value = "Arguments"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2419_b020fd77bd_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l2419_b020fd77bd_19
                            value_22 = local_t2p_l2414_3b0b36a685_0.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l2418_b1236133c1_13
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    try:
                                        value_31 = local_t2p_l2419_b020fd77bd_19
                                        local_t2p_l2420_5f8d40f5de_31 = value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_33 = local_t2p_l2420_5f8d40f5de_31
                                    value_34 = value_33 == 0.0
                                    if value_34:
                                        value_35 = "0"
                                    else:
                                        value_36 = local_t2p_l2420_5f8d40f5de_31
                                        value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                        value_35 = value_37
                                    value_38 = _roots.keep(value_35)
                                value_39 = "" + value_38
                                value_40 = value_39
                                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                _stmt_stack[-1].append(value_41)
                                state._heap.poll()
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l2414_3b0b36a685_0.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l2419_b020fd77bd_19
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                if value_47 < 0 or value_47 >= len(value_44.cells):
                                    raise PortableFault(1, None)
                                value_48 = value_44.cells[value_47].get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(True)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010(state, value_30, value_42, value_49, value_50)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_52 = local_t2p_l2419_b020fd77bd_19
                                value_53 = value_52 + 1.0
                                local_t2p_l2419_b020fd77bd_19 = value_53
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
                value_54 = local_t2p_l2418_b1236133c1_13
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = "length"
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                _stmt_stack[-1].append(value_57)
                state._heap.poll()
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l2414_3b0b36a685_0.get()
                _stmt_stack[-1].append(value_59)
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = len(value_60.cells)
                value_62 = int(value_61) & ((1 << 64) - 1)
                value_63 = float(value_62)
                value_64 = value_63
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(False)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010(state, value_55, value_58, value_66, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l2418_b1236133c1_13
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("iterator")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("values")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(False)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010(state, value_70, value_73, value_80, value_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l2416_b193d931da_2.get()
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l2418_b1236133c1_13
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = (value_85._fields[3].get() if value_85._addressed & (1 << 3) else value_85._fields[3])
                        _stmt_stack[-1].append(value_86)
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        _stmt_stack[-1].append(value_87)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_88 = "callee"
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                _stmt_stack[-1].append(value_89)
                                state._heap.poll()
                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_90)
                                value_91 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_397d872883.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_397d872883.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_89, value_90, value_91, value_92, True, False, False, False, ""))
                                local_t2p_l2421_01107d367e_93 = _roots.bind(_Cell(value_93))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_95 = _roots.keep(local_t2p_l2421_01107d367e_93)
                            value_96 = value_95
                        value_97 = value_87.capacity
                        try:
                            value_87.cells.append(_Cell(value_96))
                            value_98 = len(value_87.cells)
                            value_87.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                            if value_87.capacity != value_97:
                                value_87.owner = object()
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l2418_b1236133c1_13
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = "callee"
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                        _stmt_stack[-1].append(value_102)
                        state._heap.poll()
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l2417_81cac4db57_3.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(False)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010(state, value_100, value_103, value_105, value_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l2418_b1236133c1_13
                value_109 = value_108
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_109,))
                _roots.operands[0].append(value_110)
                return value_110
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

_linked_fn_t2p_rt_core_ts_t2p_top_269693____5ad222fe0d = False
def fn_t2p_rt_core_ts_t2p_top_269693____5ad222fe0d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269693____5ad222fe0d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269693____5ad222fe0d, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269693____5ad222fe0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_269693____5ad222fe0d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271287____ad2971aa92 = False
def fn_t2p_rt_core_ts_t2p_top_271287____ad2971aa92(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271287____ad2971aa92"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271287____ad2971aa92, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271287____ad2971aa92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271287____ad2971aa92 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271751____b3ed37b45b = False
def fn_t2p_rt_core_ts_t2p_top_271751____b3ed37b45b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271751____b3ed37b45b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271751____b3ed37b45b, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271751____b3ed37b45b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_271751____b3ed37b45b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("findLast")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_204397____1b0731dfe1), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272843____5f02931493 = False
def fn_t2p_rt_core_ts_t2p_top_272843____5f02931493(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272843____5f02931493"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272843____5f02931493, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272843____5f02931493:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272843____5f02931493 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("includes")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIncludes_167009____a26e96d43a), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74 = False
def fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("padStart")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringPadStart_171268____a43c2e5d22(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringPadStart_171268____a43c2e5d22, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringPadStart_171268____a43c2e5d22), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_274864____e358c7d99e = False
def fn_t2p_rt_core_ts_t2p_top_274864____e358c7d99e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274864____e358c7d99e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274864____e358c7d99e, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274864____e358c7d99e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274864____e358c7d99e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f = False
def fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f(state, local_t2p_l2473_648257109e_0, local_t2p_l2474_9d82f96cae_1):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f"
    global _linked_fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f = True
    with state._heap.frame(state, (local_t2p_l2473_648257109e_0, local_t2p_l2474_9d82f96cae_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2473_648257109e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("Map")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_builtinNext_277215____beb146845e(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_setData_287068____6088e13b22 = False
def fn_t2p_rt_core_ts_setData_287068____6088e13b22(state, local_t2p_l2512_7a89aa214d_0):
    "Generated function: fn_t2p_rt_core_ts_setData_287068____6088e13b22"
    global _linked_fn_t2p_rt_core_ts_setData_287068____6088e13b22, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_setData_287068____6088e13b22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_setData_287068____6088e13b22 = True
    with state._heap.frame(state, (local_t2p_l2512_7a89aa214d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2512_7a89aa214d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2512_7a89aa214d_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l2513_fb6ed2aafc_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2513_fb6ed2aafc_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2513_fb6ed2aafc_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 18
                            if value_13:
                                try:
                                    value_14 = local_t2p_l2513_fb6ed2aafc_9
                                    if value_14.tag != 18:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.cells[0].get()
                                    _roots.operands[0].append(value_15)
                                    return value_15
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
                            value_16 = local_t2p_l2513_fb6ed2aafc_9
                            value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                            value_18 = value_17 == 17
                            if value_18:
                                try:
                                    value_19 = local_t2p_l2513_fb6ed2aafc_9
                                    if value_19.tag != 17:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.cells[0].get()
                                    _roots.operands[0].append(value_20)
                                    return value_20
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
                value_21 = _Cell("not a Map or Set")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                _stmt_stack[-1].append(value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newEntries_302190____71cb642750(state)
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

_linked_fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b = False
def fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, local_t2p_l2514_d404c8bb22_0, local_t2p_l2515_c880718888_1):
    "Generated function: fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b"
    global _linked_fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b, unit_3d0c4d3b503e, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b = True
    with state._heap.frame(state, (local_t2p_l2514_d404c8bb22_0, local_t2p_l2515_c880718888_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2514_d404c8bb22_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l2514_d404c8bb22_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        value_8 = local_t2p_l2515_c880718888_1.get()
                        value_9 = value_8
                        if math.isnan(value_9):
                            value_9 = 0
                        elif math.isinf(value_9):
                            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                        else:
                            value_9 = int(value_9)
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        if value_10 < 0 or value_10 >= len(value_7):
                            raise PortableFault(1, None)
                        value_11 = value_7[value_10]
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _roots.operands[0].append(value_13)
                        return value_13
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
                value_14 = local_t2p_l2514_d404c8bb22_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = value_14.tag
                value_16 = value_15 == 7
                if value_16:
                    with _roots.heap.scope_context:
                        try:
                            value_17 = local_t2p_l2514_d404c8bb22_0.get()
                            if value_17.tag != 7:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                            value_21 = _storage._copy_1ace6f09ebc9cd(value_20, False)
                            local_t2p_l2516_1a41a36510_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l2516_1a41a36510_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l2516_1a41a36510_21
                            value_24 = _storage._read_tag_1ace6f09ebc9cd(value_23, _roots.operands[-1])
                            value_25 = value_24 == 26
                            if value_25:
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = local_t2p_l2516_1a41a36510_21
                                        if value_26.tag != 26:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.cells[0].get()
                                        local_t2p_l2517_e2a291c2ea_27 = value_27
                                        _roots.scopes[-1].append(local_t2p_l2517_e2a291c2ea_27)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_29 = None
                                        try:
                                            value_31 = local_t2p_l2517_e2a291c2ea_27
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            value_30 = value_32
                                        except PortableFault as value_33:
                                            value_29 = value_33
                                            value_30 = None
                                        if value_29 is not None:
                                            raise value_29
                                        value_30._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_34 = local_t2p_l2517_e2a291c2ea_27
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell("value")
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        local_t2p_l2518_949e473cf3_39 = value_39
                                        _roots.scopes[-1].append(local_t2p_l2518_949e473cf3_39)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_41 = None
                                        try:
                                            value_43 = local_t2p_l2517_e2a291c2ea_27
                                            if value_43 is None:
                                                raise PortableFault(1, None)
                                            value_44 = value_43.get()
                                            value_42 = value_44
                                        except PortableFault as value_45:
                                            value_41 = value_45
                                            value_42 = None
                                        if value_41 is not None:
                                            raise value_41
                                        value_42._cell(3).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_46 = local_t2p_l2518_949e473cf3_39
                                        _roots.operands[0].append(value_46)
                                        return value_46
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
                            value_47 = local_t2p_l2516_1a41a36510_21
                            value_48 = _storage._read_tag_1ace6f09ebc9cd(value_47, _roots.operands[-1])
                            value_49 = value_48 == 3
                            if value_49:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l2514_d404c8bb22_0.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l2515_c880718888_1.get()
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_51, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    _roots.operands[0].append(value_54)
                                    return value_54
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_55 = local_t2p_l2516_1a41a36510_21
                            value_56 = _storage._read_tag_1ace6f09ebc9cd(value_55, _roots.operands[-1])
                            value_57 = value_56 == 17
                            if value_57:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_58 = local_t2p_l2516_1a41a36510_21
                                            if value_58.tag != 17:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.cells[0].get()
                                            if value_59 is None:
                                                raise PortableFault(1, None)
                                            value_60 = value_59.get()
                                            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                            if value_61 is None:
                                                raise PortableFault(1, None)
                                            value_62 = value_61.get()
                                            value_63 = local_t2p_l2515_c880718888_1.get()
                                            value_64 = value_63
                                            if math.isnan(value_64):
                                                value_64 = 0
                                            elif math.isinf(value_64):
                                                value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                            else:
                                                value_64 = int(value_64)
                                            value_65 = int(value_64) & ((1 << 64) - 1)
                                            if value_65 < 0 or value_65 >= len(value_62.cells):
                                                raise PortableFault(1, None)
                                            value_66 = value_62.cells[value_65].get()
                                            value_67 = _Cell(value_66)
                                            value_68 = local_t2p_l2516_1a41a36510_21
                                            if value_68.tag != 17:
                                                raise PortableFault(1, None)
                                            value_69 = value_68.cells[0].get()
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                            if value_71 is None:
                                                raise PortableFault(1, None)
                                            value_72 = value_71.get()
                                            value_73 = local_t2p_l2515_c880718888_1.get()
                                            value_74 = value_73
                                            if math.isnan(value_74):
                                                value_74 = 0
                                            elif math.isinf(value_74):
                                                value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                            else:
                                                value_74 = int(value_74)
                                            value_75 = int(value_74) & ((1 << 64) - 1)
                                            if value_75 < 0 or value_75 >= len(value_72.cells):
                                                raise PortableFault(1, None)
                                            value_76 = value_72.cells[value_75].get()
                                            value_77 = _Cell(value_76)
                                            value_78 = _Vector([value_67, value_77], 2)
                                            local_t2p_l2519_b42d282cda_78 = _roots.bind(_Cell(value_78))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_80 = _roots.keep(local_t2p_l2519_b42d282cda_78)
                                        value_81 = value_80
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    _roots.operands[0].append(value_83)
                                    return value_83
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_84 = local_t2p_l2516_1a41a36510_21
                            value_85 = _storage._read_tag_1ace6f09ebc9cd(value_84, _roots.operands[-1])
                            value_86 = value_85 == 18
                            if value_86:
                                try:
                                    value_87 = local_t2p_l2516_1a41a36510_21
                                    if value_87.tag != 18:
                                        raise PortableFault(1, None)
                                    value_88 = value_87.cells[0].get()
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    value_92 = local_t2p_l2515_c880718888_1.get()
                                    value_93 = value_92
                                    if math.isnan(value_93):
                                        value_93 = 0
                                    elif math.isinf(value_93):
                                        value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                    else:
                                        value_93 = int(value_93)
                                    value_94 = int(value_93) & ((1 << 64) - 1)
                                    if value_94 < 0 or value_94 >= len(value_91.cells):
                                        raise PortableFault(1, None)
                                    value_95 = value_91.cells[value_94].get()
                                    _roots.operands[0].append(value_95)
                                    return value_95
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
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_96)
                return value_96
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

_linked_fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76 = False
def fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76(state, local_t2p_l2586_cf1c9b0c7a_0, local_t2p_l2587_8e0a1c6a47_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76"
    global _linked_fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76, unit_ac73ed8aef22, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_collectionErrorDataString_3de7b99f76 = True
    with state._heap.frame(state, (local_t2p_l2586_cf1c9b0c7a_0, local_t2p_l2587_8e0a1c6a47_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l2586_cf1c9b0c7a_0.get()
                local_t2p_l2588_fa62c119a8_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_5 = local_t2p_l2588_fa62c119a8_3.get()
                        value_6 = value_5.tag
                        value_7 = value_6 == 7
                        value_8 = value_7
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_8:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_9 = local_t2p_l2588_fa62c119a8_3.get()
                                if value_9.tag != 7:
                                    raise PortableFault(1, None)
                                value_10 = value_9._read(0)
                                local_t2p_l2589_df2f43f6e6_10 = value_10
                                _roots.scopes[-1].append(local_t2p_l2589_df2f43f6e6_10)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l2589_df2f43f6e6_10
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                                _stmt_stack[-1].append(value_14)
                                value_15 = _storage._read_tag_1ace6f09ebc9cd(value_14, _roots.operands[-1])
                                value_16 = value_15 != 0
                                value_17 = value_16
                                if value_16:
                                    value_18 = local_t2p_l2589_df2f43f6e6_10
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _storage._read_tag_1ace6f09ebc9cd(value_20, _roots.operands[-1])
                                    value_22 = value_21 != 12
                                    value_17 = value_22
                                if value_17:
                                    _stmt_stack.append([])
                                    try:
                                        value_23 = _Cell("t2p: collection Error diagnostics need ordinary prototype data")
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_23)
                                        _stmt_stack[-1].append(value_24)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        return ""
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
                                value_25 = local_t2p_l2589_df2f43f6e6_10
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l2587_8e0a1c6a47_1.get()
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_26, value_28)
                                local_t2p_l2590_bb4a26d32c_29 = value_29
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_31 = local_t2p_l2590_bb4a26d32c_29
                                value_32 = value_31 >= 0.0
                                if value_32:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_33 = local_t2p_l2589_df2f43f6e6_10
                                            if value_33 is None:
                                                raise PortableFault(1, None)
                                            value_34 = value_33.get()
                                            value_35 = (value_34._fields[3].get() if value_34._addressed & (1 << 3) else value_34._fields[3])
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            value_37 = local_t2p_l2590_bb4a26d32c_29
                                            value_38 = value_37
                                            if math.isnan(value_38):
                                                value_38 = 0
                                            elif math.isinf(value_38):
                                                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                            else:
                                                value_38 = int(value_38)
                                            value_39 = int(value_38) & ((1 << 64) - 1)
                                            if value_39 < 0 or value_39 >= len(value_36.cells):
                                                raise PortableFault(1, None)
                                            value_40 = value_36.cells[value_39].get()
                                            local_t2p_l2591_aaceddaff7_40 = value_40
                                            _roots.scopes[-1].append(local_t2p_l2591_aaceddaff7_40)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_42 = local_t2p_l2591_aaceddaff7_40
                                            if value_42 is None:
                                                raise PortableFault(1, None)
                                            value_43 = value_42.get()
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = (value_43._fields[4].get() if value_43._addressed & (1 << 4) else value_43._fields[4])
                                            if value_44:
                                                def value_45():
                                                    nonlocal local_t2p_l2590_bb4a26d32c_29
                                                    with _roots.heap.statement_context:
                                                        return ("",)
                                                _forwarded = value_45()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_46 = local_t2p_l2589_df2f43f6e6_10
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = local_t2p_l2591_aaceddaff7_40
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5(state, value_47, value_49)
                                            _stmt_stack[-1].append(value_50)
                                            local_t2p_l2592_7f88551ed6_50 = value_50
                                            _roots.scopes[-1].append(local_t2p_l2592_7f88551ed6_50)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_52 = local_t2p_l2592_7f88551ed6_50
                                            value_53 = value_52.tag
                                            value_54 = value_53 == 4
                                            if value_54:
                                                value_56 = local_t2p_l2592_7f88551ed6_50
                                                if value_56.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_57 = value_56._read(0)
                                                value_55 = value_57
                                            else:
                                                value_55 = ""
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
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l2589_df2f43f6e6_10
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_59)
                                _stmt_stack[-1].append(value_60)
                                local_t2p_l2588_fa62c119a8_3.value = value_60
                            except (_Return, _Thrown) as _stmt_error:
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
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            try:
                return ""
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

_linked_fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562 = False
def fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562(state, local_t2p_l2596_227c040324_0, local_t2p_l2597_9d3a32059e_1, local_t2p_l2598_5110a52ad7_2):
    "Generated function: fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562"
    global _linked_fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562 = True
    with state._heap.frame(state, (local_t2p_l2596_227c040324_0, local_t2p_l2597_9d3a32059e_1, local_t2p_l2598_5110a52ad7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2597_9d3a32059e_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2599_945dfb595f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2599_945dfb595f_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2599_945dfb595f_7
                value_10 = value_9.tag
                value_11 = value_10 == 0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l2599_945dfb595f_7
                    value_14 = value_13.tag
                    value_15 = value_14 == 1
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l2596_227c040324_0.get()
                        _stmt_stack[-1].append(value_16)
                        raise _Return(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l2598_5110a52ad7_2.get()
                if value_17:
                    value_18 = "add"
                else:
                    value_18 = "set"
                local_t2p_l2600_2d595c7e9d_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2596_227c040324_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2600_2d595c7e9d_18
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2601_3d6a60b0eb_24 = _roots.bind(_Cell(value_24))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2601_3d6a60b0eb_24.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_27)
                value_29 = not (value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l2601_3d6a60b0eb_24.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_collectionAdderDiagnostic_65e67e8179(state, value_31)
                        value_33 = value_32 + "' returned for property '"
                        value_34 = "'" + value_33
                        value_35 = local_t2p_l2600_2d595c7e9d_18
                        value_36 = value_35 + "' of object '"
                        value_37 = local_t2p_l2596_227c040324_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_38)
                        value_40 = value_39 + "' is not a function"
                        value_41 = value_36 + value_40
                        value_42 = value_34 + value_41
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        raise _Return(value_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l2599_945dfb595f_7
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_collectionIteration_29607_7b344467ff(state, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l2602_68ee85f8b3_47 = _roots.bind(_Cell(value_47))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_49 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l2602_68ee85f8b3_47.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(0.0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8(state, value_52, value_53)
                            local_t2p_l2603_084089738a_54 = value_54
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_56 = local_t2p_l2603_084089738a_54
                                    value_57 = value_56 >= 0.0
                                    value_58 = value_57
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_58:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_59 = local_t2p_l2602_68ee85f8b3_47.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = local_t2p_l2603_084089738a_54
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_60, value_62)
                                            _stmt_stack[-1].append(value_63)
                                            local_t2p_l2604_3f0dd93e69_63 = _roots.bind(_Cell(value_63))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_65 = local_t2p_l2598_5110a52ad7_2.get()
                                            if value_65:
                                                def value_66():
                                                    nonlocal local_t2p_l2600_2d595c7e9d_18, local_t2p_l2603_084089738a_54
                                                    with _roots.heap.statement_context:
                                                        value_67 = local_t2p_l2601_3d6a60b0eb_24.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l2596_227c040324_0.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_71 = local_t2p_l2604_3f0dd93e69_63.get()
                                                                value_72 = _Cell(value_71)
                                                                value_73 = _Vector([value_72], 1)
                                                                local_t2p_l2605_62ffa0b13a_73 = _roots.bind(_Cell(value_73))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_75 = _roots.keep(local_t2p_l2605_62ffa0b13a_73)
                                                            value_76 = value_75
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_68, value_70, value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                value_66()
                                            else:
                                                def value_79():
                                                    nonlocal local_t2p_l2600_2d595c7e9d_18, local_t2p_l2603_084089738a_54
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_80 = local_t2p_l2604_3f0dd93e69_63.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = value_80.tag
                                                            value_82 = value_81 != 7
                                                            if value_82:
                                                                with _roots.heap.statement_context:
                                                                    value_83 = local_t2p_l2604_3f0dd93e69_63.get()
                                                                    _stmt_stack[-1].append(value_83)
                                                                    value_84 = _Cell(value_83)
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_84)
                                                                    value_86 = value_85 + " is not an entry object"
                                                                    value_87 = "Iterator value " + value_86
                                                                    value_88 = _Cell(value_87)
                                                                    _stmt_stack[-1].append(value_88)
                                                                    value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_88)
                                                                    _stmt_stack[-1].append(value_89)
                                                                    raise _Return(value_89)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_90 = local_t2p_l2604_3f0dd93e69_63.get()
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = _Cell("0")
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            local_t2p_l2606_482246a2f6_93 = value_93
                                                            _roots.scopes[-1].append(local_t2p_l2606_482246a2f6_93)
                                                        with _roots.heap.statement_context:
                                                            value_95 = local_t2p_l2604_3f0dd93e69_63.get()
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _Cell("1")
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            local_t2p_l2607_9cdcf8c05f_98 = value_98
                                                            _roots.scopes[-1].append(local_t2p_l2607_9cdcf8c05f_98)
                                                        with _roots.heap.statement_context:
                                                            value_100 = local_t2p_l2601_3d6a60b0eb_24.get()
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = _Cell(value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = local_t2p_l2596_227c040324_0.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = _Cell(value_102)
                                                            _stmt_stack[-1].append(value_103)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_104 = local_t2p_l2606_482246a2f6_93
                                                                    value_105 = _Cell(value_104)
                                                                    value_106 = local_t2p_l2607_9cdcf8c05f_98
                                                                    value_107 = _Cell(value_106)
                                                                    value_108 = _Vector([value_105, value_107], 2)
                                                                    local_t2p_l2608_4d9e846211_108 = _roots.bind(_Cell(value_108))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_110 = _roots.keep(local_t2p_l2608_4d9e846211_108)
                                                                value_111 = value_110
                                                            value_112 = _Cell(value_111)
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_101, value_103, value_112)
                                                            _stmt_stack[-1].append(value_113)
                                                value_79()
                                        _stmt_stack.append([])
                                        try:
                                            value_114 = local_t2p_l2602_68ee85f8b3_47.get()
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = local_t2p_l2603_084089738a_54
                                            value_117 = value_116 + 1.0
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8(state, value_115, value_118)
                                            local_t2p_l2603_084089738a_54 = value_119
                                        except (_Return, _Thrown) as _stmt_error:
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
                                    pass
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    except _Thrown as value_50:
                        if value_50.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l2609_de61bbf02c_119 = _roots.bind(_Cell(value_50.value))
                                _stmt_stack.append([])
                                try:
                                    value_121 = None
                                    try:
                                        try:
                                            def value_123():
                                                nonlocal local_t2p_l2600_2d595c7e9d_18
                                                _stmt_stack.append([])
                                                try:
                                                    value_124 = local_t2p_l2602_68ee85f8b3_47.get()
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_125)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_123()
                                        except _Thrown as value_122:
                                            if value_122.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l2610_fca7191765_126 = _roots.bind(_Cell(value_122.value))
                                            else:
                                                raise
                                    except BaseException as value_122:
                                        value_121 = value_122
                                    if not isinstance(value_121, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_121):
                                                pass
                                        except BaseException as value_122:
                                            value_121 = value_122
                                    if value_121 is not None:
                                        raise value_121
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l2609_de61bbf02c_119.get()
                                    _stmt_stack[-1].append(value_128)
                                    raise _Thrown("_exception_e18b50ad06c684", value_128, True)
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_129 = local_t2p_l2596_227c040324_0.get()
                _stmt_stack[-1].append(value_129)
                raise _Return(value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_weakInitialize_299631____5a13b83775 = False
def fn_t2p_rt_core_ts_weakInitialize_299631____5a13b83775(state, local_t2p_l2611_006dd8deff_0, local_t2p_l2612_d68874409b_1, local_t2p_l2613_c60f8bb757_2):
    "Generated function: fn_t2p_rt_core_ts_weakInitialize_299631____5a13b83775"
    global _linked_fn_t2p_rt_core_ts_weakInitialize_299631____5a13b83775, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakInitialize_299631____5a13b83775:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakInitialize_299631____5a13b83775 = True
    with state._heap.frame(state, (local_t2p_l2611_006dd8deff_0, local_t2p_l2612_d68874409b_1, local_t2p_l2613_c60f8bb757_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2611_006dd8deff_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: missing weak collection constructor receiver")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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
                value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d(state)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2614_64b6db43fa_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2614_64b6db43fa_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l2611_006dd8deff_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_12 = value_15
                except PortableFault as value_16:
                    value_11 = value_16
                    value_12 = None
                value_17 = local_t2p_l2613_c60f8bb757_2.get()
                if value_17:
                    value_19 = local_t2p_l2614_64b6db43fa_9
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(20, [value_20])
                    _stmt_stack[-1].append(value_21)
                    value_18 = value_21
                else:
                    value_22 = local_t2p_l2614_64b6db43fa_9
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(19, [value_23])
                    _stmt_stack[-1].append(value_24)
                    value_18 = value_24
                if value_11 is not None:
                    raise value_11
                value_12._cell(5).value = _storage._store_1ace6f09ebc9cd(value_12._cell(5).value, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2611_006dd8deff_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l2612_d68874409b_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2613_c60f8bb757_2.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_core_ts_collectionInitialize_2985_d6458cd562(state, value_26, value_28, value_30)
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

_linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_109ef43686 = False
def fn_t2p_rt_core_ts_jsContinuationFrameHas_30_109ef43686(state, local_t2p_l2657_81f0b54e1b_0, local_t2p_l2658_93bafbe743_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameHas_30_109ef43686"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_109ef43686, unit_7b3fe7ddb961, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_109ef43686:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameHas_30_109ef43686 = True
    with state._heap.frame(state, (local_t2p_l2657_81f0b54e1b_0, local_t2p_l2658_93bafbe743_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2657_81f0b54e1b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l2657_81f0b54e1b_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_frameEntries_304889____755e1b200c(state, value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = local_t2p_l2658_93bafbe743_1.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, value_10, value_12)
                    value_14 = value_13 >= 0.0
                    value_6 = value_14
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_setClear_308582____b04342e858 = False
def fn_t2p_rt_core_ts_setClear_308582____b04342e858(state, local_t2p_l2705_9b2d67f8e4_0, local_t2p_l2706_55f5b296e8_1):
    "Generated function: fn_t2p_rt_core_ts_setClear_308582____b04342e858"
    global _linked_fn_t2p_rt_core_ts_setClear_308582____b04342e858, unit_73e301235121, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setClear_308582____b04342e858:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setClear_308582____b04342e858 = True
    with state._heap.frame(state, (local_t2p_l2705_9b2d67f8e4_0, local_t2p_l2706_55f5b296e8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2705_9b2d67f8e4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("clear")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_entriesClear_303812____dfad504a93(state, value_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b = False
def fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, local_t2p_l2767_ae24c9406f_0):
    "Generated function: fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b"
    global _linked_fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b = True
    with state._heap.frame(state, (local_t2p_l2767_ae24c9406f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2767_ae24c9406f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2767_ae24c9406f_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l2768_93acb6b521_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2768_93acb6b521_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2768_93acb6b521_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 28
                            if value_13:
                                try:
                                    value_14 = local_t2p_l2768_93acb6b521_9
                                    if value_14.tag != 28:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.cells[0].get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    _roots.operands[0].append(value_17)
                                    return value_17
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
                value_18 = _Cell("t2p: invalid private for-in state")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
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

_linked_fn_t2p_rt_core_ts_viewHas_322219____087b30733b = False
def fn_t2p_rt_core_ts_viewHas_322219____087b30733b(state, local_t2p_l2832_bc805943a5_0, local_t2p_l2833_48273588a6_1, local_t2p_l2834_9e271826bf_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_viewHas_322219____087b30733b"
    global _linked_fn_t2p_rt_core_ts_viewHas_322219____087b30733b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_viewHas_322219____087b30733b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_viewHas_322219____087b30733b = True
    with state._heap.frame(state, (local_t2p_l2832_bc805943a5_0, local_t2p_l2833_48273588a6_1, local_t2p_l2834_9e271826bf_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2832_bc805943a5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l2832_bc805943a5_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                    value_13 = value_12 != 33
                    value_7 = value_13
                if value_7:
                    try:
                        value_14 = local_t2p_l2834_9e271826bf_2.get()
                        return value_14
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
                value_15 = local_t2p_l2832_bc805943a5_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 33:
                    raise PortableFault(1, None)
                value_19 = value_18.cells[0].get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2833_48273588a6_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_20, value_22)
                local_t2p_l2835_b54cb63013_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2835_b54cb63013_23
                value_26 = -(2.0)
                value_27 = value_25 == value_26
                if value_27:
                    value_29 = local_t2p_l2834_9e271826bf_2.get()
                    value_28 = value_29
                else:
                    value_30 = local_t2p_l2835_b54cb63013_23
                    value_31 = value_30 >= 0.0
                    value_28 = value_31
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

_linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71 = False
def fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71(state, local_t2p_l2844_52f5119ac8_0, local_t2p_l2845_44f7e27253_1):
    "Generated function: fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71"
    global _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71, unit_232313f05355, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71 = True
    with state._heap.frame(state, (local_t2p_l2844_52f5119ac8_0, local_t2p_l2845_44f7e27253_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2845_44f7e27253_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2846_5d05969dbe_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2846_5d05969dbe_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2844_52f5119ac8_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2846_5d05969dbe_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3(state, value_13, value_15, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631 = False
def fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631(state, local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1):
    "Generated function: fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631"
    global _linked_fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631, unit_232313f05355, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631 = True
    with state._heap.frame(state, (local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2894_69d91519a4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2895_343d458a8a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2895_343d458a8a_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2895_343d458a8a_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2895_343d458a8a_6
                    value_13 = value_12.tag
                    value_14 = value_13 != 1
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Object prototype may only be an Object or null")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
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
                value_17 = local_t2p_l2895_343d458a8a_6
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = value_21
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_22,))
                _stmt_stack[-1].append(value_23)
                local_t2p_l2896_f91db88369_23 = value_23
                _roots.scopes[-1].append(local_t2p_l2896_f91db88369_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2894_69d91519a4_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l2897_7dd120dcba_28 = value_28
                _roots.scopes[-1].append(local_t2p_l2897_7dd120dcba_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l2897_7dd120dcba_28
                value_31 = value_30.tag
                value_32 = value_31 == 0
                if value_32:
                    value_34 = local_t2p_l2896_f91db88369_23
                    value_33 = value_34
                else:
                    value_35 = local_t2p_l2896_f91db88369_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l2897_7dd120dcba_28
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_defineProperties_329974___317ed8fbb7(state, value_36, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_33 = value_39
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5 = False
def fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, local_t2p_l2911_f55669b6bb_0, local_t2p_l2912_b36d9dfdb2_1):
    "Generated function: fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5"
    global _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5 = True
    with state._heap.frame(state, (local_t2p_l2911_f55669b6bb_0, local_t2p_l2912_b36d9dfdb2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2912_b36d9dfdb2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2913_c9cf728e16_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2913_c9cf728e16_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2912_b36d9dfdb2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2914_77a2e458a7_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2914_77a2e458a7_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2913_c9cf728e16_8
                value_18 = value_17.tag
                value_19 = value_18 != 7
                if value_19:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l2913_c9cf728e16_8
                            value_21 = value_20.tag
                            value_22 = value_21 != 4
                            value_23 = value_22
                            if not value_22:
                                value_24 = local_t2p_l2914_77a2e458a7_15
                                value_25 = value_24.tag
                                value_26 = value_25 != 4
                                value_23 = value_26
                            if value_23:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_27)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_27)
                                    return value_27
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l2913_c9cf728e16_8
                            if value_28.tag != 4:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, value_30)
                            local_t2p_l2915_36d60b393e_31 = value_31
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l2914_77a2e458a7_15
                            if value_33.tag != 4:
                                raise PortableFault(1, None)
                            value_34 = value_33._read(0)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_35)
                            local_t2p_l2916_b1498708fd_36 = value_36
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l2914_77a2e458a7_15
                            if value_38.tag != 4:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            value_40 = value_39 != "length"
                            value_41 = value_40
                            if value_40:
                                value_42 = local_t2p_l2916_b1498708fd_36
                                value_43 = value_42 < 0.0
                                value_44 = value_43
                                if not value_43:
                                    value_45 = local_t2p_l2916_b1498708fd_36
                                    value_46 = local_t2p_l2915_36d60b393e_31
                                    value_47 = value_45 >= value_46
                                    value_44 = value_47
                                value_41 = value_44
                            if value_41:
                                _stmt_stack.append([])
                                try:
                                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_48)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_48)
                                    return value_48
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_49)
                            local_t2p_l2917_e0050da074_49 = value_49
                            _roots.scopes[-1].append(local_t2p_l2917_e0050da074_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l2917_e0050da074_49
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("value")
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l2914_77a2e458a7_15
                            if value_54.tag != 4:
                                raise PortableFault(1, None)
                            value_55 = value_54._read(0)
                            value_56 = value_55 == "length"
                            if value_56:
                                value_58 = local_t2p_l2915_36d60b393e_31
                                value_59 = value_58
                                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                                _stmt_stack[-1].append(value_60)
                                state._heap.poll()
                                value_57 = value_60
                            else:
                                value_61 = local_t2p_l2913_c9cf728e16_8
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l2914_77a2e458a7_15
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_57 = value_65
                            value_66 = _Cell(value_57)
                            _stmt_stack[-1].append(value_66)
                            value_67 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_52, value_53, value_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_68 = local_t2p_l2917_e0050da074_49
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("writable")
                            _stmt_stack[-1].append(value_70)
                            value_71 = False
                            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                            _stmt_stack[-1].append(value_72)
                            state._heap.poll()
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_69, value_70, value_73)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_75 = local_t2p_l2917_e0050da074_49
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("enumerable")
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l2914_77a2e458a7_15
                            if value_78.tag != 4:
                                raise PortableFault(1, None)
                            value_79 = value_78._read(0)
                            value_80 = value_79 != "length"
                            value_81 = value_80
                            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                            _stmt_stack[-1].append(value_82)
                            state._heap.poll()
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_76, value_77, value_83)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_85 = local_t2p_l2917_e0050da074_49
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell("configurable")
                            _stmt_stack[-1].append(value_87)
                            value_88 = False
                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
                            _stmt_stack[-1].append(value_89)
                            state._heap.poll()
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_90)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_92 = local_t2p_l2917_e0050da074_49
                            _roots.operands[0].append(value_92)
                            return value_92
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
                value_93 = local_t2p_l2913_c9cf728e16_8
                if value_93.tag != 7:
                    raise PortableFault(1, None)
                value_94 = value_93._read(0)
                _stmt_stack[-1].append(value_94)
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _stmt_stack[-1].append(value_95)
                value_96 = (value_95._fields[5].get() if value_95._addressed & (1 << 5) else value_95._fields[5])
                _stmt_stack[-1].append(value_96)
                value_97 = _storage._read_tag_1ace6f09ebc9cd(value_96, _roots.operands[-1])
                value_98 = value_97 == 1
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l2913_c9cf728e16_8
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l2914_77a2e458a7_15
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_73e301235121.fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1(state, value_100, value_102)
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
                value_104 = local_t2p_l2913_c9cf728e16_8
                if value_104.tag != 7:
                    raise PortableFault(1, None)
                value_105 = value_104._read(0)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l2914_77a2e458a7_15
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_106, value_108)
                local_t2p_l2918_61dee35bd0_109 = value_109
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_111)
                local_t2p_l2919_b29aa9998b_111 = value_111
                _roots.scopes[-1].append(local_t2p_l2919_b29aa9998b_111)
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l2913_c9cf728e16_8
                if value_113.tag != 7:
                    raise PortableFault(1, None)
                value_114 = value_113._read(0)
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.get()
                value_116 = (value_115._fields[5].get() if value_115._addressed & (1 << 5) else value_115._fields[5])
                value_117 = _storage._copy_1ace6f09ebc9cd(value_116, False)
                local_t2p_l2920_82316b4fda_117 = value_117
                _roots.scopes[-1].append(local_t2p_l2920_82316b4fda_117)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l2920_82316b4fda_117
                value_120 = _storage._read_tag_1ace6f09ebc9cd(value_119, _roots.operands[-1])
                value_121 = value_120 == 33
                if value_121:
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l2920_82316b4fda_117
                        if value_122.tag != 33:
                            raise PortableFault(1, None)
                        value_123 = value_122.cells[0].get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = local_t2p_l2914_77a2e458a7_15
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_124, value_126)
                        local_t2p_l2921_da523468e0_127 = value_127
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l2921_da523468e0_127
                        value_130 = -(1.0)
                        value_131 = value_129 == value_130
                        if value_131:
                            try:
                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_132)
                                return value_132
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
                        value_133 = local_t2p_l2921_da523468e0_127
                        value_134 = value_133 >= 0.0
                        if value_134:
                            _stmt_stack.append([])
                            try:
                                value_135 = local_t2p_l2919_b29aa9998b_111
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell("value")
                                _stmt_stack[-1].append(value_137)
                                value_138 = local_t2p_l2920_82316b4fda_117
                                if value_138.tag != 33:
                                    raise PortableFault(1, None)
                                value_139 = value_138.cells[0].get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = local_t2p_l2921_da523468e0_127
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb(state, value_140, value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_136, value_137, value_144)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l2919_b29aa9998b_111
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("writable")
                                _stmt_stack[-1].append(value_148)
                                value_149 = True
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_147, value_148, value_151)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_153 = local_t2p_l2919_b29aa9998b_111
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell("enumerable")
                                _stmt_stack[-1].append(value_155)
                                value_156 = True
                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_154, value_155, value_158)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_160 = local_t2p_l2919_b29aa9998b_111
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell("configurable")
                                _stmt_stack[-1].append(value_162)
                                value_163 = True
                                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_163,))
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_161, value_162, value_165)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_167 = local_t2p_l2919_b29aa9998b_111
                                _roots.operands[0].append(value_167)
                                return value_167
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
                value_168 = local_t2p_l2920_82316b4fda_117
                value_169 = _storage._read_tag_1ace6f09ebc9cd(value_168, _roots.operands[-1])
                value_170 = value_169 == 30
                value_171 = value_170
                if value_170:
                    value_172 = local_t2p_l2914_77a2e458a7_15
                    value_173 = value_172.tag
                    value_174 = value_173 == 4
                    value_171 = value_174
                if value_171:
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l2920_82316b4fda_117
                        if value_175.tag != 30:
                            raise PortableFault(1, None)
                        value_176 = value_175.cells[1].get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l2914_77a2e458a7_15
                        if value_178.tag != 4:
                            raise PortableFault(1, None)
                        value_179 = value_178._read(0)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_177, value_180)
                        local_t2p_l2922_03dfb49f2b_181 = value_181
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l2922_03dfb49f2b_181
                        value_184 = value_183 < 0.0
                        if value_184:
                            try:
                                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_185)
                                return value_185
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
                        value_186 = local_t2p_l2919_b29aa9998b_111
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell("value")
                        _stmt_stack[-1].append(value_188)
                        value_189 = local_t2p_l2920_82316b4fda_117
                        if value_189.tag != 30:
                            raise PortableFault(1, None)
                        value_190 = value_189.cells[0].get()
                        _stmt_stack[-1].append(value_190)
                        if value_190 is None:
                            raise PortableFault(1, None)
                        value_191 = value_190.get()
                        _stmt_stack[-1].append(value_191)
                        value_192 = local_t2p_l2922_03dfb49f2b_181
                        value_193 = value_192
                        if math.isnan(value_193):
                            value_193 = 0
                        elif math.isinf(value_193):
                            value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                        else:
                            value_193 = int(value_193)
                        value_194 = int(value_193) & ((1 << 64) - 1)
                        if value_194 < 0 or value_194 >= len(value_191.cells):
                            raise PortableFault(1, None)
                        value_195 = value_191.cells[value_194].get()
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(True)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_196, value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_187, value_188, value_199)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l2919_b29aa9998b_111
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell("writable")
                        _stmt_stack[-1].append(value_203)
                        value_204 = True
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_202, value_203, value_206)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_208 = local_t2p_l2919_b29aa9998b_111
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_210)
                        value_211 = True
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_211,))
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_209, value_210, value_213)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l2919_b29aa9998b_111
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell("configurable")
                        _stmt_stack[-1].append(value_217)
                        value_218 = False
                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_218,))
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_216, value_217, value_220)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_222 = local_t2p_l2919_b29aa9998b_111
                        _roots.operands[0].append(value_222)
                        return value_222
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
                value_223 = local_t2p_l2920_82316b4fda_117
                value_224 = _storage._read_tag_1ace6f09ebc9cd(value_223, _roots.operands[-1])
                value_225 = value_224 == 3
                value_226 = value_225
                if value_225:
                    value_227 = local_t2p_l2914_77a2e458a7_15
                    value_228 = value_227.tag
                    value_229 = value_228 == 4
                    value_226 = value_229
                value_230 = value_226
                if value_226:
                    value_231 = local_t2p_l2914_77a2e458a7_15
                    if value_231.tag != 4:
                        raise PortableFault(1, None)
                    value_232 = value_231._read(0)
                    value_233 = value_232 == "length"
                    value_234 = value_233
                    if not value_233:
                        value_235 = local_t2p_l2914_77a2e458a7_15
                        if value_235.tag != 4:
                            raise PortableFault(1, None)
                        value_236 = value_235._read(0)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_237)
                        value_239 = value_238 >= 0.0
                        value_240 = value_239
                        if value_239:
                            value_241 = local_t2p_l2914_77a2e458a7_15
                            if value_241.tag != 4:
                                raise PortableFault(1, None)
                            value_242 = value_241._read(0)
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_243)
                            value_245 = local_t2p_l2920_82316b4fda_117
                            if value_245.tag != 3:
                                raise PortableFault(1, None)
                            value_246 = value_245.cells[0].get()
                            _stmt_stack[-1].append(value_246)
                            if value_246 is None:
                                raise PortableFault(1, None)
                            value_247 = value_246.get()
                            _stmt_stack[-1].append(value_247)
                            value_248 = len(value_247.cells)
                            value_249 = int(value_248) & ((1 << 64) - 1)
                            value_250 = float(value_249)
                            value_251 = value_244 < value_250
                            value_240 = value_251
                        value_252 = value_240
                        if value_240:
                            value_253 = local_t2p_l2920_82316b4fda_117
                            if value_253.tag != 3:
                                raise PortableFault(1, None)
                            value_254 = value_253.cells[1].get()
                            _stmt_stack[-1].append(value_254)
                            if value_254 is None:
                                raise PortableFault(1, None)
                            value_255 = value_254.get()
                            _stmt_stack[-1].append(value_255)
                            value_256 = local_t2p_l2914_77a2e458a7_15
                            if value_256.tag != 4:
                                raise PortableFault(1, None)
                            value_257 = value_256._read(0)
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_258)
                            value_260 = value_259
                            if math.isnan(value_260):
                                value_260 = 0
                            elif math.isinf(value_260):
                                value_260 = ((1 << 64) - 1) if value_260 > 0 else 0
                            else:
                                value_260 = int(value_260)
                            value_261 = int(value_260) & ((1 << 64) - 1)
                            if value_261 < 0 or value_261 >= len(value_255.cells):
                                raise PortableFault(1, None)
                            value_262 = value_255.cells[value_261].get()
                            value_252 = value_262
                        value_234 = value_252
                    value_230 = value_234
                if value_230:
                    _stmt_stack.append([])
                    try:
                        value_263 = local_t2p_l2919_b29aa9998b_111
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell("value")
                        _stmt_stack[-1].append(value_265)
                        value_266 = local_t2p_l2914_77a2e458a7_15
                        if value_266.tag != 4:
                            raise PortableFault(1, None)
                        value_267 = value_266._read(0)
                        value_268 = value_267 == "length"
                        if value_268:
                            value_270 = local_t2p_l2920_82316b4fda_117
                            if value_270.tag != 3:
                                raise PortableFault(1, None)
                            value_271 = value_270.cells[2].get()
                            _stmt_stack[-1].append(value_271)
                            if value_271 is None:
                                raise PortableFault(1, None)
                            value_272 = value_271.get()
                            _stmt_stack[-1].append(value_272)
                            value_273 = (value_272._fields[0].get() if value_272._addressed & (1 << 0) else value_272._fields[0])
                            value_274 = value_273
                            value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_274,))
                            _stmt_stack[-1].append(value_275)
                            value_269 = value_275
                        else:
                            value_276 = local_t2p_l2920_82316b4fda_117
                            if value_276.tag != 3:
                                raise PortableFault(1, None)
                            value_277 = value_276.cells[0].get()
                            _stmt_stack[-1].append(value_277)
                            if value_277 is None:
                                raise PortableFault(1, None)
                            value_278 = value_277.get()
                            _stmt_stack[-1].append(value_278)
                            value_279 = local_t2p_l2914_77a2e458a7_15
                            if value_279.tag != 4:
                                raise PortableFault(1, None)
                            value_280 = value_279._read(0)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_281)
                            value_283 = value_282
                            if math.isnan(value_283):
                                value_283 = 0
                            elif math.isinf(value_283):
                                value_283 = ((1 << 64) - 1) if value_283 > 0 else 0
                            else:
                                value_283 = int(value_283)
                            value_284 = int(value_283) & ((1 << 64) - 1)
                            if value_284 < 0 or value_284 >= len(value_278.cells):
                                raise PortableFault(1, None)
                            value_285 = value_278.cells[value_284].get()
                            _stmt_stack[-1].append(value_285)
                            value_269 = value_285
                        value_286 = _Cell(value_269)
                        _stmt_stack[-1].append(value_286)
                        value_287 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_264, value_265, value_286)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l2919_b29aa9998b_111
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("writable")
                        _stmt_stack[-1].append(value_290)
                        value_291 = local_t2p_l2914_77a2e458a7_15
                        if value_291.tag != 4:
                            raise PortableFault(1, None)
                        value_292 = value_291._read(0)
                        value_293 = value_292 == "length"
                        if value_293:
                            value_295 = local_t2p_l2920_82316b4fda_117
                            if value_295.tag != 3:
                                raise PortableFault(1, None)
                            value_296 = value_295.cells[2].get()
                            _stmt_stack[-1].append(value_296)
                            if value_296 is None:
                                raise PortableFault(1, None)
                            value_297 = value_296.get()
                            _stmt_stack[-1].append(value_297)
                            value_298 = (value_297._fields[4].get() if value_297._addressed & (1 << 4) else value_297._fields[4])
                            value_294 = value_298
                        else:
                            value_299 = local_t2p_l2920_82316b4fda_117
                            if value_299.tag != 3:
                                raise PortableFault(1, None)
                            value_300 = value_299.cells[2].get()
                            _stmt_stack[-1].append(value_300)
                            if value_300 is None:
                                raise PortableFault(1, None)
                            value_301 = value_300.get()
                            _stmt_stack[-1].append(value_301)
                            value_302 = (value_301._fields[2].get() if value_301._addressed & (1 << 2) else value_301._fields[2])
                            value_303 = not (value_302)
                            value_294 = value_303
                        value_304 = value_294
                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_304,))
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_289, value_290, value_306)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_308 = local_t2p_l2919_b29aa9998b_111
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_310)
                        value_311 = local_t2p_l2914_77a2e458a7_15
                        if value_311.tag != 4:
                            raise PortableFault(1, None)
                        value_312 = value_311._read(0)
                        value_313 = value_312 != "length"
                        value_314 = value_313
                        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_314,))
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_309, value_310, value_316)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_318 = local_t2p_l2919_b29aa9998b_111
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell("configurable")
                        _stmt_stack[-1].append(value_320)
                        value_321 = local_t2p_l2914_77a2e458a7_15
                        if value_321.tag != 4:
                            raise PortableFault(1, None)
                        value_322 = value_321._read(0)
                        value_323 = value_322 != "length"
                        value_324 = value_323
                        if value_323:
                            value_325 = local_t2p_l2920_82316b4fda_117
                            if value_325.tag != 3:
                                raise PortableFault(1, None)
                            value_326 = value_325.cells[2].get()
                            _stmt_stack[-1].append(value_326)
                            if value_326 is None:
                                raise PortableFault(1, None)
                            value_327 = value_326.get()
                            _stmt_stack[-1].append(value_327)
                            value_328 = (value_327._fields[3].get() if value_327._addressed & (1 << 3) else value_327._fields[3])
                            value_329 = not (value_328)
                            value_324 = value_329
                        value_330 = value_324
                        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_330,))
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_319, value_320, value_332)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_334 = local_t2p_l2919_b29aa9998b_111
                        _roots.operands[0].append(value_334)
                        return value_334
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
                value_335 = local_t2p_l2918_61dee35bd0_109
                value_336 = value_335 < 0.0
                if value_336:
                    try:
                        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_337)
                        return value_337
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
                value_338 = local_t2p_l2913_c9cf728e16_8
                if value_338.tag != 7:
                    raise PortableFault(1, None)
                value_339 = value_338._read(0)
                if value_339 is None:
                    raise PortableFault(1, None)
                value_340 = value_339.get()
                value_341 = (value_340._fields[3].get() if value_340._addressed & (1 << 3) else value_340._fields[3])
                if value_341 is None:
                    raise PortableFault(1, None)
                value_342 = value_341.get()
                value_343 = local_t2p_l2918_61dee35bd0_109
                value_344 = value_343
                if math.isnan(value_344):
                    value_344 = 0
                elif math.isinf(value_344):
                    value_344 = ((1 << 64) - 1) if value_344 > 0 else 0
                else:
                    value_344 = int(value_344)
                value_345 = int(value_344) & ((1 << 64) - 1)
                if value_345 < 0 or value_345 >= len(value_342.cells):
                    raise PortableFault(1, None)
                value_346 = value_342.cells[value_345].get()
                local_t2p_l2923_ad271c2979_346 = value_346
                _roots.scopes[-1].append(local_t2p_l2923_ad271c2979_346)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_348 = local_t2p_l2913_c9cf728e16_8
                if value_348.tag != 7:
                    raise PortableFault(1, None)
                value_349 = value_348._read(0)
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = local_t2p_l2923_ad271c2979_346
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_materializeGlobalProperty_8732d4d5f1(state, value_350, value_352)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_354 = local_t2p_l2923_ad271c2979_346
                if value_354 is None:
                    raise PortableFault(1, None)
                value_355 = value_354.get()
                _stmt_stack[-1].append(value_355)
                value_356 = (value_355._fields[8].get() if value_355._addressed & (1 << 8) else value_355._fields[8])
                value_357 = value_356 != ""
                if value_357:
                    _stmt_stack.append([])
                    try:
                        value_358 = local_t2p_l2923_ad271c2979_346
                        if value_358 is None:
                            raise PortableFault(1, None)
                        value_359 = value_358.get()
                        _stmt_stack[-1].append(value_359)
                        value_360 = (value_359._fields[8].get() if value_359._addressed & (1 << 8) else value_359._fields[8])
                        value_361 = value_360 + " needs its original builtin descriptor protocol"
                        value_362 = "t2p: " + value_361
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_363)
                        _stmt_stack[-1].append(value_364)
                        _roots.operands[0].append(value_364)
                        return value_364
                    except (_Return, _Thrown) as _stmt_error:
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
                value_365 = local_t2p_l2923_ad271c2979_346
                if value_365 is None:
                    raise PortableFault(1, None)
                value_366 = value_365.get()
                _stmt_stack[-1].append(value_366)
                value_367 = (value_366._fields[4].get() if value_366._addressed & (1 << 4) else value_366._fields[4])
                if value_367:
                    _stmt_stack.append([])
                    try:
                        value_368 = local_t2p_l2919_b29aa9998b_111
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell("get")
                        _stmt_stack[-1].append(value_370)
                        value_371 = local_t2p_l2923_ad271c2979_346
                        if value_371 is None:
                            raise PortableFault(1, None)
                        value_372 = value_371.get()
                        _stmt_stack[-1].append(value_372)
                        value_373 = (value_372._fields[2].get() if value_372._addressed & (1 << 2) else value_372._fields[2])
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_369, value_370, value_374)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_376 = local_t2p_l2919_b29aa9998b_111
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell("set")
                        _stmt_stack[-1].append(value_378)
                        value_379 = local_t2p_l2923_ad271c2979_346
                        if value_379 is None:
                            raise PortableFault(1, None)
                        value_380 = value_379.get()
                        _stmt_stack[-1].append(value_380)
                        value_381 = (value_380._fields[3].get() if value_380._addressed & (1 << 3) else value_380._fields[3])
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell(value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_377, value_378, value_382)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_384 = local_t2p_l2919_b29aa9998b_111
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = _Cell("value")
                        _stmt_stack[-1].append(value_386)
                        value_387 = local_t2p_l2913_c9cf728e16_8
                        if value_387.tag != 7:
                            raise PortableFault(1, None)
                        value_388 = value_387._read(0)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = local_t2p_l2923_ad271c2979_346
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5(state, value_389, value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_385, value_386, value_393)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_395 = local_t2p_l2919_b29aa9998b_111
                        value_396 = _Cell(value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell("writable")
                        _stmt_stack[-1].append(value_397)
                        value_398 = local_t2p_l2923_ad271c2979_346
                        if value_398 is None:
                            raise PortableFault(1, None)
                        value_399 = value_398.get()
                        _stmt_stack[-1].append(value_399)
                        value_400 = (value_399._fields[6].get() if value_399._addressed & (1 << 6) else value_399._fields[6])
                        value_401 = value_400
                        value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_401,))
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_396, value_397, value_403)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_405 = local_t2p_l2919_b29aa9998b_111
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell("enumerable")
                _stmt_stack[-1].append(value_407)
                value_408 = local_t2p_l2923_ad271c2979_346
                if value_408 is None:
                    raise PortableFault(1, None)
                value_409 = value_408.get()
                _stmt_stack[-1].append(value_409)
                value_410 = (value_409._fields[5].get() if value_409._addressed & (1 << 5) else value_409._fields[5])
                value_411 = value_410
                value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_411,))
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_406, value_407, value_413)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_415 = local_t2p_l2919_b29aa9998b_111
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell("configurable")
                _stmt_stack[-1].append(value_417)
                value_418 = local_t2p_l2923_ad271c2979_346
                if value_418 is None:
                    raise PortableFault(1, None)
                value_419 = value_418.get()
                _stmt_stack[-1].append(value_419)
                value_420 = (value_419._fields[7].get() if value_419._addressed & (1 << 7) else value_419._fields[7])
                value_421 = value_420
                value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_421,))
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_416, value_417, value_423)
            except (_Return, _Thrown) as _stmt_error:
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
                value_425 = local_t2p_l2919_b29aa9998b_111
                _roots.operands[0].append(value_425)
                return value_425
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

_linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6 = False
def fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6(state, local_t2p_l2981_b24843ea65_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6"
    global _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6 = True
    with state._heap.frame(state, (local_t2p_l2981_b24843ea65_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2981_b24843ea65_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    try:
                        return True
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
                value_5 = local_t2p_l2981_b24843ea65_0.get()
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                local_t2p_l2982_bd5ce9c8b0_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2982_bd5ce9c8b0_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2982_bd5ce9c8b0_9
                value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                value_13 = value_12 == 1
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2981_b24843ea65_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2(state, value_15)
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
                value_17 = local_t2p_l2982_bd5ce9c8b0_9
                value_18 = _storage._read_tag_1ace6f09ebc9cd(value_17, _roots.operands[-1])
                value_19 = value_18 == 16
                if value_19:
                    try:
                        return False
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
                value_20 = local_t2p_l2982_bd5ce9c8b0_9
                value_21 = _storage._read_tag_1ace6f09ebc9cd(value_20, _roots.operands[-1])
                value_22 = value_21 == 35
                if value_22:
                    try:
                        return False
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
                value_23 = local_t2p_l2982_bd5ce9c8b0_9
                value_24 = _storage._read_tag_1ace6f09ebc9cd(value_23, _roots.operands[-1])
                value_25 = value_24 == 36
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("t2p: Window named-property integrity needs its document protocol")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_26)
                        _stmt_stack[-1].append(value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return False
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
                value_28 = local_t2p_l2982_bd5ce9c8b0_9
                value_29 = _storage._read_tag_1ace6f09ebc9cd(value_28, _roots.operands[-1])
                value_30 = value_29 == 32
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = _Cell("t2p: preventing extensions needs the original native host-object protocol")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_31)
                        _stmt_stack[-1].append(value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return False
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
                value_33 = local_t2p_l2982_bd5ce9c8b0_9
                value_34 = _storage._read_tag_1ace6f09ebc9cd(value_33, _roots.operands[-1])
                value_35 = value_34 == 33
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = _Cell("t2p: preventing extensions of a byte view is not translated yet")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_36)
                        _stmt_stack[-1].append(value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return False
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
                value_38 = None
                try:
                    value_40 = local_t2p_l2981_b24843ea65_0.get()
                    if value_40.tag != 7:
                        raise PortableFault(1, None)
                    value_41 = value_40._read(0)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    value_39 = value_42
                except PortableFault as value_43:
                    value_38 = value_43
                    value_39 = None
                if value_38 is not None:
                    raise value_38
                value_39._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return True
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

_linked_fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a = False
def fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a(state, local_t2p_l3072_0e774b8190_0, local_t2p_l3073_c6859974d5_1, local_t2p_l3074_088d5522ce_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a"
    global _linked_fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a = True
    with state._heap.frame(state, (local_t2p_l3072_0e774b8190_0, local_t2p_l3073_c6859974d5_1, local_t2p_l3074_088d5522ce_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3072_0e774b8190_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 0
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l3072_0e774b8190_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = value_8.tag
                    value_10 = value_9 != 1
                    value_7 = value_10
                if value_7:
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
                value_11 = local_t2p_l3072_0e774b8190_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3073_c6859974d5_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3074_088d5522ce_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c(state, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9 = False
def fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9(state, local_t2p_l3096_f84b64351e_0, local_t2p_l3097_bc729bb12d_1):
    "Generated function: fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9"
    global _linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9 = True
    with state._heap.frame(state, (local_t2p_l3096_f84b64351e_0, local_t2p_l3097_bc729bb12d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l3096_f84b64351e_0.get()
                local_t2p_l3098_e963d931f1_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_5:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_6 = local_t2p_l3098_e963d931f1_3.get()
                                    _stmt_stack[-1].append(value_6)
                                    if value_6 is None:
                                        raise PortableFault(1, None)
                                    value_7 = value_6.get()
                                    _stmt_stack[-1].append(value_7)
                                    value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = _storage._read_tag_1ace6f09ebc9cd(value_8, _roots.operands[-1])
                                    value_10 = value_9 == 1
                                    if value_10:
                                        def value_11():
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_12)
                                                state._heap.poll()
                                                raise _Return(value_12)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_11()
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
                                    value_13 = local_t2p_l3098_e963d931f1_3.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = local_t2p_l3097_bc729bb12d_1.get()
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_14, value_16)
                                    local_t2p_l3099_6e934119fd_17 = value_17
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_19 = local_t2p_l3099_6e934119fd_17
                                    value_20 = value_19 >= 0.0
                                    if value_20:
                                        def value_21():
                                            nonlocal local_t2p_l3099_6e934119fd_17
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_22 = local_t2p_l3098_e963d931f1_3.get()
                                                    if value_22 is None:
                                                        raise PortableFault(1, None)
                                                    value_23 = value_22.get()
                                                    value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                                    if value_24 is None:
                                                        raise PortableFault(1, None)
                                                    value_25 = value_24.get()
                                                    value_26 = local_t2p_l3099_6e934119fd_17
                                                    value_27 = value_26
                                                    if math.isnan(value_27):
                                                        value_27 = 0
                                                    elif math.isinf(value_27):
                                                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                                    else:
                                                        value_27 = int(value_27)
                                                    value_28 = int(value_27) & ((1 << 64) - 1)
                                                    if value_28 < 0 or value_28 >= len(value_25.cells):
                                                        raise PortableFault(1, None)
                                                    value_29 = value_25.cells[value_28].get()
                                                    local_t2p_l3100_8d32b6bfb6_29 = value_29
                                                    _roots.scopes[-1].append(local_t2p_l3100_8d32b6bfb6_29)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_31 = local_t2p_l3100_8d32b6bfb6_29
                                                    if value_31 is None:
                                                        raise PortableFault(1, None)
                                                    value_32 = value_31.get()
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                                                    value_34 = value_33
                                                    if not value_33:
                                                        value_35 = local_t2p_l3100_8d32b6bfb6_29
                                                        if value_35 is None:
                                                            raise PortableFault(1, None)
                                                        value_36 = value_35.get()
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = (value_36._fields[8].get() if value_36._addressed & (1 << 8) else value_36._fields[8])
                                                        value_38 = value_37 != ""
                                                        value_34 = value_38
                                                    if value_34:
                                                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_40)
                                                        state._heap.poll()
                                                        value_39 = value_40
                                                    else:
                                                        value_41 = local_t2p_l3100_8d32b6bfb6_29
                                                        if value_41 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_41.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                                        _stmt_stack[-1].append(value_43)
                                                        value_39 = value_43
                                                    raise _Return(value_39)
                                        value_21()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l3098_e963d931f1_3.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l3101_d0e9644744_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l3101_d0e9644744_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l3101_d0e9644744_46
                                    value_49 = value_48.tag
                                    value_50 = value_49 != 7
                                    if value_50:
                                        def value_51():
                                            nonlocal local_t2p_l3099_6e934119fd_17
                                            _stmt_stack.append([])
                                            try:
                                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_52)
                                                state._heap.poll()
                                                raise _Return(value_52)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_51()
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
                                    value_53 = local_t2p_l3101_d0e9644744_46
                                    if value_53.tag != 7:
                                        raise PortableFault(1, None)
                                    value_54 = value_53._read(0)
                                    local_t2p_l3098_e963d931f1_3.value = value_54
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
                            pass
                        except _Continue:
                            continue
                        except _Break:
                            break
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

_linked_fn_t2p_rt_core_ts_jsUpdateKey_355515____af8472c8fc = False
def fn_t2p_rt_core_ts_jsUpdateKey_355515____af8472c8fc(state, local_t2p_l3106_0b7e172603_0, local_t2p_l3107_3d5b985799_1, local_t2p_l3108_67448000dc_2, local_t2p_l3109_29bdcc360c_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsUpdateKey_355515____af8472c8fc"
    global _linked_fn_t2p_rt_core_ts_jsUpdateKey_355515____af8472c8fc, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsUpdateKey_355515____af8472c8fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsUpdateKey_355515____af8472c8fc = True
    with state._heap.frame(state, (local_t2p_l3106_0b7e172603_0, local_t2p_l3107_3d5b985799_1, local_t2p_l3108_67448000dc_2, local_t2p_l3109_29bdcc360c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3106_0b7e172603_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3107_3d5b985799_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3108_67448000dc_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3109_29bdcc360c_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsUpdateKeyMode_355688____df064adbd0(state, value_6, value_8, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa = False
def fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa(state, local_t2p_l3158_8691571d4f_0, local_t2p_l3159_1899719eaf_1):
    "Generated function: fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa"
    global _linked_fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa = True
    with state._heap.frame(state, (local_t2p_l3158_8691571d4f_0, local_t2p_l3159_1899719eaf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l3160_2ef7bd4e38_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l3160_2ef7bd4e38_3)
                    value_6 = value_5
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3161_8ef69239fd_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3159_1899719eaf_1.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 1.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l3159_1899719eaf_1.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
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
                    value_21 = value_18.cells[value_20].get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = value_21.tag
                    value_23 = value_22 == 3
                    value_16 = value_23
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l3159_1899719eaf_1.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = 0.0
                        if math.isnan(value_26):
                            value_26 = 0
                        elif math.isinf(value_26):
                            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                        else:
                            value_26 = int(value_26)
                        value_27 = int(value_26) & ((1 << 64) - 1)
                        if value_27 < 0 or value_27 >= len(value_25.cells):
                            raise PortableFault(1, None)
                        value_28 = value_25.cells[value_27].get()
                        _stmt_stack[-1].append(value_28)
                        if value_28.tag != 3:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = fn_t2p_rt_core_ts_jsArrayHoles_63618____401319a026(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l3161_8ef69239fd_8.value = value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = _Vector([], 0)
                                    local_t2p_l3162_cce26b36bb_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l3162_cce26b36bb_32)
                                value_35 = value_34
                            local_t2p_l3163_557b80c921_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3164_ac9d3cfd14_36 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_38 = local_t2p_l3164_ac9d3cfd14_36
                                        value_39 = local_t2p_l3159_1899719eaf_1.get()
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_41 = len(value_40.cells)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        value_43 = float(value_42)
                                        value_44 = value_38 < value_43
                                        value_45 = value_44
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_45:
                                        break
                                    try:
                                        def value_46():
                                            nonlocal local_t2p_l3164_ac9d3cfd14_36
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l3163_557b80c921_35.get()
                                                _stmt_stack[-1].append(value_47)
                                                if value_47 is None:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47.get()
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l3159_1899719eaf_1.get()
                                                _stmt_stack[-1].append(value_49)
                                                if value_49 is None:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49.get()
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l3164_ac9d3cfd14_36
                                                value_52 = value_51
                                                if math.isnan(value_52):
                                                    value_52 = 0
                                                elif math.isinf(value_52):
                                                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                                else:
                                                    value_52 = int(value_52)
                                                value_53 = int(value_52) & ((1 << 64) - 1)
                                                if value_53 < 0 or value_53 >= len(value_50.cells):
                                                    raise PortableFault(1, None)
                                                value_54 = value_50.cells[value_53].get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = value_48.capacity
                                                try:
                                                    value_48.cells.append(_Cell(value_54))
                                                    value_56 = len(value_48.cells)
                                                    value_48.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                                    if value_48.capacity != value_55:
                                                        value_48.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_46()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_57():
                                            nonlocal local_t2p_l3164_ac9d3cfd14_36
                                            try:
                                                value_58 = local_t2p_l3164_ac9d3cfd14_36
                                                value_59 = value_58 + 1.0
                                                local_t2p_l3164_ac9d3cfd14_36 = value_59
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_57()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l3163_557b80c921_35.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l3161_8ef69239fd_8.value = value_62
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l3158_8691571d4f_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = value_63.tag
                value_65 = value_64 == 7
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l3161_8ef69239fd_8.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = value_67.tag
                    value_69 = value_68 == 7
                    value_66 = value_69
                if value_66:
                    try:
                        value_70 = None
                        try:
                            value_72 = local_t2p_l3158_8691571d4f_0.get()
                            if value_72.tag != 7:
                                raise PortableFault(1, None)
                            value_73 = value_72._read(0)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_71 = value_74
                        except PortableFault as value_75:
                            value_70 = value_75
                            value_71 = None
                        value_76 = local_t2p_l3161_8ef69239fd_8.get()
                        if value_76.tag != 7:
                            raise PortableFault(1, None)
                        value_77 = value_76._read(0)
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = (value_78._fields[5].get() if value_78._addressed & (1 << 5) else value_78._fields[5])
                        value_80 = _storage._copy_1ace6f09ebc9cd(value_79, False)
                        if value_70 is not None:
                            raise value_70
                        value_71._cell(5).value = _storage._store_1ace6f09ebc9cd(value_71._cell(5).value, value_80)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_81 = local_t2p_l3158_8691571d4f_0.get()
                        _roots.operands[0].append(value_81)
                        return value_81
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
                value_82 = local_t2p_l3161_8ef69239fd_8.get()
                _roots.operands[0].append(value_82)
                return value_82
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

_linked_fn_t2p_rt_core_ts_power_382289____5def2a0508 = False
def fn_t2p_rt_core_ts_power_382289____5def2a0508(state, local_t2p_l3371_166bbca1dc_0, local_t2p_l3372_531656af22_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_power_382289____5def2a0508"
    global _linked_fn_t2p_rt_core_ts_power_382289____5def2a0508, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_power_382289____5def2a0508:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_power_382289____5def2a0508 = True
    with state._heap.frame(state, (local_t2p_l3371_166bbca1dc_0, local_t2p_l3372_531656af22_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3372_531656af22_1.get()
                value_4 = local_t2p_l3372_531656af22_1.get()
                value_5 = value_3 != value_4
                if value_5:
                    try:
                        value_6 = local_t2p_l3372_531656af22_1.get()
                        return value_6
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
                value_7 = local_t2p_l3372_531656af22_1.get()
                value_8 = value_7 == 0.0
                if value_8:
                    try:
                        return 1.0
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
                value_9 = local_t2p_l3371_166bbca1dc_0.get()
                value_10 = local_t2p_l3371_166bbca1dc_0.get()
                value_11 = value_9 != value_10
                if value_11:
                    try:
                        value_12 = local_t2p_l3371_166bbca1dc_0.get()
                        return value_12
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
                value_13 = local_t2p_l3371_166bbca1dc_0.get()
                value_14 = value_13 < 0.0
                if value_14:
                    value_16 = local_t2p_l3371_166bbca1dc_0.get()
                    value_17 = -(value_16)
                    value_15 = value_17
                else:
                    value_18 = local_t2p_l3371_166bbca1dc_0.get()
                    value_15 = value_18
                local_t2p_l3373_b24b03fb94_18 = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                if 0.0 == 0.0:
                    value_20 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_20 = 1.0 / 0.0
                local_t2p_l3374_81d8bdd079_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3372_531656af22_1.get()
                value_23 = local_t2p_l3374_81d8bdd079_20
                value_24 = value_22 == value_23
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l3372_531656af22_1.get()
                    value_27 = local_t2p_l3374_81d8bdd079_20
                    value_28 = -(value_27)
                    value_29 = value_26 == value_28
                    value_25 = value_29
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l3373_b24b03fb94_18
                        value_31 = value_30 == 1.0
                        if value_31:
                            if 0.0 == 0.0:
                                value_33 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                            else:
                                value_33 = 0.0 / 0.0
                            value_32 = value_33
                        else:
                            value_34 = local_t2p_l3373_b24b03fb94_18
                            value_35 = value_34 > 1.0
                            value_36 = local_t2p_l3372_531656af22_1.get()
                            value_37 = value_36 > 0.0
                            value_38 = value_35 == value_37
                            if value_38:
                                value_40 = local_t2p_l3374_81d8bdd079_20
                                value_39 = value_40
                            else:
                                value_39 = 0.0
                            value_32 = value_39
                        return value_32
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l3372_531656af22_1.get()
                if 1.0 == 0.0:
                    value_42 = float('nan')
                else:
                    try:
                        value_42 = math.fmod(value_41, 1.0)
                    except ValueError:
                        value_42 = float('nan')
                value_43 = value_42 == 0.0
                local_t2p_l3375_6890180c13_43 = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_45 = local_t2p_l3371_166bbca1dc_0.get()
                value_46 = value_45 < 0.0
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l3371_166bbca1dc_0.get()
                    value_49 = value_48 == 0.0
                    value_50 = value_49
                    if value_49:
                        value_51 = local_t2p_l3371_166bbca1dc_0.get()
                        if value_51 == 0.0:
                            value_52 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_51))
                        else:
                            value_52 = 1.0 / value_51
                        value_53 = value_52 < 0.0
                        value_50 = value_53
                    value_47 = value_50
                local_t2p_l3376_4739abbcce_53 = value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_55 = local_t2p_l3376_4739abbcce_53
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l3375_6890180c13_43
                    value_56 = value_57
                value_58 = value_56
                if value_56:
                    value_59 = local_t2p_l3372_531656af22_1.get()
                    if 2.0 == 0.0:
                        value_60 = float('nan')
                    else:
                        try:
                            value_60 = math.fmod(value_59, 2.0)
                        except ValueError:
                            value_60 = float('nan')
                    value_61 = value_60 != 0.0
                    value_58 = value_61
                local_t2p_l3377_341d354dee_61 = value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3378_58aed99cc7_62 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l3373_b24b03fb94_18
                value_65 = value_64 == 0.0
                value_66 = value_65
                if not value_65:
                    value_67 = local_t2p_l3373_b24b03fb94_18
                    value_68 = local_t2p_l3374_81d8bdd079_20
                    value_69 = value_67 == value_68
                    value_66 = value_69
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l3373_b24b03fb94_18
                        value_71 = local_t2p_l3374_81d8bdd079_20
                        value_72 = value_70 == value_71
                        value_73 = local_t2p_l3372_531656af22_1.get()
                        value_74 = value_73 > 0.0
                        value_75 = value_72 == value_74
                        if value_75:
                            value_77 = local_t2p_l3374_81d8bdd079_20
                            value_76 = value_77
                        else:
                            value_76 = 0.0
                        local_t2p_l3378_58aed99cc7_62 = value_76
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = local_t2p_l3376_4739abbcce_53
                        value_79 = value_78
                        if value_78:
                            value_80 = local_t2p_l3375_6890180c13_43
                            value_81 = not (value_80)
                            value_79 = value_81
                        if value_79:
                            try:
                                if 0.0 == 0.0:
                                    value_82 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                else:
                                    value_82 = 0.0 / 0.0
                                return value_82
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l3373_b24b03fb94_18
                                value_84 = value_83 != 1.0
                                if value_84:
                                    with _roots.heap.statement_context:
                                        value_85 = local_t2p_l3373_b24b03fb94_18
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = local_t2p_l3372_531656af22_1.get()
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_positivePower_380687____dba622bc98(state, value_86, value_88)
                                        local_t2p_l3378_58aed99cc7_62 = value_89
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l3377_341d354dee_61
                if value_90:
                    value_92 = local_t2p_l3378_58aed99cc7_62
                    value_93 = -(value_92)
                    value_91 = value_93
                else:
                    value_94 = local_t2p_l3378_58aed99cc7_62
                    value_91 = value_94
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

_linked_fn_t2p_rt_core_ts_jsParseIntFunction_389539_45e39fdf7f = False
def fn_t2p_rt_core_ts_jsParseIntFunction_389539_45e39fdf7f(state):
    "Generated function: fn_t2p_rt_core_ts_jsParseIntFunction_389539_45e39fdf7f"
    global _linked_fn_t2p_rt_core_ts_jsParseIntFunction_389539_45e39fdf7f, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsParseIntFunction_389539_45e39fdf7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsParseIntFunction_389539_45e39fdf7f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_parseIntCache_15162____146fa10710.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("parseInt")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(2.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_de618a50001c.fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_parseIntCall_388864____26a6538290), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_parseIntCache_15162____146fa10710.value = value_9
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_core_ts_parseIntCache_15162____146fa10710.get()
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_core_ts_jsNumberGlobal_390700____9dc7c7d6b6 = False
def fn_t2p_rt_core_ts_jsNumberGlobal_390700____9dc7c7d6b6(state):
    "Generated function: fn_t2p_rt_core_ts_jsNumberGlobal_390700____9dc7c7d6b6"
    global _linked_fn_t2p_rt_core_ts_jsNumberGlobal_390700____9dc7c7d6b6, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNumberGlobal_390700____9dc7c7d6b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNumberGlobal_390700____9dc7c7d6b6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_numberGlobalCache_14996___f202fdcc17.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                            _stmt_stack[-1].append(value_4)
                            value_5 = value_4
                            _stmt_stack[-1].append(value_5)
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("Number")
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            def value_12():
                                def invoke(argument0, argument1):
                                    return unit_ac73ed8aef22.fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_12()
                                return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_numberConstruct_390416____0c6211cd0f), (state, ))
                            value_13 = _roots.keep(value_12())
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_8, value_11, value_14, value_15])
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_7, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l3439_52c1a563ac_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l3439_52c1a563ac_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l3439_52c1a563ac_20
                            if value_22.tag != 7:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("Number")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l3439_52c1a563ac_20
                            value_29 = value_28.tag
                            value_30 = value_29 == 7
                            if value_30:
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l3439_52c1a563ac_20
                                    if value_31.tag != 7:
                                        raise PortableFault(1, None)
                                    value_32 = value_31._read(0)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell("parseInt")
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = fn_t2p_rt_core_ts_jsParseIntFunction_389539_45e39fdf7f(state)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(True)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(True)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_33, value_34, value_36, value_37, value_38, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l3439_52c1a563ac_20
                                    if value_41.tag != 7:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("parseFloat")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsParseFloatFunction_3897_6a21646db4(state)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(True)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(True)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_43, value_44, value_46, value_47, value_48, value_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l3439_52c1a563ac_20
                                    if value_51.tag != 7:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._read(0)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("isInteger")
                                    _stmt_stack[-1].append(value_54)
                                    def value_55():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_55()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_385317____a683bbf19a), (state, ))
                                    value_56 = _roots.keep(value_55())
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_53, value_54, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l3439_52c1a563ac_20
                                    if value_59.tag != 7:
                                        raise PortableFault(1, None)
                                    value_60 = value_59._read(0)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("isSafeInteger")
                                    _stmt_stack[-1].append(value_62)
                                    def value_63():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_63()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_numberIsSafeInteger_38777_414fe18c65), (state, ))
                                    value_64 = _roots.keep(value_63())
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_61, value_62, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l3439_52c1a563ac_20
                                    if value_67.tag != 7:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("isFinite")
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_numberIsFinite_388043____881c3a8aa4), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_69, value_70, value_73)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l3439_52c1a563ac_20
                                    if value_75.tag != 7:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("isNaN")
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numberIsNaN_388224____d8d5ce3ad5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numberIsNaN_388224____d8d5ce3ad5, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numberIsNaN_388224____d8d5ce3ad5), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_77, value_78, value_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l3439_52c1a563ac_20
                                    if value_83.tag != 7:
                                        raise PortableFault(1, None)
                                    value_84 = value_83._read(0)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("MAX_SAFE_INTEGER")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = 9007199254740991.0
                                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(False)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(False)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_85, value_86, value_89, value_90, value_91, value_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l3439_52c1a563ac_20
                                    if value_94.tag != 7:
                                        raise PortableFault(1, None)
                                    value_95 = value_94._read(0)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("MIN_SAFE_INTEGER")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = -(9007199254740991.0)
                                    value_99 = value_98
                                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(False)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(False)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(False)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_96, value_97, value_101, value_102, value_103, value_104)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l3439_52c1a563ac_20
                                    if value_106.tag != 7:
                                        raise PortableFault(1, None)
                                    value_107 = value_106._read(0)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell("EPSILON")
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = 2.220446049250313e-16
                                    value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(False)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(False)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(False)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_108, value_109, value_112, value_113, value_114, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l3439_52c1a563ac_20
                                    if value_117.tag != 7:
                                        raise PortableFault(1, None)
                                    value_118 = value_117._read(0)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("POSITIVE_INFINITY")
                                    _stmt_stack[-1].append(value_120)
                                    if 0.0 == 0.0:
                                        value_121 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_121 = 1.0 / 0.0
                                    value_122 = value_121
                                    value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_122,))
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(False)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(False)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_119, value_120, value_124, value_125, value_126, value_127)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_129 = local_t2p_l3439_52c1a563ac_20
                                    if value_129.tag != 7:
                                        raise PortableFault(1, None)
                                    value_130 = value_129._read(0)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("NEGATIVE_INFINITY")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = -(1.0)
                                    if 0.0 == 0.0:
                                        value_134 = float('nan') if value_133 == 0.0 or math.isnan(value_133) else math.copysign(float('inf'), value_133 * math.copysign(1.0, 0.0))
                                    else:
                                        value_134 = value_133 / 0.0
                                    value_135 = value_134
                                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(False)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(False)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(False)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_131, value_132, value_137, value_138, value_139, value_140)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l3439_52c1a563ac_20
                                    if value_142.tag != 7:
                                        raise PortableFault(1, None)
                                    value_143 = value_142._read(0)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell("NaN")
                                    _stmt_stack[-1].append(value_145)
                                    if 0.0 == 0.0:
                                        value_146 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_146 = 0.0 / 0.0
                                    value_147 = value_146
                                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(False)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(False)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(False)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_144, value_145, value_149, value_150, value_151, value_152)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_154 = local_t2p_l3439_52c1a563ac_20
                                    if value_154.tag != 7:
                                        raise PortableFault(1, None)
                                    value_155 = value_154._read(0)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(False)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(False)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(False)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_156, value_157, value_161, value_162, value_163, value_164)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_166 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.get()
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = local_t2p_l3439_52c1a563ac_20
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(False)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(True)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(True)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_167, value_168, value_170, value_171, value_172, value_173)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_175 = local_t2p_l3439_52c1a563ac_20
                            value_176 = value_175.tag
                            value_177 = value_176 == 7
                            if value_177:
                                _stmt_stack.append([])
                                try:
                                    value_178 = local_t2p_l3439_52c1a563ac_20
                                    if value_178.tag != 7:
                                        raise PortableFault(1, None)
                                    value_179 = value_178._read(0)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell("Number")
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_180, value_181)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_183 = local_t2p_l3439_52c1a563ac_20
                            state.global_t2p_rt_core_ts_numberGlobalCache_14996___f202fdcc17.value = value_183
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
                value_184 = state.global_t2p_rt_core_ts_numberGlobalCache_14996___f202fdcc17.get()
                _roots.operands[0].append(value_184)
                return value_184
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

_linked_fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d = False
def fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d"
    global _linked_fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d = True
    with state._heap.frame(state, (local_t2p_l3494_afe5863b8a_0, local_t2p_l3495_dbe1d9045a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3494_afe5863b8a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_destructureState_397832___f097802045(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3496_5edcf3939f_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3496_5edcf3939f_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_7 = local_t2p_l3496_5edcf3939f_5
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                        value_10 = not (value_9)
                        value_11 = value_10
                        if value_10:
                            value_12 = local_t2p_l3496_5edcf3939f_5
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                            value_15 = local_t2p_l3495_dbe1d9045a_1.get()
                            value_16 = value_14 < value_15
                            value_11 = value_16
                        value_17 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_17:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l3496_5edcf3939f_5
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l3496_5edcf3939f_5
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_21, value_25)
                            local_t2p_l3497_dbeb274dfe_26 = value_26
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l3497_dbeb274dfe_26
                            value_29 = value_28 < 0.0
                            if value_29:
                                try:
                                    value_30 = None
                                    try:
                                        value_32 = local_t2p_l3496_5edcf3939f_5
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_31 = value_33
                                    except PortableFault as value_34:
                                        value_30 = value_34
                                        value_31 = None
                                    if value_30 is not None:
                                        raise value_30
                                    value_31._cell(3).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_35 = None
                                    try:
                                        value_37 = local_t2p_l3496_5edcf3939f_5
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        value_36 = value_38
                                    except PortableFault as value_39:
                                        value_35 = value_39
                                        value_36 = None
                                    value_40 = local_t2p_l3497_dbeb274dfe_26
                                    value_41 = value_40 + 1.0
                                    if value_35 is not None:
                                        raise value_35
                                    value_36._cell(1).value = value_41
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_42 = None
                                    try:
                                        value_44 = local_t2p_l3496_5edcf3939f_5
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        value_43 = value_45
                                    except PortableFault as value_46:
                                        value_42 = value_46
                                        value_43 = None
                                    value_47 = local_t2p_l3496_5edcf3939f_5
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                                    value_50 = value_49 + 1.0
                                    if value_42 is not None:
                                        raise value_42
                                    value_43._cell(2).value = value_50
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l3494_afe5863b8a_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_52)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405095____461ab1095d = False
def fn_t2p_rt_core_ts_t2p_top_405095____461ab1095d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405095____461ab1095d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405095____461ab1095d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405095____461ab1095d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_405095____461ab1095d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_installSymbolProtocols_28_4fed4a6b0e(state)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405302____61c146c2d7 = False
def fn_t2p_rt_core_ts_t2p_top_405302____61c146c2d7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405302____61c146c2d7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405302____61c146c2d7, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405302____61c146c2d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_405302____61c146c2d7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Object.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405365____77a7b9b81c = False
def fn_t2p_rt_core_ts_t2p_top_405365____77a7b9b81c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405365____77a7b9b81c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405365____77a7b9b81c, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405365____77a7b9b81c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_405365____77a7b9b81c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Function.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405530____96ba7cf022 = False
def fn_t2p_rt_core_ts_t2p_top_405530____96ba7cf022(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405530____96ba7cf022"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405530____96ba7cf022, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405530____96ba7cf022:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_405530____96ba7cf022 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("String.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_isNaNCache_15266___initia_218ee86d53 = False
def fn_t2p_rt_core_ts_isNaNCache_15266___initia_218ee86d53(state):
    "Generated function: fn_t2p_rt_core_ts_isNaNCache_15266___initia_218ee86d53"
    global _linked_fn_t2p_rt_core_ts_isNaNCache_15266___initia_218ee86d53, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isNaNCache_15266___initia_218ee86d53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isNaNCache_15266___initia_218ee86d53 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_moduleFunctionNames_71079_dcd484c1ab = False
def fn_t2p_rt_core_ts_moduleFunctionNames_71079_dcd484c1ab(state):
    "Generated function: fn_t2p_rt_core_ts_moduleFunctionNames_71079_dcd484c1ab"
    global _linked_fn_t2p_rt_core_ts_moduleFunctionNames_71079_dcd484c1ab, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_moduleFunctionNames_71079_dcd484c1ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_moduleFunctionNames_71079_dcd484c1ab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell(1024.0)
                _stmt_stack[-1].append(value_1)
                value_2 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_sourceDerivedClasses_8599_dbb0220076(state):
    "Generated function: fn_t2p_rt_core_ts_sourceDerivedClasses_8599_dbb0220076"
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

_linked_fn_t2p_rt_core_ts_stackSetter_106759___init_a6bc6545fc = False
def fn_t2p_rt_core_ts_stackSetter_106759___init_a6bc6545fc(state):
    "Generated function: fn_t2p_rt_core_ts_stackSetter_106759___init_a6bc6545fc"
    global _linked_fn_t2p_rt_core_ts_stackSetter_106759___init_a6bc6545fc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stackSetter_106759___init_a6bc6545fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stackSetter_106759___init_a6bc6545fc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_symbolRegistry_115515___i_b04891a7ba(state):
    "Generated function: fn_t2p_rt_core_ts_symbolRegistry_115515___i_b04891a7ba"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l14_1e0578a88a_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l14_1e0578a88a_1)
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

_linked_fn_t2p_rt_core_ts_proxyGlobalCache_263128___98d3b1990c = False
def fn_t2p_rt_core_ts_proxyGlobalCache_263128___98d3b1990c(state):
    "Generated function: fn_t2p_rt_core_ts_proxyGlobalCache_263128___98d3b1990c"
    global _linked_fn_t2p_rt_core_ts_proxyGlobalCache_263128___98d3b1990c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyGlobalCache_263128___98d3b1990c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyGlobalCache_263128___98d3b1990c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_272206_done___ini_f820ce2e41 = False
def fn_t2p_rt_core_ts_t2p_top_272206_done___ini_f820ce2e41(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272206_done___ini_f820ce2e41"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272206_done___ini_f820ce2e41, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272206_done___ini_f820ce2e41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_272206_done___ini_f820ce2e41 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_272206____1f3c1161c5(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273468_done___ini_ff652db699 = False
def fn_t2p_rt_core_ts_t2p_top_273468_done___ini_ff652db699(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273468_done___ini_ff652db699"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273468_done___ini_ff652db699, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273468_done___ini_ff652db699:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_273468_done___ini_ff652db699 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_273468____a40c9371a8(state)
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

_linked_fn_t2p_rt_core_ts_realmExit_401549___initia_271844cf54 = False
def fn_t2p_rt_core_ts_realmExit_401549___initia_271844cf54(state):
    "Generated function: fn_t2p_rt_core_ts_realmExit_401549___initia_271844cf54"
    global _linked_fn_t2p_rt_core_ts_realmExit_401549___initia_271844cf54, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_realmExit_401549___initia_271844cf54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_realmExit_401549___initia_271844cf54 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a(state)
                    def clone():
                        return value_1()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405432_done___ini_e55586cbdd = False
def fn_t2p_rt_core_ts_t2p_top_405432_done___ini_e55586cbdd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405432_done___ini_e55586cbdd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405432_done___ini_e55586cbdd, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405432_done___ini_e55586cbdd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_405432_done___ini_e55586cbdd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_405432____41fc15a7b8(state)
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
