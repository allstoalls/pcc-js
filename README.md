# pcc-js

The scalar API implements truncation, flooring, radix conversion and UTF-16 length. The runtime also provides the shared execution context for the other PCC compatibility libraries.

## Try it

Use Python 3.11 or later. Install the matching alpha release with
`python -m pip install pcc-js==0.1.0a0`.

```python
from pcc_js import numberRadixText, utf16Length

assert numberRadixText(0.125, 2) == "0.001"
assert utf16Length("A😀Z") == 4
```

## Workspace renderer

The [workspace profile](workspace/profile.json) supplies `pcc_js.runtime`
for the [Harness workspace](https://github.com/allstoalls/harness/tree/main/workspace).
It provides JavaScript values, prototype operations and the shared execution context.
The workspace and welcome renderer use separate import roots. Keep the sibling
checkouts together and run `python3.15 -I tools/run_workspace.py --verify`
from Harness to check the complete set of package hashes and ABI identifiers.

For the registered-root runtime a parent can use `pcc_js.linked.linked_calls`
to share one context across original module declarations. A lookup requires
a unique source declaration in both the linked package and its source map.
Pass a role when a file occurs in multiple realms. Values belong to that scope.

```python
from pcc_js.linked import linked_calls

with linked_calls() as js:
    data = js.object(active=js.core('jsBoolean', True))
    assert js.core('jsTruthy', js.core('jsGet', data, 'active'))
```

## Runtime and tests

The `pcc_js.runtime` subpackage contains Python modules for the
[Harness welcome renderer](https://github.com/allstoalls/harness). They share
an execution context provided by `pcc_js.runtime`. The package pins compatible
versions where needed. To isolate applications, create separate `Program()`
instances and pass an explicit context to libraries that should share state.

The wheel includes generated Python, metadata and third-party notices.
Installation and execution require no TypeScript compiler. Source paths in the
debug maps use a logical `/sources/` prefix. This release covers a subset of
the upstream APIs. Native PCC execution has separate qualification requirements.

After installing the wheel, run these checks from the repository root.

```sh
python -I tests/test_direct_semantics.py
python -I tests/test_linked_context.py
```

## Source and license

The repository includes TypeScript source under `semantics/` and the
generated Python library. The scalar entry points and dependencies are
listed in `translation/composition.json`. The translation toolchain is
maintained separately. Building a wheel uses the checked-in Python files.
Both the wheel and the Python source distribution exclude TypeScript.

The project's own code is available under the MIT license. Third-party
components retain their original terms. Their notices travel with the
runtime under `runtime/licenses/`.
