+++
id = "pair-02"
track = "together"
title = "Tests first"
minutes = 40
notebooks = ["decorators"]
exercise = "pair-02"
commands = ["pytest-run", "pytest-last-failed", "pytest-k"]
+++

A test written before the code turns a wish into a check that nobody, Claude included, can
argue with. Ask for the tests first, read them closely, watch them fail, and only then ask
for the code that makes them pass. The tests become the specification.

## Explore

```text
pyassist explore decorators
```

- Wrap a function to log, retry and cache it, which the exercise builds on.

## Try it

In `parcel-tools`:

1. Ask Claude: `Write failing tests for a function acres_to_hectares that rounds to four
   decimals and refuses negative acres. Don't write the function yet.`
2. Read the tests before running them. One promise each? The edges, such as 0 and a
   negative number? Ask for any that are missing.
3. Run `uv run pytest` and check that the tests fail for the right reason: the function
   is missing, not a typo in the test.
4. Ask Claude to make the tests pass without changing them.
5. Run the tests yourself; `uv run pytest --lf` reruns only the ones that failed last time.

## Key ideas

- A test you have seen fail is a test that can catch something.
- Review tests more carefully than code: they define what "working" means.
- Tell Claude not to change the tests to make them pass. If a test is wrong, fix it
  yourself, on purpose.
- Red, green, then tidy: a failing test, the simplest code that passes, then a cleanup
  with the tests still green.
- The "done" checks from your plan (lesson pair-01) make the first tests.

## Practice

```text
pyassist practice pair-02
```

The tests are given and are the whole specification: read them first, then write a retry
decorator until they all pass.

## Check yourself

1. Why make a test fail before writing the code?
2. What do you say if Claude changes a test to make it pass?
