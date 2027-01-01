# Architecture pictures

- **Purpose:** How the architecture pictures of the website are made, checked and changed
- **Status:** Current
- **Date:** 2027-01-01

The pictures follow two levels of the [C4 model](https://c4model.com/): `attention-matters` shows all systems (landscape), `wuffchat`, `klarflux` and `fruehlux` show the parts of one system (containers).

| Part | File |
| --- | --- |
| Model: what a picture shows, in German and English | `pictures/<name>.toml` |
| Figures taken from the code | `pictures/values.json` |
| Reading the code | `tools/picture_facts.py`, `tools/python_package.py` |
| Comparing and drawing | `tools/pictures.py` |
| Drawn pictures, never edited by hand | `themes/attention-matters/layouts/partials/pictures/` |
| Daily comparison | `.github/workflows/pictures.yml` |

The code says which parts exist, but not which of them help a reader. That choice is made in the model. Every box names the parts of the code it stands for (`covers`), every line names its `proof`, and `[ignore]` lists what is left out on purpose, with the reason. No language model is involved and no key is needed.

## When code and picture differ

The workflow *Pictures* opens an issue in this repository, or updates the open one, when

- something new appears in the code that the picture neither shows nor leaves out on purpose,
- a box or line stands for something that is gone,
- a figure in a picture has changed.

It closes the issue when everything fits again. Texts in a picture are page texts: the owner approves changes to them.

To change a picture, check out the public repositories side by side in one directory, then:

```bash
uv run python tools/pictures.py --code <directory>           # what differs
uv run python tools/pictures.py --code <directory> --write   # take over the figures and draw
uv run python tools/pictures.py                              # draw only
```

## Limits

- A new connection between two parts that the picture already shows is not noticed.
- Texts are not compared with the code, except for the figures.
- A new application needs a model and, if it is built differently, a reader in `tools/picture_facts.py`.
- Security details stay out of the pictures.
