# Chao Zhang · 张超

[English](https://cz277-thu.github.io/) · [中文](https://cz277-thu.github.io/zh.html) · [Publications](https://cz277-thu.github.io/publications.html)

This is the source for my academic homepage at Tsinghua University. The portrait is the one on my [Google Scholar profile](https://scholar.google.com/citations?user=Imkhv-YAAAAJ). Both the Scholar image and the higher-resolution copy from my Cambridge homepage are hosted locally. Each research figure links to the corresponding publication. The figures belong to the original authors and publishers.

## 更新主页

- 修改中英文简介、经历或首页三项代表作时，编辑 `_build.py` 中的 `profile`、`background` 或 `selected`。
- 论文目录共用 `_publications.json`。在数组中加入新记录，保留已有记录的 ID。新记录可以按下面的格式填写，网址请换成论文的正式链接。
- 修改上述文件后，在本目录执行 `python3 _build.py`，生成中英文首页和论文目录。只需 Python 3.9 或更高版本，无需安装第三方库。
- 打开 `index.html` 即可离线预览。把源码和生成的网页一起提交到 `main` 分支，GitHub Pages 会自动发布根目录里的静态文件。
- 如只更新简历，直接替换同名文件 `Chao-Zhang-CV.pdf`。如果原有论文在新简历中的页码变化，同步调整论文条目中的 `page` 字段并重新生成网页。

```json
{
  "id": "p171",
  "year": 2027,
  "title": "Paper title",
  "authors": "Author list",
  "venueDetail": "Venue",
  "paper": "https://example.org/paper",
  "links": []
}
```

All published pages are plain HTML. Search and figure previews are optional JavaScript enhancements. No analytics, remote fonts or client-side framework are required.
