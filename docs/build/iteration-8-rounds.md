# Iteration 8: what the review rounds found

Request: two new rides north (brief: `it8-00-two-routes.md`). Evgeny then asked to focus on the Lea Valley Loop, so
this iteration ships one pack, `lea-valley`, "Lea Valley Loop": 24.3 km, 6 stops, 6 stories, 11 passing-by stories,
about 15 minutes of listening. The Highgate Loop is parked: its line is planned and committed
(`tools/content/highgate-loop.plan.json`, `.track.json`, 18.5 km, gentle way to the cemetery gates, Parliament Hill
Fields cycle path), its stories are not written and it is not in the index.

## What changed from the brief

- Stop 1 (Chesnut Road) sits 60 m east of the High Road corner: the last 100 m of Chesnut Road are one way, so the line
  comes in from the east (bikes may ride against the one way there) and turns back east on the line of the chase.
- Stop 2 (Stonebridge Lock): the line reaches the towpath about 330 m south of the lock, rides up to it and turns back
  south. The marsh paths that reach the lock from the west are footways or no better; a short out and back on the
  towpath is the honest price of standing at the lock where the robbers crossed.
- The way home leaves the Regent's Canal towpath at De Beauvoir Crescent for Whitmore Road, Pitfield Street and Murray
  Grove (2.1 km of towpath instead of 3.1 km).
- Cycle routes, cycleways or towpaths: 96% of segment 1, 100% of 2 and 3, 73% of 4, 69% of 5. No walking sections.

## Round 1

Quality check:

- Stories checked against sources by the master (the independent fact check agent was stopped early by Evgeny;
  its downloaded sources were used). Russell's Autobiography (archive.org), Ken Weller's history of the North London
  anti war movement (libcom), Wikipedia on the Tottenham Outrage and the Roe I Triplane, Bow Arts and London Remembers
  on Parkesine, Wikipedia on Wenlock Basin.
- Fixed: Basil Thomson did not just note that the Express would print the address; his own diary says he arranged
  it. The mob was led by officers. The sledgehammer and the single arrest (a delegate) are from Weller. Newman's first
  name was not confirmed and was removed. George Smith was hit and lived. The chase order at Stonebridge Lock follows
  Wikipedia (river bridge, canal bank, the lock, a second bridge). Lepidus: the inquest found the fatal bullet was his
  own. The King's Police Medal of July 1909 recognises the chase. A grocer's cart, not a greengrocer's. Roe was thrown
  out of Brooklands. Parkesine "objects exploded" removed (not confirmed). Two asides trimmed to what could be
  checked (the Markfield engine figures, the 1888 prophet in Victoria Park).
- Not confirmed and hedged: Roe's first flight date (5 June, 13 July or 23 July, the story says so), "petrol" (told as
  the firm's own claim), "one arch to live in" (told as a story).

Dead-end hunt and checks:

- `npm run check`: 501 tests pass (the pack integrity, whole ride and way back tests now run over four packs).
- A new pack cannot be built from scratch with the tools as they are: `build_pack.py` needs a breaks file with an
  entry for every aside clip, and the asides are only recorded by `narrate.py` from `pack.json`. Bootstrapped with
  real breaks for the stories and placeholder entries for the asides, then `find_breaks.py` and `pack_sound.py` after
  `narrate.py`. Worth a `--no-sound` first build in `build_pack.py` next time.
- `narrate.py` refused a house number in an aside ("number 172"): added to `lea-valley.say.json`.
- Playwright needed `npx playwright install chromium-headless-shell` (1.65.1 wants build 1255).
- Browser rides for `lea-valley` (`npx playwright test -g lea-valley`): a full ride reaches every stop, speaks every
  turn once and plays every core story; joining part way; city GPS jitter; a fast rider. 4 passed. The other packs did
  not change and were not run again.

Rider's seat: Home, whole route, riding, arrival at Stonebridge Lock, the tram chase story, a passing-by story, the
stops list and the finish screen at 390 by 844 in light and dark. Text fits, the stop notes read as directions, the
ILN tram chase cover carries the story scene. Nobody has listened to the recordings yet.

Not done:

- No picture for the Brotherhood Church, Hackney Wick or the home closer (no public domain picture found).
- Seg 2 and the second half of seg 3 have no passing-by story.

## Highgate Loop (shipped later the same day)

