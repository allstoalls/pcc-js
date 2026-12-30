"""Exercise the renderer package's real source functions under both lookup paths."""
import json
import unittest
from importlib import import_module
from pathlib import Path

from pcc_js import runtime
from pcc_js.runtime._support import _Cell, _Context, _Vector, _WeakMap, PortableFault


def symbols():
    entries = json.loads((Path(runtime.__file__).parent / "_source_map.json").read_bytes())
    required = {"jsHasProperty", "jsObjectPrototype", "jsGetProperty", "arrayIndex",
                "jsArg", "jsTruthy", "jsToOwnKey", "JsArrayShape", "jsIsCallable", "JsValue", "JsObject", "JsSymbol", "Property", "PropertyIndex",
                "Entries", "EntryIndex", "entryIndex", "jsStrictEqual", "jsSameValueZero", "jsSameValue",
                "jsDefine", "defineData", "jsGet", "jsHasOwnPropertyKey",
                "Internal", "jsInstallNativeProperties", "findOwnKey", "jsGetPropertyFrom", "defineDataKey",
                "jsDelete", "jsDeletePropertyMode", "jsReplaceProperties", "defineAccessorKey"}
    result = {}
    for row in entries["symbols"]:
        name = row["symbol"].rsplit("_", 1)[0]
        if row["unit"] == "t2p_rt_core_ts" and name in required:
            result[name] = getattr(import_module(row["python_module"]), row["python_name"])
    return result


core = symbols()
Value = core["JsValue"]
UTF16, SYMBOL, OBJECT, BIGINT = 5, 6, 7, 8
INTERNAL, EXTENSIBLE, BOUNDARY, BLOCKED_NAMES = 6, 9, 11, 12


def string(text):
    return Value(4, (text,))


def symbol():
    # Distinct identities intentionally have the same spelling and hash.
    return Value(SYMBOL, (_Cell(core["JsSymbol"](True, "same", 7.0, False)),))


def vector(items):
    return _Cell(_Vector([_Cell(item) for item in items], len(items)))


def receiver():
    return _Cell(core["JsObject"](Value(1, ()), "", "", vector([]),
                                  core["PropertyIndex"](0, ()), 0.0, core["Internal"](0, ()),
                                  Value(0, ()), "", True, False, "", vector([]), vector([])))


def descriptor(key, number):
    return _Cell(core["Property"](key, Value(3, (float(number),)), Value(0, ()), Value(0, ()),
                                  False, True, True, True, ""))


