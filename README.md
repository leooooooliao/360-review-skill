# 360 环评写作 Skill

[![skills.sh installs](https://skills.sh/b/leooooooliao/360-review-skill)](https://skills.sh/leooooooliao/360-review-skill)
[![GitHub release downloads](https://img.shields.io/github/downloads/leooooooliao/360-review-skill/total?label=release%20downloads)](https://github.com/leooooooliao/360-review-skill/releases)

把被评价人的真实工作产出，写成自然、客观、因人而异的中文 360 评价

它不急着“生成一篇完整答案”，而会先判断材料能否支撑结论。凡是会影响个人归因、评价方向或字节范选择的疑点，会先集中问清；不影响结论的小缺口则直接舍弃，不猜测、不硬补

## 它会怎么工作

1. 使用者粘贴被评价人的成果、数据或协作事例
2. Skill 询问需要精简版、丰满版，还是两版都要
3. Skill 询问需要几个字节范；固定的“综合”不计入数量
4. Skill 询问是否需要撰写改进项，或没有可靠事实时直接写“暂无”
5. Skill 输出“业务产出 + 综合 + 指定数量的字节范”

版本、字节范数量和改进项会在同一次交互里确认；只有缺少关键事实时才追加一次具体问题

## 为什么它不容易写出 AI 味

- 先判断“为什么值得评价”，再挑证据，不逐条压缩成果
- 遇到关键疑点先问清，不在错误假设上继续生成
- 只选最能代表这个人的 3 个重点，不把所有成绩都塞进去
- 字节范按行为证据选择，不为了凑数量硬贴标签
- 精简版和丰满版扩展的是判断深度，不是条目数量

它不会逐条缩写成果，而会挑出最值得评价的 3 个核心判断，用代表性事实支撑

## 质量闭环

- Skill 成稿前会读取匿名正反例，校准“成果摘要”和“评价判断”的区别
- `tests/quality-regression.md` 覆盖偏好确认、归因追问、双版本差异和反模板检查
- `tests/check_release.py` 检查核心行为契约、隐私泄漏标记，以及发布压缩包是否与源码一致

## 隐私说明

本 Skill 不包含任何保存、上传、记录、转发或遥测用户产出与评价内容的逻辑，也不会主动把姓名、客户名、业务数据或评价材料发送到外部服务

材料只用于当前对话中的评价生成。对话平台自身的数据处理与留存仍以该平台的隐私政策为准

公开仓库只包含通用写作方法，不包含公司内部文档、内部链接、真实绩效样本或专有打分案例

本 Skill 是个人整理的通用写作辅助，不代表任何公司的官方制度、评价标准或校准结论。使用第三方对话平台时，建议先对姓名、客户名和敏感业务数据做必要脱敏

## 安装

发布后使用以下命令安装到 Codex：

```bash
npx skills add leooooooliao/360-review-skill --skill write-360-review-cn -g -a codex
```

安装后可以这样开始：

```text
使用 $write-360-review-cn 帮我写这位同事的 360 评价，以下是他的工作产出：……
```

## 统计口径

- skills.sh 徽章显示通过 `skills` CLI 产生的匿名聚合安装次数
- 该统计不包含用户粘贴的成果、评价内容、个人信息或设备信息
- 安装次数不等于实际调用次数；本 Skill 不做运行时追踪
- 如另行发布 ZIP 到 GitHub Releases，可通过 GitHub API 查看该附件的下载次数

## License

MIT
