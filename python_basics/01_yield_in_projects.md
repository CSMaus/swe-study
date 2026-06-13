## `yield` in big projects

**Memory efficiency** - when processing millions of rows from a database or huge files, a generator loads one item at a time instead of loading everything into memory at once.

```python
def read_huge_file(path):
    with open(path) as f:
        for line in f:
            yield line

# processes a 10GB file without loading it all into memory
for line in read_huge_file("huge.csv"):
    process(line)
```

**Streaming/pipelines** - chaining generators to process data step by step without intermediate lists.

```python
def parse(lines):
    for line in lines:
        yield line.split(",")

def filter_valid(rows):
    for row in rows:
        if len(row) == 3:
            yield row

# each item flows through the whole pipeline one at a time
lines = read_huge_file("data.csv")
parsed = parse(lines)
valid = filter_valid(parsed)
```

**Lazy evaluation** - computing values only when actually needed, saving time if consumer stops early.

```python
def infinite_ids():
    i = 0
    while True:
        yield i
        i += 1

# takes only first 10, generator never computes the rest
for id in infinite_ids():
    if id >= 10:
        break
    create_user(id)
```

**Pagination/batching** - fetching data in chunks from APIs or databases.

```python
def fetch_pages(api_url):
    page = 1
    while True:
        data = request(api_url, page=page)
        if not data:
            break
        yield data
        page += 1
```

In short - anywhere the full dataset is too big for memory, or where computing all values upfront is wasteful because not all of them may be needed.
