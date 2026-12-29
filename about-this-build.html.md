# About this build

This documentation was built on **2026-12-29 19:50 UTC** from commit 8267bb9 on branch master, for **azuredol 0.1.19** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 8267bb9e26ec8554ccb2bcda8098fcd8960e621f |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/azuredol       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/azuredol                                                               |
| Run          | 52600313238                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 8267bb9e26ec8554ccb2bcda8098fcd8960e621f (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                             |
|---------------|-----------------------------|
| theme         | auto (Sphinx theme shibuya) |
| accent        | #466400                     |
| api_generator | autosummary                 |
| ignore        | tests/, scrap/, examples/   |
| agent_outputs | true                        |
| aggregates    | md                          |
| ai_artifacts  | true                        |

## Package on PyPI

Latest release: 0.1.19, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/azuredol && cd azuredol
git checkout 8267bb9e26ec8554ccb2bcda8098fcd8960e621f
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
