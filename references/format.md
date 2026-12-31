# 生成格式

在技能外为用户新建一个 UTF-8 JSON 对象。除 artwork 和路径外，文案均写纯文本，可用 JSON 换行符。避免长标题，中文主标题每行约 7 字，英文约 16 个字符。先生成，再按实际屏幕换行调整。

## 字段

| 字段 | 写法 |
| --- | --- |
| year, lang | 公历年份整数，BCP 47 语言标签，如 zh-CN、en、ja |
| opening, basis, summary | 一句封面引子、简短取材依据、适合公开的卡片短句 |
| sourceTitle, farewell | 可选，折叠依据标题和一句收尾。收尾也可能出现在分享卡上 |
| counts, countBasis | 可选。按 [活跃天数, 聊天会话数, 生成的图片张数] 排列，值只能是非负整数或 null。只要有一项就附统计范围说明。全部未知则两项一起省略 |
| tokens | 可选对象。value 是累计量的显示字符串，保留约数和单位倍率，勿重复写 tokens。basis 说明来源和范围。可选 line 写一句个人回应。仅有年度值、峰值或估算时省略整项 |
| topics | 必填。详见下方聊天领域页。 |
| stories | 按故事顺序排列的对象数组，一般 1 到 4 幕。见下节 |
| nickname | 可选，有根据的用户对 GPT 的称呼。不能写用户自己的网名 |
| voice | 必填对象，同时提供 phrase 和 word。详见下文。 |
| award | 对象，title 为称号，alias 为短别名，line 为一两句颁奖词，basis 为由来，mark 为勋章和帽子共用的 SVG 路径 d 值。以 (0,0) 为中心，控制在 ±105 内，用粗描线仍看得懂的简单轮廓，起笔用 M |
| avatar | 造型对象，见下节 |
| recipient | 可选，收信人自己认可的称呼，只填名字，不带前缀或标点。未知时省略。与给 GPT 的花名 nickname 分开 |
| letter | 非空的正文段落字符串数组。不写标题、称呼和署名。页面按语言自动添加称呼与 ChatGPT 署名 |
| music | 可选，默认内嵌原创器乐曲。设为 false 可同时去掉音乐和开关 |

## 聊天最多的三个领域

在故事数组之外单独填写 topics。模板会在已有统计和第一篇故事之间插入一页。旧版数据重新生成时也要补查这一项。名称简短，basis 用回顾语言写明统计范围和分类方法，不放入会话标识、聊天原文或隐私内容。

- 覆盖完整时，mode 填 ranked，total 填范围内全部独立对话数，与 counts[1] 保持一致。excluded 填混合、未知及不宜展示的对话数。items 数组列出全部可展示领域，每项填写唯一的 name 和正整数 count。不要提前截取前三。各领域次数加 excluded 必须等于 total。生成器降序取前三，并列同名次，同分按输入顺序展示，第三项还有并列会注明数量。只有入选的名称会写入网页。
- 只有片段时，mode 填 observed，items 列一到三个仅含 name 的对象，不写次数、总数和排名。只有核对后仍无安全可展示的领域才将 topics 填为 null，不可漏键。
- 翻译界面时，topicCount、topicTotal、topicTies 各自保留一个 {n} 占位符。

## 口头禅、常用词和花名

模板在故事之后、颁奖之前自动生成两幕。最后一篇故事的 next 留空或指向用词页。不要再手工添加重复故事。旧字段 inviteName 不再影响花名页。

- voice.phrase 为含 text 和 kind 的对象。核实过的口头禅用 recurring，只有一句可核实的原话用 quote。必须回看上下文。
- voice.word 同样含 text 和 kind。统计第一用 top，并列第一之一用 tied，只有语境支持的关键词用 keyword。若有排名，在 voice.basis 里写清统计次数和范围。
- 两个键都必须写。查过资料后，仅将无可靠依据或不宜展示的项设为 JSON null。有任一结果就要填 voice.basis，简述依据，避免泄露隐私。voice.line 可写一句具体往事。注意手机上的长度。两项均无依据也保留现场自选页。新选的句子和词独立标注，与 GPT 花名分开。
- 旧版数据重新生成时，先重新核对原文，补全这两项。其他语言请按新版 en.json 补齐翻译。

## 画出一段经历

每个故事对象都需要 tab（导航短名）、kicker（眉题）、title（大标题）、body（短正文）、basis（折叠依据）。可选 accent（强调色第二行）、next（下一步按钮）、sourceTitle（依据按钮）、wash（极浅 #rrggbb 底色）、effect（sweep 横移、turn 旋入、rise 上升）。

默认 kind 为 art。提供 alt（图意描述）和 art（SVG 内部片段，不含 svg 根节点）。提供 touch（操作动词）、reveal（操作后的短句）、after（点击后的完整替代片段），通过再次点击复原。先画静态底稿，再在前后两幅中只改变有叙事意义的部分。例如把一次删改画成两版有差异的分镜，或让一条绕远的路线显出在意的停靠点。每人重新构图。