class DescriptorLookup(unittest.TestCase):
    def setUp(self):
        self.context = _Context(False)
        self.obj = receiver()
        self.target = Value(OBJECT, (self.obj,))

    def call(self, name, *args):
        return core[name](self.context, *(_Cell(item) for item in args))

    def test_live_inherited_read_and_presence(self):
        proto = receiver()
        self.obj.get()._write(0, Value(OBJECT, (proto,)))
        for slots in ([], [descriptor(string("x"), 3)], [descriptor(string("x"), 7)], []):
            self.call("jsReplaceProperties", proto, vector(slots))
            for force in (False, True):
                self.context._heap.force_collection = force
                self.assertEqual(self.call("jsHasProperty", self.target, "x"), bool(slots))
                self.assertIs(self.call("jsObjectPrototype", self.obj)._read(0), proto)
                result = self.call("jsGetProperty", self.target, string("x"))
                if slots:
                    expected = slots[0].get()._read(1)
                    self.assertEqual(result._read(0), expected._read(0))
                    result.cells[0].value = -1.0
                    self.assertNotEqual(expected._read(0), -1.0)
                else:
                    self.assertEqual(result.tag, 0)

    def test_checked_scalar_and_index_paths(self):
        for text in ("", "0", "00", "07", "23", "4294967294", "4294967295",
                     "10000000000", "٢", "２", " 1", "+2", "2.0", "a𐐷"):
            self.context._heap.force_collection = False
            fast = self.call("arrayIndex", text)
            self.context._heap.force_collection = True
            self.assertEqual(fast, self.call("arrayIndex", text), text)
        for value in (Value(0, ()), Value(1, ()), Value(2, (False,)), Value(2, (True,)),
                      Value(3, (float("nan"),)), Value(3, (-0.0,)), Value(3, (2.0,)),
                      string(""), string("0"), symbol(), self.target,
                      Value(UTF16, ("d800",)), Value(BIGINT, ("0",)), Value(BIGINT, ("12",))):
            self.context._heap.force_collection = False
            fast = self.call("jsTruthy", value)
            self.context._heap.force_collection = True
            self.assertEqual(fast, self.call("jsTruthy", value))

    def test_argument_and_key_are_value_copies(self):
        for force in (False, True):
            self.context._heap.force_collection = force
            value = string("key")
            args = vector([value])
            self.assertEqual(self.call("jsArg", args, 1.0).tag, 0)
            self.call("jsArg", args, 0.0).cells[0].value = "changed"
            self.call("jsToOwnKey", value).cells[0].value = "another"
            self.assertEqual(value._read(0), "key")

    def test_holes_inherit_while_length_and_elements_stay_live(self):
        proto = receiver()
        self.call("jsReplaceProperties", proto, vector([descriptor(string("1"), 91)]))
        self.obj.get()._write(0, Value(OBJECT, (proto,)))
        shape = _Cell(core["JsArrayShape"](3.0, False, False, False, True))
        flags = vector([True, False])
        elements = vector([string("zero"), string("one")])
        internal = core["Internal"](3, (elements, flags, shape))
        self.obj.get()._write(INTERNAL, internal)
        for force in (False, True):
            self.context._heap.force_collection = force
            flags.get().cells[1].value = False
            shape.get()._write(0, 3.0)
            self.assertEqual(self.get(string("1"))._read(0), 91.0)
            self.assertEqual(self.call("jsGet", self.target, "length")._read(0), 3.0)
            flags.get().cells[1].value = True
            shape.get()._write(0, 2.0)
            self.assertEqual(self.call("jsGetProperty", self.target, string("1"))._read(0), "one")
            self.assertEqual(self.get(string("length"))._read(0), 2.0)
            self.assertEqual(self.get(string("01")).tag, 0)
            self.assertEqual(self.get(string("0"))._read(0), "zero")
            self.assertFalse(self.call("jsIsCallable", self.target))
            internal.cells[0].value = elements

    def test_callable_object_has_live_data_without_calling_it(self):
        internal = core["Internal"](8, ("callable",))
        self.obj.get()._write(INTERNAL, internal)
        for force in (False, True):
            self.context._heap.force_collection = force
            self.assertTrue(self.call("jsIsCallable", self.target))
            self.call("jsReplaceProperties", self.obj, vector([descriptor(string("key"), 42)]))
            self.assertEqual(self.slot(string("key")), 0.0)
            self.assertEqual(self.call("jsGet", self.target, "key")._read(0), 42.0)

    def slot(self, key):
        return self.call("findOwnKey", self.obj, key)

    def get(self, key):
        return self.call("jsGetPropertyFrom", self.target, key, self.target)

    def test_native_installation_matches_last_implementation_and_keeps_extras(self):
        first, second = symbol(), symbol()
        originals = [descriptor(string("assign"), 1), descriptor(first, 2),
                     descriptor(string("assign"), 3), descriptor(second, 4),
                     descriptor(string("extra"), 5)]
        def install(force):
            self.context._heap.force_collection = force
            self.call("jsReplaceProperties", self.obj, vector(originals))
            self.call("jsInstallNativeProperties", self.obj, "Object")
            props = self.obj.get()._read(3).get().cells
            result = []
            for cell in props:
                prop = cell.get().get()
                key = prop._read(0)
                value = prop._read(1)
                result.append((key._read(0), value.tag, value._read(0) if value.tag == 3 else None,
                               tuple(prop._read(i) for i in range(4, 9))))
            return result

        actual = install(False)
        self.assertEqual(actual, install(True))
        self.assertEqual([row[2] for row in actual if row[0] == "assign"], [3])
        self.assertEqual([row[0] for row in actual[-3:]], [first._read(0), second._read(0), "extra"])

    def test_matches_generated_lookup_across_growth_and_replacement(self):
        first, second = symbol(), symbol()
        keys = [string("same"), first, string(""), string("🦉"), string("x\x00y"), second]
        keys.extend(string(f"k{i}") for i in range(140))
        for i, key in enumerate(keys):
            self.call("defineDataKey", self.obj, key, string(str(i)), True, True, True)
            self.assertEqual(self.slot(key), i)
            self.assertEqual(self.get(key)._read(0), str(i))
        self.assertEqual(self.slot(symbol()), -1)
        self.assertEqual(self.slot(string("missing")), -1)
        old = self.get(keys[0])
        self.call("defineDataKey", self.obj, keys[0], string("updated"), True, True, True)
        self.assertEqual(old._read(0), "0")
        self.assertEqual(self.get(keys[0])._read(0), "updated")
        self.assertTrue(self.call("jsDelete", self.target, "same"))
        self.assertEqual(self.slot(first), 0)
        self.assertEqual(self.slot(keys[0]), -1)
        self.call("defineDataKey", self.obj, keys[0], string("readded"), True, True, True)
        self.assertEqual(self.slot(keys[0]), len(keys)-1)

    def test_a_repeated_lookup_reads_only_new_descriptor_keys(self):
        class CountedEntry(_Cell):
            reads = 0

            def get(self):
                CountedEntry.reads += 1
                return super().get()

        entries = [CountedEntry(descriptor(string(str(i)), i)) for i in range(24)]
        properties = _Cell(_Vector(entries, 32))
        self.call("jsReplaceProperties", self.obj, properties)
        self.assertEqual(self.slot(string("22")), 22)
        self.assertEqual(CountedEntry.reads, 24)
        self.assertEqual(self.slot(string("missing")), -1)
        self.assertEqual(self.slot(string("22")), 22)
        self.assertEqual(CountedEntry.reads, 24)
        entries.append(CountedEntry(descriptor(string("missing"), 24)))
        self.assertEqual(self.slot(string("missing")), 24)
        self.assertEqual(CountedEntry.reads, 25)

    def test_definition_checks_boundaries_and_keeps_descriptor_flags(self):
        key = string("x")
        self.call("defineDataKey", self.obj, key, string("first"), False, True, False)
        self.obj.get()._write(EXTENSIBLE, False)
        self.call("defineDataKey", self.obj, key, string("second"), True, False, True)
        self.assertEqual(self.get(key)._read(0), "second")
        record = self.obj.get()._read(3).get().cells[0].get().get()
        self.assertEqual([record._read(i) for i in range(5, 8)], [True, False, True])
        self.obj.get()._write(BOUNDARY, "fixture")
        self.obj.get()._write(BLOCKED_NAMES, vector(["x"]))
        with self.assertRaises(PortableFault):
            self.call("defineDataKey", self.obj, key, string("blocked"), True, True, True)
        self.assertEqual(record._read(1)._read(0), "second")

    def test_ordinary_lookup_respects_admission_and_accessor_slots(self):
        key = string("field")
        self.call("defineAccessorKey", self.obj, key, Value(0, ()), Value(0, ()), True)
        self.assertEqual(self.slot(key), 0)
        self.assertEqual(self.slot(string("absent")), -1)
        with self.assertRaises(PortableFault):
            self.slot(Value(3, (1.0,)))
        self.obj.get()._write(BOUNDARY, "restricted")
        self.obj.get()._write(BLOCKED_NAMES, vector(["field"]))
        with self.assertRaises(PortableFault):
            self.slot(key)

    def test_string_descriptor_construction_matches_generated(self):
        def exercise(force):
            self.context._heap.force_collection = force
            ref = receiver()
            target = Value(OBJECT, (ref,))
            properties = ref.get()._read(3).get()
            changes = []
            for i in range(28):
                name = str(i % 19)
                value = string("original" + str(i))
                owner = properties.owner
                if i % 2 == 0:
                    self.call("jsDefine", target, name, value)
                else:
                    self.call("defineData", ref, name, value, False, False, i % 3 == 1)
                value.cells[0].value = "changed"
                readback = self.call("jsGet", target, name)
                self.assertEqual(readback._read(0), "original" + str(i))
                readback.cells[0].value = "changed again"
                self.assertTrue(self.call("jsHasOwnPropertyKey", target, string(name)))
                self.assertFalse(self.call("jsHasOwnPropertyKey", target, string("missing")))
                changes.append((properties.capacity, owner is properties.owner, len(properties.cells)))
            for item in properties.cells:
                row = item.get().get()
                changes.append((row._read(0)._read(0), row._read(1)._read(0),
                                tuple(row._read(i) for i in range(4, 9))))
            return changes

        self.assertEqual(exercise(False), exercise(True))

    def test_string_operations_respect_accessors_inherited_values_and_boundaries(self):
        parent = receiver()
        self.call("defineData", parent, "field", string("inherited"), True, False, False)
        self.obj.get()._write(0, Value(OBJECT, (parent,)))
        self.assertFalse(self.call("jsHasOwnPropertyKey", self.target, string("field")))
        self.assertEqual(self.call("jsGet", self.target, "field")._read(0), "inherited")
        self.call("defineAccessorKey", self.obj, string("field"), Value(0, ()), Value(0, ()), True)
        self.assertTrue(self.call("jsHasOwnPropertyKey", self.target, string("field")))
        self.assertEqual(self.call("jsGet", self.target, "field").tag, 0)
        self.obj.get()._write(EXTENSIBLE, False)
        self.call("jsDefine", self.target, "field", string("replacement"))
        self.assertEqual(self.call("jsGet", self.target, "field")._read(0), "replacement")
        self.obj.get()._write(BOUNDARY, "restricted")
        self.obj.get()._write(BLOCKED_NAMES, vector(["field"]))
        for name, args in (("jsDefine", (self.target, "field", string("new"))),
                           ("defineData", (self.obj, "field", string("new"), True, True, True)),
                           ("jsGet", (self.target, "field")),
                           ("jsHasOwnPropertyKey", (self.target, string("field")))):
            with self.assertRaises(PortableFault):
                self.call(name, *args)
        self.assertFalse(self.context._heap.frames)

    def test_equalities_and_key_search_match_generated(self):
        values = [Value(0, ()), Value(1, ()), Value(2, (False,)), Value(2, (True,)),
                  Value(3, (0.0,)), Value(3, (-0.0,)), Value(3, (float("nan"),)),
                  Value(3, (float("inf"),)), Value(3, (1.0,)), string("1"),
                  string("x"), string("x"), symbol(), symbol(), self.target,
                  Value(OBJECT, (self.obj,)), Value(OBJECT, (receiver(),)),
                  Value(UTF16, ("d800",)), Value(UTF16, ("dc00",)), Value(BIGINT, ("1",))]
        runtime.Program(self.context)
        # Insertion normalizes signed zero and maintains one live slot per key.
        # Include deleted slots and look up both original and duplicate keys.
        def table():
            live = [i not in (5, 10, 15) for i in range(len(values))]
            return _Cell(core["Entries"](vector(values), vector([]), vector(live),
                                         float(sum(live)), core["EntryIndex"](0, ())))

        def exercise(force):
            self.context._heap.force_collection = force
            results = [self.call(operation, a, b)
                       for operation in ("jsStrictEqual", "jsSameValue", "jsSameValueZero")
                       for a in values for b in values]
            entries = table()
            indices = [self.call("entryIndex", entries, key) for key in values]
            self.assertEqual(entries.get()._read(4).tag, 1)
            return results, indices

        direct = exercise(False)
        self.assertEqual(direct, exercise(True))
        self.assertEqual(direct[1][4:7], [4, 4, 6])
        self.assertEqual(direct[1][10:14], [11, 11, 12, 13])
        self.assertEqual(direct[1][14:], [14, 14, 16, 17, 18, 19])
        values[11].cells[0].value = "other"
        self.assertEqual(exercise(False), exercise(True))

    def test_key_comparisons_preserve_first_fault(self):
        left = string("key")
        left.cells[0].mark_moved()
        missing = _Cell(None, False)
        for force in (True, False):
            self.context._heap.force_collection = force
            for name in ("jsSameValue", "jsSameValueZero", "jsStrictEqual"):
                with self.subTest(force=force, name=name):
                    with self.assertRaisesRegex(RuntimeError, "moved portable"):
                        core[name](self.context, _Cell(left), missing)

    def test_empty_and_deleted_keys_do_not_read_unused_arguments(self):
        missing = _Cell(None, False)
        for keys in ([], [string("x")]):
            entries = _Cell(core["Entries"](vector(keys), vector([]),
                                            vector([False] * len(keys)), 0.0, core["EntryIndex"](0, ())))
            for force in (False, True):
                self.context._heap.force_collection = force
                self.assertEqual(core["entryIndex"](self.context, _Cell(entries), missing), -1)
        self.assertFalse(self.context._heap.frames)

    def test_duplicate_order_and_vector_identity(self):
        keys = [string("dup")] + [string(str(n)) for n in range(16)] + [string("dup")]
        props = [descriptor(key, i) for i, key in enumerate(keys)]
        for order in [props, list(reversed(props)), props[1:], props[:2]]:
            self.call("jsReplaceProperties", self.obj, vector(order))
            index = next(i for i, ref in enumerate(order) if ref.get()._read(0)._read(0) == "dup")
            self.assertEqual(self.slot(keys[0]), index)
            self.assertEqual(self.get(keys[0])._read(0), order[index].get()._read(1)._read(0))

    def test_reinstalling_the_same_vector_discards_old_positions(self):
        keys = [string(str(n)) for n in range(16)]
        properties = vector([descriptor(k, i) for i, k in enumerate(keys)])
        self.call("jsReplaceProperties", self.obj, properties)
        self.assertEqual(self.slot(keys[0]), 0)
        properties.get().cells.reverse()
        self.call("jsReplaceProperties", self.obj, properties)
        self.assertEqual(self.slot(keys[0]), 15)
        self.assertEqual(self.get(keys[0])._read(0), 0)

    def test_non_object_does_not_observe_an_unused_key(self):
        missing = _Cell(None, False)
        undefined = _Cell(Value(0, ()))
        result = core["jsGetPropertyFrom"](self.context, undefined, missing, undefined)
        self.assertEqual(result.tag, 0)

    def test_inherited_reads_observe_replacement_and_prototype_boundaries(self):
        parent = receiver()
        self.obj.get()._write(0, Value(OBJECT, (parent,)))
        for text in ("first", "changed"):
            self.call("defineData", parent, "key", string(text), True, True, True)
            self.assertEqual(self.call("jsGet", self.target, "key")._read(0), text)
            self.assertEqual(self.get(string("key"))._read(0), text)
        parent.get()._write(1, "boundary")
        with self.assertRaises(PortableFault):
            self.call("jsGet", self.target, "absent")
        self.assertEqual(self.get(string("key"))._read(0), "changed")
        self.obj.get()._write(0, Value(1, ()))
        self.assertEqual(self.call("jsGet", self.target, "key").tag, 0)
        self.assertFalse(self.context._heap.frames)

    def test_miss_prototype_accessor_and_boundary(self):
        key = string("same")
        parent = receiver()
        self.call("defineDataKey", parent, key, string("parent"), True, True, True)
        self.obj.get()._write(0, Value(OBJECT, (parent,)))
        self.assertEqual(self.get(key)._read(0), "parent")
        self.call("defineAccessorKey", self.obj, key, Value(0, ()), Value(0, ()), True)
        self.assertEqual(self.get(key).tag, 0)
        self.call("defineDataKey", self.obj, key, string("child"), True, True, True)
        self.assertEqual(self.get(key)._read(0), "child")
        self.obj.get()._write(BOUNDARY, "fixture")
        self.obj.get()._write(BLOCKED_NAMES, vector(["same"]))
        with self.assertRaises(PortableFault):
            self.get(key)

    def test_index_cannot_retain_a_value_or_supply_its_previous_contents(self):
        key = string("one")
        properties = [descriptor(key, 1)] + [descriptor(string(str(i)), i) for i in range(12)]
        self.call("jsReplaceProperties", self.obj, vector(properties))
        detached = self.get(key)
        detached._store_payload(Value(3, (8.0,)))
        self.assertEqual(self.get(key)._read(0), 1)
        properties[0].get()._write(1, Value(3, (9.0,)))
        self.assertEqual(self.get(key)._read(0), 9)

    def test_force_collection_and_distinct_receivers(self):
        other = receiver()
        for obj, prefix in [(self.obj, "left"), (other, "right")]:
            for i in range(20):
                self.call("defineDataKey", obj, string(prefix + str(i)), string(prefix), True, True, True)
        heap = self.context._heap
        table = _WeakMap(heap)
        heap.programs.append(table)
        for force in (False, True, False):
            self.context._heap.force_collection = force
            self.assertEqual(self.slot(string("left16")), 16)
            self.assertEqual(self.slot(string("right16")), -1)
            self.assertEqual(self.call("findOwnKey", other, string("right16")), 16)
            self.assertEqual(self.get(string("left16"))._read(0), "left")
        self.assertGreater(heap.collections, 0)
        self.assertFalse(heap.frames)


if __name__ == "__main__":
    unittest.main()
