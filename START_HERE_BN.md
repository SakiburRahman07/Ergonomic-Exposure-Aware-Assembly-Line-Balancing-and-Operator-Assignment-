# শুরু করার গাইড (Antigravity + Gemini 3.8 Flash + Google Colab MCP)

এই ফোল্ডারটি আপনার **IEOM Bangladesh 2026 (Paper 1)** রিসার্চের জন্য একটি সম্পূর্ণ অটোমেটেড **Google Antigravity** ওয়ার্কস্পেস। এতে আপনার আগের সব ফাইল (`PROPOSAL_LOCKED.md`, `PROPOSAL_AMENDED_v3.md`, `IMPLEMENTATION_LOG.md`, `METHODOLOGY_NOTES.md`, `src/`, `stage0/`, `stage2/`, `tests/`) সংরক্ষিত আছে এবং নতুন করে Antigravity-এর ২০২৬ স্ট্যান্ডার্ড অনুযায়ী `AGENTS.md`, `GEMINI.md`, `.agents/rules/`, `.agents/skills/`, `.agents/agents/`, `.agents/mcp_config.json`, `config/`, `state/` ও `colab/` যুক্ত করা হয়েছে।

## ধাপ ১: ডেটা Google Drive-এ আপলোড করুন
1. আপনার Google Drive-এ একটি ফোল্ডার তৈরি করুন: `MyDrive/IEOM_2026_HA4M/`
2. তার ভেতরে আপনার **217টি `.npz` স্কেলেটন ফাইলের `data/` ফোল্ডারটি** আপলোড করুন (`MyDrive/IEOM_2026_HA4M/data/`)।
3. (ঐচ্ছিক) আপনি যদি সরাসরি শেয়ার লিংক ব্যবহার করতে চান, তবে `data/` ফোল্ডারটির Google Drive লিংক কপি করে রাখুন।

## ধাপ ২: Google Drive লিংক/পাথ সেট করুন
`config/drive_data.yaml` ফাইলটি খুলুন এবং আপনার Drive পাথ বা শেয়ার লিংক বসিয়ে সেভ করুন:
```yaml
google_drive:
  drive_mount_path: "/content/drive/MyDrive/IEOM_2026_HA4M/data"
  drive_folder_url: "আপনার_গুগল_ড্রাইভ_লিংক_এখানে_দিন"
  drive_output_dir: "/content/drive/MyDrive/IEOM_2026_HA4M/outputs"
```

## ধাপ ৩: Gate G8' ক্যালিব্রেশন সিদ্ধান্ত যাচাই করুন
`config/decisions.yaml` ফাইলে আপনার অনুমোদিত `A1 (1,000 crews x 10 reps)`, `A2 (40% held-out, seed 0)` এবং `METHODOLOGY_NOTES.md §7`-এর ক্যামেরা-নির্দিষ্ট ক্যালিব্রেশন (`alpha_c = 9.65° / 24.35°`, `±5°` সেন্সিটিভিটিসহ) আগে থেকেই সেট করা আছে। আপনি চাইলে শুরু করার আগে এটি দেখে নিতে পারেন।

## ধাপ ৪: Google Antigravity-তে সেটিংস চালু করুন
1. এই সম্পূর্ণ ফোল্ডারটি **Google Antigravity IDE / App**-এ ওপেন করুন।
2. **Model** হিসেবে **Gemini 3.8 Flash** সিলেক্ট করুন।
3. **Colab MCP** সংযুক্ত আছে কিনা নিশ্চিত করুন (`/mcp` কমান্ড দিয়ে দেখুন; `.agents/mcp_config.json`-এও `colab-proxy-mcp` কনফিগ দেওয়া আছে)।
4. নিরবচ্ছিন্ন অটোমেশনের জন্য Antigravity Settings-এ:
   - **Terminal Execution Policy** -> **Turbo** (অথবা Auto) সেট করুন।
   - **Review Policy** -> **Agent Decides / Auto** সেট করুন।
5. ব্রাউজারে একটি খালি **Google Colab** নোটবুক খুলে রাখুন (অফিশিয়াল `colab-proxy-mcp` এর সাথে কানেক্ট হওয়ার জন্য)।

## ধাপ ৫: অটোনোমাস রিসার্চ শুরু করুন (একটি মাত্র কমান্ড!)
Antigravity চ্যাটে নিচের কমান্ডটি দিন:
```text
/run-autonomous-research
```
অথবা লিখুন:
```text
Read AGENTS.md, config/drive_data.yaml, config/decisions.yaml, and state/RESEARCH_STATE.json, then run /run-autonomous-research continuously on Google Colab via Colab MCP until overall_status is COMPLETED.
```

## এটি কীভাবে কাজ করবে?
- **বিরতিহীন লুপ**: প্রতিটি ধাপ (`S1` থেকে `S7`) শেষ হলে `state/RESEARCH_STATE.json` ও `state/PROGRESS.md` আপডেট করে নিজে থেকেই পরের ধাপে চলে যাবে।
- **ক্র্যাশ ও ডিসকানেক্ট প্রুফ**: Colab ডিসকানেক্ট হলে বা Antigravity-তে context compaction হলে, এটি `state/RESEARCH_STATE.json` ও Google Drive-এর চেকপয়েন্ট (`outputs/stage5_simpy/checkpoints/`) থেকে ঠিক যেখান থেকে থেমেছিল সেখান থেকেই আবার শুরু করবে।
- **কঠোর সায়েন্টিফিক গার্ডরেল**: কোনো নম্বর বানাবে না, train/held-out ডেটা লিক করবে না, এবং `G4'`, `G5'`, `G6'`, `G7'` গেটগুলো ভেরিফাই না করে পরের ধাপে যাবে না।
