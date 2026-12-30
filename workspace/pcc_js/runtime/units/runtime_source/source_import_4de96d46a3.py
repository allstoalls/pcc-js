# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
def fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_reject_986____75b11b9ae5"
    global _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l1_135d58562b_1.get()
                        value_10 = _Cell(value_9)
                        value_11 = _Vector([value_10], 1)
                        local_t2p_l2_2f5406a576_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l2_2f5406a576_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_6, value_8, value_15)
                _stmt_stack[-1].append(value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7 = False
def fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_invalid_1103____14f801bbb7"
    global _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4_683efe3e44_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_4, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4 = False
def fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2):
    "Generated function: fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4"
    global _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4, unit_276a81d31fb4, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4 = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l8_73d7c64049_4 = _roots.bind(_Cell(value_4))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9_48b1474cb7_5 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l10_bfb1783f2d_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l10_bfb1783f2d_7)
                    value_10 = value_9
                local_t2p_l11_3de17e38ad_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l5_b0cb50bf84_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_15)
                            local_t2p_l9_48b1474cb7_5 = value_16
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_17 = local_t2p_l6_67104717c4_1.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = value_17.tag
                            value_19 = value_18 != 0
                            if value_19:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_20 = local_t2p_l6_67104717c4_1.get()
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = value_20.tag
                                        value_22 = value_21 != 7
                                        if value_22:
                                            def value_23():
                                                nonlocal local_t2p_l9_48b1474cb7_5
                                                _stmt_stack.append([])
                                                try:
                                                    value_24 = local_t2p_l8_73d7c64049_4.get()
                                                    _stmt_stack[-1].append(value_24)
                                                    value_25 = _Cell(value_24)
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = _Cell("The second argument to import() must be an object")
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_25, value_26)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_28 = local_t2p_l8_73d7c64049_4.get()
                                                    _stmt_stack[-1].append(value_28)
                                                    if value_28 is None:
                                                        raise PortableFault(1, None)
                                                    value_29 = value_28.get()
                                                    _stmt_stack[-1].append(value_29)
                                                    value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                                    _stmt_stack[-1].append(value_30)
                                                    raise _Return(value_30)
                                            value_23()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l6_67104717c4_1.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell("with")
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                                        _stmt_stack[-1].append(value_34)
                                        local_t2p_l12_ce5cecb714_34 = _roots.bind(_Cell(value_34))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_36 = local_t2p_l12_ce5cecb714_34.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = value_36.tag
                                        value_38 = value_37 != 0
                                        if value_38:
                                            def value_39():
                                                nonlocal local_t2p_l9_48b1474cb7_5
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l12_ce5cecb714_34.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = value_40.tag
                                                        value_42 = value_41 != 7
                                                        if value_42:
                                                            with _roots.heap.statement_context:
                                                                value_43 = local_t2p_l8_73d7c64049_4.get()
                                                                _stmt_stack[-1].append(value_43)
                                                                value_44 = _Cell(value_43)
                                                                _stmt_stack[-1].append(value_44)
                                                                value_45 = _Cell("The 'assert' option must be an object")
                                                                _stmt_stack[-1].append(value_45)
                                                                value_46 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_44, value_45)
                                                            with _roots.heap.statement_context:
                                                                value_47 = local_t2p_l8_73d7c64049_4.get()
                                                                _stmt_stack[-1].append(value_47)
                                                                if value_47 is None:
                                                                    raise PortableFault(1, None)
                                                                value_48 = value_47.get()
                                                                _stmt_stack[-1].append(value_48)
                                                                value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                                                _stmt_stack[-1].append(value_49)
                                                                raise _Return(value_49)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l12_ce5cecb714_34.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsEnumerableOwnEntries_34_346f497bb1(state, value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631(state, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        local_t2p_l13_7c5e0b83ce_54 = value_54
                                                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_54)
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l14_1e0578a88a_55 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_57 = local_t2p_l14_1e0578a88a_55
                                                                    value_58 = local_t2p_l13_7c5e0b83ce_54
                                                                    if value_58 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_59 = value_58.get()
                                                                    value_60 = len(value_59.cells)
                                                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                                                    value_62 = float(value_61)
                                                                    value_63 = value_57 < value_62
                                                                    value_64 = value_63
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_64:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_65 = local_t2p_l13_7c5e0b83ce_54
                                                                            if value_65 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_66 = value_65.get()
                                                                            _stmt_stack[-1].append(value_66)
                                                                            value_67 = local_t2p_l14_1e0578a88a_55
                                                                            value_68 = value_67
                                                                            if math.isnan(value_68):
                                                                                value_68 = 0
                                                                            elif math.isinf(value_68):
                                                                                value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                                                            else:
                                                                                value_68 = int(value_68)
                                                                            value_69 = int(value_68) & ((1 << 64) - 1)
                                                                            if value_69 < 0 or value_69 >= len(value_66.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_70 = value_66.cells[value_69].get()
                                                                            _stmt_stack[-1].append(value_70)
                                                                            value_71 = _Cell(value_70)
                                                                            _stmt_stack[-1].append(value_71)
                                                                            value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_arrayElements_65701____0f37d3b631(state, value_71)
                                                                            _stmt_stack[-1].append(value_72)
                                                                            local_t2p_l15_c11a0aeb31_72 = value_72
                                                                            _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_72)
                                                                        try:
                                                                            value_74 = local_t2p_l15_c11a0aeb31_72
                                                                            if value_74 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_75 = value_74.get()
                                                                            value_76 = 0.0
                                                                            if math.isnan(value_76):
                                                                                value_76 = 0
                                                                            elif math.isinf(value_76):
                                                                                value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                                                            else:
                                                                                value_76 = int(value_76)
                                                                            value_77 = int(value_76) & ((1 << 64) - 1)
                                                                            if value_77 < 0 or value_77 >= len(value_75.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_78 = value_75.cells[value_77].get()
                                                                            local_t2p_l16_0ee134e0ea_78 = value_78
                                                                            _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_78)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_80 = local_t2p_l15_c11a0aeb31_72
                                                                            if value_80 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_81 = value_80.get()
                                                                            value_82 = 1.0
                                                                            if math.isnan(value_82):
                                                                                value_82 = 0
                                                                            elif math.isinf(value_82):
                                                                                value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                                            else:
                                                                                value_82 = int(value_82)
                                                                            value_83 = int(value_82) & ((1 << 64) - 1)
                                                                            if value_83 < 0 or value_83 >= len(value_81.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_84 = value_81.cells[value_83].get()
                                                                            local_t2p_l17_abcbcd630c_84 = value_84
                                                                            _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_84)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_86 = local_t2p_l17_abcbcd630c_84
                                                                            value_87 = value_86.tag
                                                                            value_88 = value_87 != 4
                                                                            if value_88:
                                                                                with _roots.heap.statement_context:
                                                                                    value_89 = local_t2p_l8_73d7c64049_4.get()
                                                                                    _stmt_stack[-1].append(value_89)
                                                                                    value_90 = _Cell(value_89)
                                                                                    _stmt_stack[-1].append(value_90)
                                                                                    value_91 = _Cell("Import assertion value must be a string")
                                                                                    _stmt_stack[-1].append(value_91)
                                                                                    value_92 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_90, value_91)
                                                                                with _roots.heap.statement_context:
                                                                                    value_93 = local_t2p_l8_73d7c64049_4.get()
                                                                                    _stmt_stack[-1].append(value_93)
                                                                                    if value_93 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_94 = value_93.get()
                                                                                    _stmt_stack[-1].append(value_94)
                                                                                    value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                                                                    _stmt_stack[-1].append(value_95)
                                                                                    raise _Return(value_95)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_96 = local_t2p_l16_0ee134e0ea_78
                                                                            value_97 = value_96.tag
                                                                            value_98 = value_97 == 4
                                                                            if value_98:
                                                                                with _roots.heap.statement_context:
                                                                                    value_99 = local_t2p_l11_3de17e38ad_10.get()
                                                                                    _stmt_stack[-1].append(value_99)
                                                                                    if value_99 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_100 = value_99.get()
                                                                                    _stmt_stack[-1].append(value_100)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_101 = local_t2p_l16_0ee134e0ea_78
                                                                                            if value_101.tag != 4:
                                                                                                raise PortableFault(1, None)
                                                                                            value_102 = value_101._read(0)
                                                                                            value_103 = local_t2p_l17_abcbcd630c_84
                                                                                            if value_103.tag != 4:
                                                                                                raise PortableFault(1, None)
                                                                                            value_104 = value_103._read(0)
                                                                                            value_105 = Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(value_102, value_104)
                                                                                            local_t2p_l18_8601e4b9fd_105 = _roots.bind(_Cell(value_105))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_107 = _roots.keep(local_t2p_l18_8601e4b9fd_105)
                                                                                        value_108 = value_107
                                                                                    value_109 = value_100.capacity
                                                                                    try:
                                                                                        value_100.cells.append(_Cell(value_108))
                                                                                        value_110 = len(value_100.cells)
                                                                                        value_100.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                                                                        if value_100.capacity != value_109:
                                                                                            value_100.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_111 = local_t2p_l14_1e0578a88a_55
                                                                        value_112 = value_111 + 1.0
                                                                        local_t2p_l14_1e0578a88a_55 = value_112
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                            value_39()
                                        else:
                                            pass
                            else:
                                pass
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l19_4c1a73dcb3_112 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l8_73d7c64049_4.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l19_4c1a73dcb3_112.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_115, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l8_73d7c64049_4.get()
                                    _stmt_stack[-1].append(value_119)
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                                    _stmt_stack[-1].append(value_121)
                                    raise _Return(value_121)
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_122 = local_t2p_l7_cf2c831fd4_2.get()
                _stmt_stack[-1].append(value_122)
                with _roots.heap.scope_context:
                    try:
                        value_123 = local_t2p_l9_48b1474cb7_5
                        value_124 = local_t2p_l11_3de17e38ad_10.get()
                        value_125 = Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(value_123, value_124)
                        local_t2p_l20_414de710bd_125 = _roots.bind(_Cell(value_125))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = _roots.keep(local_t2p_l20_414de710bd_125)
                    value_128 = value_127
                value_129 = local_t2p_l8_73d7c64049_4.get()
                _stmt_stack[-1].append(value_129)
                if value_122 is None:
                    raise PortableFault(1, None)
                value_130 = value_122.invoke(value_128, value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_131 = local_t2p_l8_73d7c64049_4.get()
                _stmt_stack[-1].append(value_131)
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131.get()
                _stmt_stack[-1].append(value_132)
                value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
                _stmt_stack[-1].append(value_133)
                raise _Return(value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7 = False
def fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7"
    global _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = local_t2p_l22_ac72df1520_1.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_6)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = local_t2p_l22_ac72df1520_1.get()
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50(state, value_9)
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
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l22_ac72df1520_1.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l23_70c7383ef8_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l21_5df930dc86_0.get()
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_21 = local_t2p_l23_70c7383ef8_13
                                        value_22 = _Cell(value_21)
                                        value_23 = _Vector([value_22], 1)
                                        local_t2p_l24_80c640f929_23 = _roots.bind(_Cell(value_23))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_25 = _roots.keep(local_t2p_l24_80c640f929_23)
                                    value_26 = value_25
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_18, value_20, value_27)
                                _stmt_stack[-1].append(value_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_4:
                        if value_4.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l25_e68f9c066f_28 = _roots.bind(_Cell(value_4.value))
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l21_5df930dc86_0.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l25_e68f9c066f_28.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_31, value_33)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_import_ts_jsImportFail_3148____01c2c3a453(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_jsImportFail_3148____01c2c3a453"
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l26_3953cfda15_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l27_bbe1d21ecf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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
