# Approving a draft update

Scheduled runs that add or change an entry don't publish it straight away. They commit the update to the branch `draft/update`, send Alan a preview (the edition PDF, the report with source links and the draft LinkedIn post) and wait. Nothing reaches `main`, GitHub Pages, the Claude live page or Drive until Alan replies "approve".

Runs with nothing new only refresh the timestamp and publish it directly, because no entry changes. While a draft is waiting, they publish nothing.

## When Alan replies "approve"

Use this in the run's own chat, or in any chat Alan asks to publish the draft. The Drive folder ID and the Claude live page slug are kept in the scheduled task "Singapore cyber incidents daily update" (list_triggers shows its prompt).

1. Clone or open the repository and fetch both branches: `git fetch --depth 20 origin main draft/update`.
2. Check out the draft and rebase it onto main: `git checkout -B draft origin/draft/update && git rebase origin/main`. If the rebase stops on the FOOT "as at" sentence in `build/gen.py` or on the "Latest update" lines in `README.md`, keep the draft's text, then `git rebase --continue`.
3. Rebuild in `build/`: `python3 gen.py && python3 i18n.py && python3 render.py "<repo>/editions/Singapore Cyber Incidents <latest disclosure date>.pdf" && python3 live.py && python3 ticker.py`, then copy `build/live.html` to `index.html`. Keep the draft's "as at" time. Commit any changed generated files with the message "Rebuild after rebase".
4. Push to main: `git -c push.negotiate=true push origin HEAD:main`, as user.name "flowstarts2020" and user.email "flowstarts2020@users.noreply.github.com".
5. Delete the draft branch: `git push origin --delete draft/update`.
6. Update the Claude live page and save to Drive (steps 7 and 8 of daily-update-prompt.md).
7. Confirm to Alan in one line with the commit hash.

## When Alan asks for changes instead

Make them on the draft branch, rebuild, push with `git push --force-with-lease origin HEAD:draft/update`, and send a new preview.

## Why the gate exists

The tracker names real organisations. An AI can misread a source, so a person checks every change to an entry before it goes public.
