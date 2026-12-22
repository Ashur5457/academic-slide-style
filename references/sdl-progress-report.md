# SDL and lab-automation progress reports / SDL 與實驗自動化進度報告

Read this when the deck reports progress on a self-driving lab, a robot arm or other lab automation. The look stays the same; this file is about how to tell the story.

報告自動化實驗室（SDL）、機器手臂或其他實驗自動化的進度時先讀這份。外觀不變，這裡只談怎麼講。

## Story order / 講述順序

1. **Whole process first.** One page with every step, and red frames on the steps this report covers.
2. **Timeline.** Phases with dates; mark the results that have a video later.
3. **For each robot task:** which real step it stands for → what failed (footage) → why (simulation) → what changed → what worked (footage).
4. **Next steps**, one page per step: the problem, the idea, what a paper offers and what we must add ourselves.
5. **Questions for an expert**, when there is someone to ask.
6. References, then hidden backup pages.

每個手臂動作的順序：對應真實流程的哪一步 → 失敗（實拍）→ 原因（模擬）→ 改法 → 成功（實拍）。整份的順序：整體流程 → 時間軸 → 各動作 → 未來工作 → 想請教的問題 → 參考文獻 → 隱藏備用頁。

## Simulation videos / 用模擬影片說明想法

Use a short MuJoCo (or similar) simulation whenever an idea is hard to see in words or in the footage: why a motion fails, what a new fixture changes, what the next step would look like. Put the explanation inside the video, so it can be followed without the speaker.

想法很難用文字或實拍說清楚時，就做一段 MuJoCo 模擬影片，例如動作為什麼失敗、新治具有什麼差別、下一步會怎麼做。說明文字直接放進影片裡，沒有講者也看得懂。

- **One question per video.** Compare two versions side by side with the same camera, and change one thing only.
- **Text in the video:** a title bar per panel, one line that changes with the step ("Open the gripper"), one result line (red for a problem, burgundy for fine), and a footnote. Short English is fine in a Chinese deck.
- **Footnote is required:** say it is a simulation, and what is exaggerated, simplified or not run. If a model or a camera program was not really run, say so.
- **Take sizes and motions from measurements** and the real robot program. List the ones that were guessed.
- `scripts/sim_video.py` (`Panel`, `compose`) adds this text to rendered frames and writes the MP4 and its poster. Look at a few frames before placing the video.

一支影片只回答一個問題；並排比較時視角相同、只改一個條件。影片下方一定要註明是模擬，以及哪些地方放大、簡化或沒有真的執行。

## Real footage / 實拍影片

- Show the failure as well as the success. Freeze the moment that matters and frame it.
- Put the speed on the page (x1, x3) and say whether two videos are the same run or different runs.
- If the practice setup differs from the real process, compare them on the page: liquid, container, amount.

失敗和成功都要放，關鍵瞬間用停格加紅框。標出播放速度，並說明兩支影片是不是同一次拍的。練習條件和真實流程不同時，要在頁面上對照。

## What is known and what is not / 已知與推測

- Mark every number as measured, calculated, from a datasheet or guessed (推測). Mark ideas not yet run on the robot as untested (還沒實測).
- Take dates and results from the test logs. If the presenter remembers it differently, use the presenter's version and tell them what the log says.
- When citing a paper, state what it measured, not what we hope it does.

數字要分清楚是實測、計算、型錄還是推測，還沒上機的做法標明「還沒實測」。日期和結果查測試日誌；和報告人記得的不同時，以報告人的說法為準，並告訴他日誌怎麼寫。

## Questions for an expert / 想請教的問題

Use a table: the options with their key numbers, or topic, our current idea (untested) and the question. Frame the questions in red. Ask things the person can answer from experience: a brand, a material, a mounting position. Leave out what we can check ourselves.

用表格列出選項和關鍵數字，或「主題、我目前的想法、想請教的問題」，問題用紅框標出。只問對方憑經驗能回答的事，自己查得到的不要問。

## Leave out / 不要放

- What the audience already knows, such as why the real process uses a certain container.
- Lessons from a task that already works and has been reported.
- Schedules and "please confirm" pages, unless asked for.
- An idea that a simpler fix makes unnecessary for now: move it to a hidden backup page.

不放：觀眾本來就知道的背景、已經成功並報告過的教訓、沒被要求的時程或「請確認」頁。暫時用不到的想法移到隱藏備用頁。

## Before handing over / 交付前

- The presenter may have edited the file in PowerPoint. Compare their saved copy with yours and keep their changes before replacing it.
- Lab photos, unpublished data and internal documents belong in the deck only, never in this skill's repository.

報告人可能自己在 PowerPoint 改過檔案，換新版前先比對並保留他的修改。實驗室照片、未發表數據和內部文件只放在簡報裡，不要放進這個 skill 的 repo。
