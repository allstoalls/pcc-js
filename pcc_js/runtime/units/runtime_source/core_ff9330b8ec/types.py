# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373335333739366436323666366335663331333733343331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_hasDescription_7f72b7d203(self):
        return self._cell(0)

    @property
    def _slot_description_c9046f7a37(self):
        return self._cell(1)

    @property
    def _slot_bucketHash_52b679c3f7(self):
        return self._cell(2)

    @property
    def _slot_registered_b1a9e56110(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73346137333435373836353633373537343639366636653533363336663730363535663332333233323335"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(0)

class Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334663632366136353633373435663334333233303334"
    __slots__ = ('_string_slots',)

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13]
        self._addressed = 0

    @property
    def _slot_proto_1cafa6d851(self):
        return self._cell(0)

    @property
    def _slot_prototypeBoundary_839cc0b83d(self):
        return self._cell(1)

    @property
    def _slot_constructBoundary_e57af7c192(self):
        return self._cell(2)

    @property
    def _slot_props_b264807709(self):
        return self._cell(3)

    @property
    def _slot_propertyIndex_f607f04372(self):
        return self._cell(4)

    @property
    def _slot_collectionHash_c4eec00700(self):
        return self._cell(5)

    @property
    def _slot_internal_3bed2cb3a3(self):
        return self._cell(6)

    @property
    def _slot_speciesGetter_5c04b962e2(self):
        return self._cell(7)

    @property
    def _slot_builtinTag_a4d5228a12(self):
        return self._cell(8)

    @property
    def _slot_extensible_7321eae954(self):
        return self._cell(9)

    @property
    def _slot_uncloneable_868eba07fa(self):
        return self._cell(10)

    @property
    def _slot_propertyBoundary_36349da95f(self):
        return self._cell(11)

    @property
    def _slot_unprovedProperties_3bca1bc251(self):
        return self._cell(12)

    @property
    def _slot_boundarySymbolKeys_8f58f5ffbd(self):
        return self._cell(13)

class Type_t2p_rt_core_ts_Property_4970____73041e626f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733530373236663730363537323734373935663334333933373330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_getter_d665a09c95(self):
        return self._cell(2)

    @property
    def _slot_setter_bab6f4cdfe(self):
        return self._cell(3)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(4)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(5)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(6)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(7)

    @property
    def _slot_unimplemented_05aca9d6bb(self):
        return self._cell(8)

