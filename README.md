# Python Pagination Helper

[English](#english) | [Italiano](#italiano)

## English

A small Python pagination exercise based on the [PaginationHelper kata on Codewars](https://www.codewars.com/kata/515bb423de843ea99400000a). Jean Carlo's earlier attempt in [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas) was incomplete; this repository contains a revised implementation.

### Usage

Requires Python 3; no external dependencies are needed.

```python
from pagination import PaginationHelper

pages = PaginationHelper([10, 20, 30, 40, 50, 60, 70], 3)
print(pages.item_count())        # 7
print(pages.page_count())        # 3
print(pages.page_item_count(2))  # 1
print(pages.page_index(4))       # 1
```

Page and item indexes start at zero. Out-of-range indexes return `-1`; an empty collection has zero pages. Page size must be a positive integer; indexes must be integers. The constructor stores a snapshot of the supplied iterable, so later changes to the original collection do not change the helper.

## Italiano

Un piccolo esercizio Python sulla paginazione basato sul [kata PaginationHelper di Codewars](https://www.codewars.com/kata/515bb423de843ea99400000a). Il precedente tentativo di Jean Carlo in [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas) era incompleto; questo repository contiene un'implementazione rivista.

### Utilizzo

È necessario Python 3; non servono dipendenze esterne.

```python
from pagination import PaginationHelper

pages = PaginationHelper([10, 20, 30, 40, 50, 60, 70], 3)
print(pages.item_count())        # 7
print(pages.page_count())        # 3
print(pages.page_item_count(2))  # 1
print(pages.page_index(4))       # 1
```

Gli indici di pagine ed elementi partono da zero. Gli indici fuori intervallo restituiscono `-1`; una raccolta vuota ha zero pagine. La dimensione della pagina deve essere un intero positivo e gli indici devono essere interi. Il costruttore conserva una copia dell'iterabile ricevuto: modifiche successive alla raccolta originale non cambiano l'oggetto.
