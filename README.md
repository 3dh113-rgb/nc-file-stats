# nc-file-stats

Summarize a generic NC / G-code **text** file: line counts, comment lines, unique `T` tool numbers, and `G0`/`G00` / `G1`/`G01` motion-word counts.

对通用 NC / G 代码**文本**做摘要：行数、注释行、唯一 T 刀号，以及 G0/G00 与 G1/G01 出现次数。

## Important / 重要说明

This is a **text summary only**. It does **not** estimate cycle time, cutting time, or feed travel. Do not treat motion-word counts as machining duration.

本工具仅做**文本统计**，**不**估算循环时间、切削时间或路径时长。运动字计数不能当作加工时间。

## Features / 功能

- Line count and non-empty line count
- Comment-only lines (`;...` or entire line of `(...)`)
- Unique `T` / `T0n` tool numbers found in code (comments stripped first)
- Counts of `G0`/`G00` and `G1`/`G01` words (case-insensitive)

## Requirements / 依赖

Python 3.9+ (stdlib only).

仅需 Python 3.9+（标准库）。

## Usage / 用法

```bash
python3 nc_file_stats.py examples/synthetic_demo.nc
python3 nc_file_stats.py path/to/program.nc
cat program.nc | python3 nc_file_stats.py
```

The file under `examples/synthetic_demo.nc` is a **synthetic** demo, not a production program.  
`examples/synthetic_demo.nc` 为**合成**演示文件，不是生产程序。

## Tests / 测试

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT © 2026 Steven Yu
