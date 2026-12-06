# Day 6：单词统计

## 做法

- `count_words(text)`：用正则取出小写字母和数字组成的单词，用 `collections.Counter` 统计每个单词的出现次数，返回字典。
- `most_common(counts, n)`：按次数从高到低、次数相同按单词排序，返回前 n 个 `(单词, 次数)`。

## 运行方法

```bash
python3 day-06/word_frequency.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例文本的词频统计和最常见的 3 个单词。