- 坐标范围 −360 到 360，中心 (0,0)，关键形状约占 500×500，边缘留出空间。建议深蓝 #1640cc、橙红 #ff532a、墨蓝 #14213d、纸白 #fffaf0，主笔画 7 到 14。用少量实色面和负空间形成主次。可按题材调一处强调色。
- 仅用 g path rect circle ellipse polygon polyline line text。支持 d、points、几何属性、transform、fill、stroke、stroke-width、stroke-linecap、stroke-linejoin、stroke-dasharray、stroke-dashoffset、opacity、stroke-opacity、fill-opacity、fill-rule、font-size、font-weight、text-anchor。颜色用十六进制或 none。用 XML 语法闭合标签与转义内容，不用外部资源、脚本、style、滤镜或链接。
- 单个组可加 class="drift"、"revolve" 或 "glint"，分别做轻浮、旋转或闪光。位移另包一层 g，避免和动画占用同一 transform。
- 仅当主题恰是深度优先搜索回溯时用 kind 为 tree 的内置可点搜索树。仅当明确涉及观察、视觉比较时可用 eye 的跟随视线。它们无需 art、alt、after、reveal、touch。绝大多数经历直接选 art。

## 小人手持物

avatar 中 coat、trim、hair、skin 都是 #rrggbb，glasses、phones 是可选布尔值。prop 取一组 1 到 40 个立体几何部件。确实适合用铅笔时也可直接取字符串 pencil。部件格式如下。

```text
["box" 或 "ball" 或 "ring", 颜色, x, y, z, a, b, c, 可选的绕 z 轴弧度]
```

握点为原点，x 向右、y 向上、z 朝观众。物体顶端宜在 y≈1。颜色可用 #rrggbb 或 coat、trim、white、hair、gold、black。box 三个尺寸是全长，ball 是半径，ring 前两项是环半径和管半径，第三项填正数。所有尺寸必须大于零。例子仅演示结构，这两个部件可以拼成放大镜，按当前人的经历更换它。

```json
[["box","coat",0,0.14,0,0.09,0.62,0.09],["ring","gold",0,0.7,0,0.28,0.045,1]]
```

## 本地化

内置简体中文和英文。其他语言含繁体中文，先复制 assets/en.json 到工作目录，保持所有键，翻译全部值，包括配乐、导出、无障碍提示及弹窗。salutation 中保留一个字面量 `{name}`，按当地书信习惯排列。unnamed 用于不知道姓名的情况。title 是 ChatGPT 品牌之后的标题部分。调用时追加 `--locale "<work>/ui.json"`。检查短语组合、标点和换行。若目标语言需要改变语序，调整工作副本内布局及导出绘制的标题。不要混用不同语言的界面。
## 可选的本地统计

仅在用户提供了完整、属于本人的 conversations.json，且已知目标年和时区时使用。先检查数据结构和覆盖范围，确认没有多人对话、导入副本或用 user 角色表示系统提示等歧义。例子中的年份和时区必须换成用户实际值。

```sh
python -X utf8 "<skill-dir>/scripts/metrics.py" "<work>/conversations.json" --year 2026 --timezone=+08:00
```

支持多个文件参数，每个文件是含 mapping 的会话数组。按全部分支中的可见用户消息处理。优先传可用的 IANA 时区，只有明确全年固定偏移时才传 +08:00 这样的值。不确定时跳过依赖时区的统计。输出只用于核对所给记录，无法验证记录是否完整。核对通过再复制 counts，并用用户的语言写 countBasis。遇到歧义、格式不兼容或缺失时间戳就先核实，保留可独立确认的字段。脚本不推断生图张数、在线时长或 token 用量。最晚夜间时刻只取一条，时间相同不分先后。


metrics.py 同时输出实际首末活跃日期、各有记录月份的活跃天数，以及消息 ID 齐全时去重后的本人消息数。首末活跃日期不能证明导出范围。未观察到的月份不自动填零。

### 本地词频统计

有完整记录时，先按写作提示词第 3 节筛出指定时段内本人写的自然语言。在私人工作目录准备 UTF-8 JSON 数组，每条消息一项，包含唯一消息标识 id、稳定对话标识 chat（均为字符串），以及 sentences（按句分组的二维词语数组，每个词为原始字符串）。先按语言正确分词，中文用可靠的中文分词工具。为口头禅保留原句词序，排除标点、引文和非本人材料，在句界和删去材料处另起一句。单词统计先排除中英文常见停用词、填充词与噪声。按语言和上下文补充过滤规则。所有数据仅在本地处理。运行以下命令。

```sh
python -X utf8 "<skill-dir>/scripts/words.py" "<work>/sentences.json"
```

需要扩充停用词时，在命令末尾加 `--stopwords "<work>/stopwords.txt"`，文件使用 UTF-8，每行一个词。核对高频词所在的原句，补充领域套话、其他语言虚词和错误切分，再重算。排名标明已排除停用词。没有有意义的候选时填 null。脚本按消息标识去重，统一宽度与大小写，输出前 20 个词、第一名并列数，以及最多 40 个跨对话重复的连续 2 至 6 词片段。回到原文核对口头禅，也要留意单词式表达及较长句子。不要在显示的中文原话里加入分词空格。重复材料不能直接算口头禅。分词不可靠或覆盖不足时只用无排名的关键词。不要把原始列表或内部标识放入 HTML 或聊天回复。
