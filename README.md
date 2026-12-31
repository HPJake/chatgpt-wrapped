<a id="top"></a>

# ChatGPT Wrapped · ChatGPT 年度回顾

[中文](#中文)　·　[English](#english)　·　[下载 ZIP / Download ZIP](https://github.com/HPJake/chatgpt-wrapped/archive/refs/heads/main.zip)

<p align="center">
  <img src="assets/dawn.png" width="49%" alt="海边日出 · Sunrise by the sea">
  <img src="assets/evening.png" width="49%" alt="星空下的海岸 · The coast at night">
</p>

## 中文

**这一年，你对 ChatGPT 说得最多的那句话是什么？**

ChatGPT Wrapped 是一个社区制作的 Codex Skill。它从你允许使用的对话、记忆和作品中挑出几个值得记住的瞬间，做成一份可以离线打开的互动 HTML。你可以翻到自己的口头禅，转一转专属的 3D 小人，最后在烟花下读一封写给你的信。

### 快速开始

需要支持 Skills 的 Codex 和 Python 3.9 或以上版本。渲染脚本只用 Python 标准库。打开成品只需要现代浏览器。

**直接让 Codex 安装**。把下面这句话发给 Codex。

```text
请用 $skill-installer 从 https://github.com/HPJake/chatgpt-wrapped 安装 Skill。SKILL.md 在仓库根目录，使用 --path . --name chatgpt-wrapped。
```

也可以在终端用 Git 安装。以下命令适用于默认安装目录下的首次安装，PowerShell、macOS 和 Linux 均可使用。如果设置过 `CODEX_HOME`，请将目标改为该目录下的 `skills/chatgpt-wrapped`。

```sh
git clone https://github.com/HPJake/chatgpt-wrapped.git "$HOME/.codex/skills/chatgpt-wrapped"
```

**开一个新对话**，发出下面的请求。可以把“今年”改成具体年份，也可以指定语言、时区和不想提起的事。

```text
$chatgpt-wrapped 帮我做今年的 ChatGPT 年度回顾。用简体中文，先从你能看到的记忆和对话开始。
找找我的口头禅和最常用的词。写信时，挑一件我自己可能已经忘了的小事。最后给我一份离线 HTML。
```

### 你会看到什么

| 章节 | 内容 |
| --- | --- |
| 相遇 | 有记录支持时，揭晓活跃天数、聊天次数、生成图片数。累计 Token 用量单独成页。 |
| 这一年的故事 | 从你改过的句子、走过的弯路或做成的作品中选材，按个人经历绘制互动插图。 |
| 你的用词和我的花名 | 口头禅和常用词放在同一页。下一页揭晓你给 GPT 的花名。没找到时，会留下一句“或许明年，你会给我取一个。” |
| 个人画像 | 先颁发专属勋章，再请出可以拖动旋转的 3D 小人。 |
| 来信与告别 | 在烟花下读信，听配乐《还有你啊》，最后收下一张竖版总结卡。 |

每页的下载按钮会把背景、文字和插画一起保存为 PNG。最后一页还可以单独下载总结卡。音乐和动画可以分别关闭。

### 需要提供哪些数据

- **只有记忆或零散对话也可以做。** Skill 只能使用本次环境中可见且你授权的材料。记忆不足时，可以补充一段真实经历。只有一句原话时会如实标注，资料不足以排名时会选一个有依据的关键词。
- **想看统计时**，可以提供覆盖指定时段的个人 `conversations.json` 和时区，并说明资料范围。口头禅看不同对话中的重复表达，最常用词看分词后的实际次数。图片记录不完整时，未知数量不会填成零。
- **累计 Token 数是可选项。** 如果个人主页有显示，可以按原样提供数值、单位和所属产品。累计用量不会算作年度用量。
- **交付时**，聊天回复中会分列已知和未知资料。网页里不会出现这两份清单。

> **分享前请注意**　离线 HTML 内含你的个人故事和整封信。建议只分享检查过的总结卡。原始聊天、`book.json` 和生成的网页请放在仓库之外。离线指生成后的浏览方式，制作时模型能接触哪些资料取决于你的运行环境和授权。

[中文写作提示词](references/writing.md) · [数据格式与本地渲染](references/format.md) · [Skill 入口](SKILL.md) · [返回顶部](#top)

---

## English

**What did you find yourself saying to ChatGPT again and again this year?**

ChatGPT Wrapped is a community-built Codex skill. It turns memories, conversations, and work you choose to share into a single interactive HTML file. Revisit a project you kept coming back to, spin a little 3D figure made for you, and read a personal letter under fireworks.

### Quick start

To create a recap, use Codex with skills enabled and Python 3.9 or later. The renderer uses the Python standard library. Anyone with a modern browser can open the finished file offline.

**Ask Codex to install the skill** by sending this message.

```text
Use $skill-installer to install https://github.com/HPJake/chatgpt-wrapped. SKILL.md is at the repository root. Use --path . --name chatgpt-wrapped.
```

Alternatively, run this Git command for a first installation in PowerShell, macOS, or Linux. If you use a custom `CODEX_HOME`, clone into its `skills/chatgpt-wrapped` directory.

```sh
git clone https://github.com/HPJake/chatgpt-wrapped.git "$HOME/.codex/skills/chatgpt-wrapped"
```

**Start a new conversation** and try the prompt below. You can specify a year, language, time zone, and topics to leave out.

```text
$chatgpt-wrapped Create my year in review in English using the memories and conversations you can access.
Look for my catchphrase and most-used word. In the letter, bring back one small moment I might have forgotten.
Give me a single offline HTML file.
```

### Inside the recap

| Chapter | What you’ll find |
| --- | --- |
| Time together | Active days, chats, and generated images when the records support them. A verified lifetime token total gets its own page. |
| Stories | Personal illustrations and interactions based on things you wrote, revised, learned, or built. |
| Your words and GPT’s nickname | A phrase and a word share one page. The next reveals your nickname for GPT or invites you to give it one next year. |
| Your portrait | A personal medal, followed by a 3D character you can drag to rotate. |
| Letter and farewell | Fireworks, a private letter, the original instrumental track *还有你啊*, and a portrait-format keepsake card. |

Download any page as a PNG with its text, background, and artwork. The final page also offers a separate share card. Music and animation have independent controls.

### What to provide

- **Memories or a few conversations are enough to start.** The skill only uses material available to the current session that you authorize. If needed, share one moment you remember. A single quote is labeled as such. When a ranking cannot be established, the recap can highlight a meaningful keyword.
- **For statistics**, provide your personal `conversations.json` for the requested period, its coverage, and your time zone. Catchphrases are checked across conversations. Word rankings require actual counts from segmented text. Missing image records are never counted as zero.
- **Lifetime token usage is optional.** If your profile shows a total, you can provide the displayed number, unit, and product. Lifetime usage is kept separate from annual activity.
- **On delivery**, the chat reply lists what is known and what remains unknown. These lists stay out of the HTML.

> **Before sharing**　The complete HTML contains personal stories and the full letter. Review the share card before posting it. Keep chat exports, `book.json`, and generated recaps outside the repository. Offline viewing applies to the finished file. Model access during creation depends on your environment and permissions.

[English writing prompt](references/writing.en.md) · [Data format and local rendering](references/format.en.md) · [Skill entry point](SKILL.md) · [Back to top](#top)

---

**开发者 / Developers** · [HTML renderer](scripts/render.py) · [Activity metrics](scripts/metrics.py) · [Word counts](scripts/words.py) · [Three.js license](assets/THREE-LICENSE.txt)

独立社区项目，与 OpenAI 官方年度回顾无关。<br>
An independent community project, unaffiliated with OpenAI.
