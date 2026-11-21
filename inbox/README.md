# 文献投递箱 (`inbox/`)

将待拆解的 PDF / EPUB / DOCX / DjVu 原始专著、档案集、期刊论文或田野访谈汇编放入本目录（`.gitignore` 自动忽略大体积二进制文件）。
运行 `python scripts/kb.py scan-inbox --write` 更新 Git 追踪清单，并用 `python scripts/extract_book.py --input inbox/<file> --out-dir sources/<category>/<slug>` 规整拆解。
