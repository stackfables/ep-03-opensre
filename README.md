# A security alert, fixed by an AI agent: demo code

The demo repository from the Stack Fables episode about [OpenSRE](https://github.com/Tracer-Cloud/opensre), an open-source CLI
agent that turns one GitHub security finding into a pull request. The app is a tiny shop's "track my orders" page. It has a
SQL injection in it, on purpose: CodeQL flags it, and the episode asks whether an agent can fix it, and whether you can trust
the fix. Everything in it is invented demo data. **Do not copy the vulnerable code.**

## Run it

You need [uv](https://docs.astral.sh/uv/) (or any Python 3.12+). No packages to install.

```bash
uv run shop.py
```

Then, in another terminal, ask for one customer's orders:

```bash
curl "http://127.0.0.1:8080/orders?email=ana@example.com"
```

You should see Ana's two orders. Run the tests the same way CI does:

```bash
python3 -m unittest -v
```

## The hole

The page builds its SQL by pasting the email into the query. Typing a quote and an always-true condition makes the database
return everyone's orders, not just yours (try it, against your own local copy only):

```bash
curl -G "http://127.0.0.1:8080/orders" --data-urlencode "email=' OR '1'='1"
```

## Files

- `shop.py`: the order lookup and its tiny web server (standard library only).
- `test_shop.py`: the tests CI runs.
- `.github/workflows/tests.yml`: runs the tests on every push to `main` and every pull request.
- `.github/workflows/codeql.yml`: runs GitHub's CodeQL scan, which is what raises the alert. Actions are pinned by commit.
