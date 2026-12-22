# v23 讲义改动的审查须知

P = `/Users/tsuba_abcccc/Library/Mobile Documents/com~apple~CloudDocs/文件/数学分析`, W = `P/v23_进行中`.

先完整阅读 `P/语言要求.md`、`P/TEACHING_STANDARD.md` (第 1–44 条), 再读 `W/GUIDE.md` (3.9、3.10 作业收入) 和 `W/GUIDE2.md` (按 2020–2025 年期末试卷补写的例题) 了解改动的来由.

审查对象: `W/work/main.tex` 相对 `W/orig/main.tex` (v22) 的全部改动, 改动区间列表在 `W/logs/diff_all.txt` (以 insert/replace 开头的行, “新”后面是 work/main.tex 中的行号). 编译好的 PDF: `/private/tmp/claude-501/s/658626270366/scratchpad/b23_m/main.pdf` (508 页; 各节起始页 3.1:317 3.2:326 3.6:392 3.7:408 3.8:431 3.9:455 3.10:472, 第一章 1.6:61, 2.6:192, 2.10:273). 看排版用 `/opt/homebrew/bin/gs -q -sDEVICE=pnggray -r100 -dFirstPage=N -dLastPage=N -o out.png PDF`. 试卷页图在 `W/exam/` (页码对应见 W/exam_analysis_*.md 开头). 只审改动的部分 (以及它与前后文的衔接), 没改的地方不提.

意见写入指定文件. 每条: 编号, 等级 (必须改/建议改/可选), 位置 (work/main.tex 行号、label、开头几个字), 问题, 可以直接替换的改法 (给出原文和改后文字). 写得好的不动, 不凑数. 不改 main.tex. 返回: 各等级条数和最重要的三条, 150 字以内.
