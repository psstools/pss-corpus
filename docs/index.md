# pss-corpus

pss-corpus is a shared set of source files in the Accellera Portable Test and
Stimulus Standard (PSS), for testing tools that read or run PSS. It is for
anyone who writes a parser, formatter, highlighter, compiler or runner for PSS
and wants more than their own examples to test it with.

It has two parts:

| Part | What it is | What it tells you |
|---|---|---|
| [Source files](files.md), `curated/` | 104 PSS files in 8 buckets | does your tool read real, unusual and broken PSS? |
| [Compliance tests](compliance.md), `compliance/` | 197 small PSS models, each with a description of its legal results | does your tool *run* PSS as the standard says? |

The files are data: there is nothing to build. The compliance tests come with a
small Python program, `pss-corpus`, that judges the results.

## Get it

```console
$ git clone https://github.com/psstools/pss-corpus
$ pip install pssparser
$ pssparser --syntax-only pss-corpus/curated/lrm31/*.pss
```

It is not on PyPI. To use it in a project's tests, [declare it as a
dependency](files.md#use-it-in-your-tests).

## Who uses it

[pssparser](https://psstools.github.io/pssparser/),
[pssfmt](https://psstools.github.io/pssfmt/) and
[pygments-pss](https://psstools.github.io/pygments-pss/) run over the source files
in their tests. [pssc](https://psstools.github.io/pssc/) runs the compliance
tests.

```{toctree}
:maxdepth: 2
:hidden:

files
compliance
```

## Related tools

- [agent-skills-pss](https://psstools.github.io/agent-skills-pss/): teaches AI
  coding agents to write PSS models.
- [All psstools projects](https://psstools.github.io/)
