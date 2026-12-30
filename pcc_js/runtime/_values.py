from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
from pcc_js.runtime.units.runtime_source import decorators_2cae6c2710 as unit_1165fc0d5f66
from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
from pcc_js.runtime.units.runtime_source import native_identity_ffdbff824d as unit_494b68d4bf7e
from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from pcc_js.runtime.units.runtime_source import host_watch_30381e44af as unit_7170dd567298
from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
from pcc_js.runtime.units.runtime_source import private_fields_6e200e0c66 as unit_82fe66313db2
from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_js.runtime.units.runtime_source import native_properties_c80e5eec2e as unit_aa270f37c9f7
from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
from pcc_js.runtime.units.runtime_source import async_generator_e0f8d319fe as unit_de5d9bd8d77f
from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254 import types as unit_e1a960e6d875
from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
from pcc_js.runtime.units.runtime_source import native_deferred_41dfcb44df as unit_f7c86c823907
from pcc_js.runtime.units.runtime_source import dynamic_scope_5ca393ba81 as unit_f957848ece40
from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563

def _zero_25eaeffadb79e2():
    return False

def _copy_25eaeffadb79e2(value, deep=False):
    return value

def _store_25eaeffadb79e2(previous, value):
    return value

def _equal_25eaeffadb79e2(left, right):
    return left == right

def _zero_4c8a208324b4df():
    return _UNINITIALIZED

def _copy_4c8a208324b4df(value, deep=False):
    return value

def _store_4c8a208324b4df(previous, value):
    return value

def _equal_4c8a208324b4df(left, right):
    return left == right

def _zero_c4c6dfa582008f():
    return ''

def _copy_c4c6dfa582008f(value, deep=False):
    return value

def _store_c4c6dfa582008f(previous, value):
    return value

def _equal_c4c6dfa582008f(left, right):
    return left == right

def _zero_062cc0f1afef0c():
    return None

def _copy_062cc0f1afef0c(value, deep=False):
    return value

def _store_062cc0f1afef0c(previous, value):
    return value

def _equal_062cc0f1afef0c(left, right):
    return left == right

def _zero_53c580655e79f7():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_zero_5abfb61b217a7a()), _Cell(_zero_cf47aa713f0633())])

