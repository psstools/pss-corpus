# Compliance tests

`compliance/` tests tools that execute PSS. Each test is a directory with

- `test.pss`, a small model that prints what it does, and
- `test.json`, a description of every legal result, derived from the clause of the
  standard that the test cites.

Your tool runs the model. The `pss-corpus` program compares what was printed with
the description, and gives a verdict. Where the standard allows several results,
such as random values, any legal one passes.

| Directory | Tests | What they cover |
|---|---|---|
| `L0-protocol`, `L0-tap` | 20 | whether the tool's output can be judged at all; run these first |
| `proc` | 50 | statements, operators and functions in `exec` blocks |
| `types` | 21 | enums, structs, collections, casts and literals |
| `comp` | 8 | component trees, initialization and type overrides |
| `act` | 29 | activities: sequences, loops, traversals and their constraints |
| `constraint` | 11 | constraints and randomization |
| `flow`, `resource` | 25 | buffers, streams, states, pools and resource claims |
| `mem`, `exec` | 16 | memory, registers, address claims and executors |
| `sync` | 3 | channels (PSS 3.1) |
| `cov` | 7 | coverage |
| `neg` | 7 | mistakes that a tool must reject |

The full catalogue, with the clause behind each test, is in the
[compliance README](https://github.com/psstools/pss-corpus/blob/main/compliance/README.md).

## An example

`compliance/proc/if_else/test.pss`, shortened, has a record in each branch:

```pss
component pss_top {
  action A {
    exec body {
      message(NONE, "@@PSS-TRACE act pss_top::A");
      int x = 5;
      if (x > 3) {
        message(NONE, "@@PSS-TRACE chk if.then x=%d", x);
      }
      if (x > 10) {
        message(NONE, "@@PSS-TRACE chk if.wrong x=%d", x);
      }
    }
  }
}
```

The body in `test.json` lists the records that must appear, in order. For the
part above, that is one:

```json
{"seq": [{"chk": "if.then", "eq": {"x": 5}}]}
```

A tool that prints `if.wrong`, leaves out `if.then` or prints `x=05` fails.

## Install the checker

Install it from a clone, with `-e` so that it finds the tests beside it:

```console
$ git clone https://github.com/psstools/pss-corpus
$ cd pss-corpus
$ pip install -e ./checker
$ pss-corpus list 'proc/if*'
proc.if.else.001                         L1  proc/if_else
proc.if.elseif.001                       L1  proc/if_elseif
proc.if.unbraced.001                     L1  proc/if_unbraced
```

If `pss-corpus list` prints nothing, it was installed without `-e`: install it
again, or name the tests with `pss-corpus --root compliance list`.

## Run a tool

The checker runs your tool through an **adapter**, a command you write once. It is
called like this for each run:

```text
<adapter> run --root <component::action> --seed <n> --out <dir> <file.pss>...
```

It writes three files to `<dir>`:

| File | Contents |
|---|---|
| `log.txt` | what the model printed, unedited |
| `outcome.json` | how the run ended: `ok`, `compile_error`, `solve_fail`, `runtime_error`, `unsupported`, `timeout` or `infra_error` |
| `diagnostics.json` | the tool's errors with file and line, if there were any |

pssc's adapter is an example to start from. With pssc installed and its repository
cloned next to this one:

```console
$ pip install pssc
$ git clone https://github.com/psstools/pssc ../pssc
$ pss-corpus run --adapter "python ../pssc/tests/compliance/adapters/pssc_bc.py" \
      --out results 'L0*' 'proc/if*'
PASS=23
report: results/report/report.html
```

Leave out the patterns to run every test, which takes several minutes. pssc 0.8.0
passes all 197 this way. The report shows each run with its
verdict and, for a failure, the evidence:

| Verdict | Meaning |
|---|---|
| PASS | a legal result, or a correct rejection at the right line |
| FAIL | an illegal result, or an error at the wrong place |
| UNSUPPORTED | the tool said that it does not support a feature |
| UNLOCATED | the tool rejected a wrong model, but gave no file and line |
| ERROR | the setup failed, so this says nothing about the tool |

If an `L0` test fails, the report marks all other results as untrusted.

## A tool you cannot run yourself

For a tool at another site, export the tests, have them run there, and import the
results:

```console
$ pss-corpus export --pss 3.0 --out bundle.tar.gz
$ pss-corpus import bundle-returned.tar.gz
```

The other site needs only Python and an adapter. `--pss 3.0` leaves out tests that
need PSS 3.1. [HANDOFF.md](https://github.com/psstools/pss-corpus/blob/main/HANDOFF.md)
describes the bundle, the files and the adapter in full.

Before you publish a report about a commercial tool, read its licence: many
restrict publishing comparisons.
