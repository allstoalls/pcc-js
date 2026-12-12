from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
from pcc_js.runtime.units.runtime_source import host_child_8991b2c851 as unit_3059049e9250
from pcc_js.runtime.units.runtime_source import native_identity_ffdbff824d as unit_494b68d4bf7e
from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
from pcc_js.runtime.units.runtime_source import native_properties_c80e5eec2e as unit_aa270f37c9f7
from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
from pcc_js.runtime.units.runtime_source import native_deferred_41dfcb44df as unit_f7c86c823907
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

def _zero_d460dbb98ef56c():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(0, [_Cell(_zero_e8b439e2c6fdb3()), _Cell(_zero_cf47aa713f0633())])

def _copy_d460dbb98ef56c(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(0, (payload[0].get(), payload[1].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(0, [_Cell(_copy_e8b439e2c6fdb3(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(1, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(2, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d460dbb98ef56c(value, operands):
    tag = value.tag
    if tag == 0:
        field0 = value._read(0)
        value._read(1)
        if operands is not None:
            operands.append(field0)
        return tag
    retained = _copy_d460dbb98ef56c(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_d460dbb98ef56c(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_e8b439e2c6fdb3(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_d460dbb98ef56c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_e8b439e2c6fdb3(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    if left.tag == 1:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_74df16a05126fa():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(0, [_Cell(_zero_e8b439e2c6fdb3())])

def _copy_74df16a05126fa(value, deep=False):
    if value.tag == 0:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(0, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(0, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(0, [_Cell(_copy_e8b439e2c6fdb3(value.cells[0].get(), deep))])
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(1, payload)
            return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(1, (payload[0].get(),))
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(1, [_Cell(_copy_e8b439e2c6fdb3(value.cells[0].get(), deep))])
    if value.tag == 2:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(2, [_Cell(_copy_d460dbb98ef56c(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(3, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep)), _Cell(_copy_cf47aa713f0633(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_74df16a05126fa(value, operands):
    tag = value.tag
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
    retained = _copy_74df16a05126fa(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_74df16a05126fa(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        previous.cells[0].value = _store_e8b439e2c6fdb3(previous.cells[0].value, values[0])
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_e8b439e2c6fdb3(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_d460dbb98ef56c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_cf47aa713f0633(previous.cells[1].value, values[1])
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_74df16a05126fa(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_e8b439e2c6fdb3(left.cells[0].get(), right.cells[0].get())
    if left.tag == 1:
        return _equal_e8b439e2c6fdb3(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_d460dbb98ef56c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get()) and _equal_cf47aa713f0633(left.cells[1].get(), right.cells[1].get())
    raise RuntimeError('invalid enumeration tag')

def _zero_798546d244897c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])

def _copy_798546d244897c(value, deep=False):
    if value.tag == 0:
        return value
    if value.tag == 1:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(1, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(1, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(1, [_Cell(_copy_e90a9fe5ca2f8a(value.cells[0].get(), deep))])
    if value.tag == 2:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(2, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(2, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(2, [_Cell(_copy_b586b6a02d8cef(value.cells[0].get(), deep))])
    if value.tag == 3:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(3, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(3, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(3, [_Cell(_copy_b59292a39d8b23(value.cells[0].get(), deep)), _Cell(_copy_d342069ceb08bf(value.cells[1].get(), deep)), _Cell(_copy_8f80210e5a7e19(value.cells[2].get(), deep))])
    if value.tag == 4:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(4, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(4, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep))])
    if value.tag == 5:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(5, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(5, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(5, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_4b41d0d20a941f(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(6, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep)), _Cell(_copy_37f69ecb266d05(value.cells[1].get(), deep)), _Cell(_copy_b59292a39d8b23(value.cells[2].get(), deep))])
    if value.tag == 7:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(7, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(7, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(7, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep))])
    if value.tag == 8:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(8, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(8, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(8, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 9:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, (payload[0].get(), payload[1].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep))])
    if value.tag == 10:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[2].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[3].get(), deep))])
    if value.tag == 11:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(11, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_9cbee93de168dd(value.cells[1].get(), deep)), _Cell(_copy_37f69ecb266d05(value.cells[2].get(), deep))])
    if value.tag == 12:
        return value
    if value.tag == 13:
        return value
    if value.tag == 14:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(14, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(14, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(14, [_Cell(_copy_9cc58b554ea2f6(value.cells[0].get(), deep))])
    if value.tag == 15:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(15, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_37f69ecb266d05(value.cells[3].get(), deep))])
    if value.tag == 16:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(16, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(16, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(16, [_Cell(_copy_f785c36c5087bc(value.cells[0].get(), deep)), _Cell(_copy_3c73d214df0c8a(value.cells[1].get(), deep)), _Cell(_copy_b664b4a9476ced(value.cells[2].get(), deep)), _Cell(_copy_141885695f4d02(value.cells[3].get(), deep)), _Cell(_copy_fb1ecca5b0f295(value.cells[4].get(), deep))])
    if value.tag == 17:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(17, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(17, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(17, [_Cell(_copy_b1fb0c471b3455(value.cells[0].get(), deep))])
    if value.tag == 18:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(18, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(18, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(18, [_Cell(_copy_b1fb0c471b3455(value.cells[0].get(), deep))])
    if value.tag == 19:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(19, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(19, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(19, [_Cell(_copy_1209208628ea17(value.cells[0].get(), deep))])
    if value.tag == 20:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(20, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(20, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(20, [_Cell(_copy_1209208628ea17(value.cells[0].get(), deep))])
    if value.tag == 21:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(21, [_Cell(_copy_37f69ecb266d05(value.cells[0].get(), deep))])
    if value.tag == 22:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(22, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(22, (payload[0].get(), payload[1].get(), payload[2].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(22, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_8dc6438624f5a9(value.cells[2].get(), deep))])
    if value.tag == 23:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(23, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(23, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(23, [_Cell(_copy_47a1f745fe2001(value.cells[0].get(), deep))])
    if value.tag == 24:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(24, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(24, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(24, [_Cell(_copy_9cbee93de168dd(value.cells[0].get(), deep))])
    if value.tag == 25:
        return value
    if value.tag == 26:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(26, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(26, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(26, [_Cell(_copy_d203849d7c71a2(value.cells[0].get(), deep))])
    if value.tag == 27:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(27, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(27, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(27, [_Cell(_copy_0e52a8964e383c(value.cells[0].get(), deep))])
    if value.tag == 28:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(28, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(28, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(28, [_Cell(_copy_c7abda3fd871bf(value.cells[0].get(), deep))])
    if value.tag == 29:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(29, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(29, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(29, [_Cell(_copy_0af296472ce24c(value.cells[0].get(), deep))])
    if value.tag == 30:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(30, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(30, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(30, [_Cell(_copy_158d49c21263b1(value.cells[0].get(), deep))])
    if value.tag == 31:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(31, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(31, (payload[0].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(31, [_Cell(_copy_73f6e78aeb9811(value.cells[0].get(), deep))])
    if value.tag == 32:
        if not deep:
            payload = value._payload
            if type(payload) is tuple:
                return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(32, payload)
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(32, (payload[0].get(), payload[1].get(), payload[2].get(), payload[3].get(), payload[4].get(), payload[5].get(),))
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(32, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[1].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[2].get(), deep)), _Cell(_copy_25eaeffadb79e2(value.cells[3].get(), deep)), _Cell(_copy_f1ca25e7a6e0a6(value.cells[4].get(), deep)), _Cell(_copy_b59292a39d8b23(value.cells[5].get(), deep))])
    if value.tag == 33:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(33, [_Cell(_copy_9cc58b554ea2f6(value.cells[0].get(), deep)), _Cell(_copy_477cc2338fb90c(value.cells[1].get(), deep))])
    if value.tag == 34:
        return value
    if value.tag == 35:
        return value
    raise RuntimeError('invalid enumeration tag')

def _read_tag_798546d244897c(value, operands):
    tag = value.tag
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
    if tag == 22:
        value._read(0)
        value._read(1)
        field2 = value._read(2)
        if operands is not None:
            operands.append(field2)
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
        if operands is not None:
            operands.append(field0)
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
    if tag == 34:
        return tag
    if tag == 35:
        return tag
    retained = _copy_798546d244897c(value, False)
    if operands is not None:
        operands.append(retained)
    return tag

def _store_798546d244897c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce) or previous.tag != value.tag:
        return value
    values = [cell.get() for cell in value.cells]
    if value.tag == 0:
        return previous
    if value.tag == 1:
        previous.cells[0].value = _store_e90a9fe5ca2f8a(previous.cells[0].value, values[0])
        return previous
    if value.tag == 2:
        previous.cells[0].value = _store_b586b6a02d8cef(previous.cells[0].value, values[0])
        return previous
    if value.tag == 3:
        previous.cells[0].value = _store_b59292a39d8b23(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_d342069ceb08bf(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_8f80210e5a7e19(previous.cells[2].value, values[2])
        return previous
    if value.tag == 4:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        return previous
    if value.tag == 5:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_4b41d0d20a941f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 6:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_37f69ecb266d05(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_b59292a39d8b23(previous.cells[2].value, values[2])
        return previous
    if value.tag == 7:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        return previous
    if value.tag == 8:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        return previous
    if value.tag == 9:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        return previous
    if value.tag == 10:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_9cbee93de168dd(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_c4c6dfa582008f(previous.cells[3].value, values[3])
        return previous
    if value.tag == 11:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_9cbee93de168dd(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_37f69ecb266d05(previous.cells[2].value, values[2])
        return previous
    if value.tag == 12:
        return previous
    if value.tag == 13:
        return previous
    if value.tag == 14:
        previous.cells[0].value = _store_9cc58b554ea2f6(previous.cells[0].value, values[0])
        return previous
    if value.tag == 15:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_25eaeffadb79e2(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_37f69ecb266d05(previous.cells[3].value, values[3])
        return previous
    if value.tag == 16:
        previous.cells[0].value = _store_f785c36c5087bc(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_3c73d214df0c8a(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_b664b4a9476ced(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_141885695f4d02(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_fb1ecca5b0f295(previous.cells[4].value, values[4])
        return previous
    if value.tag == 17:
        previous.cells[0].value = _store_b1fb0c471b3455(previous.cells[0].value, values[0])
        return previous
    if value.tag == 18:
        previous.cells[0].value = _store_b1fb0c471b3455(previous.cells[0].value, values[0])
        return previous
    if value.tag == 19:
        previous.cells[0].value = _store_1209208628ea17(previous.cells[0].value, values[0])
        return previous
    if value.tag == 20:
        previous.cells[0].value = _store_1209208628ea17(previous.cells[0].value, values[0])
        return previous
    if value.tag == 21:
        previous.cells[0].value = _store_37f69ecb266d05(previous.cells[0].value, values[0])
        return previous
    if value.tag == 22:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_c4c6dfa582008f(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_8dc6438624f5a9(previous.cells[2].value, values[2])
        return previous
    if value.tag == 23:
        previous.cells[0].value = _store_47a1f745fe2001(previous.cells[0].value, values[0])
        return previous
    if value.tag == 24:
        previous.cells[0].value = _store_9cbee93de168dd(previous.cells[0].value, values[0])
        return previous
    if value.tag == 25:
        return previous
    if value.tag == 26:
        previous.cells[0].value = _store_d203849d7c71a2(previous.cells[0].value, values[0])
        return previous
    if value.tag == 27:
        previous.cells[0].value = _store_0e52a8964e383c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 28:
        previous.cells[0].value = _store_c7abda3fd871bf(previous.cells[0].value, values[0])
        return previous
    if value.tag == 29:
        previous.cells[0].value = _store_0af296472ce24c(previous.cells[0].value, values[0])
        return previous
    if value.tag == 30:
        previous.cells[0].value = _store_158d49c21263b1(previous.cells[0].value, values[0])
        return previous
    if value.tag == 31:
        previous.cells[0].value = _store_73f6e78aeb9811(previous.cells[0].value, values[0])
        return previous
    if value.tag == 32:
        previous.cells[0].value = _store_c4c6dfa582008f(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_f1ca25e7a6e0a6(previous.cells[1].value, values[1])
        previous.cells[2].value = _store_25eaeffadb79e2(previous.cells[2].value, values[2])
        previous.cells[3].value = _store_25eaeffadb79e2(previous.cells[3].value, values[3])
        previous.cells[4].value = _store_f1ca25e7a6e0a6(previous.cells[4].value, values[4])
        previous.cells[5].value = _store_b59292a39d8b23(previous.cells[5].value, values[5])
        return previous
    if value.tag == 33:
        previous.cells[0].value = _store_9cc58b554ea2f6(previous.cells[0].value, values[0])
        previous.cells[1].value = _store_477cc2338fb90c(previous.cells[1].value, values[1])
        return previous
    if value.tag == 34:
        return previous
    if value.tag == 35:
        return previous
    raise RuntimeError('invalid enumeration tag')

def _equal_798546d244897c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_e90a9fe5ca2f8a(left.cells[0].get(), right.cells[0].get())
    if left.tag == 2:
        return _equal_b586b6a02d8cef(left.cells[0].get(), right.cells[0].get())
    if left.tag == 3:
        return _equal_b59292a39d8b23(left.cells[0].get(), right.cells[0].get()) and _equal_d342069ceb08bf(left.cells[1].get(), right.cells[1].get()) and _equal_8f80210e5a7e19(left.cells[2].get(), right.cells[2].get())
    if left.tag == 4:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get())
    if left.tag == 5:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_4b41d0d20a941f(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 6:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get()) and _equal_37f69ecb266d05(left.cells[1].get(), right.cells[1].get()) and _equal_b59292a39d8b23(left.cells[2].get(), right.cells[2].get())
    if left.tag == 7:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get())
    if left.tag == 8:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get())
    if left.tag == 9:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get())
    if left.tag == 10:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get()) and _equal_9cbee93de168dd(left.cells[2].get(), right.cells[2].get()) and _equal_c4c6dfa582008f(left.cells[3].get(), right.cells[3].get())
    if left.tag == 11:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_9cbee93de168dd(left.cells[1].get(), right.cells[1].get()) and _equal_37f69ecb266d05(left.cells[2].get(), right.cells[2].get())
    if left.tag == 12:
        return True
    if left.tag == 13:
        return True
    if left.tag == 14:
        return _equal_9cc58b554ea2f6(left.cells[0].get(), right.cells[0].get())
    if left.tag == 15:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_25eaeffadb79e2(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_37f69ecb266d05(left.cells[3].get(), right.cells[3].get())
    if left.tag == 16:
        return _equal_f785c36c5087bc(left.cells[0].get(), right.cells[0].get()) and _equal_3c73d214df0c8a(left.cells[1].get(), right.cells[1].get()) and _equal_b664b4a9476ced(left.cells[2].get(), right.cells[2].get()) and _equal_141885695f4d02(left.cells[3].get(), right.cells[3].get()) and _equal_fb1ecca5b0f295(left.cells[4].get(), right.cells[4].get())
    if left.tag == 17:
        return _equal_b1fb0c471b3455(left.cells[0].get(), right.cells[0].get())
    if left.tag == 18:
        return _equal_b1fb0c471b3455(left.cells[0].get(), right.cells[0].get())
    if left.tag == 19:
        return _equal_1209208628ea17(left.cells[0].get(), right.cells[0].get())
    if left.tag == 20:
        return _equal_1209208628ea17(left.cells[0].get(), right.cells[0].get())
    if left.tag == 21:
        return _equal_37f69ecb266d05(left.cells[0].get(), right.cells[0].get())
    if left.tag == 22:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_c4c6dfa582008f(left.cells[1].get(), right.cells[1].get()) and _equal_8dc6438624f5a9(left.cells[2].get(), right.cells[2].get())
    if left.tag == 23:
        return _equal_47a1f745fe2001(left.cells[0].get(), right.cells[0].get())
    if left.tag == 24:
        return _equal_9cbee93de168dd(left.cells[0].get(), right.cells[0].get())
    if left.tag == 25:
        return True
    if left.tag == 26:
        return _equal_d203849d7c71a2(left.cells[0].get(), right.cells[0].get())
    if left.tag == 27:
        return _equal_0e52a8964e383c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 28:
        return _equal_c7abda3fd871bf(left.cells[0].get(), right.cells[0].get())
    if left.tag == 29:
        return _equal_0af296472ce24c(left.cells[0].get(), right.cells[0].get())
    if left.tag == 30:
        return _equal_158d49c21263b1(left.cells[0].get(), right.cells[0].get())
    if left.tag == 31:
        return _equal_73f6e78aeb9811(left.cells[0].get(), right.cells[0].get())
    if left.tag == 32:
        return _equal_c4c6dfa582008f(left.cells[0].get(), right.cells[0].get()) and _equal_f1ca25e7a6e0a6(left.cells[1].get(), right.cells[1].get()) and _equal_25eaeffadb79e2(left.cells[2].get(), right.cells[2].get()) and _equal_25eaeffadb79e2(left.cells[3].get(), right.cells[3].get()) and _equal_f1ca25e7a6e0a6(left.cells[4].get(), right.cells[4].get()) and _equal_b59292a39d8b23(left.cells[5].get(), right.cells[5].get())
    if left.tag == 33:
        return _equal_9cc58b554ea2f6(left.cells[0].get(), right.cells[0].get()) and _equal_477cc2338fb90c(left.cells[1].get(), right.cells[1].get())
    if left.tag == 34:
        return True
    if left.tag == 35:
        return True
    raise RuntimeError('invalid enumeration tag')

def _zero_477cc2338fb90c():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5._empty_0

def _copy_477cc2338fb90c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5(1, [_Cell(_copy_03082cd43c7d40(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_477cc2338fb90c(value, operands):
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

def _store_477cc2338fb90c(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_1863____a6373a86d5) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_477cc2338fb90c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_03082cd43c7d40(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_37f69ecb266d05():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0

def _copy_37f69ecb266d05(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 7:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(5, [_Cell(_copy_e5d932870930c8(value.cells[0].get(), deep))])
    if value.tag == 6:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, [_Cell(_copy_d640d2fd986654(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_37f69ecb266d05(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 7:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b1, 0b1,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_37f69ecb266d05(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_37f69ecb266d05(left, right):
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
        return _equal_e5d932870930c8(left._read(0), right._read(0))
    if left.tag == 6:
        return _equal_d640d2fd986654(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_8c7fb0d0e310fd():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa._empty_0

def _copy_8c7fb0d0e310fd(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 2:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa(1, [_Cell(_copy_be596f1864d39b(value.cells[0].get(), deep)), _Cell(_copy_be596f1864d39b(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8c7fb0d0e310fd(value, operands):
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

def _store_8c7fb0d0e310fd(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_2748____2c2920e9fa) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8c7fb0d0e310fd(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1))
    raise RuntimeError('invalid enumeration tag')

def _zero_d5b111498268af():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb._empty_0

def _copy_d5b111498268af(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 6:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(2, [_Cell(_copy_25eaeffadb79e2(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(3, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    if value.tag == 4:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(4, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep))])
    if value.tag == 5:
        return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb(5, [_Cell(_copy_cf47aa713f0633(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_d5b111498268af(value, operands):
    tag = value.tag
    if tag < 0 or tag >= 6:
        raise RuntimeError('invalid enumeration tag')
    if type(value._payload) is tuple:
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0,)[tag]:
            operands.append(value._payload)
        return tag
    count = (0, 0, 1, 1, 1, 1,)[tag]
    if count == 1:
        payload = value.cells[0].get()
        if operands is not None and (0, 0, 0b0, 0b0, 0b0, 0b0,)[tag]:
            operands.append(payload)
    elif count:
        mask = (0, 0, 0b0, 0b0, 0b0, 0b0,)[tag] if operands is not None else 0
        held = []
        for i in range(count):
            payload = value.cells[i].get()
            if (mask >> i) & 1:
                held.append(payload)
        if held:
            operands.extend(held)
    return tag

def _store_d5b111498268af(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageValue_6_98e461e1fb) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_d5b111498268af(left, right):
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
        return _equal_cf47aa713f0633(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_5b3dfb61cf1a3d():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_ffa62a326c._empty_0

def _copy_5b3dfb61cf1a3d(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 3:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_ffa62a326c(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_ffa62a326c(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return value
    if value.tag == 1:
        return value
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_ffa62a326c(2, [_Cell(_copy_4522b1b808837b(value.cells[0].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_5b3dfb61cf1a3d(value, operands):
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

def _store_5b3dfb61cf1a3d(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportResolut_ffa62a326c) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_5b3dfb61cf1a3d(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return True
    if left.tag == 1:
        return True
    if left.tag == 2:
        return _equal_4522b1b808837b(left._read(0), right._read(0))
    raise RuntimeError('invalid enumeration tag')

def _zero_8edacc524fdf4c():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(0, [_Cell(_zero_c4c6dfa582008f()), _Cell(_zero_4522b1b808837b())])

def _copy_8edacc524fdf4c(value, deep=False):
    if not deep:
        if not 0 <= value.tag < 5:
            raise RuntimeError('invalid enumeration tag')
        payload = value._payload
        if type(payload) is tuple:
            return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(value.tag, payload) if payload else value
        snapshot = value._snapshot()
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(value.tag, snapshot) if snapshot else value
    if value.tag == 0:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(0, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_4522b1b808837b(value.cells[1].get(), deep))])
    if value.tag == 1:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(1, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[1].get(), deep)), _Cell(_copy_c4c6dfa582008f(value.cells[2].get(), deep)), _Cell(_copy_8b5e6c3cf09826(value.cells[3].get(), deep))])
    if value.tag == 2:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(2, [_Cell(_copy_8b5e6c3cf09826(value.cells[0].get(), deep))])
    if value.tag == 3:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(3, [_Cell(_copy_c4c6dfa582008f(value.cells[0].get(), deep)), _Cell(_copy_8b5e6c3cf09826(value.cells[1].get(), deep))])
    if value.tag == 4:
        return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104(4, [_Cell(_copy_c2503d5d91db96(value.cells[0].get(), deep)), _Cell(_copy_79bfff66a90146(value.cells[1].get(), deep))])
    raise RuntimeError('invalid enumeration tag')

def _read_tag_8edacc524fdf4c(value, operands):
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

def _store_8edacc524fdf4c(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleExport__30375b9104) or previous.tag != value.tag:
        return value
    return previous._store_payload(value)

def _equal_8edacc524fdf4c(left, right):
    if left.tag != right.tag:
        return False
    if left.tag == 0:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_4522b1b808837b(left._read(1), right._read(1))
    if left.tag == 1:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_8b5e6c3cf09826(left._read(3), right._read(3))
    if left.tag == 2:
        return _equal_8b5e6c3cf09826(left._read(0), right._read(0))
    if left.tag == 3:
        return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_8b5e6c3cf09826(left._read(1), right._read(1))
    if left.tag == 4:
        return _equal_c2503d5d91db96(left._read(0), right._read(0)) and _equal_79bfff66a90146(left._read(1), right._read(1))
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

def _zero_ac3b5d2b54f94f():
    return None

def _copy_ac3b5d2b54f94f(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_ac3b5d2b54f94f(previous, value):
    return value

def _equal_ac3b5d2b54f94f(left, right):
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

def _zero_03082cd43c7d40():
    return None

def _copy_03082cd43c7d40(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_03082cd43c7d40(previous, value):
    return value

def _equal_03082cd43c7d40(left, right):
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

def _zero_79bfff66a90146():
    return None

def _copy_79bfff66a90146(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_79bfff66a90146(previous, value):
    return value

def _equal_79bfff66a90146(left, right):
    return left == right

def _zero_3c5bf3e2405a53():
    return None

def _copy_3c5bf3e2405a53(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3c5bf3e2405a53(previous, value):
    return value

def _equal_3c5bf3e2405a53(left, right):
    return left == right

def _zero_8b5e6c3cf09826():
    return None

def _copy_8b5e6c3cf09826(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_8b5e6c3cf09826(previous, value):
    return value

def _equal_8b5e6c3cf09826(left, right):
    return left == right

def _zero_11d424775fb43b():
    return None

def _copy_11d424775fb43b(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_11d424775fb43b(previous, value):
    return value

def _equal_11d424775fb43b(left, right):
    return left == right

def _zero_10ef08b46876e9():
    return None

def _copy_10ef08b46876e9(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_10ef08b46876e9(previous, value):
    return value

def _equal_10ef08b46876e9(left, right):
    return left == right

def _zero_45540483443350():
    return None

def _copy_45540483443350(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_45540483443350(previous, value):
    return value

def _equal_45540483443350(left, right):
    return left == right

def _zero_fb1ecca5b0f295():
    return None

def _copy_fb1ecca5b0f295(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_fb1ecca5b0f295(previous, value):
    return value

def _equal_fb1ecca5b0f295(left, right):
    return left == right

def _zero_4b41d0d20a941f():
    return None

def _copy_4b41d0d20a941f(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_4b41d0d20a941f(previous, value):
    return value

def _equal_4b41d0d20a941f(left, right):
    return left == right

def _zero_1a424a53d6cbaa():
    return None

def _copy_1a424a53d6cbaa(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_1a424a53d6cbaa(previous, value):
    return value

def _equal_1a424a53d6cbaa(left, right):
    return left == right

def _zero_3c73d214df0c8a():
    return None

def _copy_3c73d214df0c8a(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_3c73d214df0c8a(previous, value):
    return value

def _equal_3c73d214df0c8a(left, right):
    return left == right

def _zero_9cbee93de168dd():
    return None

def _copy_9cbee93de168dd(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9cbee93de168dd(previous, value):
    return value

def _equal_9cbee93de168dd(left, right):
    return left == right

def _zero_b664b4a9476ced():
    return None

def _copy_b664b4a9476ced(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_b664b4a9476ced(previous, value):
    return value

def _equal_b664b4a9476ced(left, right):
    return left == right

def _zero_9cc58b554ea2f6():
    return None

def _copy_9cc58b554ea2f6(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_9cc58b554ea2f6(previous, value):
    return value

def _equal_9cc58b554ea2f6(left, right):
    return left == right

def _zero_f785c36c5087bc():
    return None

def _copy_f785c36c5087bc(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_f785c36c5087bc(previous, value):
    return value

def _equal_f785c36c5087bc(left, right):
    return left == right

def _zero_299b97834cee8d():
    return None

def _copy_299b97834cee8d(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_299b97834cee8d(previous, value):
    return value

def _equal_299b97834cee8d(left, right):
    return left == right

def _zero_e8b439e2c6fdb3():
    return None

def _copy_e8b439e2c6fdb3(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_e8b439e2c6fdb3(previous, value):
    return value

def _equal_e8b439e2c6fdb3(left, right):
    return left == right

def _zero_51e08720ca1f83():
    return None

def _copy_51e08720ca1f83(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_51e08720ca1f83(previous, value):
    return value

def _equal_51e08720ca1f83(left, right):
    return left == right

def _zero_53f6126df9a147():
    return None

def _copy_53f6126df9a147(value, deep=False):
    return value.clone() if deep and value is not None else value

def _store_53f6126df9a147(previous, value):
    return value

def _equal_53f6126df9a147(left, right):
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

def _zero_a85e8a719869a4():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29(_zero_c4c6dfa582008f(), _zero_b59292a39d8b23())

def _copy_a85e8a719869a4(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29(_copy_c4c6dfa582008f(value._read(0), deep), _copy_b59292a39d8b23(value._read(1), deep))

def _store_a85e8a719869a4(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_a85e8a719869a4(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_b59292a39d8b23(left._read(1), right._read(1))

def _zero_9336703ea6b5cd():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860(_zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_9336703ea6b5cd(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860(_copy_37f69ecb266d05(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep))

def _store_9336703ea6b5cd(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_9336703ea6b5cd(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3))

def _zero_46b7cd565f2297():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb(_zero_01d625b4853fd3(), _zero_2256a303868aa3(), _zero_37f69ecb266d05(), _zero_b59292a39d8b23(), _zero_e8b439e2c6fdb3(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_973794916a8315(), _zero_f60cf286594b1b(), _zero_22d20f53c29d04(), _zero_f5c9c479414b20())

def _copy_46b7cd565f2297(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb(_copy_01d625b4853fd3(value._read(0), deep), _copy_2256a303868aa3(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_b59292a39d8b23(value._read(3), deep), _copy_e8b439e2c6fdb3(value._read(4), deep), _copy_37f69ecb266d05(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_973794916a8315(value._read(9), deep), _copy_f60cf286594b1b(value._read(10), deep), _copy_22d20f53c29d04(value._read(11), deep), _copy_f5c9c479414b20(value._read(12), deep))

def _store_46b7cd565f2297(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb):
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
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, _store_37f69ecb266d05(previous._peek(5), field5))
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_46b7cd565f2297(left, right):
    return _equal_01d625b4853fd3(left._read(0), right._read(0)) and _equal_2256a303868aa3(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_b59292a39d8b23(left._read(3), right._read(3)) and _equal_e8b439e2c6fdb3(left._read(4), right._read(4)) and _equal_37f69ecb266d05(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_973794916a8315(left._read(9), right._read(9)) and _equal_f60cf286594b1b(left._read(10), right._read(10)) and _equal_22d20f53c29d04(left._read(11), right._read(11)) and _equal_f5c9c479414b20(left._read(12), right._read(12))

def _zero_90b529ceabaeb8():
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7(_zero_c4c6dfa582008f(), _zero_1ccc953a6d2e7d())

def _copy_90b529ceabaeb8(value, deep=False):
    return unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7(_copy_c4c6dfa582008f(value._read(0), deep), _copy_1ccc953a6d2e7d(value._read(1), deep))

def _store_90b529ceabaeb8(previous, value):
    if not isinstance(previous, unit_a28d0c353178.Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_90b529ceabaeb8(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_1ccc953a6d2e7d(left._read(1), right._read(1))

def _zero_de2ff7e319ec60():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274(_zero_b59292a39d8b23(), _zero_b59292a39d8b23(), _zero_d342069ceb08bf(), _zero_cf47aa713f0633())

def _copy_de2ff7e319ec60(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274(_copy_b59292a39d8b23(value._read(0), deep), _copy_b59292a39d8b23(value._read(1), deep), _copy_d342069ceb08bf(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep))

def _store_de2ff7e319ec60(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_11580____7c46eda274):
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

def _equal_de2ff7e319ec60(left, right):
    return _equal_b59292a39d8b23(left._read(0), right._read(0)) and _equal_b59292a39d8b23(left._read(1), right._read(1)) and _equal_d342069ceb08bf(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3))

def _zero_a1f8ca25e5019d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1(_zero_c4c6dfa582008f(), _zero_79bfff66a90146(), _zero_9cc58b554ea2f6(), _zero_25eaeffadb79e2())

def _copy_a1f8ca25e5019d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1(_copy_c4c6dfa582008f(value._read(0), deep), _copy_79bfff66a90146(value._read(1), deep), _copy_9cc58b554ea2f6(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_a1f8ca25e5019d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArgumentAlias_7210____77e855faa1):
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

def _equal_a1f8ca25e5019d(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_79bfff66a90146(left._read(1), right._read(1)) and _equal_9cc58b554ea2f6(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_330a4dda53647f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(_zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_330a4dda53647f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(_copy_cf47aa713f0633(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_330a4dda53647f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e):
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

def _equal_330a4dda53647f(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_490934ae548bd5():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7(_zero_37f69ecb266d05(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_490934ae548bd5(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7(_copy_37f69ecb266d05(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_490934ae548bd5(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_7922___3a7c5bfae7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_490934ae548bd5(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_3a714b18924546():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_6827____5574424a25(_zero_cf47aa713f0633())

def _copy_3a714b18924546(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_6827____5574424a25(_copy_cf47aa713f0633(value._read(0), deep))

def _store_3a714b18924546(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_6827____5574424a25):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_3a714b18924546(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_7e8ccef509d6ce():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0(_zero_37f69ecb266d05(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_7e8ccef509d6ce(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0(_copy_37f69ecb266d05(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_7e8ccef509d6ce(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    return previous

def _equal_7e8ccef509d6ce(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_e8f192be1dcfc7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703(_zero_37f69ecb266d05(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_37f69ecb266d05())

def _copy_e8f192be1dcfc7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703(_copy_37f69ecb266d05(value._read(0), deep), _copy_f1ca25e7a6e0a6(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_37f69ecb266d05(value._read(3), deep))

def _store_e8f192be1dcfc7(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, _store_37f69ecb266d05(previous._peek(3), field3))
    return previous

def _equal_e8f192be1dcfc7(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_f1ca25e7a6e0a6(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_37f69ecb266d05(left._read(3), right._read(3))

def _zero_3dc6d4988f3b7d():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(_zero_299b97834cee8d())

def _copy_3dc6d4988f3b7d(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(_copy_299b97834cee8d(value._read(0), deep))

def _store_3dc6d4988f3b7d(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_3dc6d4988f3b7d(left, right):
    return _equal_299b97834cee8d(left._read(0), right._read(0))

def _zero_197d800ead8657():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2())

def _copy_197d800ead8657(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_197d800ead8657(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_7819____e0222b185a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_197d800ead8657(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_5dc15011815c16():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(_zero_c4c6dfa582008f(), _zero_79bfff66a90146(), _zero_9ac46bd487e389())

def _copy_5dc15011815c16(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(_copy_c4c6dfa582008f(value._read(0), deep), _copy_79bfff66a90146(value._read(1), deep), _copy_9ac46bd487e389(value._read(2), deep))

def _store_5dc15011815c16(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_5dc15011815c16(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_79bfff66a90146(left._read(1), right._read(1)) and _equal_9ac46bd487e389(left._read(2), right._read(2))

def _zero_b048d79f9e7091():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8(_zero_37f69ecb266d05(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c80e8157e76156(), _zero_8c7fb0d0e310fd(), _zero_798546d244897c(), _zero_37f69ecb266d05(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_f1ca25e7a6e0a6(), _zero_b59292a39d8b23())

def _copy_b048d79f9e7091(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8(_copy_37f69ecb266d05(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_c80e8157e76156(value._read(3), deep), _copy_8c7fb0d0e310fd(value._read(4), deep), _copy_798546d244897c(value._read(5), deep), _copy_37f69ecb266d05(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep), _copy_c4c6dfa582008f(value._read(10), deep), _copy_f1ca25e7a6e0a6(value._read(11), deep), _copy_b59292a39d8b23(value._read(12), deep))

def _store_b048d79f9e7091(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_2403____dcfb38f0d8):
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
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, _store_8c7fb0d0e310fd(previous._peek(4), field4))
    previous._write(5, _store_798546d244897c(previous._peek(5), field5))
    previous._write(6, _store_37f69ecb266d05(previous._peek(6), field6))
    previous._write(7, field7)
    previous._write(8, field8)
    previous._write(9, field9)
    previous._write(10, field10)
    previous._write(11, field11)
    previous._write(12, field12)
    return previous

def _equal_b048d79f9e7091(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_c80e8157e76156(left._read(3), right._read(3)) and _equal_8c7fb0d0e310fd(left._read(4), right._read(4)) and _equal_798546d244897c(left._read(5), right._read(5)) and _equal_37f69ecb266d05(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9)) and _equal_c4c6dfa582008f(left._read(10), right._read(10)) and _equal_f1ca25e7a6e0a6(left._read(11), right._read(11)) and _equal_b59292a39d8b23(left._read(12), right._read(12))

def _zero_5eee0109b14a48():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd(_zero_cf47aa713f0633(), _zero_37f69ecb266d05(), _zero_f2f00db82a41ab(), _zero_f2f00db82a41ab(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633())

def _copy_5eee0109b14a48(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd(_copy_cf47aa713f0633(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_f2f00db82a41ab(value._read(2), deep), _copy_f2f00db82a41ab(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep))

def _store_5eee0109b14a48(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_5eee0109b14a48(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_f2f00db82a41ab(left._read(2), right._read(2)) and _equal_f2f00db82a41ab(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5))

def _zero_51f7e9f862955f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_51f7e9f862955f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_51f7e9f862955f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_51f7e9f862955f(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

def _zero_16b5e38efc2159():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_16b5e38efc2159(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep))

def _store_16b5e38efc2159(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40):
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

def _equal_16b5e38efc2159(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3))

def _zero_4bf3d8ceafd7f7():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10(_zero_f85050f5c6145f(), _zero_6fe78ffee1b598())

def _copy_4bf3d8ceafd7f7(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10(_copy_f85050f5c6145f(value._read(0), deep), _copy_6fe78ffee1b598(value._read(1), deep))

def _store_4bf3d8ceafd7f7(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_202079____c78447dc10):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_4bf3d8ceafd7f7(left, right):
    return _equal_f85050f5c6145f(left._read(0), right._read(0)) and _equal_6fe78ffee1b598(left._read(1), right._read(1))

def _zero_78a6c3bb2207f2():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ModuleFunctionValue_60032_25446ceae1(_zero_c4c6dfa582008f(), _zero_37f69ecb266d05())

def _copy_78a6c3bb2207f2(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ModuleFunctionValue_60032_25446ceae1(_copy_c4c6dfa582008f(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep))

def _store_78a6c3bb2207f2(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ModuleFunctionValue_60032_25446ceae1):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    return previous

def _equal_78a6c3bb2207f2(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1))

def _zero_cac84073e27d54():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_cac84073e27d54(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_37f69ecb266d05(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep))

def _store_cac84073e27d54(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4):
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
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, _store_37f69ecb266d05(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    previous._write(8, field8)
    return previous

def _equal_cac84073e27d54(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_37f69ecb266d05(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8))

def _zero_a9853a7ed1ec04():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_176791____4e114f5444(_zero_37f69ecb266d05())

def _copy_a9853a7ed1ec04(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_176791____4e114f5444(_copy_37f69ecb266d05(value._read(0), deep))

def _store_a9853a7ed1ec04(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_176791____4e114f5444):
        return value
    field0 = value._read(0)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    return previous

def _equal_a9853a7ed1ec04(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0))

def _zero_597c7600ce7212():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_111251____c05c55d755(_zero_9cbee93de168dd(), _zero_9cbee93de168dd(), _zero_9cbee93de168dd(), _zero_9cbee93de168dd(), _zero_9cbee93de168dd(), _zero_9cbee93de168dd())

def _copy_597c7600ce7212(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_111251____c05c55d755(_copy_9cbee93de168dd(value._read(0), deep), _copy_9cbee93de168dd(value._read(1), deep), _copy_9cbee93de168dd(value._read(2), deep), _copy_9cbee93de168dd(value._read(3), deep), _copy_9cbee93de168dd(value._read(4), deep), _copy_9cbee93de168dd(value._read(5), deep))

def _store_597c7600ce7212(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_111251____c05c55d755):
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

def _equal_597c7600ce7212(left, right):
    return _equal_9cbee93de168dd(left._read(0), right._read(0)) and _equal_9cbee93de168dd(left._read(1), right._read(1)) and _equal_9cbee93de168dd(left._read(2), right._read(2)) and _equal_9cbee93de168dd(left._read(3), right._read(3)) and _equal_9cbee93de168dd(left._read(4), right._read(4)) and _equal_9cbee93de168dd(left._read(5), right._read(5))

def _zero_7e869526cdcb38():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6())

def _copy_7e869526cdcb38(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_f1ca25e7a6e0a6(value._read(5), deep))

def _store_7e869526cdcb38(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_11205____99425dad67):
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

def _equal_7e869526cdcb38(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_f1ca25e7a6e0a6(left._read(5), right._read(5))

def _zero_9a18df9056f14f():
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_88393_3d957ebd2b(_zero_c4c6dfa582008f(), _zero_37f69ecb266d05())

def _copy_9a18df9056f14f(value, deep=False):
    return unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_88393_3d957ebd2b(_copy_c4c6dfa582008f(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep))

def _store_9a18df9056f14f(previous, value):
    if not isinstance(previous, unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_88393_3d957ebd2b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    return previous

def _equal_9a18df9056f14f(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1))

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

def _zero_8e0230f95737c0():
    return unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_633___fe59203c66(_zero_1bbc57c5454f73(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_37f69ecb266d05())

def _copy_8e0230f95737c0(value, deep=False):
    return unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_633___fe59203c66(_copy_1bbc57c5454f73(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_37f69ecb266d05(value._read(5), deep))

def _store_8e0230f95737c0(previous, value):
    if not isinstance(previous, unit_9c1b629d12e9.Type_t2p_rt_generator_ts_GeneratorState_633___fe59203c66):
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
    previous._write(5, _store_37f69ecb266d05(previous._peek(5), field5))
    return previous

def _equal_8e0230f95737c0(left, right):
    return _equal_1bbc57c5454f73(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_37f69ecb266d05(left._read(5), right._read(5))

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

def _zero_b5444aecbe807a():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_b6d1fc294e(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_b5444aecbe807a(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_b6d1fc294e(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_25eaeffadb79e2(value._read(9), deep))

def _store_b5444aecbe807a(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_b6d1fc294e):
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

def _equal_b5444aecbe807a(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_25eaeffadb79e2(left._read(9), right._read(9))

def _zero_d67006aea84e4f():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bbbb473efc(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_d67006aea84e4f(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bbbb473efc(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_cf47aa713f0633(value._read(10), deep))

def _store_d67006aea84e4f(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_bbbb473efc):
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

def _equal_d67006aea84e4f(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_cf47aa713f0633(left._read(10), right._read(10))

def _zero_e0fe7f6dd482d2():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_26cb0d72d1(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_be596f1864d39b())

def _copy_e0fe7f6dd482d2(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_26cb0d72d1(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_be596f1864d39b(value._read(9), deep))

def _store_e0fe7f6dd482d2(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_26cb0d72d1):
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

def _equal_e0fe7f6dd482d2(left, right):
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

def _zero_b2a5e387e55a96():
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_025693ca15(_zero_25eaeffadb79e2(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633())

def _copy_b2a5e387e55a96(value, deep=False):
    return unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_025693ca15(_copy_25eaeffadb79e2(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_cf47aa713f0633(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep), _copy_c4c6dfa582008f(value._read(5), deep), _copy_c4c6dfa582008f(value._read(6), deep), _copy_c4c6dfa582008f(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep), _copy_cf47aa713f0633(value._read(10), deep), _copy_cf47aa713f0633(value._read(11), deep), _copy_cf47aa713f0633(value._read(12), deep), _copy_cf47aa713f0633(value._read(13), deep))

def _store_b2a5e387e55a96(previous, value):
    if not isinstance(previous, unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostPathIdenti_025693ca15):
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
    return previous

def _equal_b2a5e387e55a96(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_cf47aa713f0633(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4)) and _equal_c4c6dfa582008f(left._read(5), right._read(5)) and _equal_c4c6dfa582008f(left._read(6), right._read(6)) and _equal_c4c6dfa582008f(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9)) and _equal_cf47aa713f0633(left._read(10), right._read(10)) and _equal_cf47aa713f0633(left._read(11), right._read(11)) and _equal_cf47aa713f0633(left._read(12), right._read(12)) and _equal_cf47aa713f0633(left._read(13), right._read(13))

def _zero_2367a689e14129():
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_50b064b9e6(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_2367a689e14129(value, deep=False):
    return unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_50b064b9e6(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

def _store_2367a689e14129(previous, value):
    if not isinstance(previous, unit_afafec92a2a5.Type_t2p_rt_host_process_ts_HostEnvironmentCh_50b064b9e6):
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

def _equal_2367a689e14129(left, right):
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

def _zero_1bb1f9636dc9ef():
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_992____5f92c373b6(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f())

def _copy_1bb1f9636dc9ef(value, deep=False):
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_992____5f92c373b6(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep))

def _store_1bb1f9636dc9ef(previous, value):
    if not isinstance(previous, unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonState_992____5f92c373b6):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_1bb1f9636dc9ef(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2))

def _zero_86cdcc4a5c2894():
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10208____8f17b09646(_zero_be596f1864d39b(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_37f69ecb266d05(), _zero_f1ca25e7a6e0a6(), _zero_25eaeffadb79e2(), _zero_b59292a39d8b23(), _zero_f1ca25e7a6e0a6())

def _copy_86cdcc4a5c2894(value, deep=False):
    return unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10208____8f17b09646(_copy_be596f1864d39b(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep), _copy_37f69ecb266d05(value._read(3), deep), _copy_f1ca25e7a6e0a6(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_b59292a39d8b23(value._read(6), deep), _copy_f1ca25e7a6e0a6(value._read(7), deep))

def _store_86cdcc4a5c2894(previous, value):
    if not isinstance(previous, unit_be57b8cdc201.Type_t2p_rt_json_ts_JsonWriter_10208____8f17b09646):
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
    previous._write(3, _store_37f69ecb266d05(previous._peek(3), field3))
    previous._write(4, field4)
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_86cdcc4a5c2894(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2)) and _equal_37f69ecb266d05(left._read(3), right._read(3)) and _equal_f1ca25e7a6e0a6(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_b59292a39d8b23(left._read(6), right._read(6)) and _equal_f1ca25e7a6e0a6(left._read(7), right._read(7))

def _zero_097c436e90cc26():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_97_5144653ef9(_zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_f1ca25e7a6e0a6(), _zero_9a2ec36bbe5746())

def _copy_097c436e90cc26(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_97_5144653ef9(_copy_c4c6dfa582008f(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_f1ca25e7a6e0a6(value._read(3), deep), _copy_9a2ec36bbe5746(value._read(4), deep))

def _store_097c436e90cc26(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageNode_97_5144653ef9):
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

def _equal_097c436e90cc26(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_f1ca25e7a6e0a6(left._read(3), right._read(3)) and _equal_9a2ec36bbe5746(left._read(4), right._read(4))

def _zero_ecae5fac30aa67():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_55fd489e47(_zero_d5b111498268af(), _zero_4b4e93a6506731())

def _copy_ecae5fac30aa67(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_55fd489e47(_copy_d5b111498268af(value._read(0), deep), _copy_4b4e93a6506731(value._read(1), deep))

def _store_ecae5fac30aa67(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageSnapsho_55fd489e47):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, _store_d5b111498268af(previous._peek(0), field0))
    previous._write(1, field1)
    return previous

def _equal_ecae5fac30aa67(left, right):
    return _equal_d5b111498268af(left._read(0), right._read(0)) and _equal_4b4e93a6506731(left._read(1), right._read(1))

def _zero_28c8b4e81dca26():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_2b4b7c04b7(_zero_25eaeffadb79e2(), _zero_387e802afc6ec5(), _zero_c4c6dfa582008f())

def _copy_28c8b4e81dca26(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_2b4b7c04b7(_copy_25eaeffadb79e2(value._read(0), deep), _copy_387e802afc6ec5(value._read(1), deep), _copy_c4c6dfa582008f(value._read(2), deep))

def _store_28c8b4e81dca26(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_JsMessageWriteRe_2b4b7c04b7):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_28c8b4e81dca26(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0)) and _equal_387e802afc6ec5(left._read(1), right._read(1)) and _equal_c4c6dfa582008f(left._read(2), right._read(2))

def _zero_d07883f2722ecc():
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1522____022cba6110(_zero_bc6711f74def62(), _zero_090aeb648e7eaa(), _zero_4b4e93a6506731(), _zero_25eaeffadb79e2(), _zero_c4c6dfa582008f())

def _copy_d07883f2722ecc(value, deep=False):
    return unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1522____022cba6110(_copy_bc6711f74def62(value._read(0), deep), _copy_090aeb648e7eaa(value._read(1), deep), _copy_4b4e93a6506731(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_c4c6dfa582008f(value._read(4), deep))

def _store_d07883f2722ecc(previous, value):
    if not isinstance(previous, unit_15889def3e77.Type_t2p_rt_message_clone_ts_Writer_1522____022cba6110):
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

def _equal_d07883f2722ecc(left, right):
    return _equal_bc6711f74def62(left._read(0), right._read(0)) and _equal_090aeb648e7eaa(left._read(1), right._read(1)) and _equal_4b4e93a6506731(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_c4c6dfa582008f(left._read(4), right._read(4))

def _zero_0cad53d4e8be65():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_afd4b87a1d(_zero_c2503d5d91db96(), _zero_c4c6dfa582008f(), _zero_79bfff66a90146(), _zero_9ac46bd487e389())

def _copy_0cad53d4e8be65(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_afd4b87a1d(_copy_c2503d5d91db96(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_79bfff66a90146(value._read(2), deep), _copy_9ac46bd487e389(value._read(3), deep))

def _store_0cad53d4e8be65(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsExportBinding_afd4b87a1d):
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

def _equal_0cad53d4e8be65(left, right):
    return _equal_c2503d5d91db96(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_79bfff66a90146(left._read(2), right._read(2)) and _equal_9ac46bd487e389(left._read(3), right._read(3))

def _zero_74ab9c07e1b729():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__46ab90e740(_zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_8b5e6c3cf09826())

def _copy_74ab9c07e1b729(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__46ab90e740(_copy_c4c6dfa582008f(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_8b5e6c3cf09826(value._read(2), deep))

def _store_74ab9c07e1b729(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_JsModuleImport__46ab90e740):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, field2)
    return previous

def _equal_74ab9c07e1b729(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_8b5e6c3cf09826(left._read(2), right._read(2))

def _zero_219ed06357be27():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_1636____32b46a2b40(_zero_5b15b8fb4f45ae(), _zero_cf47aa713f0633())

def _copy_219ed06357be27(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_1636____32b46a2b40(_copy_5b15b8fb4f45ae(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_219ed06357be27(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_Linking_1636____32b46a2b40):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_219ed06357be27(left, right):
    return _equal_5b15b8fb4f45ae(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_2565fdd85323fd():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_15_76b1f4edab(_zero_c2503d5d91db96(), _zero_c4c6dfa582008f())

def _copy_2565fdd85323fd(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_15_76b1f4edab(_copy_c2503d5d91db96(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep))

def _store_2565fdd85323fd(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_ResolveVisit_15_76b1f4edab):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_2565fdd85323fd(left, right):
    return _equal_c2503d5d91db96(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1))

def _zero_107c1442e58307():
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_5f5e79d866(_zero_c2503d5d91db96(), _zero_11d424775fb43b(), _zero_10ef08b46876e9(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_37f69ecb266d05())

def _copy_107c1442e58307(value, deep=False):
    return unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_5f5e79d866(_copy_c2503d5d91db96(value._read(0), deep), _copy_11d424775fb43b(value._read(1), deep), _copy_10ef08b46876e9(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_cf47aa713f0633(value._read(4), deep), _copy_cf47aa713f0633(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_25eaeffadb79e2(value._read(7), deep), _copy_25eaeffadb79e2(value._read(8), deep), _copy_37f69ecb266d05(value._read(9), deep))

def _store_107c1442e58307(previous, value):
    if not isinstance(previous, unit_5f1acd6a945c.Type_t2p_rt_module_exports_ts_SourceExports_1_5f5e79d866):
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
    previous._write(9, _store_37f69ecb266d05(previous._peek(9), field9))
    return previous

def _equal_107c1442e58307(left, right):
    return _equal_c2503d5d91db96(left._read(0), right._read(0)) and _equal_11d424775fb43b(left._read(1), right._read(1)) and _equal_10ef08b46876e9(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_cf47aa713f0633(left._read(4), right._read(4)) and _equal_cf47aa713f0633(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_25eaeffadb79e2(left._read(7), right._read(7)) and _equal_25eaeffadb79e2(left._read(8), right._read(8)) and _equal_37f69ecb266d05(left._read(9), right._read(9))

def _zero_6517216f8b73d6():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1370____7830de8033(_zero_5cc40773ccb67e(), _zero_cf47aa713f0633())

def _copy_6517216f8b73d6(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1370____7830de8033(_copy_5cc40773ccb67e(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep))

def _store_6517216f8b73d6(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_Evaluation_1370____7830de8033):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, field1)
    return previous

def _equal_6517216f8b73d6(left, right):
    return _equal_5cc40773ccb67e(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1))

def _zero_78b0f485f13875():
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2(), _zero_45540483443350(), _zero_97ea5c2c70cb8d(), _zero_53f6126df9a147(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_5cc40773ccb67e(), _zero_5cc40773ccb67e(), _zero_7a03bdabdabf55(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_37f69ecb266d05())

def _copy_78b0f485f13875(value, deep=False):
    return unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_45540483443350(value._read(3), deep), _copy_97ea5c2c70cb8d(value._read(4), deep), _copy_53f6126df9a147(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_cf47aa713f0633(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_5cc40773ccb67e(value._read(9), deep), _copy_5cc40773ccb67e(value._read(10), deep), _copy_7a03bdabdabf55(value._read(11), deep), _copy_25eaeffadb79e2(value._read(12), deep), _copy_cf47aa713f0633(value._read(13), deep), _copy_cf47aa713f0633(value._read(14), deep), _copy_cf47aa713f0633(value._read(15), deep), _copy_25eaeffadb79e2(value._read(16), deep), _copy_37f69ecb266d05(value._read(17), deep))

def _store_78b0f485f13875(previous, value):
    if not isinstance(previous, unit_fa6768f26563.Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b):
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
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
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
    previous._write(15, field15)
    previous._write(16, field16)
    previous._write(17, _store_37f69ecb266d05(previous._peek(17), field17))
    return previous

def _equal_78b0f485f13875(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_45540483443350(left._read(3), right._read(3)) and _equal_97ea5c2c70cb8d(left._read(4), right._read(4)) and _equal_53f6126df9a147(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_cf47aa713f0633(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_5cc40773ccb67e(left._read(9), right._read(9)) and _equal_5cc40773ccb67e(left._read(10), right._read(10)) and _equal_7a03bdabdabf55(left._read(11), right._read(11)) and _equal_25eaeffadb79e2(left._read(12), right._read(12)) and _equal_cf47aa713f0633(left._read(13), right._read(13)) and _equal_cf47aa713f0633(left._read(14), right._read(14)) and _equal_cf47aa713f0633(left._read(15), right._read(15)) and _equal_25eaeffadb79e2(left._read(16), right._read(16)) and _equal_37f69ecb266d05(left._read(17), right._read(17))

def _zero_366e6b2a8ba5f3():
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_2cc16fb7fd(_zero_d640d2fd986654(), _zero_c80e8157e76156(), _zero_37f69ecb266d05(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2())

def _copy_366e6b2a8ba5f3(value, deep=False):
    return unit_f7c86c823907.Type_t2p_rt_native_deferred_ts_JsDeferredNati_2cc16fb7fd(_copy_d640d2fd986654(value._read(0), deep), _copy_c80e8157e76156(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_c4c6dfa582008f(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep))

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
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, field3)
    previous._write(4, field4)
    return previous

def _equal_366e6b2a8ba5f3(left, right):
    return _equal_d640d2fd986654(left._read(0), right._read(0)) and _equal_c80e8157e76156(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_c4c6dfa582008f(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4))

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
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(_zero_cf47aa713f0633(), _zero_37f69ecb266d05())

def _copy_d5f1857d3e2abd(value, deep=False):
    return unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(_copy_cf47aa713f0633(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep))

def _store_d5f1857d3e2abd(previous, value):
    if not isinstance(previous, unit_494b68d4bf7e.Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    previous._write(0, field0)
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    return previous

def _equal_d5f1857d3e2abd(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1))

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
    return unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b(_zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_37f69ecb266d05(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633())

def _copy_92f9a9e2def430(value, deep=False):
    return unit_aa270f37c9f7.Type_t2p_rt_native_properties_ts_NativeProper_c81247816b(_copy_c4c6dfa582008f(value._read(0), deep), _copy_25eaeffadb79e2(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_25eaeffadb79e2(value._read(6), deep), _copy_37f69ecb266d05(value._read(7), deep), _copy_c4c6dfa582008f(value._read(8), deep), _copy_cf47aa713f0633(value._read(9), deep))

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
    previous._write(7, _store_37f69ecb266d05(previous._peek(7), field7))
    previous._write(8, field8)
    previous._write(9, field9)
    return previous

def _equal_92f9a9e2def430(left, right):
    return _equal_c4c6dfa582008f(left._read(0), right._read(0)) and _equal_25eaeffadb79e2(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_25eaeffadb79e2(left._read(6), right._read(6)) and _equal_37f69ecb266d05(left._read(7), right._read(7)) and _equal_c4c6dfa582008f(left._read(8), right._read(8)) and _equal_cf47aa713f0633(left._read(9), right._read(9))

def _zero_0b510c0cd80133():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_11_4f0fdbb3e9(_zero_d640d2fd986654(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_25eaeffadb79e2())

def _copy_0b510c0cd80133(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_11_4f0fdbb3e9(_copy_d640d2fd986654(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_37f69ecb266d05(value._read(3), deep), _copy_37f69ecb266d05(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep))

def _store_0b510c0cd80133(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_11_4f0fdbb3e9):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, field0)
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, _store_37f69ecb266d05(previous._peek(3), field3))
    previous._write(4, _store_37f69ecb266d05(previous._peek(4), field4))
    previous._write(5, field5)
    return previous

def _equal_0b510c0cd80133(left, right):
    return _equal_d640d2fd986654(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_37f69ecb266d05(left._read(3), right._read(3)) and _equal_37f69ecb266d05(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5))

def _zero_3864889f99815f():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80(_zero_37f69ecb266d05(), _zero_37f69ecb266d05(), _zero_37f69ecb266d05())

def _copy_3864889f99815f(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80(_copy_37f69ecb266d05(value._read(0), deep), _copy_37f69ecb266d05(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep))

def _store_3864889f99815f(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, _store_37f69ecb266d05(previous._peek(1), field1))
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    return previous

def _equal_3864889f99815f(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_37f69ecb266d05(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2))

def _zero_e27c1d6214c088():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1086____0ac661f52f(_zero_cf47aa713f0633())

def _copy_e27c1d6214c088(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1086____0ac661f52f(_copy_cf47aa713f0633(value._read(0), deep))

def _store_e27c1d6214c088(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1086____0ac661f52f):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_e27c1d6214c088(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0))

def _zero_940da4f897138f():
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1046____a28f1c44f0(_zero_25eaeffadb79e2())

def _copy_940da4f897138f(value, deep=False):
    return unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1046____a28f1c44f0(_copy_25eaeffadb79e2(value._read(0), deep))

def _store_940da4f897138f(previous, value):
    if not isinstance(previous, unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1046____a28f1c44f0):
        return value
    field0 = value._read(0)
    previous._write(0, field0)
    return previous

def _equal_940da4f897138f(left, right):
    return _equal_25eaeffadb79e2(left._read(0), right._read(0))

def _zero_b469d3c38d723a():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_42490___df7e535a5d(_zero_37f69ecb266d05(), _zero_c4c6dfa582008f(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2())

def _copy_b469d3c38d723a(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_42490___df7e535a5d(_copy_37f69ecb266d05(value._read(0), deep), _copy_c4c6dfa582008f(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep))

def _store_b469d3c38d723a(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_42490___df7e535a5d):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    field4 = value._read(4)
    field5 = value._read(5)
    previous._write(0, _store_37f69ecb266d05(previous._peek(0), field0))
    previous._write(1, field1)
    previous._write(2, field2)
    previous._write(3, field3)
    previous._write(4, field4)
    previous._write(5, field5)
    return previous

def _equal_b469d3c38d723a(left, right):
    return _equal_37f69ecb266d05(left._read(0), right._read(0)) and _equal_c4c6dfa582008f(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5))

def _zero_0bc5d26fa25396():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_26228____011ae6a533(_zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b(), _zero_be596f1864d39b())

def _copy_0bc5d26fa25396(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_26228____011ae6a533(_copy_be596f1864d39b(value._read(0), deep), _copy_be596f1864d39b(value._read(1), deep), _copy_be596f1864d39b(value._read(2), deep), _copy_be596f1864d39b(value._read(3), deep))

def _store_0bc5d26fa25396(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_26228____011ae6a533):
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

def _equal_0bc5d26fa25396(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_be596f1864d39b(left._read(1), right._read(1)) and _equal_be596f1864d39b(left._read(2), right._read(2)) and _equal_be596f1864d39b(left._read(3), right._read(3))

def _zero_fa79c6170d04e0():
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2429____00c36827cb(_zero_be596f1864d39b(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_25eaeffadb79e2(), _zero_cf47aa713f0633(), _zero_f1ca25e7a6e0a6(), _zero_cf47aa713f0633(), _zero_c4c6dfa582008f(), _zero_c4c6dfa582008f(), _zero_cf47aa713f0633(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2())

def _copy_fa79c6170d04e0(value, deep=False):
    return unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2429____00c36827cb(_copy_be596f1864d39b(value._read(0), deep), _copy_cf47aa713f0633(value._read(1), deep), _copy_25eaeffadb79e2(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_25eaeffadb79e2(value._read(4), deep), _copy_25eaeffadb79e2(value._read(5), deep), _copy_cf47aa713f0633(value._read(6), deep), _copy_f1ca25e7a6e0a6(value._read(7), deep), _copy_cf47aa713f0633(value._read(8), deep), _copy_c4c6dfa582008f(value._read(9), deep), _copy_c4c6dfa582008f(value._read(10), deep), _copy_cf47aa713f0633(value._read(11), deep), _copy_cf47aa713f0633(value._read(12), deep), _copy_25eaeffadb79e2(value._read(13), deep))

def _store_fa79c6170d04e0(previous, value):
    if not isinstance(previous, unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2429____00c36827cb):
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
    return previous

def _equal_fa79c6170d04e0(left, right):
    return _equal_be596f1864d39b(left._read(0), right._read(0)) and _equal_cf47aa713f0633(left._read(1), right._read(1)) and _equal_25eaeffadb79e2(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_25eaeffadb79e2(left._read(4), right._read(4)) and _equal_25eaeffadb79e2(left._read(5), right._read(5)) and _equal_cf47aa713f0633(left._read(6), right._read(6)) and _equal_f1ca25e7a6e0a6(left._read(7), right._read(7)) and _equal_cf47aa713f0633(left._read(8), right._read(8)) and _equal_c4c6dfa582008f(left._read(9), right._read(9)) and _equal_c4c6dfa582008f(left._read(10), right._read(10)) and _equal_cf47aa713f0633(left._read(11), right._read(11)) and _equal_cf47aa713f0633(left._read(12), right._read(12)) and _equal_25eaeffadb79e2(left._read(13), right._read(13))

def _zero_12d0222a868815():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(_zero_a282636d3a9e78(), _zero_6b257345728575(), _zero_cf47aa713f0633(), _zero_25eaeffadb79e2(), _zero_37f69ecb266d05(), _zero_9cc58b554ea2f6(), _zero_97ea5c2c70cb8d(), _zero_97ea5c2c70cb8d())

def _copy_12d0222a868815(value, deep=False):
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(_copy_a282636d3a9e78(value._read(0), deep), _copy_6b257345728575(value._read(1), deep), _copy_cf47aa713f0633(value._read(2), deep), _copy_25eaeffadb79e2(value._read(3), deep), _copy_37f69ecb266d05(value._read(4), deep), _copy_9cc58b554ea2f6(value._read(5), deep), _copy_97ea5c2c70cb8d(value._read(6), deep), _copy_97ea5c2c70cb8d(value._read(7), deep))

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
    previous._write(4, _store_37f69ecb266d05(previous._peek(4), field4))
    previous._write(5, field5)
    previous._write(6, field6)
    previous._write(7, field7)
    return previous

def _equal_12d0222a868815(left, right):
    return _equal_a282636d3a9e78(left._read(0), right._read(0)) and _equal_6b257345728575(left._read(1), right._read(1)) and _equal_cf47aa713f0633(left._read(2), right._read(2)) and _equal_25eaeffadb79e2(left._read(3), right._read(3)) and _equal_37f69ecb266d05(left._read(4), right._read(4)) and _equal_9cc58b554ea2f6(left._read(5), right._read(5)) and _equal_97ea5c2c70cb8d(left._read(6), right._read(6)) and _equal_97ea5c2c70cb8d(left._read(7), right._read(7))

def _zero_2603c0e978bea4():
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_zero_cf47aa713f0633(), _zero_1c8a9b0b3585e9(), _zero_37f69ecb266d05(), _zero_b59292a39d8b23())

def _copy_2603c0e978bea4(value, deep=False):
    return unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_copy_cf47aa713f0633(value._read(0), deep), _copy_1c8a9b0b3585e9(value._read(1), deep), _copy_37f69ecb266d05(value._read(2), deep), _copy_b59292a39d8b23(value._read(3), deep))

def _store_2603c0e978bea4(previous, value):
    if not isinstance(previous, unit_84ec445782d0.Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b):
        return value
    field0 = value._read(0)
    field1 = value._read(1)
    field2 = value._read(2)
    field3 = value._read(3)
    previous._write(0, field0)
    previous._write(1, field1)
    previous._write(2, _store_37f69ecb266d05(previous._peek(2), field2))
    previous._write(3, field3)
    return previous

def _equal_2603c0e978bea4(left, right):
    return _equal_cf47aa713f0633(left._read(0), right._read(0)) and _equal_1c8a9b0b3585e9(left._read(1), right._read(1)) and _equal_37f69ecb266d05(left._read(2), right._read(2)) and _equal_b59292a39d8b23(left._read(3), right._read(3))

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

def _zero_3a10d93934c13d():
    return None

def _copy_3a10d93934c13d(value, deep=False):
    return value

def _store_3a10d93934c13d(previous, value):
    return value

def _equal_3a10d93934c13d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1ccc953a6d2e7d():
    return None

def _copy_1ccc953a6d2e7d(value, deep=False):
    return value

def _store_1ccc953a6d2e7d(previous, value):
    return value

def _equal_1ccc953a6d2e7d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a5d5612d175442():
    return None

def _copy_a5d5612d175442(value, deep=False):
    return value

def _store_a5d5612d175442(previous, value):
    return value

def _equal_a5d5612d175442(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3f939470e743e9():
    return None

def _copy_3f939470e743e9(value, deep=False):
    return value

def _store_3f939470e743e9(previous, value):
    return value

def _equal_3f939470e743e9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b1fb0c471b3455():
    return None

def _copy_b1fb0c471b3455(value, deep=False):
    return value

def _store_b1fb0c471b3455(previous, value):
    return value

def _equal_b1fb0c471b3455(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_dde3df8c26a680():
    return None

def _copy_dde3df8c26a680(value, deep=False):
    return value

def _store_dde3df8c26a680(previous, value):
    return value

def _equal_dde3df8c26a680(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8f80210e5a7e19():
    return None

def _copy_8f80210e5a7e19(value, deep=False):
    return value

def _store_8f80210e5a7e19(previous, value):
    return value

def _equal_8f80210e5a7e19(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0e52a8964e383c():
    return None

def _copy_0e52a8964e383c(value, deep=False):
    return value

def _store_0e52a8964e383c(previous, value):
    return value

def _equal_0e52a8964e383c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b586b6a02d8cef():
    return None

def _copy_b586b6a02d8cef(value, deep=False):
    return value

def _store_b586b6a02d8cef(previous, value):
    return value

def _equal_b586b6a02d8cef(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_0af296472ce24c():
    return None

def _copy_0af296472ce24c(value, deep=False):
    return value

def _store_0af296472ce24c(previous, value):
    return value

def _equal_0af296472ce24c(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c7abda3fd871bf():
    return None

def _copy_c7abda3fd871bf(value, deep=False):
    return value

def _store_c7abda3fd871bf(previous, value):
    return value

def _equal_c7abda3fd871bf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_01d625b4853fd3():
    return None

def _copy_01d625b4853fd3(value, deep=False):
    return value

def _store_01d625b4853fd3(previous, value):
    return value

def _equal_01d625b4853fd3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d203849d7c71a2():
    return None

def _copy_d203849d7c71a2(value, deep=False):
    return value

def _store_d203849d7c71a2(previous, value):
    return value

def _equal_d203849d7c71a2(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d61e5d11d245ae():
    return None

def _copy_d61e5d11d245ae(value, deep=False):
    return value

def _store_d61e5d11d245ae(previous, value):
    return value

def _equal_d61e5d11d245ae(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d640d2fd986654():
    return None

def _copy_d640d2fd986654(value, deep=False):
    return value

def _store_d640d2fd986654(previous, value):
    return value

def _equal_d640d2fd986654(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_47a1f745fe2001():
    return None

def _copy_47a1f745fe2001(value, deep=False):
    return value

def _store_47a1f745fe2001(previous, value):
    return value

def _equal_47a1f745fe2001(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e90a9fe5ca2f8a():
    return None

def _copy_e90a9fe5ca2f8a(value, deep=False):
    return value

def _store_e90a9fe5ca2f8a(previous, value):
    return value

def _equal_e90a9fe5ca2f8a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e5d932870930c8():
    return None

def _copy_e5d932870930c8(value, deep=False):
    return value

def _store_e5d932870930c8(previous, value):
    return value

def _equal_e5d932870930c8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1209208628ea17():
    return None

def _copy_1209208628ea17(value, deep=False):
    return value

def _store_1209208628ea17(previous, value):
    return value

def _equal_1209208628ea17(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e752719445d289():
    return None

def _copy_e752719445d289(value, deep=False):
    return value

def _store_e752719445d289(previous, value):
    return value

def _equal_e752719445d289(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_22e4700a1cb0ed():
    return None

def _copy_22e4700a1cb0ed(value, deep=False):
    return value

def _store_22e4700a1cb0ed(previous, value):
    return value

def _equal_22e4700a1cb0ed(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_6732acb5cfb6bb():
    return None

def _copy_6732acb5cfb6bb(value, deep=False):
    return value

def _store_6732acb5cfb6bb(previous, value):
    return value

def _equal_6732acb5cfb6bb(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c3b606a00e2209():
    return None

def _copy_c3b606a00e2209(value, deep=False):
    return value

def _store_c3b606a00e2209(previous, value):
    return value

def _equal_c3b606a00e2209(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_8dc6438624f5a9():
    return None

def _copy_8dc6438624f5a9(value, deep=False):
    return value

def _store_8dc6438624f5a9(previous, value):
    return value

def _equal_8dc6438624f5a9(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_584acd8d61b2a0():
    return None

def _copy_584acd8d61b2a0(value, deep=False):
    return value

def _store_584acd8d61b2a0(previous, value):
    return value

def _equal_584acd8d61b2a0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_e0e6135a913faf():
    return None

def _copy_e0e6135a913faf(value, deep=False):
    return value

def _store_e0e6135a913faf(previous, value):
    return value

def _equal_e0e6135a913faf(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1f4ccf033405e5():
    return None

def _copy_1f4ccf033405e5(value, deep=False):
    return value

def _store_1f4ccf033405e5(previous, value):
    return value

def _equal_1f4ccf033405e5(left, right):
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

def _zero_87d782941a20e4():
    return None

def _copy_87d782941a20e4(value, deep=False):
    return value

def _store_87d782941a20e4(previous, value):
    return value

def _equal_87d782941a20e4(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_111d676d93d035():
    return None

def _copy_111d676d93d035(value, deep=False):
    return value

def _store_111d676d93d035(previous, value):
    return value

def _equal_111d676d93d035(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_50b5928b30f459():
    return None

def _copy_50b5928b30f459(value, deep=False):
    return value

def _store_50b5928b30f459(previous, value):
    return value

def _equal_50b5928b30f459(left, right):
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

def _zero_21b16218264871():
    return None

def _copy_21b16218264871(value, deep=False):
    return value

def _store_21b16218264871(previous, value):
    return value

def _equal_21b16218264871(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_88e4360ceb2604():
    return None

def _copy_88e4360ceb2604(value, deep=False):
    return value

def _store_88e4360ceb2604(previous, value):
    return value

def _equal_88e4360ceb2604(left, right):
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

def _zero_3fee9da169e64a():
    return None

def _copy_3fee9da169e64a(value, deep=False):
    return value

def _store_3fee9da169e64a(previous, value):
    return value

def _equal_3fee9da169e64a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1ea2e44102b59e():
    return None

def _copy_1ea2e44102b59e(value, deep=False):
    return value

def _store_1ea2e44102b59e(previous, value):
    return value

def _equal_1ea2e44102b59e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9df8eb06883fc0():
    return None

def _copy_9df8eb06883fc0(value, deep=False):
    return value

def _store_9df8eb06883fc0(previous, value):
    return value

def _equal_9df8eb06883fc0(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_387e802afc6ec5():
    return None

def _copy_387e802afc6ec5(value, deep=False):
    return value

def _store_387e802afc6ec5(previous, value):
    return value

def _equal_387e802afc6ec5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_95c77124268158():
    return None

def _copy_95c77124268158(value, deep=False):
    return value

def _store_95c77124268158(previous, value):
    return value

def _equal_95c77124268158(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4693686232a826():
    return None

def _copy_4693686232a826(value, deep=False):
    return value

def _store_4693686232a826(previous, value):
    return value

def _equal_4693686232a826(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4522b1b808837b():
    return None

def _copy_4522b1b808837b(value, deep=False):
    return value

def _store_4522b1b808837b(previous, value):
    return value

def _equal_4522b1b808837b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b190aeb9fbc9e5():
    return None

def _copy_b190aeb9fbc9e5(value, deep=False):
    return value

def _store_b190aeb9fbc9e5(previous, value):
    return value

def _equal_b190aeb9fbc9e5(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7f52878a9e0f42():
    return None

def _copy_7f52878a9e0f42(value, deep=False):
    return value

def _store_7f52878a9e0f42(previous, value):
    return value

def _equal_7f52878a9e0f42(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5d824640885799():
    return None

def _copy_5d824640885799(value, deep=False):
    return value

def _store_5d824640885799(previous, value):
    return value

def _equal_5d824640885799(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_431f79c7a95f1a():
    return None

def _copy_431f79c7a95f1a(value, deep=False):
    return value

def _store_431f79c7a95f1a(previous, value):
    return value

def _equal_431f79c7a95f1a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_3e9994d069154a():
    return None

def _copy_3e9994d069154a(value, deep=False):
    return value

def _store_3e9994d069154a(previous, value):
    return value

def _equal_3e9994d069154a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c2503d5d91db96():
    return None

def _copy_c2503d5d91db96(value, deep=False):
    return value

def _store_c2503d5d91db96(previous, value):
    return value

def _equal_c2503d5d91db96(left, right):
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

def _zero_841dd879561052():
    return None

def _copy_841dd879561052(value, deep=False):
    return value

def _store_841dd879561052(previous, value):
    return value

def _equal_841dd879561052(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2256a303868aa3():
    return None

def _copy_2256a303868aa3(value, deep=False):
    return value

def _store_2256a303868aa3(previous, value):
    return value

def _equal_2256a303868aa3(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f36cf9fe247c98():
    return None

def _copy_f36cf9fe247c98(value, deep=False):
    return value

def _store_f36cf9fe247c98(previous, value):
    return value

def _equal_f36cf9fe247c98(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_d491b1bb30567d():
    return None

def _copy_d491b1bb30567d(value, deep=False):
    return value

def _store_d491b1bb30567d(previous, value):
    return value

def _equal_d491b1bb30567d(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_ba7b2e984ccdb7():
    return None

def _copy_ba7b2e984ccdb7(value, deep=False):
    return value

def _store_ba7b2e984ccdb7(previous, value):
    return value

def _equal_ba7b2e984ccdb7(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b13e550a33d262():
    return None

def _copy_b13e550a33d262(value, deep=False):
    return value

def _store_b13e550a33d262(previous, value):
    return value

def _equal_b13e550a33d262(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_97b4e950faf6c7():
    return None

def _copy_97b4e950faf6c7(value, deep=False):
    return value

def _store_97b4e950faf6c7(previous, value):
    return value

def _equal_97b4e950faf6c7(left, right):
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

def _zero_22d20f53c29d04():
    return None

def _copy_22d20f53c29d04(value, deep=False):
    return value

def _store_22d20f53c29d04(previous, value):
    return value

def _equal_22d20f53c29d04(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b59292a39d8b23():
    return None

def _copy_b59292a39d8b23(value, deep=False):
    return value

def _store_b59292a39d8b23(previous, value):
    return value

def _equal_b59292a39d8b23(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_9a2ec36bbe5746():
    return None

def _copy_9a2ec36bbe5746(value, deep=False):
    return value

def _store_9a2ec36bbe5746(previous, value):
    return value

def _equal_9a2ec36bbe5746(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_562f855973070a():
    return None

def _copy_562f855973070a(value, deep=False):
    return value

def _store_562f855973070a(previous, value):
    return value

def _equal_562f855973070a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_be596f1864d39b():
    return None

def _copy_be596f1864d39b(value, deep=False):
    return value

def _store_be596f1864d39b(previous, value):
    return value

def _equal_be596f1864d39b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_f5c9c479414b20():
    return None

def _copy_f5c9c479414b20(value, deep=False):
    return value

def _store_f5c9c479414b20(previous, value):
    return value

def _equal_f5c9c479414b20(left, right):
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

def _zero_f60cf286594b1b():
    return None

def _copy_f60cf286594b1b(value, deep=False):
    return value

def _store_f60cf286594b1b(previous, value):
    return value

def _equal_f60cf286594b1b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_42fd82b6fabb5b():
    return None

def _copy_42fd82b6fabb5b(value, deep=False):
    return value

def _store_42fd82b6fabb5b(previous, value):
    return value

def _equal_42fd82b6fabb5b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1bbc57c5454f73():
    return None

def _copy_1bbc57c5454f73(value, deep=False):
    return value

def _store_1bbc57c5454f73(previous, value):
    return value

def _equal_1bbc57c5454f73(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_973794916a8315():
    return None

def _copy_973794916a8315(value, deep=False):
    return value

def _store_973794916a8315(previous, value):
    return value

def _equal_973794916a8315(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_73f6e78aeb9811():
    return None

def _copy_73f6e78aeb9811(value, deep=False):
    return value

def _store_73f6e78aeb9811(previous, value):
    return value

def _equal_73f6e78aeb9811(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_158d49c21263b1():
    return None

def _copy_158d49c21263b1(value, deep=False):
    return value

def _store_158d49c21263b1(previous, value):
    return value

def _equal_158d49c21263b1(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_090aeb648e7eaa():
    return None

def _copy_090aeb648e7eaa(value, deep=False):
    return value

def _store_090aeb648e7eaa(previous, value):
    return value

def _equal_090aeb648e7eaa(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_65b63173cacb0e():
    return None

def _copy_65b63173cacb0e(value, deep=False):
    return value

def _store_65b63173cacb0e(previous, value):
    return value

def _equal_65b63173cacb0e(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_c80e8157e76156():
    return None

def _copy_c80e8157e76156(value, deep=False):
    return value

def _store_c80e8157e76156(previous, value):
    return value

def _equal_c80e8157e76156(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7a302342e82109():
    return None

def _copy_7a302342e82109(value, deep=False):
    return value

def _store_7a302342e82109(previous, value):
    return value

def _equal_7a302342e82109(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_27ce831e5de7b8():
    return None

def _copy_27ce831e5de7b8(value, deep=False):
    return value

def _store_27ce831e5de7b8(previous, value):
    return value

def _equal_27ce831e5de7b8(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_b6e9ffd5433f4f():
    return None

def _copy_b6e9ffd5433f4f(value, deep=False):
    return value

def _store_b6e9ffd5433f4f(previous, value):
    return value

def _equal_b6e9ffd5433f4f(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_a80882db564407():
    return None

def _copy_a80882db564407(value, deep=False):
    return value

def _store_a80882db564407(previous, value):
    return value

def _equal_a80882db564407(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_bd466a82390a6b():
    return None

def _copy_bd466a82390a6b(value, deep=False):
    return value

def _store_bd466a82390a6b(previous, value):
    return value

def _equal_bd466a82390a6b(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_4b4e93a6506731():
    return None

def _copy_4b4e93a6506731(value, deep=False):
    return value

def _store_4b4e93a6506731(previous, value):
    return value

def _equal_4b4e93a6506731(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_2c25f97dc54813():
    return None

def _copy_2c25f97dc54813(value, deep=False):
    return value

def _store_2c25f97dc54813(previous, value):
    return value

def _equal_2c25f97dc54813(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_1be240898d057a():
    return None

def _copy_1be240898d057a(value, deep=False):
    return value

def _store_1be240898d057a(previous, value):
    return value

def _equal_1be240898d057a(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5b15b8fb4f45ae():
    return None

def _copy_5b15b8fb4f45ae(value, deep=False):
    return value

def _store_5b15b8fb4f45ae(previous, value):
    return value

def _equal_5b15b8fb4f45ae(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_5cc40773ccb67e():
    return None

def _copy_5cc40773ccb67e(value, deep=False):
    return value

def _store_5cc40773ccb67e(previous, value):
    return value

def _equal_5cc40773ccb67e(left, right):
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

def _zero_230566b3724a23():
    return None

def _copy_230566b3724a23(value, deep=False):
    return value

def _store_230566b3724a23(previous, value):
    return value

def _equal_230566b3724a23(left, right):
    return _reference_identity(left) == _reference_identity(right)

def _zero_7a03bdabdabf55():
    return None

def _copy_7a03bdabdabf55(value, deep=False):
    return value

def _store_7a03bdabdabf55(previous, value):
    return value

def _equal_7a03bdabdabf55(left, right):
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

def _zero_ab558fcbdde906():
    return _Tuple([_Cell(_zero_1d34608f1d8389()), _Cell(_zero_d6d3d99f4428c1()), _Cell(_zero_78fe137819865d()), _Cell(_zero_78fe137819865d())])

def _copy_ab558fcbdde906(value, deep=False):
    return _Tuple([_Cell(_copy_1d34608f1d8389(value.cells[0].get(), deep)), _Cell(_copy_d6d3d99f4428c1(value.cells[1].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[2].get(), deep)), _Cell(_copy_78fe137819865d(value.cells[3].get(), deep))])

def _store_ab558fcbdde906(previous, value):
    if not isinstance(previous, _Tuple):
        return value
    values = [cell.get() for cell in value.cells]
    previous.cells[0].value = _store_1d34608f1d8389(previous.cells[0].value, values[0])
    previous.cells[1].value = _store_d6d3d99f4428c1(previous.cells[1].value, values[1])
    previous.cells[2].value = _store_78fe137819865d(previous.cells[2].value, values[2])
    previous.cells[3].value = _store_78fe137819865d(previous.cells[3].value, values[3])
    return previous

def _equal_ab558fcbdde906(left, right):
    return _equal_1d34608f1d8389(left.cells[0].get(), right.cells[0].get()) and _equal_d6d3d99f4428c1(left.cells[1].get(), right.cells[1].get()) and _equal_78fe137819865d(left.cells[2].get(), right.cells[2].get()) and _equal_78fe137819865d(left.cells[3].get(), right.cells[3].get())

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

def _zero_333798e33960dd():
    return _Vector([], 0)

def _copy_333798e33960dd(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_74df16a05126fa(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_333798e33960dd(previous, value):
    return value

def _equal_333798e33960dd(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_74df16a05126fa(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_f2c51c12bda7fa():
    return _Vector([], 0)

def _copy_f2c51c12bda7fa(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_37f69ecb266d05(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_f2c51c12bda7fa(previous, value):
    return value

def _equal_f2c51c12bda7fa(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_37f69ecb266d05(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ef09aabd5e3dbe():
    return _Vector([], 0)

def _copy_ef09aabd5e3dbe(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_d5b111498268af(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ef09aabd5e3dbe(previous, value):
    return value

def _equal_ef09aabd5e3dbe(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_d5b111498268af(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_6e3de86cc0e08d():
    return _Vector([], 0)

def _copy_6e3de86cc0e08d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_8edacc524fdf4c(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_6e3de86cc0e08d(previous, value):
    return value

def _equal_6e3de86cc0e08d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_8edacc524fdf4c(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_12143744f1e01b():
    return _Vector([], 0)

def _copy_12143744f1e01b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_ac3b5d2b54f94f(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_12143744f1e01b(previous, value):
    return value

def _equal_12143744f1e01b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_ac3b5d2b54f94f(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_0ac2e4fc26562b():
    return _Vector([], 0)

def _copy_0ac2e4fc26562b(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3a10d93934c13d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_0ac2e4fc26562b(previous, value):
    return value

def _equal_0ac2e4fc26562b(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3a10d93934c13d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_04952543c8068d():
    return _Vector([], 0)

def _copy_04952543c8068d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_1ccc953a6d2e7d(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_04952543c8068d(previous, value):
    return value

def _equal_04952543c8068d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_1ccc953a6d2e7d(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8e323f093ea456():
    return _Vector([], 0)

def _copy_8e323f093ea456(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_a5d5612d175442(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8e323f093ea456(previous, value):
    return value

def _equal_8e323f093ea456(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_a5d5612d175442(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_0cc093e1a62957():
    return _Vector([], 0)

def _copy_0cc093e1a62957(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_3f939470e743e9(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_0cc093e1a62957(previous, value):
    return value

def _equal_0cc093e1a62957(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_3f939470e743e9(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_9f6371bc3d44bd():
    return _Vector([], 0)

def _copy_9f6371bc3d44bd(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_dde3df8c26a680(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_9f6371bc3d44bd(previous, value):
    return value

def _equal_9f6371bc3d44bd(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_dde3df8c26a680(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8f8dcd0e6f3c19():
    return _Vector([], 0)

def _copy_8f8dcd0e6f3c19(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_d61e5d11d245ae(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8f8dcd0e6f3c19(previous, value):
    return value

def _equal_8f8dcd0e6f3c19(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_d61e5d11d245ae(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_69c57ac10d2c8a():
    return _Vector([], 0)

def _copy_69c57ac10d2c8a(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_d640d2fd986654(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_69c57ac10d2c8a(previous, value):
    return value

def _equal_69c57ac10d2c8a(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_d640d2fd986654(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_472b1dfd2b03db():
    return _Vector([], 0)

def _copy_472b1dfd2b03db(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_e752719445d289(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_472b1dfd2b03db(previous, value):
    return value

def _equal_472b1dfd2b03db(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_e752719445d289(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_df85dedf6be047():
    return _Vector([], 0)

def _copy_df85dedf6be047(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_22e4700a1cb0ed(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_df85dedf6be047(previous, value):
    return value

def _equal_df85dedf6be047(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_22e4700a1cb0ed(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_aeea17d81afd29():
    return _Vector([], 0)

def _copy_aeea17d81afd29(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_8dc6438624f5a9(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_aeea17d81afd29(previous, value):
    return value

def _equal_aeea17d81afd29(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_8dc6438624f5a9(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_ca54f75a99ff2d():
    return _Vector([], 0)

def _copy_ca54f75a99ff2d(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_584acd8d61b2a0(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_ca54f75a99ff2d(previous, value):
    return value

def _equal_ca54f75a99ff2d(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_584acd8d61b2a0(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_93b7f084a9869f():
    return _Vector([], 0)

def _copy_93b7f084a9869f(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_88e4360ceb2604(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_93b7f084a9869f(previous, value):
    return value

def _equal_93b7f084a9869f(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_88e4360ceb2604(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_3350d4f3573bad():
    return _Vector([], 0)

def _copy_3350d4f3573bad(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_9df8eb06883fc0(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_3350d4f3573bad(previous, value):
    return value

def _equal_3350d4f3573bad(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_9df8eb06883fc0(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_610d70547ad8a4():
    return _Vector([], 0)

def _copy_610d70547ad8a4(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_b190aeb9fbc9e5(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_610d70547ad8a4(previous, value):
    return value

def _equal_610d70547ad8a4(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_b190aeb9fbc9e5(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_452b3d4b9a5ccd():
    return _Vector([], 0)

def _copy_452b3d4b9a5ccd(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_5d824640885799(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_452b3d4b9a5ccd(previous, value):
    return value

def _equal_452b3d4b9a5ccd(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_5d824640885799(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_1db2cb1f55f571():
    return _Vector([], 0)

def _copy_1db2cb1f55f571(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_431f79c7a95f1a(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_1db2cb1f55f571(previous, value):
    return value

def _equal_1db2cb1f55f571(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_431f79c7a95f1a(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_62519efcfc1f85():
    return _Vector([], 0)

def _copy_62519efcfc1f85(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_c2503d5d91db96(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_62519efcfc1f85(previous, value):
    return value

def _equal_62519efcfc1f85(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_c2503d5d91db96(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_a91043ce1bb97a():
    return _Vector([], 0)

def _copy_a91043ce1bb97a(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_841dd879561052(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_a91043ce1bb97a(previous, value):
    return value

def _equal_a91043ce1bb97a(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_841dd879561052(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

def _zero_8afb878ad6d894():
    return _Vector([], 0)

def _copy_8afb878ad6d894(value, deep=False):
    if not deep:
        raise RuntimeError('non-Copy vector read')
    return _Vector([_Cell(_copy_2256a303868aa3(cell.get(), True)) for cell in value.cells], len(value.cells))

def _store_8afb878ad6d894(previous, value):
    return value

def _equal_8afb878ad6d894(left, right):
    return len(left.cells) == len(right.cells) and all(_equal_2256a303868aa3(a.get(), b.get()) for a, b in zip(left.cells, right.cells))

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

def _zero_955f5b21871cbc():
    return None

def _copy_955f5b21871cbc(value, deep=False):
    return value

def _store_955f5b21871cbc(previous, value):
    return value

def _equal_955f5b21871cbc(left, right):
    return left == right

def _zero_f85050f5c6145f():
    return None

def _copy_f85050f5c6145f(value, deep=False):
    return value

def _store_f85050f5c6145f(previous, value):
    return value

def _equal_f85050f5c6145f(left, right):
    return left == right

def _zero_bc6711f74def62():
    return None

def _copy_bc6711f74def62(value, deep=False):
    return value

def _store_bc6711f74def62(previous, value):
    return value

def _equal_bc6711f74def62(left, right):
    return left == right

def _zero_b397eee21cce8e():
    return None

def _copy_b397eee21cce8e(value, deep=False):
    return value

def _store_b397eee21cce8e(previous, value):
    return value

def _equal_b397eee21cce8e(left, right):
    return left == right

def _zero_830a97bb9db6dd():
    return None

def _copy_830a97bb9db6dd(value, deep=False):
    return value

def _store_830a97bb9db6dd(previous, value):
    return value

def _equal_830a97bb9db6dd(left, right):
    return left == right

def _zero_6fe78ffee1b598():
    return None

def _copy_6fe78ffee1b598(value, deep=False):
    return value

def _store_6fe78ffee1b598(previous, value):
    return value

def _equal_6fe78ffee1b598(left, right):
    return left == right
