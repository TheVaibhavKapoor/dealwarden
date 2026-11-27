# Getting started

You need Python 3.10 or newer and git.

```bash
git clone https://github.com/TheVaibhavKapoor/dealwarden.git
cd dealwarden
pip install .
dealwarden demo
```

Then use your own data:

```bash
dealwarden init
dealwarden add deal="Website redesign" company="Example Co" stage=proposal value=12000
dealwarden run
```

If the `dealwarden` command is not found, use `python -m dealwarden` instead.

No install? [Use the playground](https://thevaibhavkapoor.github.io/dealwarden/).