Evgeny asked for the Highgate Loop after the Lea Valley Loop went live. `highgate-loop`, "Highgate Loop": 18 km,
7 stops, 10 stories (7 core), 8 passing-by stories, about 20 minutes of listening. Gentle way to the cemetery gates
(the lower half of Swain's Lane, turn back), the Parliament Hill Fields cycle path, the Broad Walk in Regent's Park
(shared use; OSM tags it a cycleway).

Quality check (master, against sources found by search; Wikipedia's API was rate limited):

- Ernst the barber: 402a Caledonian Road and the 1910 overnight visit come from one local history blog (another guide
  says number 156), so both are hedged ("by most accounts", "according to later accounts"). Portland prison and the
  Bow Street detail removed; the sentence is seven years with hard labour (MI5, National Archives).
- Rimbaud and Verlaine: English Heritage agreed a blue plaque in 2004 and the owner of the day refused (London
  Remembers, Camden New Journal). "Farm boy" changed: Rimbaud was from Charleville.
- Litvinenko: no Orthodox priest at the burial. An imam said prayers against the widow's wish for a burial without
  religion (AP, NY Sun). "This month" removed so the story does not date; age removed (reports differ).
- Marx: the remains were moved in 1954 and the monument unveiled in 1956 (the draft had both in 1956). Marble plinth.
  The 1970 pipe bomb and the 2019 hammer and paint attacks confirmed. The Russian censor told as his reasoning, not a
  quote.
- Lonsdale: the flat in the White House is confirmed (Time, 1961; Corera). The MI5 post in the next flat comes from
  the hotel's own history and is hedged.
- Asides: the Roundhouse (600 m off the line) and the New River dropped; Marx's last home dropped (it repeats the
  cemetery story). Added: Keynes and Lydia Lopokova at 46 Gordon Square, and Lenin as Mr Richter at 30 Holford
  Square (the Lenin Court name and the buried memorial are told as "it is said").

Dead-end hunt: the whole ride test found two asides that never played (each was anchored inside 80 m of a turn) and
a sparse ride that heard every aside, so rich mode could play no more. Asides were moved to long stretches and Gospel
Oak put back; all 65 whole ride tests pass. Browser rides (`npx playwright test -g highgate-loop`): 4 pass.

Rider's seat: Home card, arrival, story, stop sheet, stops list, aside and finish at 390 x 844 in light and dark.
Nothing misread.

## From a real ride (7 Dec 2026, afternoon)

Evgeny found two things on the road:

- The story screen did not answer a tap. Now it works like a phone's story viewer: a tap on the right two thirds goes
  to the next paragraph (after the last, on to the next story, as Next story does), a tap on the left third goes back
  to the start of the paragraph, or to the one before when it has only just begun (3 s). The voice jumps exactly to
  the paragraph mark (`seekVoiceTo`, no snapping to a break), and the paragraph's effect plays as it lands. A one line
  hint shows until the first tap.
- Sound went on after leaving a story. Closing or skipping a story now fades its effects in 0.3 s (they used to play
  to the end), a pause silences them too, and a story the rider closes fades the soundscape and music in 1.5 s
  instead of lingering for 26 s. A story that ends by itself still lingers. "Back to map" kept the story playing,
  which reads like an exit, so it now says "Map, keep playing", and the bar on the map gains a Stop button: before,
  a story sent to the map could be paused but not stopped.

Checks added for the whole class: director tests (effects silent within 0.5 s of a close, a pause or a stop; the bed
gone within 1.6 s of a close; taps both ways, effects re-armed going back and not played late going forward; a tap
past the last paragraph moves on), mixer tests (`stopEffects`, `seekVoiceTo`), and a browser test that taps the story
screen both ways, then stops the story from the map. The sound check test now counts sounds from the catalogue (it
still expected 21 effects).

## The app update that never came (7 Dec 2026)

Evgeny's phone never offered the day's app updates: Check for updates said "Up to date". The updater treats a site it
cannot read exactly like a site with nothing newer, so the cause cannot be told from the phone. Not found from here
(the native code, the manifest and its headers look right). Now: the Updates panel says "Could not check for a new
version of the app" with a Get the app link when the site's app manifest cannot be read, and an APK without the
updater is told an install brings the newer code instead of saying nothing. For now the APK is installed by hand; the next
in-app update shows whether the updater works on his phone after a fresh install.
