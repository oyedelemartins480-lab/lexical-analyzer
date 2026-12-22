# lexical-analyzer

Tokenise source code.

## Run

```bash
python lexer.py [file.c]
```

## Example output

```text
  1 KEYWORD  int
  1 IDENT    x
  1 OP       =
  1 NUMBER   10
  1 PUNCT    ;
  2 KEYWORD  if
  2 PUNCT    (
  2 IDENT    x
  2 OP       >=
  2 NUMBER   5
  2 PUNCT    )
  2 KEYWORD  return
  2 IDENT    x
  2 OP       *
```

## Concepts practised

- Tokens
- Regular expressions
- Longest match ordering

## Tests

```bash
pytest
```
