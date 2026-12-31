# Render a personal recap

Prepare one UTF-8 JSON object outside the skill directory. Use plain text for copy, with JSON line breaks if needed. Artwork and paths have their own formats. Aim for short headings, about seven Chinese characters or sixteen English characters per line. Adjust after checking the real layout.

## Fields in book.json

| Field | Meaning |
| --- | --- |
| `year`, `lang` | Integer calendar year and BCP 47 language tag such as `zh-CN`, `en` or `ja`. Choose the language before writing. |
| `opening`, `basis`, `summary` | One opening line, a short note on the evidence, and a shareable line for the card. The opening may appear on the card, too. |
| `sourceTitle`, `farewell` | Optional label for the evidence note and a closing line. The latter can also appear on the card. |
| `counts`, `countBasis` | Optional array in the order [active days, distinct chats, generated images]. Each value is a nonnegative integer or `null`. Include a description of scope in `countBasis` whenever any count is known. If all are unknown, omit both fields. |
| `tokens` | Optional object. Use a string `value` with the lifetime total, retaining scale and any approximation without repeating the word tokens. Include `basis` for the source and scope, and optionally `line` for a brief personal response. Omit the object if you have only annual usage, a peak or an inferred estimate. |
| `topics` | Required. See the top-three topic page below. |
| `stories` | Ordered array of story objects, usually one to four. See below. |
| `nickname` | Optional verified name the user calls GPT. Exclude the user's own handle. |
| `voice` | Required object with both `phrase` and `word`. See the words section. |
| `award` | An object with `title` for the award, `alias` for a short alternate name, `line` for a sentence or two of citation, `basis` for the reason, and `mark` for the SVG path data shared by the medal and hat. Begin with M. Center a simple shape at (0,0) within ±105 units. Keep it legible at a thick stroke width. |
| `avatar` | A character design object. See below. |
| `recipient` | Optional preferred name of the reader only. No prefix or punctuation. Omit when unknown. This is independent of `nickname`, the name for GPT. |
| `letter` | A nonempty array of body paragraphs. No heading, salutation or signature. The page inserts the localized greeting and ChatGPT signature. |
| `music` | Optional. The original instrumental is included by default. Set to false to omit both audio and its control. |

## Top three topics

Supply `topics` separately from `stories`. The renderer inserts one page between the available statistics and the first story. Review this field when migrating older books. Keep labels short and use a localized, safe `basis` describing coverage and classification. Do not include chat IDs, raw messages, or private labels.

- Complete records: set `mode` to `ranked`. Provide `total` (all distinct chats in scope, consistent with counts[1]), `excluded` (mixed, unknown and withheld chats), and `items` with every eligible field, each containing a unique `name` and positive integer `count`. Do not truncate before rendering. Counts plus excluded must equal total. The renderer selects up to three, ranks ties equally, preserves input order within ties and notes additional ties at the cutoff. Only the selected names go into HTML.
- Partial records: use `mode` = `observed` and one to three `items` with `name` only. Leave out totals and rankings. Use JSON null for `topics` only after review if no field is safe to show. The key cannot be omitted.
- Translate the topic labels too. Retain the literal `{n}` placeholder in `topicCount`, `topicTotal` and `topicTies`.

## Words and nickname

The built-in scenes follow the stories and precede the award. Leave the last story’s `next` unset or point it to the words chapter. Do not add duplicate story pages. The old `inviteName` flag has no effect.

- `voice.phrase` takes an object with `text` and `kind`. Use `recurring` for a verified catchphrase or `quote` for a short verbatim excerpt. Check the actual wording in context.
- `voice.word` takes an object with `text` and `kind`. Use `top` for the measured winner, `tied` for one of the joint winners, or `keyword` for a word supported by context alone. Include the count and scope for a measured result in `voice.basis`.
- Both keys must be present. After checking the evidence, set just the unsupported value to JSON null. If either value is known, supply `voice.basis` with a concise, safe provenance note. Use `voice.line` for a brief personal moment. Keep copy compact for phones. If both are null the scene still offers a local choice. New choices have their own labels. A new GPT nickname is independent of these choices.
- When revising older books, review the original material for both values before rendering. For other languages translate the new UI strings from the current en.json too.

## Draw an experience

Each story needs `tab` (short navigation label), `kicker` (eyebrow), `title`, `body` and `basis` (collapsible evidence). Optional fields are `accent` for a highlighted second line, `next` for the next button, `sourceTitle` for the evidence button, `wash` for a very light #rrggbb background, and `effect` for an entrance such as `sweep`, `turn` or `rise`.

The default `kind` is `art`. Supply `alt` and an `art` string containing the inner SVG fragment without a root svg element. For a two-state illustration, provide `touch` (action label), `reveal` (short response) and `after` (complete replacement fragment). A second click restores the original. Draw a common base and change the parts that tell the story. A revision might change one panel of a storyboard. A detour might reveal the stop that made the trip worthwhile.

