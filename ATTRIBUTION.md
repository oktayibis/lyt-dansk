> Copied from the app's source. The dictionary and the extra words it mentions are published here as [`data/dictionary.json`](data/dictionary.json) and [`data/extra_words.json`](data/extra_words.json); other paths refer to the app's source, which is not public.

# Attribution

Lyt Dansk is built on open data and a few services. This file credits them and states their licences. The app shows the same information under **Me › Profile › About, Sources & licences** (`DanishVocab/Views/AboutView.swift`), and each dictionary entry links to its Wiktionary page.

## Dictionary: Wiktionary

- **What:** about 23,000 Danish words with English meanings, inflected forms, IPA pronunciation, synonyms and antonyms (`DanishVocab/Data/dictionary.json`).
- **Authors:** [Wiktionary contributors](https://en.wiktionary.org/wiki/Wiktionary:Copyrights), Danish entries of [English Wiktionary](https://en.wiktionary.org).
- **Extracted by:** [kaikki.org](https://kaikki.org/dictionary/Danish/) with [wiktextract](https://github.com/tatuylonen/wiktextract) by Tatu Ylonen. Tatu Ylonen: *Wiktextract: Wiktionary as Machine-Readable Structured Data*, Proceedings of the 13th Conference on Language Resources and Evaluation (LREC), pp. 1317–1325, Marseille, 2022.
- **Licence:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Wiktionary text is also available under the GFDL).
- **Changes:** `scripts/import_dictionary.swift` keeps up to six meanings and the main inflected forms per entry, merges entries with the same word and part of speech, drops form-of entries, adds a frequency rank, and adds the words in `scripts/extra_words.json`.
- **Share-alike:** `dictionary.json`, including the extra words, is shared under CC BY-SA 4.0. The App Store copy of the app carries Apple's terms; the file itself is free to download from this repository without them, and About links to it.

## Word frequency: FrequencyWords and OpenSubtitles

- **What:** the Danish 50,000-word frequency list, used only to rank dictionary entries. The list itself is not included in the app.
- **Author:** [Hermit Dave, FrequencyWords](https://github.com/hermitdave/FrequencyWords) (content CC BY-SA 4.0, code MIT).
- **Underlying data:** the [OpenSubtitles 2018](https://opus.nlpl.eu/legacy/OpenSubtitles-v2018.php) corpus from [OPUS](https://opus.nlpl.eu) (P. Lison and J. Tiedemann, *OpenSubtitles2016: Extracting Large Parallel Corpora from Movie and TV Subtitles*, LREC 2016), built from subtitles on [opensubtitles.org](https://www.opensubtitles.org).
- **Licence:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Extra everyday words

- **What:** 47 words Wiktionary lacks, such as *Rejsekort*, *MitID* and *pantbon* (`scripts/extra_words.json`).
- **Author:** Lyt Dansk, written with Claude (Anthropic).
- **Licence:** CC BY-SA 4.0, as part of `dictionary.json`.

## Course, words and sentences

- **What:** the Module 1 lessons, photo cases and sound topics (`DanishVocab/Data/course_m1_*.json`, `exam_m1_cases.json`, `sounds.json`), the exam questions (`scripts/exam/`), the number drills (`numbers.json`), the 1950 pack words with their example sentences and pictures, the 360 practical sentences (`scripts/sentences/situations.json`) and one example sentence for every dictionary word (`scripts/sentences/words.json`).
- **Author:** Oktay Ibis, written with Claude (Anthropic): Claude Sonnet for the situations and the ~5,000 most frequent words, Claude Haiku for the rest.
- **Licence:** [MIT](LICENSE).
- They have not yet been fully reviewed by a native Danish speaker. Corrections are welcome as issues or pull requests.

## Pictures: Fluent Emoji

- **What:** `DanishVocab/Emoji.xcassets`, the Color pictures of the emoji the content uses, copied unchanged by `scripts/import_fluent_emoji.swift`.
- **Author:** Microsoft Corporation, [Fluent Emoji](https://github.com/microsoft/fluentui-emoji).
- **Licence:** MIT; the app shows this text under the Pictures credit:

```
MIT License

Copyright (c) Microsoft Corporation.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE
```

## Pronunciation

- **Recordings:** `DanishVocab/Audio` was generated with [ElevenLabs](https://elevenlabs.io) (voice "Søren") on a paid plan, under the [ElevenLabs terms](https://elevenlabs.io/terms-of-use).
- **Exam recordings:** the Module 1 exam questions and answers (`m1.*.mp3`) use the ElevenLabs voices "Frederik" (questions) and "Isabella" (answers), under the same terms.
- **Number drills:** `num.*.mp3` use the same four voices as the Module 1 course, recorded at speed 0.85, under the same terms.
- **Everyday sentences:** the 360 situation sentences (`cafe.01.mp3` …) use the ElevenLabs voices "Frederik", "Isabella" and "Søren K" in turn, recorded at speed 0.85, under the same terms.
- **Module 1 course:** lessons, photo cases and sound topics (`m1.u01.l1.d01.mp3`, `m1.case.01-intro.mp3`, `snd.01.w1.mp3` …) use the ElevenLabs voices "Isabella", "Susan – Warm Danish Narrator", "Frederik" and "Søren K", recorded at speed 0.80, under the same terms.
- **Device voice:** sentences without a recording are read by the Danish voice of iOS (Apple).

## App

- **Code, icon and drawings:** Oktay Ibis, written with Claude (Anthropic) in Claude Code. [MIT](LICENSE).
- SF Symbols, and the few emoji Fluent has no picture for, are drawn by iOS on the device; they are not bundled with the app.
