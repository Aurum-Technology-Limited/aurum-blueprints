---
id: science-research.scientific-manuscript-writing
name: Scientific Manuscript Writing
description: "Turn finished research into a clear, honest paper: one message, figures in order, a full draft, calm rounds with co-authors, and the checks that matter before anyone submits it."
category: business
version: 1.0.0
tags: [science-research, scientific-manuscript-writing, researcher, student, academic-writing, research-paper, co-authors, science-writing, publishing]
author: Aurum Technology
starter_structure:
  templates:
    - metrics-log
    - meeting-notes
    - content-pipeline
  pillars:
    - name: Science & Research
      emoji: "🔬"
      description: "Doing research for a living: research questions and literature, study design and ethics, lab and field work, data and analysis, writing and peer review, grants, collaborations and a research career."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Scientific Manuscript Writing
          description: "Drafting research papers with clear structure, figures and arguments, and coordinating co-authors through revisions."
          projects:
            - name: Your paper's main message in one sentence
              description: |-
                ## Purpose
                Papers that try to say five things are remembered for none. Writing one sentence that states what you found and why it matters to your field gives you a test for every figure, paragraph and reference: if it does not support the sentence, it probably belongs elsewhere.

                ## Milestones
                1. Three versions of the sentence written in everyday words.
                2. One chosen that names the finding and not just the topic.
                3. The sentence checked against your real results, so it claims no more than they show.
                4. Two people, one in your field and one outside it, able to say it back.

                ## Notes
                "We studied soil bacteria" is a topic. "Soil bacteria recovered within two years of replanting" is a message.

                Before you start: this plan is general information to help you organise your own work. It does not replace your professional judgement, the rules of your regulator or professional body, your firm's policies, or advice from a qualified lawyer, accountant or other adviser. Where a law, code or standard applies, use the current official version for your country, and get qualified sign-off on regulated or safety-critical work.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One sentence states the finding and why it matters, and two people have repeated it back correctly."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down what you would tell a colleague in the corridor about your result"
                - "Rewrite it twice, each time naming the finding more exactly"
                - "Check every word of it against your main figure or table"
                - "Ask one person in your field and one outside it to say it back"
            - name: Three model papers taken apart
              description: |-
                ## Purpose
                Good papers are the best and cheapest writing teachers. Choosing three from your field that you enjoyed reading, and marking what each paragraph is there to do, gives you a working pattern for length, order and tone, without borrowing anybody's words.

                ## Milestones
                1. Three papers chosen for being clear, not only for being famous.
                2. The job of every paragraph noted in the margin.
                3. Paragraphs, figures and references counted for each.
                4. A one-page pattern written for your own paper.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A one-page pattern, drawn from three marked-up papers, shows the order, length and job of each part of your own paper."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Pick three papers you found easy to follow"
                - "Write the job of each paragraph in two or three words"
                - "Count paragraphs, figures and references in each"
                - "Take apart one more paper you admired @recurring(monthly:12)"
            - name: Who is an author, and in what order
              description: |-
                ## Purpose
                Arguments over names are easier to prevent than to settle. Talking early about who is doing what, which rules your field and institution use for authorship, and how the order will be decided lets people put in the work knowing where they stand.

                ## Milestones
                1. Your institution's and field's authorship rules found and shared.
                2. Each person's contribution written down, using a standard list of roles such as CRediT if it helps.
                3. A provisional author list and order agreed by everyone on it.
                4. A plan for people who helped but are not authors, such as a thank-you in the acknowledgements.

                ## Notes
                Nobody should be added as a favour, or left out because they have moved on. If you feel pressured, speak to your research integrity office or ombudsperson.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Everyone involved has agreed in writing to a provisional author list, an order and the reason for it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find the authorship rules your institution or field follows"
                - "List everyone who has helped and what each of them did"
                - "Share a provisional list and ask for corrections by a set day"
                - "Look at the author list again in case roles have changed @recurring(quarterly)"
            - name: Figures and tables laid out in story order
              description: |-
                ## Purpose
                Many readers look at the figures first, and some look at little else. Laying rough versions on a table or a slide and moving them about until they tell the story without words shows you which result leads, which is missing and which is only there because it was hard work.

                ## Milestones
                1. A rough version of every possible figure and table in one place.
                2. The order changed until a colleague can follow it without explanation.
                3. One line under each, saying what it shows.
                4. Spare figures moved to a reserve pile.

                ## Notes
                Rough sketches are fine at this stage. Polishing comes after the order is settled.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Rough figures and tables are in a fixed order, each with a one-line point, and a colleague has followed the story without help."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Print or sketch every figure and table you might use"
                - "Lay them out and write the point of each in one line"
                - "Ask a colleague to tell you the story they see"
                - "Move anything that does not support your main message to the reserve pile"
            - name: Bullet-point outline of the whole paper
              description: |-
                ## Purpose
                An outline is much cheaper to change than a draft. One line for each paragraph, in the order you plan to write them, lets your co-authors argue about the logic before anyone has grown fond of a sentence, and turns a frightening document into a list of small jobs.

                ## Milestones
                1. One bullet for every planned paragraph, each stating a point and not a topic.
                2. Figures, tables and key references placed beside the bullets that need them.
                3. Comments from co-authors on the logic, not on wording.
                4. An agreed outline saved with the date.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A dated outline has one point for every paragraph, shows where each figure goes and has been agreed by the co-authors."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write section headings and one bullet for each paragraph you expect"
                - "Turn every topic into a point with a verb in it"
                - "Put the figure or reference each bullet needs beside it"
                - "Send the outline to co-authors with two questions about the logic"
            - name: Methods section written while you still remember it
              description: |-
                ## Purpose
                Methods are the easiest part to write and the easiest to forget. Starting here gives you a first success, and writing down what was really done, including the parts that went wrong, while the notebook is open saves weeks of hunting for a temperature, a setting or a version number.

                ## Milestones
                1. Every step written in the past tense and in the order it happened.
                2. Materials, instruments, software versions and settings taken from your records, not from memory.
                3. Changes from the original plan stated openly.
                4. Someone from your field able to say what they would still need to repeat the work.

                ## Notes
                Add approval numbers and consent details now, where your study needed them.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A full methods draft has been checked against the notebook or records, and a colleague has listed what they would still need to repeat it."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Open your notebook or files and list every step in order"
                - "Write the first three steps as plain sentences today"
                - "Add versions, settings and quantities from your records"
                - "Ask a colleague what they would need to know to repeat it"
            - name: A writing slot you can really keep
              description: |-
                ## Purpose
                Papers are mostly written in ordinary weeks, not in the free month that never comes. Two short sessions at a time and place you can defend, with the next small job already chosen, keep the text fresh in your mind and take away the half hour of wondering where you were.

                ## Milestones
                1. Two weekly slots chosen to suit your energy and your duties.
                2. The slots shown as busy in your calendar, and the people around you told.
                3. A note left at the end of each session on what to do next.
                4. Three weeks of slots kept, with none longer than you could manage.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "At least five of the last six writing slots took place, and each ended with a written next step."
                cadence: rolling
              tasks:
                - "Look at last week and find two half hours you could have protected"
                - "Block them for the next month and tell the people who will notice"
                - "Sit down for the writing slot @recurring(weekly:tue,thu)"
                - "End each session by writing the first line of the next job"
            - name: Reader, article type and length limits known early
              description: |-
                ## Purpose
                Knowing whether you are writing a short report, a full article or a case study changes every section. Picking the kind of reader and two or three likely journals now, and noting their limits on words, figures and references, stops you writing nine thousand words for a space that holds three.

                ## Milestones
                1. The reader you have in mind described in one line.
                2. Two or three possible journals noted, with their article types.
                3. Limits on words, abstract, figures and references copied from their own author pages.
                4. The tightest limits used as your working target.

                ## Notes
                This is only a direction. Choosing where to send the finished paper is a separate decision for the whole team. Check that each journal is one your library trusts, or use the free Think. Check. Submit. checklist, because some journals take a fee and give no real review.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A short note names the reader, two or three possible journals and the word, figure and reference limits copied from their author pages."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write one line on who should care about this result"
                - "Look at where your ten most important references were published"
                - "Copy the limits from the author pages of two or three journals"
                - "Put the tightest limits at the top of your outline"
            - name: All your references in one free library
              description: |-
                ## Purpose
                Typing references by hand costs days at the end. A free reference manager, set up before you write, keeps every paper you cite in one place, drops citations into the text and rebuilds the list when the style changes.

                ## Milestones
                1. One reference manager chosen that your co-authors can also use.
                2. Everything you plan to cite added, with duplicates removed.
                3. Ten entries checked against the original paper for names, year, title and page numbers.
                4. A test citation and list created in your writing software.

                ## Notes
                Automatic imports are often wrong in small ways, such as capital letters or missing authors. Check as you add.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every paper you plan to cite is in one shared library, and a test document shows working citations."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask your co-authors or library which free reference manager they use"
                - "Import the papers you know you will cite"
                - "Check ten entries against the papers themselves"
                - "Tidy new references and remove duplicates @recurring(monthly:19)"
            - name: One shared folder and one live draft
              description: |-
                ## Purpose
                Files called final, final two and really final have cost many teams a good paragraph. One shared folder with a single live draft, a naming rule and a note of who is holding the pen means that nobody spends an evening editing an old copy.

                ## Milestones
                1. One folder with places for the draft, figures, data, references and old versions.
                2. A naming rule with the date first and the version clear.
                3. One live draft, with changes tracked and one person holding the pen at a time if you do not edit together online.
                4. A short log of big decisions, such as a dropped figure and why.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every co-author can open the one live draft, old versions are in a separate place and the log shows the last three decisions."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Create the folder and move every version you can find into it"
                - "Write the naming rule at the top of a short read-me file"
                - "Tell co-authors which file is live and how to make changes"
                - "Save a dated copy of the live draft in the archive @recurring(monthly:28)"
            - name: First complete rough draft of the paper
              description: |-
                ## Purpose
                A whole bad draft is worth more than a perfect introduction. Writing every section quickly from the outline, leaving gaps marked for missing facts, gets you past the hardest point, and from then on you are improving something instead of facing a blank page.

                ## Milestones
                1. Every section present, even where a paragraph is only a few rough lines.
                2. Gaps marked with one symbol you can search for.
                3. No time spent on polishing, references or formatting.
                4. The draft read once from start to finish by you alone.

                ## Notes
                Write the sections in whichever order comes easiest. Many people start with methods and results and finish with the introduction and abstract.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A complete draft exists with every section present and every gap marked, and you have read it through once."
                cadence: one-shot
                effort_hours_estimate: "20"
              tasks:
                - "Choose the easiest paragraph in the outline and write it now"
                - "Pick a symbol for gaps and use it instead of stopping to look things up"
                - "Write one section at a time from the bullets, without editing"
                - "Read the whole draft once and list the five biggest problems"
            - name: Results section told one figure at a time
              description: |-
                ## Purpose
                Results sections get lost when they describe everything in the order it was done. Taking each figure in turn, saying what you asked, what you found and how large it was, and leaving the meaning for later lets the reader build the story one solid step at a time.

                ## Milestones
                1. One or two paragraphs for each figure or table, in the agreed order.
                2. The main number for each finding in the text, with its uncertainty.
                3. Findings that did not fit your hopes reported as clearly as the rest.
                4. Explanations and comparisons with other studies kept for the discussion, unless your field combines the two.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each figure has its own paragraphs that state the question, the finding and its size, and no result shown is missing from the text."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Write one sentence for each figure that starts with what you found"
                - "Add the key number and its uncertainty to each"
                - "Move every sentence that explains why to the discussion"
                - "Check that each figure and table is mentioned in order"
            - name: Introduction that narrows to your question
              description: |-
                ## Purpose
                Readers want to know why this question, and why now, within a page or so. Moving from the wider problem to what is known, to the gap, to what you did takes four or five paragraphs in many fields, and spares them a history of the whole subject.

                ## Milestones
                1. A first sentence that an interested outsider could follow.
                2. The gap in knowledge stated in one clear sentence.
                3. Only the studies that lead to your question cited, and described fairly.
                4. A last paragraph that says what you set out to do.

                ## Notes
                Search again for work that already answers your question. It is better for you to find it than a reviewer.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A reader outside the project can underline the problem, the gap and the aim in the introduction without help."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Write the gap as one sentence before anything else"
                - "List the five studies a reader must know to understand it"
                - "Draft four paragraphs on the problem, what is known, the gap and what you did"
                - "Ask someone outside the project to underline the gap"
            - name: Discussion that answers the question first
              description: |-
                ## Purpose
                Nobody should have to wait until the last page to find out what you concluded. Opening with a plain answer to the question you asked, then how it fits with earlier work, what might explain it, its limits and what follows gives the section a spine.

                ## Milestones
                1. A first paragraph that answers the question from the introduction.
                2. The two or three most relevant earlier studies compared, including any that disagree.
                3. Other possible explanations considered openly.
                4. A closing paragraph that says what follows without promising too much.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The first paragraph of the discussion answers the question asked in the introduction, and at least one study that disagrees is discussed fairly."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Copy your question from the introduction and answer it in two sentences"
                - "List the studies that agree and those that do not"
                - "Write down two other explanations for your result"
                - "End with what a reader should do or ask next"
            - name: Study limitations written honestly
              description: |-
                ## Purpose
                Every study has weak points, and readers trust authors who name them first. Saying what each limit could do to the result, which way it might push it and what you did about it is far stronger than a line saying that more research is needed.

                ## Milestones
                1. Every weak point you know of listed privately.
                2. The three or four that could change the conclusion chosen for the paper.
                3. For each, its likely effect on the result explained.
                4. Nothing in the title or abstract that the limits contradict.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The manuscript names its three or four main limits and says how each might have changed the result."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down what you would attack if this were a rival's paper"
                - "Choose the points that could really change the conclusion"
                - "Explain the likely direction and size of each effect"
                - "Read the abstract again and tone down anything the limits contradict"
            - name: Title and abstract checked hardest of all
              description: |-
                ## Purpose
                Far more people will read the title and abstract than the paper, and many will decide from them whether to read on. Writing them last, from the finished text, with the main finding and its number included, and testing them on people who were not involved is worth a whole session.

                ## Milestones
                1. An abstract covering why, what you did, what you found and what it means, within the limit.
                2. Every number in it matched to the main text.
                3. Five titles written, and the clearest chosen by three readers.
                4. Words that people would search for included naturally.

                ## Notes
                Check whether the journal wants headings inside the abstract and whether abbreviations are allowed.
              priority: high
              deadlineOffsetDays: 75
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The abstract is within the limit, every number in it matches the text and three readers picked the title from a list of five."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write one sentence each for why, how, what you found and what it means"
                - "Check each number against the results section"
                - "Write five titles and ask three people which paper they would open"
                - "Read the abstract alone and ask whether it would mislead a hurried reader"
            - name: Figure legends a reader can follow alone
              description: |-
                ## Purpose
                Figures travel without their paper, into talks, lectures and messages. A legend that says what is shown, how many samples or people it covers, what the bars, colours and symbols mean and which test was used lets a reader understand it without turning back to the methods.

                ## Milestones
                1. A first line for each legend that states what the figure shows.
                2. Every symbol, colour, error bar and abbreviation explained.
                3. The number of samples, people or repeats given.
                4. Each figure understood by someone who has not read the paper.

                ## Notes
                Get written permission, and credit the source, before you reuse or adapt anybody else's figure. Keep the original image files, and never edit a picture in a way that changes what it shows.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A colleague who has not read the paper can explain every figure from its legend alone."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Cover the text and read one legend as a stranger would"
                - "Add what each bar, colour and symbol means"
                - "State the number of samples, people or repeats in every legend"
                - "Show each figure with its legend to a colleague and ask what it says"
            - name: Weekly log of writing time and progress
              description: |-
                ## Purpose
                Writing feels as if it is going nowhere until you can see it moving. A line a week with the time spent, what was finished and what got in the way shows which days work for you and gives you something honest to tell your supervisor or co-authors.

                ## Milestones
                1. A simple log with date, minutes, what was done and what blocked you.
                2. A weekly target based on time or small jobs, not on words alone.
                3. Eight weeks logged, including the bad ones.
                4. One change made to your slots because of what the log shows.

                ## Notes
                Start from the **Metrics log** template. Compare yourself only with your own last month.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight weeks of writing are logged with time and jobs finished, and one change has been made because of the pattern."
                cadence: rolling
              tasks:
                - "Set up the log with date, minutes, finished and blocked by"
                - "Choose a weekly target you could meet in a bad week"
                - "Fill in this week's line @recurring(weekly:fri)"
                - "Look for your two best days after a month and protect them"
            - name: Regular co-author check-in
              description: |-
                ## Purpose
                Co-authors drift when they hear nothing for two months and then get forty pages. A short, regular update on what is done, what is next and which one decision you need keeps people useful, and makes it normal for them to say that they have no time.

                ## Milestones
                1. A rhythm agreed, such as a monthly call or a written note.
                2. The same four lines used every time: done, next, blocked and one decision needed.
                3. Time zones, leave and teaching terms taken into account.
                4. Three check-ins held, with decisions noted.

                ## Notes
                Start from the **Meeting notes** template if you meet by call.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three check-ins in a row have been held or sent, each with a recorded decision or a clear statement that none was needed."
                cadence: rolling
              tasks:
                - "Ask co-authors whether they prefer a call or a written note"
                - "Write the first update in four lines"
                - "Send or hold the co-author check-in @recurring(monthly:5)"
                - "Note each decision where everybody can see it"
            - name: One round of co-author comments with one deadline
              description: |-
                ## Purpose
                Comments that arrive one at a time over six weeks contradict each other and wear you out. Sending one version to everyone, with a date, three questions and a line on what not to worry about yet, then answering the comments as a set, turns revision into a job with an end.

                ## Milestones
                1. One version sent to all co-authors on the same day, with a reply date.
                2. Three questions asked, so people know what kind of help you need.
                3. Every comment gathered in one table with your answer.
                4. Clashing comments settled with the people who made them.

                ## Notes
                Thank people for the comments you do not use, and say briefly why.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "One round of comments was gathered by the agreed date, and every comment has a recorded answer."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Choose a version and a reply date two or three weeks away"
                - "Write the three questions you most want answered"
                - "Collect all comments in one table and mark the ones that clash"
                - "Reply to everyone with a summary of what changed"
            - name: Monthly view of every paper in progress
              description: |-
                ## Purpose
                Half-finished papers multiply quietly. Seeing each one on a single page, with its stage, its next step and whose turn it is, shows which is nearly done and deserves your time this month, and which should be parked without guilt.

                ## Milestones
                1. Every paper listed with its stage, next step and who has it now.
                2. The one closest to finished marked as this month's priority.
                3. Papers with no movement for three months parked or closed on purpose.
                4. Three monthly looks completed.

                ## Notes
                Start from the **Content pipeline** template, with stages such as outline, draft, comments, final check and submitted.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every paper you are part of shows a stage, a next step and a name, updated within the last month."
                cadence: rolling
              tasks:
                - "List every paper you have promised, started or half written"
                - "Write the next step and the person holding each one"
                - "Update the stages and choose this month's priority @recurring(monthly:2)"
                - "Tell co-authors honestly about any paper you are parking"
            - name: Writing group that meets every week
              description: |-
                ## Purpose
                Writing beside other people, even in silence, makes it easier to start. A group of three to six who say what they will do, write for an hour and report back needs no teacher and no money, and it works online as well as in a library corner.

                ## Milestones
                1. Three to six people from any field who want the same hour.
                2. A simple pattern: say your goal, write, say what you did.
                3. A rule that nobody has to share text unless they want to.
                4. Six sessions held, with someone else able to start them.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six weekly sessions have been held with at least three people, and a second person can run them."
                cadence: rolling
              tasks:
                - "Message five people who are also writing something"
                - "Agree a day, a length and a place or link"
                - "Join the writing group @recurring(weekly:wed)"
                - "Ask someone else to lead the next session"
            - name: Backups of drafts, data and figures
              description: |-
                ## Purpose
                Laptops are dropped, stolen and left on trains, and a lost month of work before a deadline is hard to laugh about. Three copies in at least two places, one of them run by your institution or another approved service, with a real test that you can get a file back, takes an afternoon to arrange.

                ## Milestones
                1. Every place your draft, data, code and figures live written down.
                2. An automatic copy running to approved storage.
                3. A second copy kept somewhere separate.
                4. One file restored from the backup to prove that it works.

                ## Notes
                Personal, medical or confidential data may only be stored where your ethics approval and institution allow. Ask before you use a private cloud account or a memory stick.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Drafts, data, code and figures are copied automatically to approved storage, and a file has been restored successfully within the last three months."
                cadence: rolling
              tasks:
                - "List where your files live now and which exist only once"
                - "Ask your institution what storage is approved for your kind of data"
                - "Check that the automatic copy has run @recurring(monthly:15)"
                - "Open a file from the backup to prove that it works @recurring(quarterly)"
            - name: Cited papers checked for corrections and retractions
              description: |-
                ## Purpose
                Published work is sometimes corrected or withdrawn after you have cited it, and leaning on it without knowing is embarrassing. Checking your list now and then, above all the few studies your argument rests on, takes minutes with a free retraction database or the notices on the journal's own page.

                ## Milestones
                1. The five references your argument depends on marked.
                2. Each of those opened on the journal's own page and checked for notices.
                3. The whole list run through a retraction check.
                4. Any problem paper replaced, or cited with its status made clear.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The whole reference list has been checked for corrections and retractions within the last three months, with the date noted."
                cadence: rolling
              tasks:
                - "Mark the five references your argument could not do without"
                - "Open each one on the journal's page and look for notices"
                - "Check the full list against a retraction database @recurring(quarterly)"
                - "Note the date of the check beside the reference list"
            - name: Paragraphs that carry one idea each
              description: |-
                ## Purpose
                Most unclear papers are unclear one paragraph at a time. When the first sentence makes the point and every other sentence supports it, a hurried reader can skim the openings and still follow you. Practising on one section changes how you draft the rest.

                ## Milestones
                1. The first sentence of every paragraph in one section read aloud as a list.
                2. Paragraphs with two ideas split, and weak ones merged or cut.
                3. Each opening sentence stating a point and not just a subject.
                4. A reader able to sum up the section from the opening sentences alone.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A reader can summarise one full section correctly from the first sentence of each paragraph."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Copy the first sentence of each paragraph in one section into a list"
                - "Read the list and mark where the story jumps"
                - "Split or merge three paragraphs"
                - "Ask someone to sum up the section from the list"
            - name: Cutting a fifth of the words in a draft paper
              description: |-
                ## Purpose
                Readers have little time, and most drafts can lose a fifth without losing a fact. Spotting repeated points, padding such as "it is interesting to note that", and sentences that only announce the next one is a skill you will use in everything you write.

                ## Milestones
                1. Your own five favourite padding phrases listed.
                2. One section cut by a fifth with every fact still there.
                3. The short version compared with the long one by a colleague.
                4. The same habits applied to the rest of the draft.

                ## Notes
                Follow your team's rules on AI tools before you put unpublished text into one.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One section is a fifth shorter than before, and a colleague confirms that no fact is missing."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Count the words in one section and work out a fifth"
                - "Cross out every phrase that could go without loss"
                - "Ask the agent to list repeated points in the section, then decide each cut yourself"
                - "Give both versions to a colleague to compare"
            - name: Numbers, units and uncertainty written clearly
              description: |-
                ## Purpose
                Results with the wrong unit, six decimal places or no sign of their uncertainty make readers doubt everything around them. Your field has rules for rounding, units, sample sizes and intervals, and applying them the same way in the text, tables and abstract is quick and catches real mistakes.

                ## Milestones
                1. The conventions of your field or journal for numbers and units found.
                2. Every figure in the text given with its unit, sample size and a measure of uncertainty where needed.
                3. Rounding consistent between text, tables and figures.
                4. The wording around statistics read by someone who knows the method.

                ## Notes
                If you are unsure what a test allows you to say, ask a statistician before you write it down, not after the reviewers do.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Every number in the results has a unit, a sample size and a consistent number of decimals, and someone who knows the method has read the statistical wording."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Find the number and unit rules in a style guide for your field"
                - "Highlight every number in the results section"
                - "Fix units, decimals and sample sizes one paragraph at a time"
                - "Ask a statistician or experienced colleague to read the statistical sentences"
            - name: Paraphrasing and citing without copying
              description: |-
                ## Purpose
                Copying a sentence to change later is how honest people end up accused of plagiarism. Reading a passage, closing it, writing the idea in your own words and adding the reference straight away is safer, and it shows you quickly whether you understood it.

                ## Milestones
                1. A note-taking habit that marks copied words with quotation marks.
                2. Five passages rewritten from memory, then compared with the original.
                3. Your own earlier papers cited where you repeat yourself.
                4. Your institution's rules on plagiarism and text reuse read.

                ## Notes
                A text-matching tool can help you check, but ask which tools you may use before you upload unpublished work.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Five passages have been rewritten from memory, compared with the source and cited, and no copied sentence remains unmarked in your notes."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read your institution's page on plagiarism and reusing your own text"
                - "Choose a passage, close it and write the idea in two sentences"
                - "Compare your version with the original and fix anything too close"
                - "Search your draft for sentences that came straight from your notes"
            - name: Claims no stronger than the evidence
              description: |-
                ## Purpose
                Proves, causes and first are small words that get papers into trouble. Matching the verb to the study, such as "was linked with" for an observation, and keeping the same strength in the title, abstract and discussion, is honest and harder to attack.

                ## Milestones
                1. A personal scale of verbs from weak to strong, with an example of each.
                2. Every claim in the abstract and discussion marked and matched to its evidence.
                3. Claims to be the first checked, softened or removed.
                4. Hedging trimmed, so that no sentence says may or might twice.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Every claim in the abstract and discussion has been matched to a result or a reference, and its wording changed where it was too strong or too timid."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Underline every claim in your abstract and discussion"
                - "Write beside each one the result or reference that supports it"
                - "Change the verbs that promise more than the study can show"
                - "Remove doubled-up words such as might possibly"
            - name: Plain-language summary for non-specialists
              description: |-
                ## Purpose
                The people who took part in your study, paid for it or live with the problem may never get past the abstract. Some journals and funders ask for a short summary in plain language, and even when they do not, two hundred words on what you asked, what you found and what it does not mean will make you surer of your own point.

                ## Milestones
                1. A summary of about two hundred words with no unexplained terms.
                2. The main caution stated as plainly as the main finding.
                3. The text read by two people outside your field.
                4. A version ready to share with participants, funders or your family.

                ## Notes
                For health topics, do not suggest that readers change a treatment. Send them to their own doctor or nurse.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Two people outside your field have read the summary and can say what was found and what it does not mean."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Explain the study aloud to someone outside your field and note the words they did not know"
                - "Write two hundred words using their questions as the order"
                - "Add one sentence on what the result does not mean"
                - "Ask two readers to tell you the finding in their own words"
            - name: Deciding between one paper and two
              description: |-
                ## Purpose
                Findings rarely fall into neat papers. Splitting one study into thin slices wastes readers' time and can look like padding, while cramming two questions into one paper buries both. Deciding by the question, and moving useful detail to a supplement, keeps each paper whole.

                ## Milestones
                1. The questions your results answer listed, each in one line.
                2. Each result placed under the question it serves.
                3. A choice made between one paper, two papers or a paper with a supplement.
                4. Any overlap between papers stated openly in each of them.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A written decision assigns every result to one paper, a second paper or a supplement, with the reason, and the co-authors have agreed."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write each question your results answer on its own line"
                - "Sort your figures under those questions"
                - "Ask what a reader would lose if the work were split"
                - "Record the decision and share it with the co-authors"
            - name: Reporting guideline chosen and followed
              description: |-
                ## Purpose
                Many kinds of study have a published checklist of what readers need to know, from trials and surveys to animal work and interviews. The EQUATOR Network collects them for health research, free to use. Working through the right one while you draft is easier than finding out at the end that something was never recorded.

                ## Milestones
                1. The guideline that fits your study type found, or a note on what your field uses instead.
                2. Every item marked as done, missing or not relevant.
                3. Missing items added to the text where they belong.
                4. The completed checklist saved with the draft.

                ## Notes
                Never guess to fill an item. If something was not recorded, say so.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A completed checklist shows the page or reason for every item, and missing items have been added to the draft."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Search the EQUATOR Network site, or ask your library, for the guideline for your study type"
                - "Print the checklist and mark what is already in your draft"
                - "Add the missing items to the right sections"
                - "Save the finished checklist beside the draft"
            - name: Ethics, funding, conflict and data statements
              description: |-
                ## Purpose
                The short statements near the end carry real weight, and errors in them can delay a paper or damage trust. Collecting the approval numbers, grant numbers, competing interests and data details from every author early means that you are not chasing them on the last evening.

                ## Milestones
                1. Approval and consent details matched to the official letters.
                2. Funding sources and grant numbers confirmed by each author.
                3. A declaration of competing interests from every author, including those with none.
                4. A data and code statement that says what is shared and where, or why not.

                ## Notes
                When in doubt, disclose. Ask your ethics committee or research office about anything unusual. Ethics approval can rarely be given after the work is done, so if any is missing, ask before you write further.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The draft contains ethics, funding, competing interest and data statements, each confirmed in writing by the people they concern."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Find the approval letters and copy the numbers exactly"
                - "Email every author to ask for funding details and competing interests"
                - "Decide with the team what data and code can be shared"
                - "Check the four statements against the letters and replies"
            - name: Rules for AI tools in the manuscript
              description: |-
                ## Purpose
                Language tools can tidy a sentence and also invent a reference that does not exist. Journals generally do not accept an AI tool as an author, and many ask you to say how you used one, so agree as a team what is allowed, what must be checked by a person and what will be declared.

                ## Milestones
                1. Your institution's rules and two likely journals' policies read.
                2. A list of allowed uses, and of uses you rule out, agreed by all authors.
                3. A rule that confidential data and unpublished results stay out of tools that have not been approved.
                4. A note kept of which tool was used, for what and when.

                ## Notes
                The authors remain responsible for every word, number and reference, however it was produced.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "All authors have agreed a one-page rule on AI use, and a log is ready for the statement the journal may ask for."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read the AI policy of your institution and of two journals you may choose"
                - "Write down three uses you all accept and three you rule out"
                - "Start a short log of tool, purpose and date"
                - "Check whether the AI policies have changed @recurring(quarterly)"
            - name: Settling a disagreement between co-authors
              description: |-
                ## Purpose
                Good teams disagree about what a result means, and the paper is better for it when it is handled well. Separating facts from tastes, going back to the data, giving each view a fair hearing and knowing who decides in the end keeps a scientific argument from becoming a personal one.

                ## Milestones
                1. The disagreement written in two or three neutral sentences.
                2. Each side's evidence set out beside it.
                3. A meeting held with one person keeping to the question.
                4. The outcome recorded, including a sentence in the paper if real doubt remains.

                ## Notes
                If it is about data you do not trust, pressure or credit, stop and speak in confidence to your research integrity office.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "The disagreement, the evidence for each side and the agreed outcome are written down, and everybody involved has confirmed it."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write the disagreement so that both sides would accept the wording"
                - "Ask each person which result would change their mind"
                - "Hold one meeting with a neutral colleague in the chair"
                - "Note the outcome and change the text the same week"
            - name: Rescue plan for a draft that is stuck
              description: |-
                ## Purpose
                Every writer has a draft that has not moved for months. It is usually stuck for one plain reason: a missing analysis, an unanswered email, a paragraph you dread or a message that was never clear. Naming it, and taking one small step this week, is often enough to get it moving.

                ## Milestones
                1. The real reason for the delay named in one sentence.
                2. The paper's main message written again from scratch.
                3. The remaining work broken into jobs of under an hour.
                4. One job finished, or an honest decision to stop.

                ## Notes
                If everything feels impossible and not just this paper, talk to someone you trust, a doctor or your institution's support service.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The stuck draft has a named cause, a list of jobs under an hour and either one job finished or a recorded decision to stop."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Open the draft and write down the date you last changed it"
                - "Write one honest sentence on why it has not moved"
                - "List the remaining jobs and cut each to under an hour"
                - "Do the smallest one today"
            - name: Friendly review by two people outside the project
              description: |-
                ## Purpose
                You cannot see the gaps in a story you have lived with for a year. Two readers who were not involved, one who knows the field and one who does not, will find much of what a stranger would trip over, while it is still cheap to fix.

                ## Milestones
                1. Two readers who have agreed, with a date and a clear idea of the help you want.
                2. A clean copy with line numbers and three questions sent to them.
                3. Their comments sorted into must fix, should fix and matter of taste.
                4. A thank-you sent, with a note on what changed and an offer to return the favour.

                ## Notes
                Ask your co-authors before an unpublished draft leaves the team, and ask readers to keep it to themselves.
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Two people outside the project have commented on the full draft, and every must-fix point has been dealt with."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Ask two readers now, and agree when the draft will reach them"
                - "Write three questions, starting with where they got lost"
                - "Sort the comments into must fix, should fix and taste"
                - "Thank them and offer to read something of theirs"
            - name: Two-day writing retreat that costs nothing
              description: |-
                ## Purpose
                Some jobs, such as reordering a discussion, need a long run at them. Two days in a library, a spare room or a borrowed office, with a small goal for each session, breaks outdoors and no email, can move a paper further than a month of snatched hours.

                ## Milestones
                1. Two days agreed with work, family or housemates well in advance.
                2. One goal for each half day, the hardest on the first morning.
                3. Breaks, meals and a finishing time planned.
                4. A note written at the end on what is left.

                ## Notes
                If two days are out of reach, two mornings will do. Plan rest as firmly as writing.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Two days or four half days were spent on the paper, with the goal and the result of each session written down."
                cadence: one-shot
                effort_hours_estimate: "14"
              tasks:
                - "Choose the two days and tell everyone who might need you"
                - "Write one goal for each half day"
                - "Gather the papers, files and passwords you will need the day before"
                - "Write what is left to do before you stop"
            - name: Final consistency check and every author's approval
              description: |-
                ## Purpose
                Small mismatches, such as 48 people in the abstract and 46 in the table, make careful readers doubt the rest. One slow read for numbers, names, figures and references, by someone rested, followed by a clear yes from every author to the same version, is the last job before the paper leaves your hands.

                ## Milestones
                1. Every number in the abstract, text, tables and figures compared.
                2. Every figure, table and reference mentioned in the text and present.
                3. Names, affiliations and identifiers such as ORCID confirmed by each author.
                4. Written approval of the same dated version from every author.

                ## Notes
                Approval means a reply from each person. Silence is not a yes. Send the paper to one journal at a time. Nearly all journals forbid sending the same work to two at once.
              priority: high
              deadlineOffsetDays: 120
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One dated version has passed the checklist and every author has approved it in writing."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Make a checklist of numbers, names, figures, tables and references"
                - "Read the paper from the last section to the first against the checklist"
                - "Ask someone rested to compare the numbers in the abstract and the tables"
                - "Send the final version and ask every author for a written yes by a set date"
            - name: First paper as a student
              description: |-
                ## Purpose
                Nobody tells you the unwritten rules, so ask. A supervisor who explains how papers happen in your group, a plan with small dates, an older student to talk to and permission to write badly at first make a first paper something you learn from instead of something you dread.

                ## Milestones
                1. A talk held with your supervisor on the message, the authors, the dates and how they like to give comments.
                2. An older student or postdoc who has agreed to answer small questions.
                3. A first section sent early, even if it is rough.
                4. A plan for the paper that fits around courses, work and rest.

                ## Notes
                If you meet behaviour that is unfair or frightening, your student union, graduate office or ombudsperson can advise you in confidence.
              priority: medium
              deadlineOffsetDays: 180
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Your supervisor has seen a rough section and a full draft by the dates you agreed, and you know who the authors are."
                cadence: phased
                effort_hours_estimate: "60"
              tasks:
                - "Write five questions about how papers are written in your group"
                - "Book half an hour with your supervisor to go through them"
                - "Ask an older student to show you one of their early drafts"
                - "Send one rough section within a month and ask for two comments"
            - name: Thesis chapter turned into a paper
              description: |-
                ## Purpose
                Theses show everything you know, while papers make one point to busy readers. Starting from the message and the figures, and writing fresh instead of deleting paragraphs from a sixty-page chapter, is usually faster and gives a shorter, clearer result.

                ## Milestones
                1. The one message in the chapter that deserves a paper chosen.
                2. Your university's rules on publishing thesis work, and any embargo, checked.
                3. A new outline built from the figures, with the literature review cut to what the question needs.
                4. A draft of normal article length, with former supervisors and co-authors in agreement.

                ## Notes
                Tell the journal that the work comes from a thesis. Many accept this, but ask if you are not sure.
              priority: medium
              deadlineOffsetDays: 120
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A draft of article length has been written from a fresh outline, and the university's rules and the co-authors' agreement are on file."
                cadence: phased
                effort_hours_estimate: "30"
              tasks:
                - "Write the chapter's one message in a sentence"
                - "Check your university's rules on publishing thesis chapters"
                - "Choose the four figures that carry the message"
                - "Write a new outline without opening the chapter"
            - name: Paper written in your second language
              description: |-
                ## Purpose
                Your science does not need perfect grammar to be good, but unclear sentences can hide it. Writing short sentences first, thinking in whichever language helps, keeping a list of phrases that work and saving the language check for the end lets you spend your energy on the argument.

                ## Milestones
                1. A first draft written without stopping to fix grammar.
                2. A personal list of useful phrases from papers you admire, used as patterns and not copied.
                3. Your ten most common mistakes listed and searched for.
                4. A fluent reader asked to mark only what is unclear or wrong.

                ## Notes
                Some universities, societies and journals offer free or low-cost language help. Ask before you pay anyone, and never pay somebody to write the science for you.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A full draft has been checked for your ten most common mistakes and read by a fluent speaker for clarity."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Write one paragraph today in short sentences, in any mixture of languages"
                - "Collect ten sentence patterns from papers you enjoyed"
                - "List the mistakes people correct most often in your writing"
                - "Ask what free language help your university or society offers"
            - name: Paper written around clinics, teaching or caring
              description: |-
                ## Purpose
                Long quiet days are a luxury many researchers never have. Breaking the paper into jobs of fifteen to thirty minutes, keeping the list on your phone and matching each job to how tired you are lets it grow in lunch breaks, waiting rooms and quiet evenings.

                ## Milestones
                1. The whole paper broken into jobs of half an hour or less.
                2. Each job marked for a fresh, a normal or a tired brain.
                3. Co-authors told honestly how fast you can go.
                4. Two small jobs finished most weeks for two months.

                ## Notes
                Keep patient and participant data off personal devices, however short the job.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "At least twelve small jobs have been finished in eight weeks, and co-authors have agreed to a realistic date."
                cadence: rolling
              tasks:
                - "Break the next section into jobs of under thirty minutes"
                - "Mark each one fresh, normal or tired"
                - "Choose this week's two or three small jobs @recurring(weekly:sun)"
                - "Tell co-authors what pace is realistic for you"
            - name: Community or citizen science project written up
              description: |-
                ## Purpose
                Bird counts, river tests, patient groups and neighbourhood surveys hold findings that deserve to be read. Working with a researcher who knows the format, agreeing how volunteers will be credited and being open about how the data was gathered gives your group a fair place in the record.

                ## Milestones
                1. The question, the method and who took part written on one page.
                2. A researcher or librarian who has agreed to guide you.
                3. A group decision on authors, credit and permission to use the data.
                4. Limits of the data stated in the group's own words.

                ## Notes
                If the project involved people's health, personal details or protected sites and species, ask about ethics approval and what must stay private before you publish.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A first draft exists with an experienced guide, and the group has agreed in writing how volunteers and authors will be credited."
                cadence: phased
                effort_hours_estimate: "25"
              tasks:
                - "Write one page on what the group asked, did and found"
                - "Contact a university department or library and ask for a guide"
                - "Ask volunteers how they would like to be credited"
                - "Write down how the data was collected and checked"
            - name: Null results and old data finally written up
              description: |-
                ## Purpose
                Careful studies that found no effect can save somebody else from repeating them, and data in a drawer helps nobody. Checking that the records are still complete, that permission still holds and that the question still matters tells you within a week whether to write it up.

                ## Milestones
                1. The data, the protocol and the notes found and still readable.
                2. Approval, consent and former colleagues' agreement confirmed.
                3. A search made for what has been published since.
                4. A decision to write a short paper, share the dataset or let it go.

                ## Notes
                Say how large an effect the study could have picked up. No clear difference is not the same as no difference.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A recorded decision to write up, share or let go is based on complete records, confirmed permission and a fresh literature search."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Find the data, the protocol and the notebook in one afternoon"
                - "Write to the people who worked on it and ask where they stand"
                - "Search for studies on the question since your data was collected"
                - "Decide, and set a date for the first outline if the answer is yes"
            - name: Senior author guiding a first-time writer
              description: |-
                ## Purpose
                Rewriting a student's draft yourself is quick and teaches them little. Agreeing the outline together, commenting on one level at a time (the argument, then the paragraphs, then the words) and returning drafts within a promised time builds a writer as well as a paper.

                ## Milestones
                1. Expectations agreed on dates, authorship and how comments will come.
                2. The outline approved before any full section is written.
                3. Comments limited to one level in each round, with something good named first.
                4. Drafts returned within the time you promised.
              priority: low
              frontmatter:
                mode: service
                output_kind: knowledge
                success_criteria: "The first-time writer has taken one paper from outline to full draft, and every draft came back within the promised time."
                cadence: phased
                effort_hours_estimate: "20"
              tasks:
                - "Meet to agree dates, authorship and how you both like to work"
                - "Read the outline and ask questions instead of correcting it"
                - "Comment on the argument only in the first round"
                - "Talk through the draft together for thirty minutes @recurring(monthly:9)"
            - name: Narrative review with a clear argument
              description: |-
                ## Purpose
                Reviews that list one study after another are catalogues. Readers come back to the ones that take a position, group the evidence, explain why studies disagree and say what should happen next, while being open about how the papers were found.

                ## Milestones
                1. The question and the position you are testing written in two sentences.
                2. A record of where and how you searched, and what you left out.
                3. Studies grouped by idea in a table and not by author.
                4. Evidence against your position given a fair place.

                ## Notes
                If the aim is to find every study, use the methods of a systematic review and plan it with a librarian.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A full outline groups the studies by idea, states a position and gives the search record and the strongest evidence against it."
                cadence: phased
                effort_hours_estimate: "60"
              tasks:
                - "Write your position and the best argument against it"
                - "Note the databases, words and dates of your search"
                - "Build a table with studies in rows and ideas in columns"
                - "Repeat the search and add what is new @recurring(quarterly)"
            - name: Manuscript with twenty or more authors
              description: |-
                ## Purpose
                With a large team, the writing is half the job and the coordination is the other half. A small writing group that holds the pen, a shared table of names, roles and declarations, and one named person sending one message at a time keep a big paper from collapsing under its own email.

                ## Milestones
                1. A writing group of three to five named, with one lead.
                2. A table of authors, affiliations, contributions and declarations that people fill in themselves.
                3. Two comment rounds with dates, and a rule for people who do not reply.
                4. A publication agreement accepted in writing by every site.

                ## Notes
                Agree early how group authorship and long author lists will be shown, because journals handle them differently. No reply can mean no comments, but it never counts as approval. Every author must still say yes to the final version.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Every author has filled in the table and approved the final version, following a written agreement on rounds and dates."
                cadence: phased
                effort_hours_estimate: "40"
              tasks:
                - "Name the writing group and the person who sends all messages"
                - "Build the author table and ask people to fill in their own line"
                - "Write the rule on reply dates and get it agreed"
                - "Send every author a one-page progress note @recurring(monthly:20)"
            - name: Case report with the patient's consent
              description: |-
                ## Purpose
                One patient's story can teach other clinicians something, and it belongs to that person first. Written consent for publication, careful removal of details that could identify them and a check with your hospital or practice come before the first paragraph, because an online report cannot be called back.

                ## Milestones
                1. Written consent for publication on the right form, separate from consent to treatment.
                2. Your organisation's rules on case reports followed.
                3. Details that are not needed, such as exact dates, places and occupation, removed.
                4. A reporting checklist for case reports, such as CARE, completed.

                ## Notes
                If the patient has died or cannot consent, ask your ethics committee or legal team who may decide. Offer the patient a chance to read the report.
              priority: high
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "Signed consent for publication and your organisation's approval are on file, and a colleague has confirmed that the report contains no unnecessary identifying details."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Ask your organisation what approval a case report needs"
                - "Talk with the patient, without pressure, about what would be published and where"
                - "Remove every detail the teaching point does not need"
                - "Ask a colleague who knows the case whether the patient could be recognised"
            - name: Methods or software paper others can use
              description: |-
                ## Purpose
                Methods papers succeed when a stranger can make the thing work. That means a clear statement of when to use it and when not to, a worked example with real data, a comparison with what people do now and a plan for who answers questions next year.

                ## Milestones
                1. A worked example that runs from raw input to final result.
                2. A fair comparison with at least one existing method.
                3. Code, materials or templates stored somewhere lasting, with a licence.
                4. One outside user who has followed the instructions without help.

                ## Notes
                If the method might be patented, speak to your technology transfer office or a patent attorney before you share or publish it, because publishing first can end that chance.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Someone outside the team has reproduced the worked example from the paper and its files alone."
                cadence: phased
                effort_hours_estimate: "40"
              tasks:
                - "Write down when your method should not be used"
                - "Prepare a small example dataset that can be shared"
                - "Ask someone outside the team to follow the instructions while you stay silent"
                - "Decide who will answer questions and for how long"
---

# Scientific Manuscript Writing

Writing a paper is how a finished study becomes something other people can use, and it is a craft you can build in ordinary weeks. This area is for researchers at every stage: students on a first paper, clinicians and technicians writing outside their day job, community scientists, and senior authors guiding others. It begins with a one-sentence message, the authors, the figures and a rough draft, then takes each section in turn, the routines for time, co-authors and backups, the skills of clear and honest prose, the decisions that hold a team together, the final checks, the situations of different writers, and finally reviews, case reports and very large author lists.

What repeats is two short writing slots and a one-line log each week, a monthly update to co-authors, a monthly look at every paper in progress and a quarterly check of backups and cited papers. The Metrics log, Meeting notes and Content pipeline templates pair with the projects that name them. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