- Use a coordinate range of −360 to 360 centered at (0,0). Keep the main subject within roughly 500×500 units. Suggested colors are cobalt #1640cc, orange #ff532a, ink #14213d and paper #fffaf0. Use 7–14 unit main strokes, a few solid areas and deliberate negative space. Adjust an accent to suit the subject.
- Supported elements are `g path rect circle ellipse polygon polyline line text`. Supported attributes include `d points x y x1 y1 x2 y2 cx cy r rx ry width height transform fill stroke stroke-width stroke-linecap stroke-linejoin stroke-dasharray stroke-dashoffset opacity stroke-opacity fill-opacity fill-rule font-size font-weight text-anchor class`. Use hex colors or `none`. Close tags and escape content as XML. Avoid external resources, links, scripts, inline styles and filters.
- A group may use one motion class, `drift`, `revolve` or `glint`. Wrap it in a separate group for positioning to avoid competing transforms.
- Use built-in `kind` values sparingly. Use `tree` for depth-first search and backtracking or `eye` for an experience specifically about looking or comparing visuals. Those two scenes need no `art`, `alt`, `after`, `reveal` or `touch`.

## Make the figure's handheld object

In `avatar`, set `coat`, `trim`, `hair` and `skin` to #rrggbb colors. Optional booleans `glasses` and `phones` add glasses and headphones. Design `prop` as an array of 1–40 solid parts. The string `pencil` is also available when a pencil genuinely fits the story.

```text
[shape, color, x, y, z, a, b, c, optional rotation around z in radians]
```

The origin is the grip. Positive x points right, y up and z toward the viewer. Aim for a top around y = 1. Choose a hex color or `coat`, `trim`, `white`, `hair`, `gold` or `black`. For `box`, use full dimensions. For `ball`, use radii. For `ring`, use ring radius, tube radius and a positive placeholder. All three dimensions must be positive. Keep numeric magnitudes below 10. This magnifying glass shows the syntax only. Choose an object that belongs to the current user.

```json
[["box","coat",0,0.14,0,0.09,0.62,0.09],["ring","gold",0,0.7,0,0.28,0.045,1]]
```

## Localize the interface

Simplified Chinese and English are built in. For other languages, including Traditional Chinese, copy `assets/en.json` to the private working directory. Keep every key and translate all values, including music, downloads, accessibility text and dialogs. Keep exactly one literal `{name}` placeholder in `salutation`. Translate `unnamed` as the natural greeting for a reader whose name is unknown. The UI key `title` supplies the part after the ChatGPT brand. Add `--locale "<work>/ui.json"` to the render command. Check word order, punctuation, combined phrases and wrapping. If the language requires different ordering, adjust the heading layout and title drawing in a working copy of the template. Use one consistent language across the interface.

## Optional local statistics

Use this only with the person's own complete conversations.json, a known time zone and the requested year. Check the schema and coverage first. Rule out mixed participants, imported duplicates and system instructions recorded under the user role. Replace the sample year and time zone.

```sh
python -X utf8 "<skill-dir>/scripts/metrics.py" "<work>/conversations.json" --year 2026 --timezone=+08:00
```

The script accepts multiple file arguments. Each file must contain an array of conversations with `mapping`. It considers visible user messages across all branches. Prefer an available IANA time zone. Use a fixed offset only when known to apply throughout the period. Skip time-dependent metrics when the zone is uncertain.

The script can measure only the supplied records. It cannot check completeness. Verify the output before copying `counts` and writing a localized `countBasis`. Investigate ambiguous fields, incompatible formats and missing timestamps. Keep only independently supported figures. The script does not infer image counts, time online or token usage. It reports at most one latest nighttime timestamp, with no claim of uniqueness in a tie.


The metrics output also gives first and last observed dates, active days by observed month, and a distinct user message count when IDs are available. Do not treat observation dates as proof of export coverage or fill unobserved months with zero.

### Local vocabulary counts

For complete records, prepare a private UTF-8 JSON array of reviewed user messages from the requested period. Each row has unique string `id`, string `chat` (stable conversation ID), and `sentences`, an array of arrays of word strings in original order. Follow section 3 of the writing prompt. Split at sentence and excluded-text boundaries. Segment with a language-appropriate tokenizer before counting. Keep original word order for catchphrases. Exclude punctuation and non-user material. The word ranking filters common Chinese and English stop words, filler and noise. Review each language for additional context-specific exclusions before ranking. Keep all data and results local. Run

```sh
python -X utf8 "<skill-dir>/scripts/words.py" "<work>/sentences.json"
```

For language-specific or domain-specific exclusions, append `--stopwords "<work>/stopwords.txt"` with one word per UTF-8 line. Inspect top candidates in context, add generic or broken tokens and recount. Label winners as content words after filtering. If nothing meaningful survives, use null. The script deduplicates by message ID and normalizes width and case. It lists up to 20 words with the size of the top tie, and 40 candidate sequences of two to six words spanning multiple chats. Check the original text for natural phrases, including single-word expressions and longer phrases the search can miss. Never join segmented Chinese with spaces in the displayed quotation. Repeated content alone does not establish a catchphrase. Without valid segmentation or sufficient coverage, use an unranked keyword. Keep raw lists and IDs out of the HTML and reply.