class Type_t2p_rt_core_ts_JsByteStore_8687____bbcc331320(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334323739373436353533373436663732363535663338333633383337"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_bytes_277089d91c(self):
        return self._cell(0)

    @property
    def _slot_buffer_d0ca8c2ac0(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_JsByteView_8944____997db09a24(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73346137333432373937343635353636393635373735663338333933343334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_store_824d80d719(self):
        return self._cell(0)

    @property
    def _slot_offset_c1d60fe581(self):
        return self._cell(1)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(2)

    @property
    def _slot_format_e904c9ccfa(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733343137323732363137393533363836313730363535663339333233323335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(0)

    @property
    def _slot_packed_88cb8a087b(self):
        return self._cell(1)

    @property
    def _slot_frozen_ffb304816a(self):
        return self._cell(2)

    @property
    def _slot_sealed_c9d0036bed(self):
        return self._cell(3)

    @property
    def _slot_lengthWritable_55b3334cb0(self):
        return self._cell(4)

class Type_t2p_rt_core_ts_JsDateState_9350____f725904481(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334343631373436353533373436313734363535663339333333353330"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_time_336074805f(self):
        return self._cell(0)

class Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733353037323666373837393533373436313734363535663339333333393336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(1)

    @property
    def _slot_active_9687961165(self):
        return self._cell(2)

    @property
    def _slot_callable_c15849ab11(self):
        return self._cell(3)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(4)

class Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733346536313664363537333730363136333635343236393665363436393665363735663339333633323337"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_read_3316348dba(self):
        return self._cell(1)

    @property
    def _slot_initialized_19559f1ac8(self):
        return self._cell(2)

class Type_t2p_rt_core_ts_JsArgumentAlias_9733____c235cb3216(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733343137323637373536643635366537343431366336393631373335663339333733333333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_read_3316348dba(self):
        return self._cell(1)

    @property
    def _slot_write_10fd874b68(self):
        return self._cell(2)

    @property
    def _slot_active_9687961165(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73346137333530373236663664363937333635356633313330333033343330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_fulfilled_6030ced8c6(self):
        return self._cell(2)

    @property
    def _slot_rejected_20cd938a2e(self):
        return self._cell(3)

    @property
    def _slot_handled_4e724e52bb(self):
        return self._cell(4)

    @property
    def _slot_rejectionIndex_1ce844b66e(self):
        return self._cell(5)

class Type_t2p_rt_core_ts_JsIteration_10342____cedd8b1230(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733343937343635373236313734363936663665356633313330333333343332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(1)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73346137333432373536393663373436393665343937343635373236313734363936663665356633313330333433343335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(1)

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334353665373536643635373236313734363936663665356633313330333633333332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(1)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(2)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334343635373337343732373536333734373537323635356633313333333433323331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_iterator_ef9baedff2(self):
        return self._cell(0)

    @property
    def _slot_cursor_46a4eebd20(self):
        return self._cell(1)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(2)

    @property
    def _slot_done_a4c3ed04a9(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733532363536373435373837303530373236663637373236313664356633313333333733323338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_indices_91744de3d4(self):
        return self._cell(1)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(2)

    @property
    def _slot_registers_58e59b575b(self):
        return self._cell(3)

    @property
    def _slot_unicode_2fcf76a4c3(self):
        return self._cell(4)

    @property
    def _slot_ignoreCase_d2f0185bff(self):
        return self._cell(5)

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(6)

class Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733435366537343732363936353733356633313334333133323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(0)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

    @property
    def _slot_size_ccdcbe846f(self):
        return self._cell(3)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(4)

class Type_t2p_rt_core_ts_JsNameIndex_19753____2815e0bfe5(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733346536313664363534393665363436353738356633313339333733353333"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(0)

    @property
    def _slot_buckets_4985c9d4a6(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334333666366437303639366336353634343637353665363337343639366636653432366636343739356633373334333933363331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_parameters_f528212a49(self):
        return self._cell(0)

    @property
    def _slot_body_230d8358dc(self):
        return self._cell(1)

    @property
    def _slot_implementation_da31012c40(self):
        return self._cell(2)

    @property
    def _slot_strict_3a3127f5ea(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733533366637353732363336353433363136633663343637323631366436353566333133303335333233313338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_callee_92ca4c0ced(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_constructing_51c0ae2f39(self):
        return self._cell(2)

    @property
    def _slot_result_f6a214f7a5(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334333631373037343735373236353634343637323631366436353566333133303335333333313338"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_constructing_51c0ae2f39(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73343537323732366637323533373436313633366235333663366637343566333133303335333933323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(2)

    @property
    def _slot_frames_594cfd2607(self):
        return self._cell(3)

class Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7335333739366436323666366335323635363736393733373437323739343536653734373237393566333133313336333133383335"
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

class Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73353236353637343537383730343836663666366237333566333133363334333133323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_make_d05aa2a15f(self):
        return self._cell(0)

    @property
    def _slot_match_4945a70fa7(self):
        return self._cell(1)

    @property
    def _slot_matchAll_82d3031153(self):
        return self._cell(2)

    @property
    def _slot_search_2419329067(self):
        return self._cell(3)

    @property
    def _slot_replace_7ab3778776(self):
        return self._cell(4)

    @property
    def _slot_split_ad1a64057f(self):
        return self._cell(5)

class Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733533366637323734353337343631373436353566333233313335333133373334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_work_00e13ed7af(self):
        return self._cell(0)

    @property
    def _slot_comparefn_b8a03b26d5(self):
        return self._cell(1)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(2)

    @property
    def _slot_base_cae662172f(self):
        return self._cell(3)

    @property
    def _slot_runLength_54e3f779f1(self):
        return self._cell(4)

    @property
    def _slot_power_07d715edb6(self):
        return self._cell(5)

    @property
    def _slot_size_ccdcbe846f(self):
        return self._cell(6)

    @property
    def _slot_minGallop_abf3f7564c(self):
        return self._cell(7)

class Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733530373236663738373935323635373636663633363137343639366636653566333233363333333733373335"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_proxy_1241936d4d(self):
        return self._cell(0)

class Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733353736353631366235333734366637323631363736353566333233393330333333393332"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_objects_e4cd302972(self):
        return self._cell(0)

    @property
    def _slot_symbols_1ea50a8caf(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733465373536633663363937333638346236353739346336313632363536633566333333353336333633323336"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_rendered_69d0044d65(self):
        return self._cell(0)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73343537383734363536653634363536343465373536643632363537323566333333383332333033393331"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_hi_8f43434664(self):
        return self._cell(0)

    @property
    def _slot_lo_9294ab3803(self):
        return self._cell(1)

class Type_t2p_rt_core_ts_JsValue_977____173020b428(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f7334613733353636313663373536353566333933373337"
    __slots__ = ()
Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0 = Type_t2p_rt_core_ts_JsValue_977____173020b428(0, ())
Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1 = Type_t2p_rt_core_ts_JsValue_977____173020b428(1, ())

class Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733461373334353732373236663732343636313633373436663732373935663333333633363334"
    __slots__ = ()
Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0 = Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(0, ())

class Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f73353037323666373036353732373437393439366536343635373835663334333533373334"
    __slots__ = ()
Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0 = Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(0, ())

class Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733439366537343635373236653631366335663335333133383333"
    __slots__ = ()

class Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333666373236353566373437335f733435366537343732373934393665363436353738356633313334333233333331"
    __slots__ = ()
Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd._empty_0 = Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(0, ())
