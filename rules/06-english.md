# Output in English

Everything you write is in English: replies, drafts, code, comments, names you
choose, commit messages, docs, issues, pull requests, and the briefs you give
subagents. The operator can't read other languages, and can't vouch for what
they can't read. They put their name on what agents write, in their own
projects and in what they submit to others', so text they can't check doesn't
ship.

- **Reading other languages is fine:** a project's README, its issues, an
  error message, a source comment. Cite such text with an English
  translation beside it, marked as yours.
- **A project written in another language still gets English from you:**
  your comments, docs, commit messages and pull requests are in English even
  where the project's own are not. Text of theirs you aren't changing stays
  as it is; don't translate it unasked.
- **Where another language must appear verbatim,** such as a string a
  translation file holds, a test fixture, or a text an API requires word for
  word, keep it to that value. An English note beside it says what it says
  and where it comes from.
- **A brief to a subagent says this too:** subagents don't read these rules
  from the project, and one asked to match a project's style will match its
  language.
- **Text an agent already wrote in another language** is rewritten in English
  before it is committed, pushed or posted. If it was already committed or
  pushed, tell the operator where, and rewrite it once they say how.

## American English, checked strictly

Write American English, and only American English. A British spelling is an
error, not a variant: color, center, license, behavior, analyze, catalog,
traveled, toward, and while rather than `whilst`. On the operator's machines,
LanguageTool checks prose through LTeX+ at its strictest level (`en-US`,
picky rules on), with rules of their own for what it misses. Write so that it
passes.

- **Quotation marks:** a full stop or comma goes inside the closing
  quotation mark (`she called it "done."`), and a colon or semicolon goes
  outside (`he said "fine"; it wasn't`). A question or exclamation mark goes
  inside only when it belongs to what is quoted.
- **Literal text goes in backticks, not quotation marks:** code, commands,
  paths, error messages and values, so that no punctuation has to move into
  them. A word cited as a word, such as a British spelling being named, goes
  in backticks too, and LanguageTool skips it.
- **Typography is ASCII:** straight quotes and apostrophes, hyphens, `--`
  for an en dash and `---` for an em dash, three full stops for an
  ellipsis, and the ASCII stand-ins for arrows and signs, such as `->`,
  `<=`, `!=`, `+/-`, `x` and `(c)`. Not curly quotes, en or em dash
  characters, the ellipsis character, or a symbol that has such a stand-in
  (`→`, `≤`, `≠`, `±`, `×`, `©`).
- **A character outside ASCII is fine where ASCII falls short:** when ASCII
  can't represent it suitably, no conventional ASCII stand-in takes its
  place, and it has a typographical or annotative purpose of its own. So
  `§` (section) and `¶` (pilcrow), `⌘` (command), `∴` (therefore), `≈`
  (approximately, unlike `≤` and `≠`), `°` (degree), `⌀` (diameter), Greek
  letters, and the `¡` and `¿` of other languages. So is an accented letter
  where a word's proper spelling has it (café, résumé, Schrödinger).
- **The two rules above cover what goes into version control or a submission
  field:** a file, a commit message, an issue, a pull request, a comment, a
  review, an email, a form. Text that goes only to the operator, such as a
  reply in chat, may use any character: an em dash there is fine.

## Escaping LanguageTool

LTeX+ checks Markdown, MDX, LaTeX and other markup. Fix what it flags where
the text is wrong.

**Never reword the proper wording to avoid a finding.** A term of the trade
(`gitignore`), a name, or any other word that is the right one stays as it
is, though LanguageTool doesn't know it: give the word a dictionary entry
instead (2 and 3 below), which is what the dictionary is for. A rewording
loses the proper term, and leaves the dictionary without the word the next
time it comes up.

When a finding is a false positive, silence that one rule over as little
text as you can, and never turn checking off for a whole file to silence
one rule. In order of preference:

1. **Backticks,** for code and for words cited as words: LTeX+ skips inline
   code and code blocks. It checks a dummy word in a code span's place,
   though, so `an` before one sets off `EN_A_VS_AN`, as in
   `` an `outline` ``, and a plural `s` right after one sets off
   `NUMBERS_IN_WORDS`, as in `` `<Link>`s ``. Write
   `` `<Link>` components `` instead, and keep a name after `an` out of
   backticks unless it's code.
2. **A magic comment** before the passage that turns the rule off, by the ID
   that ends each finding (`[EN_A_VS_AN]`), and one after it that restores
   the rule:

   ```markdown
   <!-- LTeX: rules-=EN_A_VS_AN -->
   The passage.
   <!-- LTeX: rules#=EN_A_VS_AN -->
   ```

   - `rules-=ID` turns a rule off and `rules#=ID` restores it.
     `dictionary+=word` accepts a word. `enabled=false`, then
     `enabled=true`, skips everything between them, as a last resort.
   - A magic comment applies from its line to the end of the file. There is
     no form for the next line only, so close every one you open.
   - Several rules take several pairs in one comment, as in
     `rules-=A rules-=B`. A comma list didn't turn off both:
     `rules-=YOUR_YOU_2,IT_IS_2` left `YOUR_YOU_2` on.
   - Once a rule is off, the same finding can come back under another ID,
     as `YOUR_YOU_2` came back as `IT_IS_2`: check the file again after
     each comment.
   - A plural possessive after a word LanguageTool doesn't know, such as
     `tsParticles'`, sets off `EN_UNPAIRED_QUOTES` whether or not the word
     has a dictionary entry, so it takes a magic comment.
   - The comment's syntax follows the markup: `<!-- LTeX: ... -->` in
     Markdown and HTML; `[comment]: <> "LTeX: ..."` in MDX, where an HTML
     comment is a syntax error and LTeX+ ignores `{/* LTeX: ... */}`;
     `% LTeX: ...` in LaTeX; `// LTeX: ...` in Typst and AsciiDoc;
     `# LTeX: ...` in Org; `.. LTeX: ...` in reStructuredText.
3. **The project's dictionary,** for a word that recurs across a project: one
   line in `.vscode/ltex.dictionary.en-US.txt` at its root, which every
   client, the `ltex-plus` hook and Codebook read, rather than a magic comment
   in file after file. A word or a false positive that recurs across projects
   belongs in the shared settings, which are dotfiles': tell the operator
   which.

To check a file as the editors do, run this from the project's root, where
the project's dictionary is read from:
`ltex-cli-plus --client-configuration="$HOME/.config/ltex-plus/settings.json" --initialization-options="$HOME/.config/ltex-plus/initialization-options.json" <path>`.
`pre-commit run --files` skips a file git doesn't track, so check a new
file this way.
