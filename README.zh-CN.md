# Job CV Tailor

Job CV Tailor 是一个 Codex skill，用来把一份原始 CV 转成完整的“岗位搜索 + 匹配分析 + 定制简历”工作流。

它可以帮助 Codex：

- 从 CV 中提取并结构化事实；
- 搜索当前岗位，或解析用户提供的 JD；
- 按岗位方向评估匹配度；
- 生成岗位矩阵；
- 针对不同岗位生成定制 CV；
- 做真实性审计，确保简历改写能追溯到原始 CV。

## 适合什么时候用

当你希望 Codex 做这些事情时，可以使用这个 skill：

- 根据 CV 搜索适合的岗位；
- 比较 CV 和一个或多个岗位描述；
- 为某个公司、岗位或岗位方向重写 CV；
- 生成更适合 ATS 的简历版本；
- 输出岗位匹配矩阵；
- 准备针对具体岗位的 CV、resume、cover letter 或 LinkedIn 申请材料。

## 文件结构

```text
job-cv-tailor/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   ├── job-matrix-template.csv
│   └── tailored-cv-template.md
├── references/
│   ├── academic-research-cv.md
│   ├── cryptography-security-cv.md
│   ├── cv-fact-base-schema.md
│   ├── cv-tailoring-rules.md
│   ├── intake.md
│   ├── job-search-strategy.md
│   ├── ml-engineering-cv.md
│   ├── output-contracts.md
│   ├── quant-cv.md
│   ├── scoring-rubric.md
│   └── truth-audit.md
└── scripts/
    ├── build_job_matrix.py
    ├── extract_cv_text.py
    └── parse_job_description.py
```

## 安装方法

把整个 `job-cv-tailor` 文件夹复制到你的 Codex skills 目录：

```text
~/.codex/skills/job-cv-tailor
```

Windows 上通常是：

```text
C:\Users\<你的用户名>\.codex\skills\job-cv-tailor
```

复制完成后，重启或刷新 Codex，让它重新发现这个 skill。

## 示例用法

```text
Use $job-cv-tailor to search suitable jobs from my CV and create targeted CV versions.
```

也可以直接用中文说：

```text
使用 $job-cv-tailor，根据我的 CV 搜索适合的岗位，并生成不同方向的定制 CV。
```

```text
使用 $job-cv-tailor，对比我的 CV 和这个 JD，然后帮我改成适合这个岗位的版本。
```

```text
使用 $job-cv-tailor，分别为密码学研究、机器学习工程和量化研究生成 CV 版本。
```

## 工作流程

这个 skill 的核心流程是：

1. 提取 CV 文本，并建立结构化事实库。
2. 只询问必要的求职偏好信息。
3. 搜索当前岗位，或解析用户提供的 JD。
4. 把岗位整理成标准矩阵。
5. 评估岗位匹配度并识别短板。
6. 为选定岗位方向生成定制 CV。
7. 交付前做真实性审计。

## 脚本说明

### `extract_cv_text.py`

从 `.pdf`、`.docx`、`.txt`、`.md`、`.tex` 等 CV 文件中提取文本。

```bash
python scripts/extract_cv_text.py path/to/cv.pdf --output cv.txt
```

### `parse_job_description.py`

把粘贴的岗位描述文本解析成标准岗位 JSON。

```bash
python scripts/parse_job_description.py jd.txt --output parsed_job.json
```

### `build_job_matrix.py`

根据岗位 JSON 生成 CSV 和 Markdown 格式的岗位矩阵。

```bash
python scripts/build_job_matrix.py parsed_jobs.json --cv-text cv.txt --csv job_matrix.csv --md job_matrix.md
```

## 隐私和真实性原则

这个仓库只应该包含可复用的 skill 文件，不应该包含用户的 CV、提取出的 CV 事实库、岗位搜索结果或定制简历草稿。

这个 skill 的设计重点是保护真实性：

- 把原始 CV 当作事实边界；
- 对不确定内容使用 `[CONFIRM]` 标记；
- 把缺失的岗位要求明确列为 gap；
- 不编造公司、日期、学历、论文、指标或技能。

## License

如果你准备公开发布这个仓库，可以自行添加合适的开源许可证。