def _copy_53c580655e79f7(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, (payload[0].get(), payload[1].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [_Cell(_copy_5abfb61b217a7a(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_53c580655e79f7(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 3 and (True, False, False,)[tag]:
        return tag
    if tag == 0:
        field0 = value._read(0)
        value._read(1)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_53c580655e79f7(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_53c580655e79f7(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_5abfb61b217a7a(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_53c580655e79f7(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_5abfb61b217a7a(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 1:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_f902fbded23d74():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_zero_610c774f96af8c())])

def _copy_f902fbded23d74(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [_Cell(_copy_610c774f96af8c(value.cells[0].get(), deep))])
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, [_Cell(_copy_5abfb61b217a7a(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, [_Cell(_copy_5abfb61b217a7a(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(3, [_Cell(_copy_53c580655e79f7(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, [_Cell(_copy_9d25841688b9ee(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f902fbded23d74(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 6 and (True, True, True, False, False, True,)[tag]:
        return tag
    if tag == 0:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 1:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 2:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 5:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_f902fbded23d74(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_f902fbded23d74(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_610c774f96af8c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_5abfb61b217a7a(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_5abfb61b217a7a(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_53c580655e79f7(previous.cells[0].value, values[0])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_9d25841688b9ee(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_f902fbded23d74(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_610c774f96af8c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 1:
        return _equal_5abfb61b217a7a(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_5abfb61b217a7a(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_53c580655e79f7(left.cells[0].get(), right.cells[0].get())
    if left.tag == 4:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_9d25841688b9ee(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_f50207fca4beaf():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd._empty_0

def _copy_f50207fca4beaf(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f50207fca4beaf(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f50207fca4beaf(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f50207fca4beaf(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_bd2038ed2e069f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, [])

def _copy_bd2038ed2e069f(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, [_Cell(_copy_edb6342dcecc44(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, [_Cell(_copy_fc5c3c7f2e2445(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, [_Cell(_copy_870fcc7e178af6(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_c5bf2a83e3d390(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_eced0ae29df9d7(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(6, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep)), _Cell(_copy_722c8d56560652(value.cells[1].get(), deep)), _Cell(_copy_870fcc7e178af6(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep))])
    if value.tag == 8:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[1].get(), deep)), _Cell(_copy_765b31aad12408(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9be3972a976d0c(value.cells[1].get(), deep)), _Cell(_copy_722c8d56560652(value.cells[2].get(), deep))])
    if value.tag == 12:
        return value
    if value.tag == 13:
        return value
    if value.tag == 14:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(14, [_Cell(_copy_8c7fe72ef95c07(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_722c8d56560652(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, [_Cell(_copy_cdae87055b2950(value.cells[0].get(), deep)), _Cell(_copy_d8847f56c7b987(value.cells[1].get(), deep)), _Cell(_copy_9362493d4f1905(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_8a2338099b6597(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, [_Cell(_copy_76f12d64a3ccce(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, [_Cell(_copy_76f12d64a3ccce(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, [_Cell(_copy_da3d4d13303018(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, [_Cell(_copy_da3d4d13303018(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep))])
    if value.tag == 22:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(22, [_Cell(_copy_722c8d56560652(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_1228964c3a7dc7(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, [_Cell(_copy_83c659d2a79fdb(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, [_Cell(_copy_765b31aad12408(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(26, [_Cell(_copy_01ef6fcdf74d97(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, [_Cell(_copy_67e4d28a8adffe(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, [_Cell(_copy_803180653e93d5(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, [_Cell(_copy_e57cb62bf5f942(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, [_Cell(_copy_5fce046e5e7ee5(value.cells[0].get(), deep)), _Cell(_copy_75995234d42b61(value.cells[1].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, [_Cell(_copy_e2b4d4fa1c7a00(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_870fcc7e178af6(value.cells[5].get(), deep))])
    if value.tag == 33:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(33, [_Cell(_copy_8a9aaadacfd8e0(value.cells[0].get(), deep))])
    if value.tag == 34:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(34, [_Cell(_copy_7151989bb41cfb(value.cells[0].get(), deep))])
    if value.tag == 35:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [_Cell(_copy_8c7fe72ef95c07(value.cells[0].get(), deep)), _Cell(_copy_ce16abd79699d0(value.cells[1].get(), deep))])
    if value.tag == 36:
        return value
    if value.tag == 37:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_bd2038ed2e069f(value, operands):
    tag = value.tag
    if operands is None and type(value._payload) is tuple and 0 <= tag < 38 and (True, True, True, True, True, True, False, True, True, True, True, False, True, True, True, False, True, True, True, True, True, False, False, True, True, True, True, True, True, True, True, True, True, True, True, False, True, True,)[tag]:
        return tag
    if tag == 0:
        return tag
    if tag == 1:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 2:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 3:
        field0 = value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
            operands.append(field2)
        return tag
    if tag == 4:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 5:
        value._read(0)
        field1 = value._read(1)
        value._read(2)
        value._read(3)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 7:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 8:
        value._read(0)
        return tag
    if tag == 9:
        value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field1)
        return tag
    if tag == 10:
        value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        value._read(3)
        if operands is not None:
            operands.append(field1)
            operands.append(field2)
        return tag
    if tag == 12:
        return tag
    if tag == 13:
        return tag
    if tag == 14:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 16:
        field0 = value._read(0)
        field1 = value._read(1)
        field2 = value._read(2)
        field3 = value._read(3)
        field4 = value._read(4)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
            operands.append(field2)
            operands.append(field3)
            operands.append(field4)
        return tag
    if tag == 17:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 18:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 19:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 20:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 23:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 24:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 25:
        return tag
    if tag == 26:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 27:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 28:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 29:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 30:
        field0 = value._read(0)
        field1 = value._read(1)
        if operands is not None:
            operands.append(field0)
            operands.append(field1)
        return tag
    if tag == 31:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 32:
        value._read(0)
        field1 = value._read(1)
        value._read(2)
        value._read(3)
        field4 = value._read(4)
        field5 = value._read(5)
        if operands is not None:
            operands.append(field1)
            operands.append(field4)
            operands.append(field5)
        return tag
    if tag == 33:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 34:
        field0 = value._read(0)
        if operands is not None:
            operands.append(field0)
        return tag
    if tag == 36:
        return tag
    if tag == 37:
        return tag
    retained = _copy_bd2038ed2e069f(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_bd2038ed2e069f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_edb6342dcecc44(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_fc5c3c7f2e2445(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_870fcc7e178af6(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_c5bf2a83e3d390(previous.cells[2].value, values[2])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_eced0ae29df9d7(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 6:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_722c8d56560652(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_870fcc7e178af6(previous.cells[2].value, values[2])
        return previous
    if value.tag == 7:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        return previous
    if value.tag == 8:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 9:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        return previous
    if value.tag == 10:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_765b31aad12408(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_765b31aad12408(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 11:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9be3972a976d0c(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_722c8d56560652(previous.cells[2].value, values[2])
        return previous
    if value.tag == 12:
        return previous
    if value.tag == 13:
        return previous
    if value.tag == 14:
        previous.cells[0].value = _store_8c7fe72ef95c07(previous.cells[0].value, values[0])
        return previous
    if value.tag == 15:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_722c8d56560652(previous.cells[3].value, values[3])
        return previous
    if value.tag == 16:
        previous.cells[0].value = _store_cdae87055b2950(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d8847f56c7b987(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_9362493d4f1905(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_141885695f4d02(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_8a2338099b6597(previous.cells[4].value, values[4])
        return previous
    if value.tag == 17:
        previous.cells[0].value = _store_76f12d64a3ccce(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_76f12d64a3ccce(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_da3d4d13303018(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_da3d4d13303018(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_722c8d56560652(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_1228964c3a7dc7(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_83c659d2a79fdb(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_765b31aad12408(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_01ef6fcdf74d97(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_67e4d28a8adffe(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_803180653e93d5(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_e57cb62bf5f942(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_5fce046e5e7ee5(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_75995234d42b61(previous.cells[1].value, values[1])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_e2b4d4fa1c7a00(previous.cells[0].value, values[0])
        return previous
    if value.tag == 32:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_f1ca25e7a6e0a6(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_25eaeffadb79e2(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_f1ca25e7a6e0a6(previous.cells[4].value, values[4])
        previous.cells[5].value = _store_870fcc7e178af6(previous.cells[5].value, values[5])
        return previous
    if value.tag == 33:
        previous.cells[0].value = _store_8a9aaadacfd8e0(previous.cells[0].value, values[0])
        return previous
    if value.tag == 34:
        previous.cells[0].value = _store_7151989bb41cfb(previous.cells[0].value, values[0])
        return previous
    if value.tag == 35:
        previous.cells[0].value = _store_8c7fe72ef95c07(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_ce16abd79699d0(previous.cells[1].value, values[1])
        return previous
    if value.tag == 36:
        return previous
    if value.tag == 37:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_bd2038ed2e069f(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_edb6342dcecc44(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_fc5c3c7f2e2445(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_870fcc7e178af6(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_c5bf2a83e3d390(left.cells[2].get(), right.cells[2].get())
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_eced0ae29df9d7(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 6:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get()) and _equal_722c8d56560652(left.cells[1].get(), right.cells[1].get()) and _equal_870fcc7e178af6(left.cells[2].get(), right.cells[2].get())
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get())
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 9:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get())
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_765b31aad12408(left.cells[1].get(), right.cells[1].get()) and _equal_765b31aad12408(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 11:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9be3972a976d0c(left.cells[1].get(), right.cells[1].get()) and _equal_722c8d56560652(left.cells[2].get(), right.cells[2].get())
    if left.tag == 12:
        return True
    if left.tag == 13:
        return True
    if left.tag == 14:
        return _equal_8c7fe72ef95c07(left.cells[0].get(), right.cells[0].get())
    if left.tag == 15:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_722c8d56560652(left.cells[3].get(), right.cells[3].get())
    if left.tag == 16:
        return _equal_cdae87055b2950(left.cells[0].get(), right.cells[0].get()) and _equal_d8847f56c7b987(left.cells[1].get(), right.cells[1].get()) and _equal_9362493d4f1905(left.cells[2].get(), right.cells[2].get()) and _equal_141885695f4d02(left.cells[3].get(), right.cells[3].get()) and _equal_8a2338099b6597(left.cells[4].get(), right.cells[4].get())
    if left.tag == 17:
        return _equal_76f12d64a3ccce(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_76f12d64a3ccce(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_da3d4d13303018(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_da3d4d13303018(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_722c8d56560652(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_1228964c3a7dc7(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_83c659d2a79fdb(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_765b31aad12408(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_01ef6fcdf74d97(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_67e4d28a8adffe(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_803180653e93d5(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_e57cb62bf5f942(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_5fce046e5e7ee5(left.cells[0].get(), right.cells[0].get()) and _equal_75995234d42b61(left.cells[1].get(), right.cells[1].get())
    if left.tag == 31:
        return _equal_e2b4d4fa1c7a00(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_870fcc7e178af6(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_8a9aaadacfd8e0(left.cells[0].get(), right.cells[0].get())
    if left.tag == 34:
        return _equal_7151989bb41cfb(left.cells[0].get(), right.cells[0].get())
    if left.tag == 35:
        return _equal_8c7fe72ef95c07(left.cells[0].get(), right.cells[0].get()) and _equal_ce16abd79699d0(left.cells[1].get(), right.cells[1].get())
    if left.tag == 36:
        return True
    if left.tag == 37:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_ce16abd79699d0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0

def _copy_ce16abd79699d0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(1, [_Cell(_copy_3bb2445c2e0182(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ce16abd79699d0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ce16abd79699d0(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ce16abd79699d0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_3bb2445c2e0182(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_722c8d56560652():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0

def _copy_722c8d56560652(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 9:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(6, [_Cell(_copy_1331cf6873bb9a(value.cells[0].get(), deep))])
    if value.tag == 7:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, [_Cell(_copy_f9adc43bc0c01c(value.cells[0].get(), deep))])
    if value.tag == 8:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_722c8d56560652(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 9:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b0, 0b1, 0b1, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_722c8d56560652(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_722c8d56560652(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_25eaeffadb79e2(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_1331cf6873bb9a(left._read(0), right._read(0))
    if left.tag == 7:
        return _equal_f9adc43bc0c01c(left._read(0), right._read(0))
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_3d23029fde3656():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0

def _copy_3d23029fde3656(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_3d23029fde3656(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_3d23029fde3656(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_3d23029fde3656(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_1917ae050cf5fe():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e._empty_0

def _copy_1917ae050cf5fe(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 7:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e(6, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_1917ae050cf5fe(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 7:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b0, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_1917ae050cf5fe(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_9143ecb70e) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_1917ae050cf5fe(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_25eaeffadb79e2(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_4838e1cf1a7089():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0

def _copy_4838e1cf1a7089(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 3:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, [_Cell(_copy_15fe35202fe457(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_4838e1cf1a7089(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 3:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_4838e1cf1a7089(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_4838e1cf1a7089(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_15fe35202fe457(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_f5aea813c72cd8():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_15fe35202fe457())])

def _copy_f5aea813c72cd8(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 5:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_15fe35202fe457(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(1, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[2].get(), deep)), _Cell(_copy_c20c2f8f3f45cc(value.cells[3].get(), deep))])
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(2, [_Cell(_copy_c20c2f8f3f45cc(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(3, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c20c2f8f3f45cc(value.cells[1].get(), deep))])
    if value.tag == 4:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, [_Cell(_copy_474b9a2763946a(value.cells[0].get(), deep)), _Cell(_copy_f815f33b202dec(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_f5aea813c72cd8(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 5:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag]:
            operands.append(value._payload)
        return tag
    count = (2, 4, 1, 2, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0b10, 0b1000, 0b1, 0b10, 0b11,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_f5aea813c72cd8(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_f5aea813c72cd8(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_15fe35202fe457(left._read(1), right._read(1))
    if left.tag == 1:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_c20c2f8f3f45cc(left._read(3), right._read(3))
    if left.tag == 2:
        return _equal_c20c2f8f3f45cc(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c20c2f8f3f45cc(left._read(1), right._read(1))
    if left.tag == 4:
        return _equal_474b9a2763946a(left._read(0), right._read(0)) and _equal_f815f33b202dec(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_48dfed9e430384():
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_e64d5f33bb(0, [_Cell(_zero_c4c6dfa582008f())])

def _copy_48dfed9e430384(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_e64d5f33bb(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_e64d5f33bb(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_e64d5f33bb(0, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 1:
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_e64d5f33bb(1, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_48dfed9e430384(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0b0, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0b0, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0b0, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_48dfed9e430384(previous, value):
    if not isinstance(previous, unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_e64d5f33bb) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_48dfed9e430384(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 1:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_ad6faea3527c49():
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134._empty_0

def _copy_ad6faea3527c49(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 11:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134(3, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134(4, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 5:
        return value
    if value.tag == 6:
        return value
    if value.tag == 7:
        return value
    if value.tag == 8:
        return value
    if value.tag == 9:
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134(9, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 10:
        return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_ad6faea3527c49(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 11:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0, 0, 0, 0, 0b0, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0, 0, 0, 0, 0b0, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0, 0, 0, 0, 0b0, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_ad6faea3527c49(previous, value):
    if not isinstance(previous, unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_528f844134) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_ad6faea3527c49(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_25eaeffadb79e2(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    if left.tag == 4:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    if left.tag == 5:
        return True
    if left.tag == 6:
        return True
    if left.tag == 7:
        return True
    if left.tag == 8:
        return True
    if left.tag == 9:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_9fa7527467f867():
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c._empty_0

def _copy_9fa7527467f867(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c(1, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_9fa7527467f867(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b00,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 2,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b00,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b00,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_9fa7527467f867(previous, value):
    if not isinstance(previous, unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_9fa7527467f867(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_a618905ecbd1f0():
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33._empty_0

def _copy_a618905ecbd1f0(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 3:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33(2, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_a618905ecbd1f0(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 3:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_a618905ecbd1f0(previous, value):
    if not isinstance(previous, unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_a618905ecbd1f0(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_6b257345728575():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0

def _copy_6b257345728575(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(1, [_Cell(_copy_de690c1d5b272a(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_6b257345728575(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 2:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_6b257345728575(previous, value):
    if not isinstance(previous, unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_6b257345728575(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_de690c1d5b272a(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_cf47aa713f0633():
    return 0.0

def _copy_cf47aa713f0633(value, deep=False):
    return value

def _store_cf47aa713f0633(previous, value):
    return value

def _equal_cf47aa713f0633(left, right):
    return left == right

def _zero_95241f816b2f68():
    return None

def _copy_95241f816b2f68(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_95241f816b2f68(previous, value):
    return value

def _equal_95241f816b2f68(left, right):
    return left == right

def _zero_b46bc03360edea():
    return None

def _copy_b46bc03360edea(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_b46bc03360edea(previous, value):
    return value

def _equal_b46bc03360edea(left, right):
    return left == right

def _zero_331bbb3546a991():
    return None

def _copy_331bbb3546a991(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_331bbb3546a991(previous, value):
    return value

def _equal_331bbb3546a991(left, right):
    return left == right

def _zero_89a6bfb55ac724():
    return None

def _copy_89a6bfb55ac724(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_89a6bfb55ac724(previous, value):
    return value

def _equal_89a6bfb55ac724(left, right):
    return left == right

def _zero_141885695f4d02():
    return None

def _copy_141885695f4d02(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_141885695f4d02(previous, value):
    return value

def _equal_141885695f4d02(left, right):
    return left == right

def _zero_3cae4f8a99b75d():
    return None

def _copy_3cae4f8a99b75d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3cae4f8a99b75d(previous, value):
    return value

def _equal_3cae4f8a99b75d(left, right):
    return left == right

def _zero_3bb2445c2e0182():
    return None

def _copy_3bb2445c2e0182(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3bb2445c2e0182(previous, value):
    return value

def _equal_3bb2445c2e0182(left, right):
    return left == right

def _zero_9ac46bd487e389():
    return None

def _copy_9ac46bd487e389(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9ac46bd487e389(previous, value):
    return value

def _equal_9ac46bd487e389(left, right):
    return left == right

def _zero_97ea5c2c70cb8d():
    return None

def _copy_97ea5c2c70cb8d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_97ea5c2c70cb8d(previous, value):
    return value

def _equal_97ea5c2c70cb8d(left, right):
    return left == right

def _zero_f815f33b202dec():
    return None

def _copy_f815f33b202dec(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_f815f33b202dec(previous, value):
    return value

def _equal_f815f33b202dec(left, right):
    return left == right

def _zero_1d131deab8bb3e():
    return None

def _copy_1d131deab8bb3e(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_1d131deab8bb3e(previous, value):
    return value

def _equal_1d131deab8bb3e(left, right):
    return left == right

def _zero_c20c2f8f3f45cc():
    return None

def _copy_c20c2f8f3f45cc(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_c20c2f8f3f45cc(previous, value):
    return value

def _equal_c20c2f8f3f45cc(left, right):
    return left == right

def _zero_a9ffc87a58e786():
    return None

def _copy_a9ffc87a58e786(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_a9ffc87a58e786(previous, value):
    return value

def _equal_a9ffc87a58e786(left, right):
    return left == right

def _zero_3fadd7d0ee056d():
    return None

def _copy_3fadd7d0ee056d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3fadd7d0ee056d(previous, value):
    return value

def _equal_3fadd7d0ee056d(left, right):
    return left == right

def _zero_94d057deab5fca():
    return None

def _copy_94d057deab5fca(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_94d057deab5fca(previous, value):
    return value

def _equal_94d057deab5fca(left, right):
    return left == right

def _zero_a9ac87486f03fc():
    return None

def _copy_a9ac87486f03fc(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_a9ac87486f03fc(previous, value):
    return value

def _equal_a9ac87486f03fc(left, right):
    return left == right

def _zero_8a2338099b6597():
    return None

def _copy_8a2338099b6597(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_8a2338099b6597(previous, value):
    return value

def _equal_8a2338099b6597(left, right):
    return left == right

def _zero_eced0ae29df9d7():
    return None

def _copy_eced0ae29df9d7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_eced0ae29df9d7(previous, value):
    return value

def _equal_eced0ae29df9d7(left, right):
    return left == right

def _zero_9d244c8207c0e7():
    return None

def _copy_9d244c8207c0e7(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9d244c8207c0e7(previous, value):
    return value

def _equal_9d244c8207c0e7(left, right):
    return left == right

def _zero_d8847f56c7b987():
    return None

def _copy_d8847f56c7b987(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_d8847f56c7b987(previous, value):
    return value

def _equal_d8847f56c7b987(left, right):
    return left == right

def _zero_9be3972a976d0c():
    return None

def _copy_9be3972a976d0c(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9be3972a976d0c(previous, value):
    return value

def _equal_9be3972a976d0c(left, right):
    return left == right

def _zero_765b31aad12408():
    return None

def _copy_765b31aad12408(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_765b31aad12408(previous, value):
    return value

def _equal_765b31aad12408(left, right):
    return left == right

def _zero_9362493d4f1905():
    return None

def _copy_9362493d4f1905(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9362493d4f1905(previous, value):
    return value

def _equal_9362493d4f1905(left, right):
    return left == right

def _zero_8c7fe72ef95c07():
    return None

def _copy_8c7fe72ef95c07(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_8c7fe72ef95c07(previous, value):
    return value

def _equal_8c7fe72ef95c07(left, right):
    return left == right

def _zero_cdae87055b2950():
    return None

def _copy_cdae87055b2950(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_cdae87055b2950(previous, value):
    return value

def _equal_cdae87055b2950(left, right):
    return left == right

def _zero_6a24832e9242bf():
    return None

def _copy_6a24832e9242bf(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_6a24832e9242bf(previous, value):
    return value

def _equal_6a24832e9242bf(left, right):
    return left == right

def _zero_e7db962bb6f774():
    return None

def _copy_e7db962bb6f774(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_e7db962bb6f774(previous, value):
    return value

def _equal_e7db962bb6f774(left, right):
    return left == right

def _zero_5abfb61b217a7a():
    return None

def _copy_5abfb61b217a7a(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_5abfb61b217a7a(previous, value):
    return value

def _equal_5abfb61b217a7a(left, right):
    return left == right

def _zero_92469b14b6b95a():
    return None

def _copy_92469b14b6b95a(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_92469b14b6b95a(previous, value):
    return value

def _equal_92469b14b6b95a(left, right):
    return left == right

def _zero_789c2abe4fd50d():
    return None

def _copy_789c2abe4fd50d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_789c2abe4fd50d(previous, value):
    return value

def _equal_789c2abe4fd50d(left, right):
    return left == right

def _zero_d6d3d99f4428c1():
    return 0

def _copy_d6d3d99f4428c1(value, deep=False):
    return value

def _store_d6d3d99f4428c1(previous, value):
    return value

def _equal_d6d3d99f4428c1(left, right):
    return left == right

def _zero_073f6ba6801047():
    return 0

def _copy_073f6ba6801047(value, deep=False):
    return value

def _store_073f6ba6801047(previous, value):
    return value

def _equal_073f6ba6801047(left, right):
    return left == right

def _zero_78fe137819865d():
    return 0

def _copy_78fe137819865d(value, deep=False):
    return value

def _store_78fe137819865d(previous, value):
    return value

def _equal_78fe137819865d(left, right):
    return left == right

def _zero_37f3a8b5d63c0d():
    return 0

def _copy_37f3a8b5d63c0d(value, deep=False):
    return value

def _store_37f3a8b5d63c0d(previous, value):
    return value

def _equal_37f3a8b5d63c0d(left, right):
    return left == right

def _zero_f6594df3739460():
    return 0

def _copy_f6594df3739460(value, deep=False):
    return value

def _store_f6594df3739460(previous, value):
    return value

def _equal_f6594df3739460(left, right):
    return left == right

def _zero_84d59dd25f4660():
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(_zero_cf47aa713f0633(), _zero_722c8d56560652(), _zero_1150e0ca726c9d())

def _copy_84d59dd25f4660(value, deep=False):
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963(_copy_cf47aa713f0633(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_1150e0ca726c9d(value._read(2), deep))

def _store_84d59dd25f4660(previous, value):
    if not isinstance(previous, unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_0dd0cab963):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    return previous

def _equal_84d59dd25f4660(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_1150e0ca726c9d(left._read(2), right._read(2))

def _zero_692836e9e7048d():
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(_zero_955e10d7ec5e6b(), _zero_0fd61173dc5ccb(), _zero_cf47aa713f0633(), _zero_c5420c76241662(), _zero_cf47aa713f0633())

def _copy_692836e9e7048d(value, deep=False):
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71(_copy_955e10d7ec5e6b(value._read(0), deep), _copy_0fd61173dc5ccb(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_c5420c76241662(value._read(3), deep), _copy_cf47aa713f0633(value._read(4), deep))

def _store_692836e9e7048d(previous, value):
    if not isinstance(previous, unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_AsyncGenerator_44aceecd71):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_692836e9e7048d(left, right):
    return _equal_955e10d7ec5e6b(left._read(0), right._read(0)) and _equal_0fd61173dc5ccb(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_c5420c76241662(left._read(3), right._read(3)) and _equal_cf47aa713f0633(left._read(4), right._read(4))

def _zero_8dd9040755b48a():
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(_zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_5abfb61b217a7a())

def _copy_8dd9040755b48a(value, deep=False):
    return unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb(_copy_25eaeffadb79e2(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_5abfb61b217a7a(value._read(3), deep))

def _store_8dd9040755b48a(previous, value):
    if not isinstance(previous, unit_de5d9bd8d77f.Type_t2p_rt_async_generator_ts_DelegatedItera_178cf42bdb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_8dd9040755b48a(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_5abfb61b217a7a(left._read(3), right._read(3))

def _zero_cfe2f0202b474f():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_cfe2f0202b474f(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_cfe2f0202b474f(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_cfe2f0202b474f(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_630eb749d9f5a2():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_630eb749d9f5a2(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_630eb749d9f5a2(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_630eb749d9f5a2(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_727007d6092668():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(_zero_610c774f96af8c(), _zero_53c580655e79f7(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_727007d6092668(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(_copy_610c774f96af8c(value._read(0), deep), _copy_53c580655e79f7(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_727007d6092668(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, _store_53c580655e79f7(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_727007d6092668(left, right):
    return _equal_610c774f96af8c(left._read(0), right._read(0)) and _equal_53c580655e79f7(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_8be4019fefdd71():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_zero_c4c6dfa582008f(), _zero_870fcc7e178af6())

def _copy_8be4019fefdd71(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_copy_c4c6dfa582008f(value._read(0), deep), _copy_870fcc7e178af6(value._read(1), deep))

def _store_8be4019fefdd71(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_8be4019fefdd71(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_870fcc7e178af6(left._read(1), right._read(1))

def _zero_ca01a3edf303ac():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_ca01a3edf303ac(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_copy_722c8d56560652(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_ca01a3edf303ac(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_ca01a3edf303ac(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_c5d49321de3398():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_zero_db4fb8d6e37c5d(), _zero_1150e0ca726c9d(), _zero_722c8d56560652(), _zero_870fcc7e178af6(), _zero_5abfb61b217a7a(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_5c6b02d3f12fa9(), _zero_32d72f07c54f67(), _zero_e62c292f220991(), _zero_290a81b0916fed())

def _copy_c5d49321de3398(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_copy_db4fb8d6e37c5d(value._read(0), deep), _copy_1150e0ca726c9d(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_870fcc7e178af6(value._read(3), deep), _copy_5abfb61b217a7a(value._read(4), deep), _copy_722c8d56560652(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_5c6b02d3f12fa9(value._read(9), deep), _copy_32d72f07c54f67(value._read(10), deep), _copy_e62c292f220991(value._read(11), deep), _copy_290a81b0916fed(value._read(12), deep))

def _store_c5d49321de3398(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_722c8d56560652(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_c5d49321de3398(left, right):
    return _equal_db4fb8d6e37c5d(left._read(0), right._read(0)) and _equal_1150e0ca726c9d(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_870fcc7e178af6(left._read(3), right._read(3)) and _equal_5abfb61b217a7a(left._read(4), right._read(4)) and _equal_722c8d56560652(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_5c6b02d3f12fa9(left._read(9), right._read(9)) and _equal_32d72f07c54f67(left._read(10), right._read(10)) and _equal_e62c292f220991(left._read(11), right._read(11)) and _equal_290a81b0916fed(left._read(12), right._read(12))

def _zero_d2da8ac6a07fe1():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_zero_c4c6dfa582008f(), _zero_a3171f24c2de0e())

def _copy_d2da8ac6a07fe1(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_copy_c4c6dfa582008f(value._read(0), deep), _copy_a3171f24c2de0e(value._read(1), deep))

def _store_d2da8ac6a07fe1(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_d2da8ac6a07fe1(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_a3171f24c2de0e(left._read(1), right._read(1))

def _zero_06a4726e153eab():
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(_zero_be596f1864d39b(), _zero_be596f1864d39b())

def _copy_06a4726e153eab(value, deep=False):
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(_copy_be596f1864d39b(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep))

def _store_06a4726e153eab(previous, value):
    if not isinstance(previous, unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_06a4726e153eab(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))

def _zero_fade4d2d964dbd():
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(_zero_be596f1864d39b(), _zero_cf47aa713f0633())

def _copy_fade4d2d964dbd(value, deep=False):
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_fade4d2d964dbd(previous, value):
    if not isinstance(previous, unit_524762336638.Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_fade4d2d964dbd(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_be7d19d4681d72():
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(_zero_25eaeffadb79e2(), _zero_be596f1864d39b())

def _copy_be7d19d4681d72(value, deep=False):
    return unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(_copy_25eaeffadb79e2(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep))

def _store_be7d19d4681d72(previous, value):
    if not isinstance(previous, unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_be7d19d4681d72(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))

def _zero_e3069fa03aa5dc():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354(_zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_e3069fa03aa5dc(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354(_copy_c4c6dfa582008f(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep))

def _store_e3069fa03aa5dc(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_e3069fa03aa5dc(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1))

def _zero_176172410fca8b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_722c8d56560652(), _zero_25eaeffadb79e2())

def _copy_176172410fca8b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_176172410fca8b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_176172410fca8b(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_c626dc363360bb():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_zero_870fcc7e178af6(), _zero_870fcc7e178af6(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633(), _zero_f50207fca4beaf())

def _copy_c626dc363360bb(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_copy_870fcc7e178af6(value._read(0), deep), _copy_870fcc7e178af6(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_f50207fca4beaf(value._read(4), deep))

def _store_c626dc363360bb(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_f50207fca4beaf(previous._peek(4), field4))
    return previous

def _equal_c626dc363360bb(left, right):
    return _equal_870fcc7e178af6(left._read(0), right._read(0)) and _equal_870fcc7e178af6(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_f50207fca4beaf(left._read(4), right._read(4))

def _zero_e65bb371d2cd07():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(_zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_5d40b334e8b0bf())

def _copy_e65bb371d2cd07(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(_copy_25eaeffadb79e2(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_5d40b334e8b0bf(value._read(3), deep))

def _store_e65bb371d2cd07(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_e65bb371d2cd07(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_5d40b334e8b0bf(left._read(3), right._read(3))

def _zero_1348df35af4511():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(_zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_1348df35af4511(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_1348df35af4511(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_1348df35af4511(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_12959045cee0a0():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_zero_c4c6dfa582008f(), _zero_f815f33b202dec(), _zero_8c7fe72ef95c07(), _zero_25eaeffadb79e2())

def _copy_12959045cee0a0(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_copy_c4c6dfa582008f(value._read(0), deep), _copy_f815f33b202dec(value._read(1), deep), _copy_8c7fe72ef95c07(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_12959045cee0a0(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_12959045cee0a0(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_f815f33b202dec(left._read(1), right._read(1)) and _equal_8c7fe72ef95c07(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_5d0463bbe2441f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_5d0463bbe2441f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_5d0463bbe2441f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_5d0463bbe2441f(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_2a346cd6907589():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_zero_722c8d56560652(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_2a346cd6907589(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_copy_722c8d56560652(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_2a346cd6907589(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_2a346cd6907589(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_2af3a17dcfec0f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_zero_be596f1864d39b(), _zero_722c8d56560652())

def _copy_2af3a17dcfec0f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_copy_be596f1864d39b(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_2af3a17dcfec0f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_2af3a17dcfec0f(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_5fd2aabccec0a2():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_zero_7151989bb41cfb(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_5fd2aabccec0a2(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_copy_7151989bb41cfb(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_5fd2aabccec0a2(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsByteView_8944____997db09a24):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_5fd2aabccec0a2(left, right):
    return _equal_7151989bb41cfb(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_c14147f4458f9b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_zero_cf47aa713f0633())

def _copy_c14147f4458f9b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_copy_cf47aa713f0633(value._read(0), deep))

def _store_c14147f4458f9b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_c14147f4458f9b(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_d79180cf7320ab():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_zero_722c8d56560652(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_d79180cf7320ab(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_copy_722c8d56560652(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_d79180cf7320ab(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_d79180cf7320ab(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_23d0b2766f9122():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_zero_722c8d56560652(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_722c8d56560652())

def _copy_23d0b2766f9122(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_copy_722c8d56560652(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep))

def _store_23d0b2766f9122(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    return previous

def _equal_23d0b2766f9122(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3))

def _zero_c2ebc3e34ac53c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_zero_e7db962bb6f774())

def _copy_c2ebc3e34ac53c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_copy_e7db962bb6f774(value._read(0), deep))

def _store_c2ebc3e34ac53c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_c2ebc3e34ac53c(left, right):
    return _equal_e7db962bb6f774(left._read(0), right._read(0))

def _zero_6232dd08cc18f3():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2())

def _copy_6232dd08cc18f3(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_6232dd08cc18f3(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_6232dd08cc18f3(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_dcaee5e1ec2b4f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_zero_f1ca25e7a6e0a6(), _zero_a6c453af4b1e8d())

def _copy_dcaee5e1ec2b4f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_a6c453af4b1e8d(value._read(1), deep))

def _store_dcaee5e1ec2b4f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_dcaee5e1ec2b4f(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_a6c453af4b1e8d(left._read(1), right._read(1))

def _zero_d468c2c2a01066():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_zero_c4c6dfa582008f(), _zero_f815f33b202dec(), _zero_9ac46bd487e389())

def _copy_d468c2c2a01066(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_copy_c4c6dfa582008f(value._read(0), deep), _copy_f815f33b202dec(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_d468c2c2a01066(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_d468c2c2a01066(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_f815f33b202dec(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_ffa7798710883c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_6594d632575f7a(), _zero_3d23029fde3656(), _zero_cf47aa713f0633(), _zero_bd2038ed2e069f(), _zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_870fcc7e178af6())

def _copy_ffa7798710883c(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_copy_722c8d56560652(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_6594d632575f7a(value._read(3), deep), _copy_3d23029fde3656(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_bd2038ed2e069f(value._read(6), deep), _copy_722c8d56560652(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_25eaeffadb79e2(value._read(10), deep), _copy_c4c6dfa582008f(value._read(11), deep), _copy_f1ca25e7a6e0a6(value._read(12), deep), _copy_870fcc7e178af6(value._read(13), deep))

def _store_ffa7798710883c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_3d23029fde3656(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, _store_bd2038ed2e069f(previous._peek(6), field6))
    previous._write(7, _store_722c8d56560652(previous._peek(7), field7))
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    return previous

def _equal_ffa7798710883c(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_6594d632575f7a(left._read(3), right._read(3)) and _equal_3d23029fde3656(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_bd2038ed2e069f(left._read(6), right._read(6)) and _equal_722c8d56560652(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_25eaeffadb79e2(left._read(10), right._read(10)) and _equal_c4c6dfa582008f(left._read(11), right._read(11)) and _equal_f1ca25e7a6e0a6(left._read(12), right._read(12)) and _equal_870fcc7e178af6(left._read(13), right._read(13))

def _zero_2dcceee2ac4ed5():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_zero_cf47aa713f0633(), _zero_722c8d56560652(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_2dcceee2ac4ed5(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_copy_cf47aa713f0633(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_2dcceee2ac4ed5(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_2dcceee2ac4ed5(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_0be14b106d6fca():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_0be14b106d6fca(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_0be14b106d6fca(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_0be14b106d6fca(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_f89beb651a1347():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_f89beb651a1347(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_f89beb651a1347(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_f89beb651a1347(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_9bf70581218179():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_zero_919629444f8002(), _zero_4bba190d28f197())

def _copy_9bf70581218179(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_copy_919629444f8002(value._read(0), deep), _copy_4bba190d28f197(value._read(1), deep))

def _store_9bf70581218179(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_9bf70581218179(left, right):
    return _equal_919629444f8002(left._read(0), right._read(0)) and _equal_4bba190d28f197(left._read(1), right._read(1))

def _zero_370e326ae3931b():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_370e326ae3931b(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_370e326ae3931b(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_370e326ae3931b(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_b4c7094173daf7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_b4c7094173daf7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_b4c7094173daf7(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_b4c7094173daf7(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_aeca0205278f23():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294(_zero_722c8d56560652())

def _copy_aeca0205278f23(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294(_copy_722c8d56560652(value._read(0), deep))

def _store_aeca0205278f23(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294):
        return value
    field0 = value._read(0)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    return previous

def _equal_aeca0205278f23(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0))

def _zero_8cce177828b719():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140(_zero_765b31aad12408(), _zero_765b31aad12408(), _zero_765b31aad12408(), _zero_765b31aad12408(), _zero_765b31aad12408(), _zero_765b31aad12408())

def _copy_8cce177828b719(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140(_copy_765b31aad12408(value._read(0), deep), _copy_765b31aad12408(value._read(1), deep), _copy_765b31aad12408(value._read(2), deep), _copy_765b31aad12408(value._read(3), deep), _copy_765b31aad12408(value._read(4), deep), _copy_765b31aad12408(value._read(5), deep))

def _store_8cce177828b719(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_8cce177828b719(left, right):
    return _equal_765b31aad12408(left._read(0), right._read(0)) and _equal_765b31aad12408(left._read(1), right._read(1)) and _equal_765b31aad12408(left._read(2), right._read(2)) and _equal_765b31aad12408(left._read(3), right._read(3)) and _equal_765b31aad12408(left._read(4), right._read(4)) and _equal_765b31aad12408(left._read(5), right._read(5))

def _zero_80e3a762cc1b5f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_zero_be596f1864d39b(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_80e3a762cc1b5f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_copy_be596f1864d39b(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_f1ca25e7a6e0a6(value._read(6), deep))

def _store_80e3a762cc1b5f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    return previous

def _equal_80e3a762cc1b5f(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_f1ca25e7a6e0a6(left._read(6), right._read(6))

def _zero_45978488884b1e():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b(_zero_870fcc7e178af6(), _zero_722c8d56560652(), _zero_cf47aa713f0633(), _zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_45978488884b1e(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b(_copy_870fcc7e178af6(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_be596f1864d39b(value._read(3), deep), _copy_be596f1864d39b(value._read(4), deep), _copy_be596f1864d39b(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep))

def _store_45978488884b1e(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_45978488884b1e(left, right):
    return _equal_870fcc7e178af6(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_be596f1864d39b(left._read(3), right._read(3)) and _equal_be596f1864d39b(left._read(4), right._read(4)) and _equal_be596f1864d39b(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7))

def _zero_eb93bedf6506e9():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(_zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_722c8d56560652())

def _copy_eb93bedf6506e9(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(_copy_722c8d56560652(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep))

def _store_eb93bedf6506e9(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    return previous

def _equal_eb93bedf6506e9(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3))

def _zero_cee47c712bd5b1():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(_zero_c4c6dfa582008f(), _zero_722c8d56560652())

def _copy_cee47c712bd5b1(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(_copy_c4c6dfa582008f(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_cee47c712bd5b1(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_cee47c712bd5b1(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_237eedbd3da3bc():
    return unit_e9780ac52faa.Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(_zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_237eedbd3da3bc(value, deep=False):
    return unit_e9780ac52faa.Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_cf47aa713f0633(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep))

def _store_237eedbd3da3bc(previous, value):
    if not isinstance(previous, unit_e9780ac52faa.Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_237eedbd3da3bc(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_cf47aa713f0633(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7))

def _zero_322ef5d8d22882():
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(_zero_870fcc7e178af6(), _zero_10cea069dbdf86(), _zero_870fcc7e178af6())

def _copy_322ef5d8d22882(value, deep=False):
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(_copy_870fcc7e178af6(value._read(0), deep), _copy_10cea069dbdf86(value._read(1), deep), _copy_870fcc7e178af6(value._read(2), deep))

def _store_322ef5d8d22882(previous, value):
    if not isinstance(previous, unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_322ef5d8d22882(left, right):
    return _equal_870fcc7e178af6(left._read(0), right._read(0)) and _equal_10cea069dbdf86(left._read(1), right._read(1)) and _equal_870fcc7e178af6(left._read(2), right._read(2))

def _zero_dc006b1d0daf18():
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(_zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_870fcc7e178af6())

def _copy_dc006b1d0daf18(value, deep=False):
    return unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(_copy_25eaeffadb79e2(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_870fcc7e178af6(value._read(2), deep))

def _store_dc006b1d0daf18(previous, value):
    if not isinstance(previous, unit_1165fc0d5f66.Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, field2)
    return previous

def _equal_dc006b1d0daf18(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_870fcc7e178af6(left._read(2), right._read(2))

def _zero_ea7a922ee4860d():
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(_zero_f1ca25e7a6e0a6(), _zero_870fcc7e178af6(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_3bb2445c2e0182())

def _copy_ea7a922ee4860d(value, deep=False):
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(_copy_f1ca25e7a6e0a6(value._read(0), deep), _copy_870fcc7e178af6(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep), _copy_3bb2445c2e0182(value._read(4), deep))

def _store_ea7a922ee4860d(previous, value):
    if not isinstance(previous, unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    previous._write(4, field4)
    return previous

def _equal_ea7a922ee4860d(left, right):
    return _equal_f1ca25e7a6e0a6(left._read(0), right._read(0)) and _equal_870fcc7e178af6(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3)) and _equal_3bb2445c2e0182(left._read(4), right._read(4))

def _zero_316860c67d3eae():
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(_zero_be596f1864d39b(), _zero_cf47aa713f0633())

def _copy_316860c67d3eae(value, deep=False):
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_316860c67d3eae(previous, value):
    if not isinstance(previous, unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_316860c67d3eae(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_ec89827fb77bcf():
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(_zero_722c8d56560652(), _zero_722c8d56560652())

def _copy_ec89827fb77bcf(value, deep=False):
    return unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_ec89827fb77bcf(previous, value):
    if not isinstance(previous, unit_f957848ece40.Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_ec89827fb77bcf(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_8fccab2161fab9():
    return unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(_zero_0fd61173dc5ccb(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_5abfb61b217a7a(), _zero_25eaeffadb79e2(), _zero_722c8d56560652())

def _copy_8fccab2161fab9(value, deep=False):
    return unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b(_copy_0fd61173dc5ccb(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_722c8d56560652(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_722c8d56560652(value._read(7), deep), _copy_722c8d56560652(value._read(8), deep), _copy_5abfb61b217a7a(value._read(9), deep), _copy_25eaeffadb79e2(value._read(10), deep), _copy_722c8d56560652(value._read(11), deep))

def _store_8fccab2161fab9(previous, value):
    if not isinstance(previous, unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_762___f0ac07710b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_722c8d56560652(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, _store_722c8d56560652(previous._peek(7), field7))
    previous._write(8, _store_722c8d56560652(previous._peek(8), field8))
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, _store_722c8d56560652(previous._peek(11), field11))
    return previous

def _equal_8fccab2161fab9(left, right):
    return _equal_0fd61173dc5ccb(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_722c8d56560652(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_722c8d56560652(left._read(7), right._read(7)) and _equal_722c8d56560652(left._read(8), right._read(8)) and _equal_5abfb61b217a7a(left._read(9), right._read(9)) and _equal_25eaeffadb79e2(left._read(10), right._read(10)) and _equal_722c8d56560652(left._read(11), right._read(11))

def _zero_94362f65984bc1():
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(_zero_c4c6dfa582008f(), _zero_cf47aa713f0633())

def _copy_94362f65984bc1(value, deep=False):
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(_copy_c4c6dfa582008f(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_94362f65984bc1(previous, value):
    if not isinstance(previous, unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_94362f65984bc1(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_243dc8af8f6951():
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(_zero_cf47aa713f0633(), _zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_243dc8af8f6951(value, deep=False):
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(_copy_cf47aa713f0633(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_243dc8af8f6951(previous, value):
    if not isinstance(previous, unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_243dc8af8f6951(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_46b95157ee4aca():
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_46b95157ee4aca(value, deep=False):
    return unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_46b95157ee4aca(previous, value):
    if not isinstance(previous, unit_3059049e9250.Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_46b95157ee4aca(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_793c8dda3cf368():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_793c8dda3cf368(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep))

def _store_793c8dda3cf368(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_7f9c90d52e):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    return previous

def _equal_793c8dda3cf368(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9))

def _zero_5ac69304868337():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_5ac69304868337(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_cf47aa713f0633(value._read(10), deep))

def _store_5ac69304868337(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_ce3a23c777):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    return previous

def _equal_5ac69304868337(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_cf47aa713f0633(left._read(10), right._read(10))

def _zero_adf5b126683b4a():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_be596f1864d39b())

def _copy_adf5b126683b4a(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_be596f1864d39b(value._read(9), deep))

def _store_adf5b126683b4a(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_02fa3faeb7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    return previous

def _equal_adf5b126683b4a(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_be596f1864d39b(left._read(9), right._read(9))

def _zero_f7beeb07a467b6():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f())

def _copy_f7beeb07a467b6(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_f7beeb07a467b6(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bc7df54d13):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_f7beeb07a467b6(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_19f1771d87eb8b():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(_zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_19f1771d87eb8b(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_19f1771d87eb8b(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_19f1771d87eb8b(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_be1e05d4775a2a():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_be596f1864d39b())

def _copy_be1e05d4775a2a(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_cf47aa713f0633(value._read(10), deep), _copy_cf47aa713f0633(value._read(11), deep), _copy_cf47aa713f0633(value._read(12), deep), _copy_cf47aa713f0633(value._read(13), deep), _copy_be596f1864d39b(value._read(14), deep))

def _store_be1e05d4775a2a(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_df21cb45c5):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    field14 = value._read(14)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    previous._write(14, field14)
    return previous

def _equal_be1e05d4775a2a(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_cf47aa713f0633(left._read(10), right._read(10)) and _equal_cf47aa713f0633(left._read(11), right._read(11)) and _equal_cf47aa713f0633(left._read(12), right._read(12)) and _equal_cf47aa713f0633(left._read(13), right._read(13)) and _equal_be596f1864d39b(left._read(14), right._read(14))

def _zero_e6a33c3db57e5e():
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_e6a33c3db57e5e(value, deep=False):
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_e6a33c3db57e5e(previous, value):
    if not isinstance(previous, unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_e6a33c3db57e5e(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_363fbe4eaf90d2():
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_363fbe4eaf90d2(value, deep=False):
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_363fbe4eaf90d2(previous, value):
    if not isinstance(previous, unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_363fbe4eaf90d2(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_1454fb5358c84a():
    return unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(_zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_1454fb5358c84a(value, deep=False):
    return unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_1454fb5358c84a(previous, value):
    if not isinstance(previous, unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_1454fb5358c84a(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_58e170b3f2336f():
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977(_zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f())

def _copy_58e170b3f2336f(value, deep=False):
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_58e170b3f2336f(previous, value):
    if not isinstance(previous, unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_58e170b3f2336f(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_bc91f2cf8b82d5():
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633())

def _copy_bc91f2cf8b82d5(value, deep=False):
    return unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep))

def _store_bc91f2cf8b82d5(previous, value):
    if not isinstance(previous, unit_7170dd567298.Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_bc91f2cf8b82d5(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2))

def _zero_d5ae7c826b7c62():
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f())

def _copy_d5ae7c826b7c62(value, deep=False):
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_d5ae7c826b7c62(previous, value):
    if not isinstance(previous, unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportAttribute_598___587ebee3f1):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_d5ae7c826b7c62(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_00f0207b39a7ce():
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(_zero_c4c6dfa582008f(), _zero_bd466a82390a6b())

def _copy_00f0207b39a7ce(value, deep=False):
    return unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f(_copy_c4c6dfa582008f(value._read(0), deep), _copy_bd466a82390a6b(value._read(1), deep))

def _store_00f0207b39a7ce(previous, value):
    if not isinstance(previous, unit_083d643c8e34.Type_t2p_rt_import_ts_JsImportRequest_665____1c30c8e57f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_00f0207b39a7ce(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_bd466a82390a6b(left._read(1), right._read(1))

def _zero_0bc8abf38bcea5():
    return unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(_zero_bef83a3cfde59c(), _zero_cf47aa713f0633())

def _copy_0bc8abf38bcea5(value, deep=False):
    return unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(_copy_bef83a3cfde59c(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_0bc8abf38bcea5(previous, value):
    if not isinstance(previous, unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_0bc8abf38bcea5(left, right):
    return _equal_bef83a3cfde59c(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_40f12106371aa5():
    return unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(_zero_c4c6dfa582008f(), _zero_be596f1864d39b())

def _copy_40f12106371aa5(value, deep=False):
    return unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(_copy_c4c6dfa582008f(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep))

def _store_40f12106371aa5(previous, value):
    if not isinstance(previous, unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_40f12106371aa5(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))

def _zero_84302641f915f8():
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_1028____e1581794af(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f())

def _copy_84302641f915f8(value, deep=False):
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_1028____e1581794af(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep))

def _store_84302641f915f8(previous, value):
    if not isinstance(previous, unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_1028____e1581794af):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_84302641f915f8(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2))

def _zero_24ef2a2e66eeb5():
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(_zero_be596f1864d39b(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_722c8d56560652(), _zero_f1ca25e7a6e0a6(), _zero_25eaeffadb79e2(), _zero_870fcc7e178af6(), _zero_f1ca25e7a6e0a6())

def _copy_24ef2a2e66eeb5(value, deep=False):
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(_copy_be596f1864d39b(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep), _copy_f1ca25e7a6e0a6(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_870fcc7e178af6(value._read(6), deep), _copy_f1ca25e7a6e0a6(value._read(7), deep))

def _store_24ef2a2e66eeb5(previous, value):
    if not isinstance(previous, unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_24ef2a2e66eeb5(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3)) and _equal_f1ca25e7a6e0a6(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_870fcc7e178af6(left._read(6), right._read(6)) and _equal_f1ca25e7a6e0a6(left._read(7), right._read(7))

def _zero_6c67d42dd2ffe9():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(_zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6(), _zero_e6982ed7e3e52e())

def _copy_6c67d42dd2ffe9(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595(_copy_c4c6dfa582008f(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_f1ca25e7a6e0a6(value._read(3), deep), _copy_e6982ed7e3e52e(value._read(4), deep))

def _store_6c67d42dd2ffe9(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_10_4aa42fd595):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_6c67d42dd2ffe9(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_f1ca25e7a6e0a6(left._read(3), right._read(3)) and _equal_e6982ed7e3e52e(left._read(4), right._read(4))

def _zero_91445e46a0e66b():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(_zero_1917ae050cf5fe(), _zero_b27d4251862e57())

def _copy_91445e46a0e66b(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2(_copy_1917ae050cf5fe(value._read(0), deep), _copy_b27d4251862e57(value._read(1), deep))

def _store_91445e46a0e66b(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_168a01fca2):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, _store_1917ae050cf5fe(previous._peek(0), field0))
    previous._write(1, field1)
    return previous

def _equal_91445e46a0e66b(left, right):
    return _equal_1917ae050cf5fe(left._read(0), right._read(0)) and _equal_b27d4251862e57(left._read(1), right._read(1))

def _zero_adbc7a75492478():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(_zero_25eaeffadb79e2(), _zero_8d92884d659b6f(), _zero_c4c6dfa582008f())

def _copy_adbc7a75492478(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056(_copy_25eaeffadb79e2(value._read(0), deep), _copy_8d92884d659b6f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep))

def _store_adbc7a75492478(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_860a985056):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_adbc7a75492478(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_8d92884d659b6f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2))

def _zero_20cfdfe6d8a74e():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(_zero_e74cb95900c667(), _zero_bfe6771c6544a6(), _zero_b27d4251862e57(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_20cfdfe6d8a74e(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200(_copy_e74cb95900c667(value._read(0), deep), _copy_bfe6771c6544a6(value._read(1), deep), _copy_b27d4251862e57(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep))

def _store_20cfdfe6d8a74e(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1589____d00aec6200):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_20cfdfe6d8a74e(left, right):
    return _equal_e74cb95900c667(left._read(0), right._read(0)) and _equal_bfe6771c6544a6(left._read(1), right._read(1)) and _equal_b27d4251862e57(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4))

def _zero_7a19afc30658ef():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_zero_474b9a2763946a(), _zero_c4c6dfa582008f(), _zero_f815f33b202dec(), _zero_9ac46bd487e389())

def _copy_7a19afc30658ef(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_copy_474b9a2763946a(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_f815f33b202dec(value._read(2), deep), _copy_9ac46bd487e389(value._read(3), deep))

def _store_7a19afc30658ef(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_7a19afc30658ef(left, right):
    return _equal_474b9a2763946a(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_f815f33b202dec(left._read(2), right._read(2)) and _equal_9ac46bd487e389(left._read(3), right._read(3))

def _zero_988464ed547062():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c20c2f8f3f45cc())

def _copy_988464ed547062(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c20c2f8f3f45cc(value._read(2), deep))

def _store_988464ed547062(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_988464ed547062(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c20c2f8f3f45cc(left._read(2), right._read(2))

def _zero_e0a190bbd474fc():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(_zero_9f81672d38f6d6(), _zero_cf47aa713f0633())

def _copy_e0a190bbd474fc(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(_copy_9f81672d38f6d6(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_e0a190bbd474fc(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_e0a190bbd474fc(left, right):
    return _equal_9f81672d38f6d6(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_1fde824d6eeb53():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(_zero_474b9a2763946a(), _zero_c4c6dfa582008f())

def _copy_1fde824d6eeb53(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(_copy_474b9a2763946a(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_1fde824d6eeb53(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_1fde824d6eeb53(left, right):
    return _equal_474b9a2763946a(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_a4517d047589ee():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(_zero_474b9a2763946a(), _zero_a9ffc87a58e786(), _zero_3fadd7d0ee056d(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_75995234d42b61(), _zero_62a5585981f349())

def _copy_a4517d047589ee(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(_copy_474b9a2763946a(value._read(0), deep), _copy_a9ffc87a58e786(value._read(1), deep), _copy_3fadd7d0ee056d(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_cf47aa713f0633(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_722c8d56560652(value._read(9), deep), _copy_75995234d42b61(value._read(10), deep), _copy_62a5585981f349(value._read(11), deep))

def _store_a4517d047589ee(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, _store_722c8d56560652(previous._peek(9), field9))
    previous._write(10, field10)
    previous._write(11, field11)
    return previous

def _equal_a4517d047589ee(left, right):
    return _equal_474b9a2763946a(left._read(0), right._read(0)) and _equal_a9ffc87a58e786(left._read(1), right._read(1)) and _equal_3fadd7d0ee056d(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_cf47aa713f0633(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_722c8d56560652(left._read(9), right._read(9)) and _equal_75995234d42b61(left._read(10), right._read(10)) and _equal_62a5585981f349(left._read(11), right._read(11))

def _zero_606e24626876fe():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(_zero_d4eec66fd519c5(), _zero_cf47aa713f0633())

def _copy_606e24626876fe(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(_copy_d4eec66fd519c5(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_606e24626876fe(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1486____57f3042224):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_606e24626876fe(left, right):
    return _equal_d4eec66fd519c5(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_4345e7f24b941c():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_zero_2e89a016242f63(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2(), _zero_94d057deab5fca(), _zero_97ea5c2c70cb8d(), _zero_789c2abe4fd50d(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_d4eec66fd519c5(), _zero_d4eec66fd519c5(), _zero_9ea4c5a67790dc(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_722c8d56560652())

def _copy_4345e7f24b941c(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_copy_2e89a016242f63(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_94d057deab5fca(value._read(4), deep), _copy_97ea5c2c70cb8d(value._read(5), deep), _copy_789c2abe4fd50d(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_d4eec66fd519c5(value._read(10), deep), _copy_d4eec66fd519c5(value._read(11), deep), _copy_9ea4c5a67790dc(value._read(12), deep), _copy_25eaeffadb79e2(value._read(13), deep), _copy_cf47aa713f0633(value._read(14), deep), _copy_cf47aa713f0633(value._read(15), deep), _copy_cf47aa713f0633(value._read(16), deep), _copy_25eaeffadb79e2(value._read(17), deep), _copy_722c8d56560652(value._read(18), deep))

def _store_4345e7f24b941c(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    field14 = value._read(14)
    field15 = value._read(15)
    field16 = value._read(16)
    field17 = value._read(17)
    field18 = value._read(18)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    previous._write(14, field14)
    previous._write(15, field15)
    previous._write(16, field16)
    previous._write(17, field17)
    previous._write(18, _store_722c8d56560652(previous._peek(18), field18))
    return previous

def _equal_4345e7f24b941c(left, right):
    return _equal_2e89a016242f63(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_94d057deab5fca(left._read(4), right._read(4)) and _equal_97ea5c2c70cb8d(left._read(5), right._read(5)) and _equal_789c2abe4fd50d(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_d4eec66fd519c5(left._read(10), right._read(10)) and _equal_d4eec66fd519c5(left._read(11), right._read(11)) and _equal_9ea4c5a67790dc(left._read(12), right._read(12)) and _equal_25eaeffadb79e2(left._read(13), right._read(13)) and _equal_cf47aa713f0633(left._read(14), right._read(14)) and _equal_cf47aa713f0633(left._read(15), right._read(15)) and _equal_cf47aa713f0633(left._read(16), right._read(16)) and _equal_25eaeffadb79e2(left._read(17), right._read(17)) and _equal_722c8d56560652(left._read(18), right._read(18))

def _zero_89de3fc5e1bac0():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_zero_cf47aa713f0633(), _zero_722c8d56560652())

def _copy_89de3fc5e1bac0(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_copy_cf47aa713f0633(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_89de3fc5e1bac0(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_89de3fc5e1bac0(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_366e6b2a8ba5f3():
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_2cc16fb7fd(_zero_f9adc43bc0c01c(), _zero_6594d632575f7a(), _zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_366e6b2a8ba5f3(value, deep=False):
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_2cc16fb7fd(_copy_f9adc43bc0c01c(value._read(0), deep), _copy_6594d632575f7a(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_366e6b2a8ba5f3(previous, value):
    if not isinstance(previous, unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_2cc16fb7fd):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_366e6b2a8ba5f3(left, right):
    return _equal_f9adc43bc0c01c(left._read(0), right._read(0)) and _equal_6594d632575f7a(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_76985d770220c8():
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_a961a874ee(_zero_cf47aa713f0633(), _zero_a618905ecbd1f0(), _zero_25eaeffadb79e2(), _zero_b43f2ab3a39130(), _zero_c4c6dfa582008f())

def _copy_76985d770220c8(value, deep=False):
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_a961a874ee(_copy_cf47aa713f0633(value._read(0), deep), _copy_a618905ecbd1f0(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_b43f2ab3a39130(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep))

def _store_76985d770220c8(previous, value):
    if not isinstance(previous, unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_a961a874ee):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, field0)
    previous._write(1, _store_a618905ecbd1f0(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_76985d770220c8(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_a618905ecbd1f0(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_b43f2ab3a39130(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4))

def _zero_a12852669deee4():
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_c7284ca5ef(_zero_48dfed9e430384(), _zero_25eaeffadb79e2(), _zero_ad6faea3527c49(), _zero_ad6faea3527c49(), _zero_ad6faea3527c49(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_a12852669deee4(value, deep=False):
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_c7284ca5ef(_copy_48dfed9e430384(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_ad6faea3527c49(value._read(2), deep), _copy_ad6faea3527c49(value._read(3), deep), _copy_ad6faea3527c49(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep))

def _store_a12852669deee4(previous, value):
    if not isinstance(previous, unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_c7284ca5ef):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, _store_48dfed9e430384(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, _store_ad6faea3527c49(previous._peek(2), field2))
    previous._write(3, _store_ad6faea3527c49(previous._peek(3), field3))
    previous._write(4, _store_ad6faea3527c49(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_a12852669deee4(left, right):
    return _equal_48dfed9e430384(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_ad6faea3527c49(left._read(2), right._read(2)) and _equal_ad6faea3527c49(left._read(3), right._read(3)) and _equal_ad6faea3527c49(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7))

def _zero_6b3b695587f46a():
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_a539412316(_zero_be596f1864d39b(), _zero_9ee2a634422638())

def _copy_6b3b695587f46a(value, deep=False):
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_a539412316(_copy_be596f1864d39b(value._read(0), deep), _copy_9ee2a634422638(value._read(1), deep))

def _store_6b3b695587f46a(previous, value):
    if not isinstance(previous, unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_a539412316):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_6b3b695587f46a(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_9ee2a634422638(left._read(1), right._read(1))

def _zero_d5f1857d3e2abd():
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(_zero_cf47aa713f0633(), _zero_722c8d56560652())

def _copy_d5f1857d3e2abd(value, deep=False):
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(_copy_cf47aa713f0633(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_d5f1857d3e2abd(previous, value):
    if not isinstance(previous, unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_d5f1857d3e2abd(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_7f2af4dba5bf09():
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIdenti_a428817c2e(_zero_9ee2a634422638())

def _copy_7f2af4dba5bf09(value, deep=False):
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIdenti_a428817c2e(_copy_9ee2a634422638(value._read(0), deep))

def _store_7f2af4dba5bf09(previous, value):
    if not isinstance(previous, unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIdenti_a428817c2e):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_7f2af4dba5bf09(left, right):
    return _equal_9ee2a634422638(left._read(0), right._read(0))

def _zero_c47e3334b00e36():
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIdenti_6be9155ad6(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_a618905ecbd1f0())

def _copy_c47e3334b00e36(value, deep=False):
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIdenti_6be9155ad6(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_a618905ecbd1f0(value._read(2), deep))

def _store_c47e3334b00e36(previous, value):
    if not isinstance(previous, unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeIdenti_6be9155ad6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_a618905ecbd1f0(previous._peek(2), field2))
    return previous

def _equal_c47e3334b00e36(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_a618905ecbd1f0(left._read(2), right._read(2))

def _zero_92f9a9e2def430():
    return unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b(_zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633())

def _copy_92f9a9e2def430(value, deep=False):
    return unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b(_copy_c4c6dfa582008f(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_722c8d56560652(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep))

def _store_92f9a9e2def430(previous, value):
    if not isinstance(previous, unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, _store_722c8d56560652(previous._peek(7), field7))
    previous._write(8, field8)
    previous._write(9, field9)
    return previous

def _equal_92f9a9e2def430(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_722c8d56560652(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9))

def _zero_af5466c13e300b():
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(_zero_c4c6dfa582008f(), _zero_722c8d56560652())

def _copy_af5466c13e300b(value, deep=False):
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89(_copy_c4c6dfa582008f(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep))

def _store_af5466c13e300b(previous, value):
    if not isinstance(previous, unit_82fe66313db2.Type_t2p_rt_private_fields_ts_ClassFieldKey_3_667976ac89):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    return previous

def _equal_af5466c13e300b(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1))

def _zero_c7ea36b27c1ff9():
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(_zero_a3171f24c2de0e(), _zero_c4c6dfa582008f(), _zero_722c8d56560652())

def _copy_c7ea36b27c1ff9(value, deep=False):
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Field_459____3ddcced144(_copy_a3171f24c2de0e(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep))

def _store_c7ea36b27c1ff9(previous, value):
    if not isinstance(previous, unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Field_459____3ddcced144):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    return previous

def _equal_c7ea36b27c1ff9(left, right):
    return _equal_a3171f24c2de0e(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2))

def _zero_6c9d5c34285000():
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(_zero_91c46454a6a412())

def _copy_6c9d5c34285000(value, deep=False):
    return unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c(_copy_91c46454a6a412(value._read(0), deep))

def _store_6c9d5c34285000(previous, value):
    if not isinstance(previous, unit_82fe66313db2.Type_t2p_rt_private_fields_ts_Fields_528____07a41f2a4c):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_6c9d5c34285000(left, right):
    return _equal_91c46454a6a412(left._read(0), right._read(0))

def _zero_d11195829e9c2d():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(_zero_f9adc43bc0c01c(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652(), _zero_25eaeffadb79e2())

def _copy_d11195829e9c2d(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(_copy_f9adc43bc0c01c(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_722c8d56560652(value._read(3), deep), _copy_722c8d56560652(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep))

def _store_d11195829e9c2d(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, _store_722c8d56560652(previous._peek(3), field3))
    previous._write(4, _store_722c8d56560652(previous._peek(4), field4))
    previous._write(5, field5)
    return previous

def _equal_d11195829e9c2d(left, right):
    return _equal_f9adc43bc0c01c(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_722c8d56560652(left._read(3), right._read(3)) and _equal_722c8d56560652(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5))

def _zero_b240268a73a4ff():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_zero_722c8d56560652(), _zero_722c8d56560652(), _zero_722c8d56560652())

def _copy_b240268a73a4ff(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(_copy_722c8d56560652(value._read(0), deep), _copy_722c8d56560652(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep))

def _store_b240268a73a4ff(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, _store_722c8d56560652(previous._peek(1), field1))
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    return previous

def _equal_b240268a73a4ff(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_722c8d56560652(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2))

def _zero_f9ebd128b5aaa1():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(_zero_cf47aa713f0633())

def _copy_f9ebd128b5aaa1(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(_copy_cf47aa713f0633(value._read(0), deep))

def _store_f9ebd128b5aaa1(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_f9ebd128b5aaa1(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_a8a36a75d84cdf():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(_zero_25eaeffadb79e2())

def _copy_a8a36a75d84cdf(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(_copy_25eaeffadb79e2(value._read(0), deep))

def _store_a8a36a75d84cdf(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_a8a36a75d84cdf(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0))

def _zero_26e23042bec21c():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134(_zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_26e23042bec21c(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134(_copy_722c8d56560652(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep))

def _store_26e23042bec21c(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_26e23042bec21c(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5))

def _zero_750d5f2e183a37():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(_zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b())

def _copy_750d5f2e183a37(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(_copy_be596f1864d39b(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep), _copy_be596f1864d39b(value._read(2), deep), _copy_be596f1864d39b(value._read(3), deep))

def _store_750d5f2e183a37(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_750d5f2e183a37(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1)) and _equal_be596f1864d39b(left._read(2), right._read(2)) and _equal_be596f1864d39b(left._read(3), right._read(3))

def _zero_7cbd8df4a79c66():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_722c8d56560652(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_7cbd8df4a79c66(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep), _copy_f1ca25e7a6e0a6(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_722c8d56560652(value._read(10), deep), _copy_c4c6dfa582008f(value._read(11), deep), _copy_cf47aa713f0633(value._read(12), deep), _copy_cf47aa713f0633(value._read(13), deep), _copy_25eaeffadb79e2(value._read(14), deep))

def _store_7cbd8df4a79c66(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    field8 = value._read(8)
    field9 = value._read(9)
    field10 = value._read(10)
    field11 = value._read(11)
    field12 = value._read(12)
    field13 = value._read(13)
    field14 = value._read(14)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, _store_722c8d56560652(previous._peek(10), field10))
    previous._write(11, field11)
    previous._write(12, field12)
    previous._write(13, field13)
    previous._write(14, field14)
    return previous

def _equal_7cbd8df4a79c66(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7)) and _equal_f1ca25e7a6e0a6(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_722c8d56560652(left._read(10), right._read(10)) and _equal_c4c6dfa582008f(left._read(11), right._read(11)) and _equal_cf47aa713f0633(left._read(12), right._read(12)) and _equal_cf47aa713f0633(left._read(13), right._read(13)) and _equal_25eaeffadb79e2(left._read(14), right._read(14))

def _zero_1cfd4f1a214399():
    return unit_7687066f878b.Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(_zero_722c8d56560652(), _zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_1cfd4f1a214399(value, deep=False):
    return unit_7687066f878b.Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48(_copy_722c8d56560652(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_1cfd4f1a214399(previous, value):
    if not isinstance(previous, unit_7687066f878b.Type_t2p_rt_standard_globals_ts_IntegerView_3_dc9db51d48):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_722c8d56560652(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_1cfd4f1a214399(left, right):
    return _equal_722c8d56560652(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_12d0222a868815():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(_zero_a282636d3a9e78(), _zero_6b257345728575(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_722c8d56560652(), _zero_8c7fe72ef95c07(), _zero_97ea5c2c70cb8d(), _zero_97ea5c2c70cb8d())

def _copy_12d0222a868815(value, deep=False):
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(_copy_a282636d3a9e78(value._read(0), deep), _copy_6b257345728575(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_722c8d56560652(value._read(4), deep), _copy_8c7fe72ef95c07(value._read(5), deep), _copy_97ea5c2c70cb8d(value._read(6), deep), _copy_97ea5c2c70cb8d(value._read(7), deep))

def _store_12d0222a868815(previous, value):
    if not isinstance(previous, unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    field6 = value._read(6)
    field7 = value._read(7)
    previous._write(0, field0)
    previous._write(1, _store_6b257345728575(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_722c8d56560652(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_12d0222a868815(left, right):
    return _equal_a282636d3a9e78(left._read(0), right._read(0)) and _equal_6b257345728575(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_722c8d56560652(left._read(4), right._read(4)) and _equal_8c7fe72ef95c07(left._read(5), right._read(5)) and _equal_97ea5c2c70cb8d(left._read(6), right._read(6)) and _equal_97ea5c2c70cb8d(left._read(7), right._read(7))

def _zero_2603c0e978bea4():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_zero_cf47aa713f0633(), _zero_1c8a9b0b3585e9(), _zero_722c8d56560652(), _zero_870fcc7e178af6())

def _copy_2603c0e978bea4(value, deep=False):
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_copy_cf47aa713f0633(value._read(0), deep), _copy_1c8a9b0b3585e9(value._read(1), deep), _copy_722c8d56560652(value._read(2), deep), _copy_870fcc7e178af6(value._read(3), deep))

def _store_2603c0e978bea4(previous, value):
    if not isinstance(previous, unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_722c8d56560652(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_2603c0e978bea4(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_1c8a9b0b3585e9(left._read(1), right._read(1)) and _equal_722c8d56560652(left._read(2), right._read(2)) and _equal_870fcc7e178af6(left._read(3), right._read(3))

def _zero_1bb794a322772b():
    return unit_8216e04c66d9.Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(_zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_1bb794a322772b(value, deep=False):
    return unit_8216e04c66d9.Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(_copy_cf47aa713f0633(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_1bb794a322772b(previous, value):
    if not isinstance(previous, unit_8216e04c66d9.Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_1bb794a322772b(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_1aedee3b65c205():
    return None

def _copy_1aedee3b65c205(value, deep=False):
    return value

def _store_1aedee3b65c205(previous, value):
    return value

def _equal_1aedee3b65c205(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5c8ecf4f929697():
    return None

def _copy_5c8ecf4f929697(value, deep=False):
    return value

def _store_5c8ecf4f929697(previous, value):
    return value

def _equal_5c8ecf4f929697(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_363b4c9a7d5117():
    return None

def _copy_363b4c9a7d5117(value, deep=False):
    return value

def _store_363b4c9a7d5117(previous, value):
    return value

def _equal_363b4c9a7d5117(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_28397063e67d59():
    return None

def _copy_28397063e67d59(value, deep=False):
    return value

def _store_28397063e67d59(previous, value):
    return value

def _equal_28397063e67d59(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_409ff892c36da8():
    return None

def _copy_409ff892c36da8(value, deep=False):
    return value

def _store_409ff892c36da8(previous, value):
    return value

def _equal_409ff892c36da8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6944a2157933f9():
    return None

def _copy_6944a2157933f9(value, deep=False):
    return value

def _store_6944a2157933f9(previous, value):
    return value

def _equal_6944a2157933f9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9d25841688b9ee():
    return None

def _copy_9d25841688b9ee(value, deep=False):
    return value

def _store_9d25841688b9ee(previous, value):
    return value

def _equal_9d25841688b9ee(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_651723e33faa4a():
    return None

def _copy_651723e33faa4a(value, deep=False):
    return value

def _store_651723e33faa4a(previous, value):
    return value

def _equal_651723e33faa4a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fef02ff58c75fb():
    return None

def _copy_fef02ff58c75fb(value, deep=False):
    return value

def _store_fef02ff58c75fb(previous, value):
    return value

def _equal_fef02ff58c75fb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6a6f7f86e8a15c():
    return None

def _copy_6a6f7f86e8a15c(value, deep=False):
    return value

def _store_6a6f7f86e8a15c(previous, value):
    return value

def _equal_6a6f7f86e8a15c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a3171f24c2de0e():
    return None

def _copy_a3171f24c2de0e(value, deep=False):
    return value

def _store_a3171f24c2de0e(previous, value):
    return value

def _equal_a3171f24c2de0e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_90d1954fc21afd():
    return None

def _copy_90d1954fc21afd(value, deep=False):
    return value

def _store_90d1954fc21afd(previous, value):
    return value

def _equal_90d1954fc21afd(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_32eb68daff82c6():
    return None

def _copy_32eb68daff82c6(value, deep=False):
    return value

def _store_32eb68daff82c6(previous, value):
    return value

def _equal_32eb68daff82c6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ee2847564bdc67():
    return None

def _copy_ee2847564bdc67(value, deep=False):
    return value

def _store_ee2847564bdc67(previous, value):
    return value

def _equal_ee2847564bdc67(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dd5df2894a0a6d():
    return None

def _copy_dd5df2894a0a6d(value, deep=False):
    return value

def _store_dd5df2894a0a6d(previous, value):
    return value

def _equal_dd5df2894a0a6d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2ba63963be207e():
    return None

def _copy_2ba63963be207e(value, deep=False):
    return value

def _store_2ba63963be207e(previous, value):
    return value

def _equal_2ba63963be207e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bae1426f84e26b():
    return None

def _copy_bae1426f84e26b(value, deep=False):
    return value

def _store_bae1426f84e26b(previous, value):
    return value

def _equal_bae1426f84e26b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c3445e5626ab87():
    return None

def _copy_c3445e5626ab87(value, deep=False):
    return value

def _store_c3445e5626ab87(previous, value):
    return value

def _equal_c3445e5626ab87(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_76f12d64a3ccce():
    return None

def _copy_76f12d64a3ccce(value, deep=False):
    return value

def _store_76f12d64a3ccce(previous, value):
    return value

def _equal_76f12d64a3ccce(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_79bb8447d3bdf9():
    return None

def _copy_79bb8447d3bdf9(value, deep=False):
    return value

def _store_79bb8447d3bdf9(previous, value):
    return value

def _equal_79bb8447d3bdf9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cdf7330f9b28f7():
    return None

def _copy_cdf7330f9b28f7(value, deep=False):
    return value

def _store_cdf7330f9b28f7(previous, value):
    return value

def _equal_cdf7330f9b28f7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cba8e0aaa70155():
    return None

def _copy_cba8e0aaa70155(value, deep=False):
    return value

def _store_cba8e0aaa70155(previous, value):
    return value

def _equal_cba8e0aaa70155(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c5bf2a83e3d390():
    return None

def _copy_c5bf2a83e3d390(value, deep=False):
    return value

def _store_c5bf2a83e3d390(previous, value):
    return value

def _equal_c5bf2a83e3d390(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_67e4d28a8adffe():
    return None

def _copy_67e4d28a8adffe(value, deep=False):
    return value

def _store_67e4d28a8adffe(previous, value):
    return value

def _equal_67e4d28a8adffe(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7151989bb41cfb():
    return None

def _copy_7151989bb41cfb(value, deep=False):
    return value

def _store_7151989bb41cfb(previous, value):
    return value

def _equal_7151989bb41cfb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8a9aaadacfd8e0():
    return None

def _copy_8a9aaadacfd8e0(value, deep=False):
    return value

def _store_8a9aaadacfd8e0(previous, value):
    return value

def _equal_8a9aaadacfd8e0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fc5c3c7f2e2445():
    return None

def _copy_fc5c3c7f2e2445(value, deep=False):
    return value

def _store_fc5c3c7f2e2445(previous, value):
    return value

def _equal_fc5c3c7f2e2445(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e57cb62bf5f942():
    return None

def _copy_e57cb62bf5f942(value, deep=False):
    return value

def _store_e57cb62bf5f942(previous, value):
    return value

def _equal_e57cb62bf5f942(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_803180653e93d5():
    return None

def _copy_803180653e93d5(value, deep=False):
    return value

def _store_803180653e93d5(previous, value):
    return value

def _equal_803180653e93d5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_db4fb8d6e37c5d():
    return None

def _copy_db4fb8d6e37c5d(value, deep=False):
    return value

def _store_db4fb8d6e37c5d(previous, value):
    return value

def _equal_db4fb8d6e37c5d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_01ef6fcdf74d97():
    return None

def _copy_01ef6fcdf74d97(value, deep=False):
    return value

def _store_01ef6fcdf74d97(previous, value):
    return value

def _equal_01ef6fcdf74d97(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_75995234d42b61():
    return None

def _copy_75995234d42b61(value, deep=False):
    return value

def _store_75995234d42b61(previous, value):
    return value

def _equal_75995234d42b61(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bd9bf67bc4363c():
    return None

def _copy_bd9bf67bc4363c(value, deep=False):
    return value

def _store_bd9bf67bc4363c(previous, value):
    return value

def _equal_bd9bf67bc4363c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f9adc43bc0c01c():
    return None

def _copy_f9adc43bc0c01c(value, deep=False):
    return value

def _store_f9adc43bc0c01c(previous, value):
    return value

def _equal_f9adc43bc0c01c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_83c659d2a79fdb():
    return None

def _copy_83c659d2a79fdb(value, deep=False):
    return value

def _store_83c659d2a79fdb(previous, value):
    return value

def _equal_83c659d2a79fdb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_edb6342dcecc44():
    return None

def _copy_edb6342dcecc44(value, deep=False):
    return value

def _store_edb6342dcecc44(previous, value):
    return value

def _equal_edb6342dcecc44(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1331cf6873bb9a():
    return None

def _copy_1331cf6873bb9a(value, deep=False):
    return value

def _store_1331cf6873bb9a(previous, value):
    return value

def _equal_1331cf6873bb9a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_da3d4d13303018():
    return None

def _copy_da3d4d13303018(value, deep=False):
    return value

def _store_da3d4d13303018(previous, value):
    return value

def _equal_da3d4d13303018(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dc5f61e8806b0c():
    return None

def _copy_dc5f61e8806b0c(value, deep=False):
    return value

def _store_dc5f61e8806b0c(previous, value):
    return value

def _equal_dc5f61e8806b0c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fda48058d6d0e8():
    return None

def _copy_fda48058d6d0e8(value, deep=False):
    return value

def _store_fda48058d6d0e8(previous, value):
    return value

def _equal_fda48058d6d0e8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1d0e90e42c2e2d():
    return None

def _copy_1d0e90e42c2e2d(value, deep=False):
    return value

def _store_1d0e90e42c2e2d(previous, value):
    return value

def _equal_1d0e90e42c2e2d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c4fea68a769ef7():
    return None

def _copy_c4fea68a769ef7(value, deep=False):
    return value

def _store_c4fea68a769ef7(previous, value):
    return value

def _equal_c4fea68a769ef7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1228964c3a7dc7():
    return None

def _copy_1228964c3a7dc7(value, deep=False):
    return value

def _store_1228964c3a7dc7(previous, value):
    return value

def _equal_1228964c3a7dc7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cf5b6671c3498f():
    return None

def _copy_cf5b6671c3498f(value, deep=False):
    return value

def _store_cf5b6671c3498f(previous, value):
    return value

def _equal_cf5b6671c3498f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_10193a3d3fb25a():
    return None

def _copy_10193a3d3fb25a(value, deep=False):
    return value

def _store_10193a3d3fb25a(previous, value):
    return value

def _equal_10193a3d3fb25a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a2587cfed1e710():
    return None

def _copy_a2587cfed1e710(value, deep=False):
    return value

def _store_a2587cfed1e710(previous, value):
    return value

def _equal_a2587cfed1e710(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e0e6135a913faf():
    return None

def _copy_e0e6135a913faf(value, deep=False):
    return value

def _store_e0e6135a913faf(previous, value):
    return value

def _equal_e0e6135a913faf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c97855e5645d01():
    return None

def _copy_c97855e5645d01(value, deep=False):
    return value

def _store_c97855e5645d01(previous, value):
    return value

def _equal_c97855e5645d01(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_983bacd827cf02():
    return None

def _copy_983bacd827cf02(value, deep=False):
    return value

def _store_983bacd827cf02(previous, value):
    return value

def _equal_983bacd827cf02(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_fcec4ca52ef2a6():
    return None

def _copy_fcec4ca52ef2a6(value, deep=False):
    return value

def _store_fcec4ca52ef2a6(previous, value):
    return value

def _equal_fcec4ca52ef2a6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_55d52ace14f602():
    return None

def _copy_55d52ace14f602(value, deep=False):
    return value

def _store_55d52ace14f602(previous, value):
    return value

def _equal_55d52ace14f602(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a7e77d07ef3b8b():
    return None

def _copy_a7e77d07ef3b8b(value, deep=False):
    return value

def _store_a7e77d07ef3b8b(previous, value):
    return value

def _equal_a7e77d07ef3b8b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9e06cdf26680ac():
    return None

def _copy_9e06cdf26680ac(value, deep=False):
    return value

def _store_9e06cdf26680ac(previous, value):
    return value

def _equal_9e06cdf26680ac(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0d6608bb25912c():
    return None

def _copy_0d6608bb25912c(value, deep=False):
    return value

def _store_0d6608bb25912c(previous, value):
    return value

def _equal_0d6608bb25912c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1746e872e18e2a():
    return None

def _copy_1746e872e18e2a(value, deep=False):
    return value

def _store_1746e872e18e2a(previous, value):
    return value

def _equal_1746e872e18e2a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_aae1404fd2a28c():
    return None

def _copy_aae1404fd2a28c(value, deep=False):
    return value

def _store_aae1404fd2a28c(previous, value):
    return value

def _equal_aae1404fd2a28c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b1e00b16e3750f():
    return None

def _copy_b1e00b16e3750f(value, deep=False):
    return value

def _store_b1e00b16e3750f(previous, value):
    return value

def _equal_b1e00b16e3750f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_404310312a8102():
    return None

def _copy_404310312a8102(value, deep=False):
    return value

def _store_404310312a8102(previous, value):
    return value

def _equal_404310312a8102(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_773c03669df3cf():
    return None

def _copy_773c03669df3cf(value, deep=False):
    return value

def _store_773c03669df3cf(previous, value):
    return value

def _equal_773c03669df3cf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2ba55829e0b8c5():
    return None

def _copy_2ba55829e0b8c5(value, deep=False):
    return value

def _store_2ba55829e0b8c5(previous, value):
    return value

def _equal_2ba55829e0b8c5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ce7a88aa758da1():
    return None

def _copy_ce7a88aa758da1(value, deep=False):
    return value

def _store_ce7a88aa758da1(previous, value):
    return value

def _equal_ce7a88aa758da1(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_30ff069f8a710a():
    return None

def _copy_30ff069f8a710a(value, deep=False):
    return value

def _store_30ff069f8a710a(previous, value):
    return value

def _equal_30ff069f8a710a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e67318111d4f01():
    return None

def _copy_e67318111d4f01(value, deep=False):
    return value

def _store_e67318111d4f01(previous, value):
    return value

def _equal_e67318111d4f01(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c86dc55816e5e0():
    return None

def _copy_c86dc55816e5e0(value, deep=False):
    return value

def _store_c86dc55816e5e0(previous, value):
    return value

def _equal_c86dc55816e5e0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1c8a9b0b3585e9():
    return None

def _copy_1c8a9b0b3585e9(value, deep=False):
    return value

def _store_1c8a9b0b3585e9(previous, value):
    return value

def _equal_1c8a9b0b3585e9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bdd32a82351ddb():
    return None

def _copy_bdd32a82351ddb(value, deep=False):
    return value

def _store_bdd32a82351ddb(previous, value):
    return value

def _equal_bdd32a82351ddb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7b6642f7845a9c():
    return None

def _copy_7b6642f7845a9c(value, deep=False):
    return value

def _store_7b6642f7845a9c(previous, value):
    return value

def _equal_7b6642f7845a9c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bdd9d7562f9060():
    return None

def _copy_bdd9d7562f9060(value, deep=False):
    return value

def _store_bdd9d7562f9060(previous, value):
    return value

def _equal_bdd9d7562f9060(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_722741609db57f():
    return None

def _copy_722741609db57f(value, deep=False):
    return value

def _store_722741609db57f(previous, value):
    return value

def _equal_722741609db57f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_520fb7587c3d16():
    return None

def _copy_520fb7587c3d16(value, deep=False):
    return value

def _store_520fb7587c3d16(previous, value):
    return value

def _equal_520fb7587c3d16(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bef83a3cfde59c():
    return None

def _copy_bef83a3cfde59c(value, deep=False):
    return value

def _store_bef83a3cfde59c(previous, value):
    return value

def _equal_bef83a3cfde59c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7842bcece390b8():
    return None

def _copy_7842bcece390b8(value, deep=False):
    return value

def _store_7842bcece390b8(previous, value):
    return value

def _equal_7842bcece390b8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_72e3b6969eb905():
    return None

def _copy_72e3b6969eb905(value, deep=False):
    return value

def _store_72e3b6969eb905(previous, value):
    return value

def _equal_72e3b6969eb905(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_db8c9aec635952():
    return None

def _copy_db8c9aec635952(value, deep=False):
    return value

def _store_db8c9aec635952(previous, value):
    return value

def _equal_db8c9aec635952(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8d92884d659b6f():
    return None

def _copy_8d92884d659b6f(value, deep=False):
    return value

def _store_8d92884d659b6f(previous, value):
    return value

def _equal_8d92884d659b6f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8b7532442b1213():
    return None

def _copy_8b7532442b1213(value, deep=False):
    return value

def _store_8b7532442b1213(previous, value):
    return value

def _equal_8b7532442b1213(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6fa063c3305c4c():
    return None

def _copy_6fa063c3305c4c(value, deep=False):
    return value

def _store_6fa063c3305c4c(previous, value):
    return value

def _equal_6fa063c3305c4c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_15fe35202fe457():
    return None

def _copy_15fe35202fe457(value, deep=False):
    return value

def _store_15fe35202fe457(previous, value):
    return value

def _equal_15fe35202fe457(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_299849373b80bb():
    return None

def _copy_299849373b80bb(value, deep=False):
    return value

def _store_299849373b80bb(previous, value):
    return value

def _equal_299849373b80bb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_67d252af32bb84():
    return None

def _copy_67d252af32bb84(value, deep=False):
    return value

def _store_67d252af32bb84(previous, value):
    return value

def _equal_67d252af32bb84(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3dbbeb4a2ce5c7():
    return None

def _copy_3dbbeb4a2ce5c7(value, deep=False):
    return value

def _store_3dbbeb4a2ce5c7(previous, value):
    return value

def _equal_3dbbeb4a2ce5c7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9b8d6bee8b4180():
    return None

def _copy_9b8d6bee8b4180(value, deep=False):
    return value

def _store_9b8d6bee8b4180(previous, value):
    return value

def _equal_9b8d6bee8b4180(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_168da7e6456bdc():
    return None

def _copy_168da7e6456bdc(value, deep=False):
    return value

def _store_168da7e6456bdc(previous, value):
    return value

def _equal_168da7e6456bdc(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_474b9a2763946a():
    return None

def _copy_474b9a2763946a(value, deep=False):
    return value

def _store_474b9a2763946a(previous, value):
    return value

def _equal_474b9a2763946a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6bc9910e181f1c():
    return None

def _copy_6bc9910e181f1c(value, deep=False):
    return value

def _store_6bc9910e181f1c(previous, value):
    return value

def _equal_6bc9910e181f1c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_735c473c89ff1f():
    return None

def _copy_735c473c89ff1f(value, deep=False):
    return value

def _store_735c473c89ff1f(previous, value):
    return value

def _equal_735c473c89ff1f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_82ed68783d3119():
    return None

def _copy_82ed68783d3119(value, deep=False):
    return value

def _store_82ed68783d3119(previous, value):
    return value

def _equal_82ed68783d3119(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3bf253f8725505():
    return None

def _copy_3bf253f8725505(value, deep=False):
    return value

def _store_3bf253f8725505(previous, value):
    return value

def _equal_3bf253f8725505(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a0cd924c8663da():
    return None

def _copy_a0cd924c8663da(value, deep=False):
    return value

def _store_a0cd924c8663da(previous, value):
    return value

def _equal_a0cd924c8663da(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c49710991aa760():
    return None

def _copy_c49710991aa760(value, deep=False):
    return value

def _store_c49710991aa760(previous, value):
    return value

def _equal_c49710991aa760(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_71e6afb0675755():
    return None

def _copy_71e6afb0675755(value, deep=False):
    return value

def _store_71e6afb0675755(previous, value):
    return value

def _equal_71e6afb0675755(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_50b38dd02ed13a():
    return None

def _copy_50b38dd02ed13a(value, deep=False):
    return value

def _store_50b38dd02ed13a(previous, value):
    return value

def _equal_50b38dd02ed13a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d904f5b2979f1d():
    return None

def _copy_d904f5b2979f1d(value, deep=False):
    return value

def _store_d904f5b2979f1d(previous, value):
    return value

def _equal_d904f5b2979f1d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3176bfe3b85878():
    return None

def _copy_3176bfe3b85878(value, deep=False):
    return value

def _store_3176bfe3b85878(previous, value):
    return value

def _equal_3176bfe3b85878(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_040649521a562b():
    return None

def _copy_040649521a562b(value, deep=False):
    return value

def _store_040649521a562b(previous, value):
    return value

def _equal_040649521a562b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c1cf25b24d55fb():
    return None

def _copy_c1cf25b24d55fb(value, deep=False):
    return value

def _store_c1cf25b24d55fb(previous, value):
    return value

def _equal_c1cf25b24d55fb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1c7bf4d49a13ac():
    return None

def _copy_1c7bf4d49a13ac(value, deep=False):
    return value

def _store_1c7bf4d49a13ac(previous, value):
    return value

def _equal_1c7bf4d49a13ac(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1150e0ca726c9d():
    return None

def _copy_1150e0ca726c9d(value, deep=False):
    return value

def _store_1150e0ca726c9d(previous, value):
    return value

def _equal_1150e0ca726c9d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e25f2379db89a5():
    return None

def _copy_e25f2379db89a5(value, deep=False):
    return value

def _store_e25f2379db89a5(previous, value):
    return value

def _equal_e25f2379db89a5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b7d6bb15427940():
    return None

def _copy_b7d6bb15427940(value, deep=False):
    return value

def _store_b7d6bb15427940(previous, value):
    return value

def _equal_b7d6bb15427940(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_05a09c55d5d893():
    return None

def _copy_05a09c55d5d893(value, deep=False):
    return value

def _store_05a09c55d5d893(previous, value):
    return value

def _equal_05a09c55d5d893(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3151d72a5774b8():
    return None

def _copy_3151d72a5774b8(value, deep=False):
    return value

def _store_3151d72a5774b8(previous, value):
    return value

def _equal_3151d72a5774b8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2cd134c34ec644():
    return None

def _copy_2cd134c34ec644(value, deep=False):
    return value

def _store_2cd134c34ec644(previous, value):
    return value

def _equal_2cd134c34ec644(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_64c4e36905b686():
    return None

def _copy_64c4e36905b686(value, deep=False):
    return value

def _store_64c4e36905b686(previous, value):
    return value

def _equal_64c4e36905b686(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_56fb07baa99d53():
    return None

def _copy_56fb07baa99d53(value, deep=False):
    return value

def _store_56fb07baa99d53(previous, value):
    return value

def _equal_56fb07baa99d53(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_de690c1d5b272a():
    return None

def _copy_de690c1d5b272a(value, deep=False):
    return value

def _store_de690c1d5b272a(previous, value):
    return value

def _equal_de690c1d5b272a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_db966c9a9c9c95():
    return None

def _copy_db966c9a9c9c95(value, deep=False):
    return value

def _store_db966c9a9c9c95(previous, value):
    return value

def _equal_db966c9a9c9c95(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d342069ceb08bf():
    return None

def _copy_d342069ceb08bf(value, deep=False):
    return value

def _store_d342069ceb08bf(previous, value):
    return value

def _equal_d342069ceb08bf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f1ca25e7a6e0a6():
    return None

def _copy_f1ca25e7a6e0a6(value, deep=False):
    return value

def _store_f1ca25e7a6e0a6(previous, value):
    return value

def _equal_f1ca25e7a6e0a6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e62c292f220991():
    return None

def _copy_e62c292f220991(value, deep=False):
    return value

def _store_e62c292f220991(previous, value):
    return value

def _equal_e62c292f220991(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_870fcc7e178af6():
    return None

def _copy_870fcc7e178af6(value, deep=False):
    return value

def _store_870fcc7e178af6(previous, value):
    return value

def _equal_870fcc7e178af6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e6982ed7e3e52e():
    return None

def _copy_e6982ed7e3e52e(value, deep=False):
    return value

def _store_e6982ed7e3e52e(previous, value):
    return value

def _equal_e6982ed7e3e52e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_62a5585981f349():
    return None

def _copy_62a5585981f349(value, deep=False):
    return value

def _store_62a5585981f349(previous, value):
    return value

def _equal_62a5585981f349(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_99915e554a8b2d():
    return None

def _copy_99915e554a8b2d(value, deep=False):
    return value

def _store_99915e554a8b2d(previous, value):
    return value

def _equal_99915e554a8b2d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_be596f1864d39b():
    return None

def _copy_be596f1864d39b(value, deep=False):
    return value

def _store_be596f1864d39b(previous, value):
    return value

def _equal_be596f1864d39b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_290a81b0916fed():
    return None

def _copy_290a81b0916fed(value, deep=False):
    return value

def _store_290a81b0916fed(previous, value):
    return value

def _equal_290a81b0916fed(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2803e92519e803():
    return None

def _copy_2803e92519e803(value, deep=False):
    return value

def _store_2803e92519e803(previous, value):
    return value

def _equal_2803e92519e803(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f2f00db82a41ab():
    return None

def _copy_f2f00db82a41ab(value, deep=False):
    return value

def _store_f2f00db82a41ab(previous, value):
    return value

def _equal_f2f00db82a41ab(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c5420c76241662():
    return None

def _copy_c5420c76241662(value, deep=False):
    return value

def _store_c5420c76241662(previous, value):
    return value

def _equal_c5420c76241662(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_955e10d7ec5e6b():
    return None

def _copy_955e10d7ec5e6b(value, deep=False):
    return value

def _store_955e10d7ec5e6b(previous, value):
    return value

def _equal_955e10d7ec5e6b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_610c774f96af8c():
    return None

def _copy_610c774f96af8c(value, deep=False):
    return value

def _store_610c774f96af8c(previous, value):
    return value

def _equal_610c774f96af8c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_32d72f07c54f67():
    return None

def _copy_32d72f07c54f67(value, deep=False):
    return value

def _store_32d72f07c54f67(previous, value):
    return value

def _equal_32d72f07c54f67(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_90a496ecf91ce3():
    return None

def _copy_90a496ecf91ce3(value, deep=False):
    return value

def _store_90a496ecf91ce3(previous, value):
    return value

def _equal_90a496ecf91ce3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0fd61173dc5ccb():
    return None

def _copy_0fd61173dc5ccb(value, deep=False):
    return value

def _store_0fd61173dc5ccb(previous, value):
    return value

def _equal_0fd61173dc5ccb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5c6b02d3f12fa9():
    return None

def _copy_5c6b02d3f12fa9(value, deep=False):
    return value

def _store_5c6b02d3f12fa9(previous, value):
    return value

def _equal_5c6b02d3f12fa9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5d40b334e8b0bf():
    return None

def _copy_5d40b334e8b0bf(value, deep=False):
    return value

def _store_5d40b334e8b0bf(previous, value):
    return value

def _equal_5d40b334e8b0bf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_40657b6430b8e3():
    return None

def _copy_40657b6430b8e3(value, deep=False):
    return value

def _store_40657b6430b8e3(previous, value):
    return value

def _equal_40657b6430b8e3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e2b4d4fa1c7a00():
    return None

def _copy_e2b4d4fa1c7a00(value, deep=False):
    return value

def _store_e2b4d4fa1c7a00(previous, value):
    return value

def _equal_e2b4d4fa1c7a00(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5fce046e5e7ee5():
    return None

def _copy_5fce046e5e7ee5(value, deep=False):
    return value

def _store_5fce046e5e7ee5(previous, value):
    return value

def _equal_5fce046e5e7ee5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bfe6771c6544a6():
    return None

def _copy_bfe6771c6544a6(value, deep=False):
    return value

def _store_bfe6771c6544a6(previous, value):
    return value

def _equal_bfe6771c6544a6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6594d632575f7a():
    return None

def _copy_6594d632575f7a(value, deep=False):
    return value

def _store_6594d632575f7a(previous, value):
    return value

def _equal_6594d632575f7a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dbf0dff17b16f7():
    return None

def _copy_dbf0dff17b16f7(value, deep=False):
    return value

def _store_dbf0dff17b16f7(previous, value):
    return value

def _equal_dbf0dff17b16f7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_03cb4d1675dbb5():
    return None

def _copy_03cb4d1675dbb5(value, deep=False):
    return value

def _store_03cb4d1675dbb5(previous, value):
    return value

def _equal_03cb4d1675dbb5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5c43f6617790de():
    return None

def _copy_5c43f6617790de(value, deep=False):
    return value

def _store_5c43f6617790de(previous, value):
    return value

def _equal_5c43f6617790de(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_10cea069dbdf86():
    return None

def _copy_10cea069dbdf86(value, deep=False):
    return value

def _store_10cea069dbdf86(previous, value):
    return value

def _equal_10cea069dbdf86(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ade671190e66ea():
    return None

def _copy_ade671190e66ea(value, deep=False):
    return value

def _store_ade671190e66ea(previous, value):
    return value

def _equal_ade671190e66ea(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b6e9ffd5433f4f():
    return None

def _copy_b6e9ffd5433f4f(value, deep=False):
    return value

def _store_b6e9ffd5433f4f(previous, value):
    return value

def _equal_b6e9ffd5433f4f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8dbfa957db4b19():
    return None

def _copy_8dbfa957db4b19(value, deep=False):
    return value

def _store_8dbfa957db4b19(previous, value):
    return value

def _equal_8dbfa957db4b19(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bd466a82390a6b():
    return None

def _copy_bd466a82390a6b(value, deep=False):
    return value

def _store_bd466a82390a6b(previous, value):
    return value

def _equal_bd466a82390a6b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b27d4251862e57():
    return None

def _copy_b27d4251862e57(value, deep=False):
    return value

def _store_b27d4251862e57(previous, value):
    return value

def _equal_b27d4251862e57(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f13034590e9307():
    return None

def _copy_f13034590e9307(value, deep=False):
    return value

def _store_f13034590e9307(previous, value):
    return value

def _equal_f13034590e9307(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8597725600e8df():
    return None

def _copy_8597725600e8df(value, deep=False):
    return value

def _store_8597725600e8df(previous, value):
    return value

def _equal_8597725600e8df(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9f81672d38f6d6():
    return None

def _copy_9f81672d38f6d6(value, deep=False):
    return value

def _store_9f81672d38f6d6(previous, value):
    return value

def _equal_9f81672d38f6d6(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d4eec66fd519c5():
    return None

def _copy_d4eec66fd519c5(value, deep=False):
    return value

def _store_d4eec66fd519c5(previous, value):
    return value

def _equal_d4eec66fd519c5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2e89a016242f63():
    return None

def _copy_2e89a016242f63(value, deep=False):
    return value

def _store_2e89a016242f63(previous, value):
    return value

def _equal_2e89a016242f63(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_df0605f9402f6d():
    return None

def _copy_df0605f9402f6d(value, deep=False):
    return value

def _store_df0605f9402f6d(previous, value):
    return value

def _equal_df0605f9402f6d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7e62f1fc23cd8c():
    return None

def _copy_7e62f1fc23cd8c(value, deep=False):
    return value

def _store_7e62f1fc23cd8c(previous, value):
    return value

def _equal_7e62f1fc23cd8c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b43f2ab3a39130():
    return None

def _copy_b43f2ab3a39130(value, deep=False):
    return value

def _store_b43f2ab3a39130(previous, value):
    return value

def _equal_b43f2ab3a39130(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9ee2a634422638():
    return None

def _copy_9ee2a634422638(value, deep=False):
    return value

def _store_9ee2a634422638(previous, value):
    return value

def _equal_9ee2a634422638(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_eaa5913085c394():
    return None

def _copy_eaa5913085c394(value, deep=False):
    return value

def _store_eaa5913085c394(previous, value):
    return value

def _equal_eaa5913085c394(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c210365a2f54b8():
    return None

def _copy_c210365a2f54b8(value, deep=False):
    return value

def _store_c210365a2f54b8(previous, value):
    return value

def _equal_c210365a2f54b8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0bb2642697f39d():
    return None

def _copy_0bb2642697f39d(value, deep=False):
    return value

def _store_0bb2642697f39d(previous, value):
    return value

def _equal_0bb2642697f39d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_91c46454a6a412():
    return None

def _copy_91c46454a6a412(value, deep=False):
    return value

def _store_91c46454a6a412(previous, value):
    return value

def _equal_91c46454a6a412(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6f5d7a4efa3f38():
    return None

def _copy_6f5d7a4efa3f38(value, deep=False):
    return value

def _store_6f5d7a4efa3f38(previous, value):
    return value

def _equal_6f5d7a4efa3f38(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9ea4c5a67790dc():
    return None

def _copy_9ea4c5a67790dc(value, deep=False):
    return value

def _store_9ea4c5a67790dc(previous, value):
    return value

def _equal_9ea4c5a67790dc(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c54c4e25946c7d():
    return None

def _copy_c54c4e25946c7d(value, deep=False):
    return value

def _store_c54c4e25946c7d(previous, value):
    return value

def _equal_c54c4e25946c7d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a282636d3a9e78():
    return None

def _copy_a282636d3a9e78(value, deep=False):
    return value

def _store_a282636d3a9e78(previous, value):
    return value

def _equal_a282636d3a9e78(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a6c453af4b1e8d():
    return None

def _copy_a6c453af4b1e8d(value, deep=False):
    return value

def _store_a6c453af4b1e8d(previous, value):
    return value

def _equal_a6c453af4b1e8d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_cc23250e3fd88d():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_c4c6dfa582008f())])

def _copy_cc23250e3fd88d(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep))])

def _store_cc23250e3fd88d(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    return previous

def _equal_cc23250e3fd88d(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get())

def _zero_c9b0a45e0cd3c2():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_1d34608f1d8389())])

def _copy_c9b0a45e0cd3c2(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_1d34608f1d8389(value.cells[1].get(), deep))])

def _store_c9b0a45e0cd3c2(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_1d34608f1d8389(previous.cells[1].value, values[1])
    return previous

def _equal_c9b0a45e0cd3c2(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_1d34608f1d8389(left.cells[1].get(), right.cells[1].get())

def _zero_59bba8900f9c0b():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_5e6d58727e6290())])

def _copy_59bba8900f9c0b(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_5e6d58727e6290(value.cells[1].get(), deep))])

def _store_59bba8900f9c0b(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_5e6d58727e6290(previous.cells[1].value, values[1])
    return previous

def _equal_59bba8900f9c0b(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_5e6d58727e6290(left.cells[1].get(), right.cells[1].get())

def _zero_8ce5779fc5d47c():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_012b4d87822b8c())])

def _copy_8ce5779fc5d47c(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_012b4d87822b8c(value.cells[1].get(), deep))])

def _store_8ce5779fc5d47c(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_012b4d87822b8c(previous.cells[1].value, values[1])
    return previous

def _equal_8ce5779fc5d47c(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_012b4d87822b8c(left.cells[1].get(), right.cells[1].get())

def _zero_511d978907357b():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_861a8aa42cc683())])

def _copy_511d978907357b(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_861a8aa42cc683(value.cells[1].get(), deep))])

def _store_511d978907357b(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_861a8aa42cc683(previous.cells[1].value, values[1])
    return previous

def _equal_511d978907357b(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_861a8aa42cc683(left.cells[1].get(), right.cells[1].get())

def _zero_5f2819dc29a564():
    return _Tuple([_Cell(_zero_25eaeffadb79e2()), _Cell(_zero_4a30511a47b4eb())])

def _copy_5f2819dc29a564(value, deep=False):
    return _Tuple([_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep)), _Cell(_copy_4a30511a47b4eb(value.cells[1].get(), deep))])

def _store_5f2819dc29a564(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_25eaeffadb79e2(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_4a30511a47b4eb(previous.cells[1].value, values[1])
    return previous

def _equal_5f2819dc29a564(left, right):
    return _equal_25eaeffadb79e2(left.cells[0].get(), right.cells[0].get()) and _equal_4a30511a47b4eb(left.cells[1].get(), right.cells[1].get())

def _zero_1d34608f1d8389():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f())])

def _copy_1d34608f1d8389(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[4].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[5].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[6].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[7].get(), deep))])

def _store_1d34608f1d8389(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
    previous.cells[4].value = _store_c4c6dfa582008f(previous.cells[4].value, values[4])
    previous.cells[5].value = _store_c4c6dfa582008f(previous.cells[5].value, values[5])
    previous.cells[6].value = _store_c4c6dfa582008f(previous.cells[6].value, values[6])
    previous.cells[7].value = _store_c4c6dfa582008f(previous.cells[7].value, values[7])
    return previous

def _equal_1d34608f1d8389(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get()) and _equal_c4c6dfa582008f(left.cells[4].get(), right.cells[4].get()) and _equal_c4c6dfa582008f(left.cells[5].get(), right.cells[5].get()) and _equal_c4c6dfa582008f(left.cells[6].get(), right.cells[6].get()) and _equal_c4c6dfa582008f(left.cells[7].get(), right.cells[7].get())

def _zero_0720d546f4d087():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d()), _Cell(_zero_78fe137819865d())])

def _copy_0720d546f4d087(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[3].get(), deep))])

def _store_0720d546f4d087(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_78fe137819865d(previous.cells[3].value, values[3])
    return previous

def _equal_0720d546f4d087(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get()) and _equal_78fe137819865d(left.cells[3].get(), right.cells[3].get())

def _zero_b90f778808a189():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d())])

def _copy_b90f778808a189(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep))])

def _store_b90f778808a189(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    return previous

def _equal_b90f778808a189(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get())

def _zero_49d0275804bcf7():
    return _Tuple([_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_78fe137819865d())])

def _copy_49d0275804bcf7(value, deep=False):
    return _Tuple([_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[1].get(), deep))])

def _store_49d0275804bcf7(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_78fe137819865d(previous.cells[1].value, values[1])
    return previous

def _equal_49d0275804bcf7(left, right):
    return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_78fe137819865d(left.cells[1].get(), right.cells[1].get())

def _zero_e634e1e4fd6474():
    return _Tuple([_Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_c4c6dfa582008f())])

def _copy_e634e1e4fd6474(value, deep=False):
    return _Tuple([_Cell(_copy_d6d3d99f4428c1(value.cells[0].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[1].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])

def _store_e634e1e4fd6474(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_d6d3d99f4428c1(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_d6d3d99f4428c1(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_d6d3d99f4428c1(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
    return previous

def _equal_e634e1e4fd6474(left, right):
    return _equal_d6d3d99f4428c1(left.cells[0].get(), right.cells[0].get()) and _equal_d6d3d99f4428c1(left.cells[1].get(), right.cells[1].get()) and _equal_d6d3d99f4428c1(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())

def _zero_dacef83587d133():
    return _Tuple([_Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_286a965f7ec2aa()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_073f6ba6801047())])

def _copy_dacef83587d133(value, deep=False):
    return _Tuple([_Cell(_copy_d6d3d99f4428c1(value.cells[0].get(), deep)), _Cell(_copy_286a965f7ec2aa(value.cells[1].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[2].get(), deep)), _Cell(_copy_073f6ba6801047(value.cells[3].get(), deep))])

def _store_dacef83587d133(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_d6d3d99f4428c1(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_286a965f7ec2aa(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_d6d3d99f4428c1(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_073f6ba6801047(previous.cells[3].value, values[3])
    return previous

def _equal_dacef83587d133(left, right):
    return _equal_d6d3d99f4428c1(left.cells[0].get(), right.cells[0].get()) and _equal_286a965f7ec2aa(left.cells[1].get(), right.cells[1].get()) and _equal_d6d3d99f4428c1(left.cells[2].get(), right.cells[2].get()) and _equal_073f6ba6801047(left.cells[3].get(), right.cells[3].get())

def _zero_5e6d58727e6290():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_25eaeffadb79e2())])

def _copy_5e6d58727e6290(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep))])

def _store_5e6d58727e6290(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
    return previous

def _equal_5e6d58727e6290(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get())

def _zero_012b4d87822b8c():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_78fe137819865d()), _Cell(_zero_78fe137819865d()), _Cell(_zero_e2759b90c13537())])

def _copy_012b4d87822b8c(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[3].get(), deep)), _Cell(_copy_e2759b90c13537(value.cells[4].get(), deep))])

def _store_012b4d87822b8c(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_d6d3d99f4428c1(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_78fe137819865d(previous.cells[3].value, values[3])
    previous.cells[4].value = _store_e2759b90c13537(previous.cells[4].value, values[4])
    return previous

def _equal_012b4d87822b8c(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_d6d3d99f4428c1(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get()) and _equal_78fe137819865d(left.cells[3].get(), right.cells[3].get()) and _equal_e2759b90c13537(left.cells[4].get(), right.cells[4].get())

def _zero_861a8aa42cc683():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_78fe137819865d())])

def _copy_861a8aa42cc683(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[1].get(), deep))])

def _store_861a8aa42cc683(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_78fe137819865d(previous.cells[1].value, values[1])
    return previous

def _equal_861a8aa42cc683(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_78fe137819865d(left.cells[1].get(), right.cells[1].get())

def _zero_4a30511a47b4eb():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_286a965f7ec2aa())])

def _copy_4a30511a47b4eb(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_286a965f7ec2aa(value.cells[1].get(), deep))])

def _store_4a30511a47b4eb(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_286a965f7ec2aa(previous.cells[1].value, values[1])
    return previous

def _equal_4a30511a47b4eb(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_286a965f7ec2aa(left.cells[1].get(), right.cells[1].get())

def _zero_59d4c2d33ff47b():
    return _Vector([], 0)

def _copy_59d4c2d33ff47b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_25eaeffadb79e2(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_59d4c2d33ff47b(previous, value):
    return value

def _equal_59d4c2d33ff47b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_25eaeffadb79e2(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8368d0f8083d83():
    return _Vector([], 0)

def _copy_8368d0f8083d83(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c4c6dfa582008f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8368d0f8083d83(previous, value):
    return value

def _equal_8368d0f8083d83(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c4c6dfa582008f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_574398f298222d():
    return _Vector([], 0)

def _copy_574398f298222d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f902fbded23d74(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_574398f298222d(previous, value):
    return value

def _equal_574398f298222d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f902fbded23d74(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_97e21b7ad594c7():
    return _Vector([], 0)

def _copy_97e21b7ad594c7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_722c8d56560652(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_97e21b7ad594c7(previous, value):
    return value

def _equal_97e21b7ad594c7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_722c8d56560652(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8f5a892b583fdb():
    return _Vector([], 0)

def _copy_8f5a892b583fdb(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1917ae050cf5fe(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8f5a892b583fdb(previous, value):
    return value

def _equal_8f5a892b583fdb(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1917ae050cf5fe(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_3fe4d3dc8557ef():
    return _Vector([], 0)

def _copy_3fe4d3dc8557ef(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_4838e1cf1a7089(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3fe4d3dc8557ef(previous, value):
    return value

def _equal_3fe4d3dc8557ef(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_4838e1cf1a7089(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_3a524a0f39b952():
    return _Vector([], 0)

def _copy_3a524a0f39b952(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f5aea813c72cd8(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3a524a0f39b952(previous, value):
    return value

def _equal_3a524a0f39b952(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f5aea813c72cd8(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e2759b90c13537():
    return _Vector([], 0)

def _copy_e2759b90c13537(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_cf47aa713f0633(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e2759b90c13537(previous, value):
    return value

def _equal_e2759b90c13537(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_cf47aa713f0633(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_93664b8cde1687():
    return _Vector([], 0)

def _copy_93664b8cde1687(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_95241f816b2f68(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_93664b8cde1687(previous, value):
    return value

def _equal_93664b8cde1687(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_95241f816b2f68(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_c22fdb8210dfb3():
    return _Vector([], 0)

def _copy_c22fdb8210dfb3(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_89a6bfb55ac724(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_c22fdb8210dfb3(previous, value):
    return value

def _equal_c22fdb8210dfb3(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_89a6bfb55ac724(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_daaa2d225cab12():
    return _Vector([], 0)

def _copy_daaa2d225cab12(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_97ea5c2c70cb8d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_daaa2d225cab12(previous, value):
    return value

def _equal_daaa2d225cab12(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_97ea5c2c70cb8d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_c3fb704655f212():
    return _Vector([], 0)

def _copy_c3fb704655f212(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_78fe137819865d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_c3fb704655f212(previous, value):
    return value

def _equal_c3fb704655f212(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_78fe137819865d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_286a965f7ec2aa():
    return _Vector([], 0)

def _copy_286a965f7ec2aa(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f6594df3739460(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_286a965f7ec2aa(previous, value):
    return value

def _equal_286a965f7ec2aa(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f6594df3739460(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_4e71681ad75fb5():
    return _Vector([], 0)

def _copy_4e71681ad75fb5(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_28397063e67d59(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_4e71681ad75fb5(previous, value):
    return value

def _equal_4e71681ad75fb5(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_28397063e67d59(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_1d424f4f27ded3():
    return _Vector([], 0)

def _copy_1d424f4f27ded3(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_6944a2157933f9(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_1d424f4f27ded3(previous, value):
    return value

def _equal_1d424f4f27ded3(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_6944a2157933f9(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a401b65937f0b7():
    return _Vector([], 0)

def _copy_a401b65937f0b7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_651723e33faa4a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a401b65937f0b7(previous, value):
    return value

def _equal_a401b65937f0b7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_651723e33faa4a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_93651264cc7260():
    return _Vector([], 0)

def _copy_93651264cc7260(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_6a6f7f86e8a15c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_93651264cc7260(previous, value):
    return value

def _equal_93651264cc7260(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_6a6f7f86e8a15c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_fff652376d3717():
    return _Vector([], 0)

def _copy_fff652376d3717(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_a3171f24c2de0e(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_fff652376d3717(previous, value):
    return value

def _equal_fff652376d3717(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_a3171f24c2de0e(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_de8abef7760d07():
    return _Vector([], 0)

def _copy_de8abef7760d07(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_90d1954fc21afd(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_de8abef7760d07(previous, value):
    return value

def _equal_de8abef7760d07(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_90d1954fc21afd(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a035169fe3dd77():
    return _Vector([], 0)

def _copy_a035169fe3dd77(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_32eb68daff82c6(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a035169fe3dd77(previous, value):
    return value

def _equal_a035169fe3dd77(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_32eb68daff82c6(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_12957fa9936932():
    return _Vector([], 0)

def _copy_12957fa9936932(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_bae1426f84e26b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_12957fa9936932(previous, value):
    return value

def _equal_12957fa9936932(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_bae1426f84e26b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_5425d493cc69b8():
    return _Vector([], 0)

def _copy_5425d493cc69b8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c3445e5626ab87(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_5425d493cc69b8(previous, value):
    return value

def _equal_5425d493cc69b8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c3445e5626ab87(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_4361d8b96b0a5b():
    return _Vector([], 0)

def _copy_4361d8b96b0a5b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_cba8e0aaa70155(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_4361d8b96b0a5b(previous, value):
    return value

def _equal_4361d8b96b0a5b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_cba8e0aaa70155(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_379703423b84f8():
    return _Vector([], 0)

def _copy_379703423b84f8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_bd9bf67bc4363c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_379703423b84f8(previous, value):
    return value

def _equal_379703423b84f8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_bd9bf67bc4363c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_d7e6785d3d99d9():
    return _Vector([], 0)

def _copy_d7e6785d3d99d9(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_f9adc43bc0c01c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_d7e6785d3d99d9(previous, value):
    return value

def _equal_d7e6785d3d99d9(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_f9adc43bc0c01c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_48df5c57a26e46():
    return _Vector([], 0)

def _copy_48df5c57a26e46(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_fda48058d6d0e8(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_48df5c57a26e46(previous, value):
    return value

def _equal_48df5c57a26e46(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_fda48058d6d0e8(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_225308dfa1ed20():
    return _Vector([], 0)

def _copy_225308dfa1ed20(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1228964c3a7dc7(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_225308dfa1ed20(previous, value):
    return value

def _equal_225308dfa1ed20(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1228964c3a7dc7(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_5ac87abbee1718():
    return _Vector([], 0)

def _copy_5ac87abbee1718(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_10193a3d3fb25a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_5ac87abbee1718(previous, value):
    return value

def _equal_5ac87abbee1718(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_10193a3d3fb25a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_fecc533b0db586():
    return _Vector([], 0)

def _copy_fecc533b0db586(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_a2587cfed1e710(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_fecc533b0db586(previous, value):
    return value

def _equal_fecc533b0db586(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_a2587cfed1e710(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_baaacabe47c872():
    return _Vector([], 0)

def _copy_baaacabe47c872(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_983bacd827cf02(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_baaacabe47c872(previous, value):
    return value

def _equal_baaacabe47c872(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_983bacd827cf02(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_0045b68d3e2df0():
    return _Vector([], 0)

def _copy_0045b68d3e2df0(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_9e06cdf26680ac(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_0045b68d3e2df0(previous, value):
    return value

def _equal_0045b68d3e2df0(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_9e06cdf26680ac(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_576f9d37dc86a9():
    return _Vector([], 0)

def _copy_576f9d37dc86a9(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_ce7a88aa758da1(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_576f9d37dc86a9(previous, value):
    return value

def _equal_576f9d37dc86a9(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_ce7a88aa758da1(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_cc1fbf1b780eee():
    return _Vector([], 0)

def _copy_cc1fbf1b780eee(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_e67318111d4f01(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_cc1fbf1b780eee(previous, value):
    return value

def _equal_cc1fbf1b780eee(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_e67318111d4f01(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a73e55497e008a():
    return _Vector([], 0)

def _copy_a73e55497e008a(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_bdd9d7562f9060(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a73e55497e008a(previous, value):
    return value

def _equal_a73e55497e008a(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_bdd9d7562f9060(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_b530697dfa7dd7():
    return _Vector([], 0)

def _copy_b530697dfa7dd7(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_db8c9aec635952(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_b530697dfa7dd7(previous, value):
    return value

def _equal_b530697dfa7dd7(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_db8c9aec635952(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_54c4fcc1324936():
    return _Vector([], 0)

def _copy_54c4fcc1324936(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_299849373b80bb(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_54c4fcc1324936(previous, value):
    return value

def _equal_54c4fcc1324936(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_299849373b80bb(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_fb8b4f3bfef51e():
    return _Vector([], 0)

def _copy_fb8b4f3bfef51e(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3dbbeb4a2ce5c7(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_fb8b4f3bfef51e(previous, value):
    return value

def _equal_fb8b4f3bfef51e(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3dbbeb4a2ce5c7(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8790934a45e6b4():
    return _Vector([], 0)

def _copy_8790934a45e6b4(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_9b8d6bee8b4180(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8790934a45e6b4(previous, value):
    return value

def _equal_8790934a45e6b4(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_9b8d6bee8b4180(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6ec38f672425a8():
    return _Vector([], 0)

def _copy_6ec38f672425a8(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_474b9a2763946a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6ec38f672425a8(previous, value):
    return value

def _equal_6ec38f672425a8(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_474b9a2763946a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_e9c7469d5817ca():
    return _Vector([], 0)

def _copy_e9c7469d5817ca(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_6bc9910e181f1c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_e9c7469d5817ca(previous, value):
    return value

def _equal_e9c7469d5817ca(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_6bc9910e181f1c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_be0e351b676f9b():
    return _Vector([], 0)

def _copy_be0e351b676f9b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_735c473c89ff1f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_be0e351b676f9b(previous, value):
    return value

def _equal_be0e351b676f9b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_735c473c89ff1f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6ea7e42036f4c0():
    return _Vector([], 0)

def _copy_6ea7e42036f4c0(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_82ed68783d3119(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6ea7e42036f4c0(previous, value):
    return value

def _equal_6ea7e42036f4c0(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_82ed68783d3119(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_972d8320ccebe0():
    return _Vector([], 0)

def _copy_972d8320ccebe0(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3bf253f8725505(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_972d8320ccebe0(previous, value):
    return value

def _equal_972d8320ccebe0(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3bf253f8725505(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_40e76ed1bfa434():
    return _Vector([], 0)

def _copy_40e76ed1bfa434(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c49710991aa760(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_40e76ed1bfa434(previous, value):
    return value

def _equal_40e76ed1bfa434(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c49710991aa760(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8d38a2fa5e6a38():
    return _Vector([], 0)

def _copy_8d38a2fa5e6a38(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_50b38dd02ed13a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8d38a2fa5e6a38(previous, value):
    return value

def _equal_8d38a2fa5e6a38(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_50b38dd02ed13a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_1d2ca4fa6bbd0f():
    return _Vector([], 0)

def _copy_1d2ca4fa6bbd0f(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_d904f5b2979f1d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_1d2ca4fa6bbd0f(previous, value):
    return value

def _equal_1d2ca4fa6bbd0f(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_d904f5b2979f1d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_f9f4bfed356c94():
    return _Vector([], 0)

def _copy_f9f4bfed356c94(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3176bfe3b85878(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_f9f4bfed356c94(previous, value):
    return value

def _equal_f9f4bfed356c94(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3176bfe3b85878(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_3f7482f9012da3():
    return _Vector([], 0)

def _copy_3f7482f9012da3(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_040649521a562b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3f7482f9012da3(previous, value):
    return value

def _equal_3f7482f9012da3(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_040649521a562b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_d06e221403a12c():
    return _Vector([], 0)

def _copy_d06e221403a12c(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1c7bf4d49a13ac(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_d06e221403a12c(previous, value):
    return value

def _equal_d06e221403a12c(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1c7bf4d49a13ac(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_075c5209b3598e():
    return _Vector([], 0)

def _copy_075c5209b3598e(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1150e0ca726c9d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_075c5209b3598e(previous, value):
    return value

def _equal_075c5209b3598e(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1150e0ca726c9d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_f3d77611cc3518():
    return _Vector([], 0)

def _copy_f3d77611cc3518(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_64c4e36905b686(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_f3d77611cc3518(previous, value):
    return value

def _equal_f3d77611cc3518(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_64c4e36905b686(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_5d0ae8370ed6f0():
    return _Vector([], 0)

def _copy_5d0ae8370ed6f0(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_de690c1d5b272a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_5d0ae8370ed6f0(previous, value):
    return value

def _equal_5d0ae8370ed6f0(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_de690c1d5b272a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_12f6919229f4c1():
    return _Vector([], 0)

def _copy_12f6919229f4c1(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_be596f1864d39b(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_12f6919229f4c1(previous, value):
    return value

def _equal_12f6919229f4c1(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_be596f1864d39b(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_a7fea9fd0279e6():
    return None

def _copy_a7fea9fd0279e6(value, deep=False):
    return value

def _store_a7fea9fd0279e6(previous, value):
    return value

def _equal_a7fea9fd0279e6(left, right):
    return left == right

def _zero_4d4dee0d11371b():
    return None

def _copy_4d4dee0d11371b(value, deep=False):
    return value

def _store_4d4dee0d11371b(previous, value):
    return value

def _equal_4d4dee0d11371b(left, right):
    return left == right

def _zero_f8d4de666962c9():
    return None

def _copy_f8d4de666962c9(value, deep=False):
    return value

def _store_f8d4de666962c9(previous, value):
    return value

def _equal_f8d4de666962c9(left, right):
    return left == right

def _zero_919629444f8002():
    return None

def _copy_919629444f8002(value, deep=False):
    return value

def _store_919629444f8002(previous, value):
    return value

def _equal_919629444f8002(left, right):
    return left == right

def _zero_e74cb95900c667():
    return None

def _copy_e74cb95900c667(value, deep=False):
    return value

def _store_e74cb95900c667(previous, value):
    return value

def _equal_e74cb95900c667(left, right):
    return left == right

def _zero_b93c6ce88c42b4():
    return None

def _copy_b93c6ce88c42b4(value, deep=False):
    return value

def _store_b93c6ce88c42b4(previous, value):
    return value

def _equal_b93c6ce88c42b4(left, right):
    return left == right

def _zero_3cc8afd692d2d1():
    return None

def _copy_3cc8afd692d2d1(value, deep=False):
    return value

def _store_3cc8afd692d2d1(previous, value):
    return value

def _equal_3cc8afd692d2d1(left, right):
    return left == right

def _zero_664779aba9f35d():
    return None

def _copy_664779aba9f35d(value, deep=False):
    return value

def _store_664779aba9f35d(previous, value):
    return value

def _equal_664779aba9f35d(left, right):
    return left == right

def _zero_07f9ea8ba7ed0c():
    return None

def _copy_07f9ea8ba7ed0c(value, deep=False):
    return value

def _store_07f9ea8ba7ed0c(previous, value):
    return value

def _equal_07f9ea8ba7ed0c(left, right):
    return left == right

def _zero_0d64f8eccd68da():
    return None

def _copy_0d64f8eccd68da(value, deep=False):
    return value

def _store_0d64f8eccd68da(previous, value):
    return value

def _equal_0d64f8eccd68da(left, right):
    return left == right

def _zero_384ee550a3cd05():
    return None

def _copy_384ee550a3cd05(value, deep=False):
    return value

def _store_384ee550a3cd05(previous, value):
    return value

def _equal_384ee550a3cd05(left, right):
    return left == right

def _zero_ca8f2779b2e36b():
    return None

def _copy_ca8f2779b2e36b(value, deep=False):
    return value

def _store_ca8f2779b2e36b(previous, value):
    return value

def _equal_ca8f2779b2e36b(left, right):
    return left == right

def _zero_a4fdcb1af3c9ef():
    return None

def _copy_a4fdcb1af3c9ef(value, deep=False):
    return value

def _store_a4fdcb1af3c9ef(previous, value):
    return value

def _equal_a4fdcb1af3c9ef(left, right):
    return left == right

def _zero_926d1070814f8a():
    return None

def _copy_926d1070814f8a(value, deep=False):
    return value

def _store_926d1070814f8a(previous, value):
    return value

def _equal_926d1070814f8a(left, right):
    return left == right

def _zero_c3674170475ef2():
    return None

def _copy_c3674170475ef2(value, deep=False):
    return value

def _store_c3674170475ef2(previous, value):
    return value

def _equal_c3674170475ef2(left, right):
    return left == right

def _zero_4bba190d28f197():
    return None

def _copy_4bba190d28f197(value, deep=False):
    return value

def _store_4bba190d28f197(previous, value):
    return value

def _equal_4bba190d28f197(left, right):
    return left == right

def _zero_10e2dde3657c36():
    return None

def _copy_10e2dde3657c36(value, deep=False):
    return value

def _store_10e2dde3657c36(previous, value):
    return value

def _equal_10e2dde3657c36(left, right):
    return left == right
