# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663639366437303666373237343566373437335f73346137333439366437303666373237343431373437343732363936323735373436353566333533393338"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663639366437303666373237343566373437335f733461373334393664373036663732373435323635373137353635373337343566333633363335"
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
def fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, local_t2p_l29793_9994b21fab_0, local_t2p_l29794_4527133d76_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_reject_986____75b11b9ae5"
    global _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_import_ts_reject_986____75b11b9ae5 = True
    with state._heap.frame(state, (local_t2p_l29793_9994b21fab_0, local_t2p_l29794_4527133d76_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29793_9994b21fab_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l29794_4527133d76_1.get()
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l29795_d00d7b6090_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l29795_d00d7b6090_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_9, value_17)
                _stmt_stack[-1].append(value_18)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, local_t2p_l29796_af6a79f0b4_0, local_t2p_l29797_2169de1eaa_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_invalid_1103____14f801bbb7"
    global _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_import_ts_invalid_1103____14f801bbb7 = True
    with state._heap.frame(state, (local_t2p_l29796_af6a79f0b4_0, local_t2p_l29797_2169de1eaa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29796_af6a79f0b4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l29797_2169de1eaa_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_6, value_8)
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
def fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, local_t2p_l29798_cda09cf88d_0, local_t2p_l29799_5c44ed2b41_1, local_t2p_l29800_e09280062f_2):
    "Generated function: fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4"
    global _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4, unit_276a81d31fb4, unit_51fda80c043a, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4 = True
    with state._heap.frame(state, (local_t2p_l29798_cda09cf88d_0, local_t2p_l29799_5c44ed2b41_1, local_t2p_l29800_e09280062f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l29801_d41ae0782a_4 = _roots.bind(_Cell(value_4))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l29802_e7a402d2c9_5 = ""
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
                        local_t2p_l29803_d39b041f6e_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l29803_d39b041f6e_7)
                    value_10 = value_9
                local_t2p_l29804_e8c6528b5e_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                            value_14 = local_t2p_l29798_cda09cf88d_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_16)
                            local_t2p_l29802_e7a402d2c9_5 = value_17
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_18 = local_t2p_l29799_5c44ed2b41_1.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                            value_20 = value_19 != 0
                            if value_20:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_21 = local_t2p_l29799_5c44ed2b41_1.get()
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                                        value_23 = value_22 != 7
                                        if value_23:
                                            def value_24():
                                                nonlocal local_t2p_l29802_e7a402d2c9_5
                                                _stmt_stack.append([])
                                                try:
                                                    value_25 = local_t2p_l29801_d41ae0782a_4.get()
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = _Cell(value_25)
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = _Cell("The second argument to import() must be an object")
                                                    _stmt_stack[-1].append(value_27)
                                                    value_28 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_26, value_27)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_29 = local_t2p_l29801_d41ae0782a_4.get()
                                                    _stmt_stack[-1].append(value_29)
                                                    if value_29 is None:
                                                        raise PortableFault(1, None)
                                                    value_30 = value_29.get()
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                                                    _stmt_stack[-1].append(value_32)
                                                    raise _Return(value_32)
                                            value_24()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_33 = local_t2p_l29799_5c44ed2b41_1.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell("with")
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, value_36)
                                        _stmt_stack[-1].append(value_37)
                                        local_t2p_l29805_a31d0f0bdf_37 = _roots.bind(_Cell(value_37))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_39 = local_t2p_l29805_a31d0f0bdf_37.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                                        value_41 = value_40 != 0
                                        if value_41:
                                            def value_42():
                                                nonlocal local_t2p_l29802_e7a402d2c9_5
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_43 = local_t2p_l29805_a31d0f0bdf_37.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                                                        value_45 = value_44 != 7
                                                        if value_45:
                                                            with _roots.heap.statement_context:
                                                                value_46 = local_t2p_l29801_d41ae0782a_4.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = _Cell(value_46)
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = _Cell("The 'assert' option must be an object")
                                                                _stmt_stack[-1].append(value_48)
                                                                value_49 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_47, value_48)
                                                            with _roots.heap.statement_context:
                                                                value_50 = local_t2p_l29801_d41ae0782a_4.get()
                                                                _stmt_stack[-1].append(value_50)
                                                                if value_50 is None:
                                                                    raise PortableFault(1, None)
                                                                value_51 = value_50.get()
                                                                _stmt_stack[-1].append(value_51)
                                                                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                                                                _stmt_stack[-1].append(value_52)
                                                                value_53 = _storage._copy_722c8d56560652(value_52, False)
                                                                _stmt_stack[-1].append(value_53)
                                                                raise _Return(value_53)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_54 = local_t2p_l29805_a31d0f0bdf_37.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _Cell(value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = unit_de618a50001c.fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72(state, value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf(state, value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        local_t2p_l29806_3cc73c1f93_59 = value_59
                                                        _roots.scopes[-1].append(local_t2p_l29806_3cc73c1f93_59)
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l29807_82782bd5ab_60 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_62 = local_t2p_l29807_82782bd5ab_60
                                                                    value_63 = local_t2p_l29806_3cc73c1f93_59
                                                                    if value_63 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_64 = value_63.get()
                                                                    value_65 = len(value_64.cells)
                                                                    value_66 = int(value_65) & ((1 << 64) - 1)
                                                                    value_67 = float(value_66)
                                                                    value_68 = value_62 < value_67
                                                                    value_69 = value_68
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_69:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_70 = local_t2p_l29806_3cc73c1f93_59
                                                                            if value_70 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_71 = value_70.get()
                                                                            _stmt_stack[-1].append(value_71)
                                                                            value_72 = local_t2p_l29807_82782bd5ab_60
                                                                            value_73 = value_72
                                                                            if math.isnan(value_73):
                                                                                value_73 = 0
                                                                            elif math.isinf(value_73):
                                                                                value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                                            else:
                                                                                value_73 = int(value_73)
                                                                            value_74 = int(value_73) & ((1 << 64) - 1)
                                                                            if value_74 < 0 or value_74 >= len(value_71.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_75 = value_71.cells[value_74].get()
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                                                                            _stmt_stack[-1].append(value_76)
                                                                            value_77 = _Cell(value_76)
                                                                            _stmt_stack[-1].append(value_77)
                                                                            value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf(state, value_77)
                                                                            _stmt_stack[-1].append(value_78)
                                                                            local_t2p_l29808_142f7185c4_78 = value_78
                                                                            _roots.scopes[-1].append(local_t2p_l29808_142f7185c4_78)
                                                                        try:
                                                                            value_80 = local_t2p_l29808_142f7185c4_78
                                                                            if value_80 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_81 = value_80.get()
                                                                            value_82 = 0.0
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
                                                                            value_85 = _storage._copy_722c8d56560652(value_84, False)
                                                                            local_t2p_l29809_5fae600f45_85 = value_85
                                                                            _roots.scopes[-1].append(local_t2p_l29809_5fae600f45_85)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_87 = local_t2p_l29808_142f7185c4_78
                                                                            if value_87 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_88 = value_87.get()
                                                                            value_89 = 1.0
                                                                            if math.isnan(value_89):
                                                                                value_89 = 0
                                                                            elif math.isinf(value_89):
                                                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                                            else:
                                                                                value_89 = int(value_89)
                                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                                            if value_90 < 0 or value_90 >= len(value_88.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_91 = value_88.cells[value_90].get()
                                                                            value_92 = _storage._copy_722c8d56560652(value_91, False)
                                                                            local_t2p_l29810_9064d62635_92 = value_92
                                                                            _roots.scopes[-1].append(local_t2p_l29810_9064d62635_92)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_94 = local_t2p_l29810_9064d62635_92
                                                                            value_95 = _storage._read_tag_722c8d56560652(value_94, _roots.operands[-1])
                                                                            value_96 = value_95 != 4
                                                                            if value_96:
                                                                                with _roots.heap.statement_context:
                                                                                    value_97 = local_t2p_l29801_d41ae0782a_4.get()
                                                                                    _stmt_stack[-1].append(value_97)
                                                                                    value_98 = _Cell(value_97)
                                                                                    _stmt_stack[-1].append(value_98)
                                                                                    value_99 = _Cell("Import assertion value must be a string")
                                                                                    _stmt_stack[-1].append(value_99)
                                                                                    value_100 = fn_t2p_rt_import_ts_invalid_1103____14f801bbb7(state, value_98, value_99)
                                                                                with _roots.heap.statement_context:
                                                                                    value_101 = local_t2p_l29801_d41ae0782a_4.get()
                                                                                    _stmt_stack[-1].append(value_101)
                                                                                    if value_101 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_102 = value_101.get()
                                                                                    _stmt_stack[-1].append(value_102)
                                                                                    value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                                                                                    _stmt_stack[-1].append(value_103)
                                                                                    value_104 = _storage._copy_722c8d56560652(value_103, False)
                                                                                    _stmt_stack[-1].append(value_104)
                                                                                    raise _Return(value_104)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_105 = local_t2p_l29809_5fae600f45_85
                                                                            value_106 = _storage._read_tag_722c8d56560652(value_105, _roots.operands[-1])
                                                                            value_107 = value_106 == 4
                                                                            if value_107:
                                                                                with _roots.heap.statement_context:
                                                                                    value_108 = local_t2p_l29804_e8c6528b5e_10.get()
                                                                                    _stmt_stack[-1].append(value_108)
                                                                                    if value_108 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_109 = value_108.get()
                                                                                    _stmt_stack[-1].append(value_109)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_110 = local_t2p_l29809_5fae600f45_85
                                                                                            if value_110.tag != 4:
                                                                                                raise PortableFault(1, None)
                                                                                            value_111 = value_110._read(0)
                                                                                            value_112 = local_t2p_l29810_9064d62635_92
                                                                                            if value_112.tag != 4:
                                                                                                raise PortableFault(1, None)
                                                                                            value_113 = value_112._read(0)
                                                                                            value_114 = Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(value_111, value_113)
                                                                                            local_t2p_l29811_a6e700a176_114 = _roots.bind(_Cell(value_114))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_116 = _roots.keep(local_t2p_l29811_a6e700a176_114)
                                                                                        value_117 = value_116
                                                                                    value_118 = value_109.capacity
                                                                                    try:
                                                                                        value_109.cells.append(_Cell(value_117))
                                                                                        value_119 = len(value_109.cells)
                                                                                        value_109.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                                                                                        if value_109.capacity != value_118:
                                                                                            value_109.owner = object()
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
                                                                        value_120 = local_t2p_l29807_82782bd5ab_60
                                                                        value_121 = value_120 + 1.0
                                                                        local_t2p_l29807_82782bd5ab_60 = value_121
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                            value_42()
                                        else:
                                            pass
                            else:
                                pass
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l29812_476940f19b_121 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l29801_d41ae0782a_4.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l29812_476940f19b_121.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _storage._copy_722c8d56560652(value_125, False)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_124, value_127)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_129 = local_t2p_l29801_d41ae0782a_4.get()
                                    _stmt_stack[-1].append(value_129)
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = (value_130._fields[0].get() if value_130._addressed & (1 << 0) else value_130._fields[0])
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _storage._copy_722c8d56560652(value_131, False)
                                    _stmt_stack[-1].append(value_132)
                                    raise _Return(value_132)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_133 = local_t2p_l29800_e09280062f_2.get()
                _stmt_stack[-1].append(value_133)
                with _roots.heap.scope_context:
                    try:
                        value_134 = local_t2p_l29802_e7a402d2c9_5
                        value_135 = local_t2p_l29804_e8c6528b5e_10.get()
                        value_136 = Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(value_134, value_135)
                        local_t2p_l29813_22082e65ba_136 = _roots.bind(_Cell(value_136))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = _roots.keep(local_t2p_l29813_22082e65ba_136)
                    value_139 = value_138
                value_140 = local_t2p_l29801_d41ae0782a_4.get()
                _stmt_stack[-1].append(value_140)
                if value_133 is None:
                    raise PortableFault(1, None)
                value_141 = value_133.invoke(value_139, value_140)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l29801_d41ae0782a_4.get()
                _stmt_stack[-1].append(value_142)
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142.get()
                _stmt_stack[-1].append(value_143)
                value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                _stmt_stack[-1].append(value_144)
                value_145 = _storage._copy_722c8d56560652(value_144, False)
                _stmt_stack[-1].append(value_145)
                raise _Return(value_145)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7(state, local_t2p_l29814_b42834c28f_0, local_t2p_l29815_02154c0a15_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7"
    global _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7, unit_5f1acd6a945c, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_import_ts_jsImportCompleteModule__54b9e23db7 = True
    with state._heap.frame(state, (local_t2p_l29814_b42834c28f_0, local_t2p_l29815_02154c0a15_1,)) as _roots:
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
                                value_5 = local_t2p_l29815_02154c0a15_1.get()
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
                                value_8 = local_t2p_l29815_02154c0a15_1.get()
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
                                value_11 = local_t2p_l29815_02154c0a15_1.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l29816_951f276978_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l29816_951f276978_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l29814_b42834c28f_0.get()
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                                _stmt_stack[-1].append(value_17)
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = local_t2p_l29816_951f276978_13
                                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                                        value_24 = _Cell(value_23)
                                        value_25 = _Vector([value_24], 1)
                                        local_t2p_l29817_398dfd69ec_25 = _roots.bind(_Cell(value_25))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_27 = _roots.keep(local_t2p_l29817_398dfd69ec_25)
                                    value_28 = value_27
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_19, value_21, value_29)
                                _stmt_stack[-1].append(value_30)
                            except (_Return, _Thrown) as _stmt_error:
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
                        if value_4.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l29818_3094c83037_30 = _roots.bind(_Cell(value_4.value))
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l29814_b42834c28f_0.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l29818_3094c83037_30.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_33, value_36)
                                except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_import_ts_jsImportFail_3148____01c2c3a453(state, local_t2p_l29819_885910852a_0, local_t2p_l29820_a71d8db5aa_1) -> None:
    "Generated function: fn_t2p_rt_import_ts_jsImportFail_3148____01c2c3a453"
    with state._heap.frame(state, (local_t2p_l29819_885910852a_0, local_t2p_l29820_a71d8db5aa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29819_885910852a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l29820_a71d8db5aa_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_import_ts_reject_986____75b11b9ae5(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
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
