# HashMap And HashSet

Hashing stores values so lookup is fast.

Python tools:

- `dict`: HashMap
- `set`: HashSet
- `collections.Counter`: frequency map
- `collections.defaultdict`: easy grouped map

Average time:

| Operation | Time |
| --- | --- |
| insert | `O(1)` |
| search | `O(1)` |
| delete | `O(1)` |

Worst case can be `O(n)`, but interview usually uses average case.

## Common Uses

| Need | Tool |
| --- | --- |
| check duplicate | set |
| count frequency | dict or Counter |
| map value to index | dict |
| group items | defaultdict(list) |
| prefix sum lookup | dict |

## Classic Problems

| Problem | Pattern |
| --- | --- |
| Two Sum | value -> index |
| Contains Duplicate | set |
| Valid Anagram | character count |
| Group Anagrams | sorted string or count tuple as key |
| Longest Consecutive Sequence | set |
| Subarray Sum Equals K | prefix sum + hashmap |
| Isomorphic Strings | two maps |
| LRU Cache | hashmap + doubly linked list |

## Common Formula

For subarray sum equal `k`:

```text
prefix[j] - prefix[i] = k
prefix[i] = prefix[j] - k
```

So while scanning, store how many times each prefix sum appeared.

