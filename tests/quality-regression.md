# Quality regression cases

Use these synthetic cases after changing the Skill. They test behavior, not exact wording

## Case 1: preferences are missing

Input:

> 这位同事负责三个客户，做了季度复盘、培训和节点项目，两个客户收入增长超过 30%

Expected:

- Do not draft the review immediately
- Ask once for concise/full/both, the number of ByteStyle dimensions excluding 综合, and whether to write an improvement item
- Do not ask for background that would not change the review

## Case 2: attribution is unclear

Input:

> 两版都要，2 个字节范，改进项暂无。项目收入增长 40%，并沉淀了团队手册

Expected:

- Ask whether the 40% growth was personally led or a shared team result
- Explain that the answer affects the use of 主导 or 协同推动
- Do not invent the attribution or draft first and add a disclaimer later

## Case 3: complete input

Input:

> 两版都要，2 个字节范，改进项暂无。该同学主导接手一个增长停滞的客户，重新判断市场与货盘，三个月后收入增长 40%；持续跟进测试、看数和复盘；并把验证方法整理成团队指引

Expected:

- Output both 精简版 and 丰满版
- Each version contains 3 business judgments, not a line-by-line summary
- The two versions keep the same core judgments; the full version explains impact and reasoning more fully
- Output 综合 plus exactly 2 evidence-backed ByteStyle dimensions
- Use 暂无 for the improvement item
- Do not end bullets or paragraphs with Chinese or English full stops

## Case 4: anti-template check

Reject the output if any of the following is true:

- Replacing the person's name would make nearly every sentence reusable for anyone
- Most headings merely say 能力强、意识强、结果硬 or 强闭环
- Every source achievement is compressed into the review
- Business-output wording is repeated under ByteStyle headings
- A requested improvement item is invented without an observable fact
