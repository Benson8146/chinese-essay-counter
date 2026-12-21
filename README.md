# Chinese Essay Counter

中文作文字数统计：按中考作文口径统计**正文含标点**字数，并和目标字数对比。

## Usage

No dependencies; Python 3.10+.

    python3 essay_counter.py --file essay.txt --target 650
    python3 essay_counter.py --text "那天，我回家晚了。" --target 650

    正文含标点: 9 字
    其中汉字: 7 字
    标点符号: 2 个
    段落: 1 段
    目标 650 字: 还差 641 字

Whitespace and line breaks are not counted; punctuation is.

## Tests

    python3 -m unittest test_essay_counter

## License

MIT
