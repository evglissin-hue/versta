# Iteration 8: two new rides north, "Highgate Loop" and "Lea Valley Loop"

Request (Evgeny, 7 Dec 2026): a couple of new bike routes from home for Versta, then build them. He chose both
suggestions: a north loop to Highgate and a north-east loop up the Lea Valley. For Highgate he asked for a gentler way
up than the Swain's Lane climb. Standing wishes from earlier rides: mostly bike lanes, open to the sun, in directions
the other rides do not go, 1.5 to 2 hours of riding; quality, not quantity; small deviations from the line are fine
for core stops so the subject can be seen; core stories can be a little longer.

Update the same day: Evgeny asked to focus on the Lea Valley Loop. It ships in this iteration; the Highgate Loop is
parked with its line planned (see `iteration-8-rounds.md`).

Read first: `CLAUDE.md`, `docs/adding-a-route.md`, and for the content shape and voice
`tools/content/chelsea-loop.route.json`, `tools/content/royal-docks.route.json` and their `.asides.json`.

## Master decisions

- Two packs, both bicycling, both end at Wenlock Basin (home), like the others. Stop 0 is the first stop on the way
  out; stop ids and pack ids as below.
- Do not retell what the other packs tell. Already told: Lenin at Holford Square and in the Reading Room, the Iskra
  room at the Marx Memorial Library (Chelsea Loop); the 1907 congress delegates at Tower House, the Okhrana agent and
  the Fels loan (Thames Loop, Whitechapel); the Chelsea Loop's home closer also mentions the 1907 congress; Sidney
  Street and Peter the Painter, Jacob Peters (Royal Docks); Blunt's confession and the fourth man, Philby's flight
  from Beirut in one line (Chelsea Loop, Portman Square); Bourdin and the Greenwich bomb; Lody and Jakobs at the
  Tower; the Eagle and Pop Goes the Weasel; the Regent's Canal cargo at Wenlock Basin. A one line nod back is fine
  ("the congress you heard about in Whitechapel"), a retelling is not.
- The rides go north, where no ride goes yet.

### Pack `highgate-loop`, "Highgate Loop" (about 20 km)

North-west through Pentonville and Camden on Cycleway 6, up to Highgate Cemetery by the gentle lower half of Swain's
Lane (turn back at the gates: no 20% climb to the village), across Gospel Oak to Belsize Park, over Primrose Hill's
edge into Regent's Park, and home along the Euston Road side streets. Theme: the Soviet spies of north London, and the
grave Russians visit.

| # | id | name | stand (approx lat, lng) | stories |
|---|---|---|---|---|
| 0 | pentonville | Pentonville, Caledonian Road | 51.545, -0.117, by the prison | The Kaiser's barber: Karl Gustav Ernst's shop on Caledonian Road as the post box of German naval intelligence, Kell's new Secret Service Bureau opening the letters from 1911, the August 1914 round-up (core, Spies). Optional: Roger Casement, hanged here on 3 August 1916; the U-boat landing, the diaries and the reprieve campaign (optional, Spies), only if it can be told plainly and checkably. Check the barber's real address and say where it is from the stop. |
| 1 | royal-college-street | Royal College Street, Camden | number 8, on Cycleway 6 | Rimbaud and Verlaine at number 8, summer 1873: the lodgings, the herring, the shot in Brussels (core). |
| 2 | highgate-cemetery | Highgate Cemetery, Swain's Lane | between the two gates | Litvinenko: polonium, the Millennium Hotel, the funeral here on 7 December 2006 and the 2016 inquiry (core, Spies, Russia). Marx: died in Maitland Park in 1883, eleven or so mourners, Engels's speech, the 1956 monument, the pilgrims (core, Russia). |
| 3 | isokon | Isokon Building, Lawn Road | across Lawn Road from it | Arnold Deutsch, the recruiter of the Cambridge spies, living in the Lawn Road Flats (core, Spies, Russia). Optional: the building and its other tenants (Gropius, Breuer, Agatha Christie) if the facts hold; Christie only with what can be checked. |
| 4 | regents-park | Regent's Park, Chester Road at the Broad Walk | 51.5284, -0.1500 | Philby recruited by Deutsch in Regent's Park, June 1934, brought by Edith Tudor-Hart (core, Spies, Russia). |
| 5 | white-house | The White House, Albany Street | 51.5252, -0.1436 | Konon Molody as "Gordon Lonsdale", his flat here, MI5's watching post next door, the Portland ring, the arrest in January 1961, the swap for Greville Wynne in 1964 (core, Spies, Russia). |
| 6 | home | Wenlock Basin, home | 51.53153, -0.096019 | A short closer, about 100 words, not the Eagle and not the canal cargo (optional). |

Passing-by asides (the writer picks the subjects, about 8, one per 1.3 km): candidates are Engels at 122 Regent's
Park Road, Marx's last home in Maitland Park Road, the Roundhouse, King's Cross and Camden goods yards, the Fleet under
Kentish Town, Parliament Hill, Winnie the bear at the zoo, the Regent's Park mosque where Litvinenko's funeral prayers
were said. Check each is on or beside the line described in the table.

### Pack `lea-valley`, "Lea Valley Loop" (about 24 km)

North on Cycleway 1 through De Beauvoir, Dalston and Stoke Newington to Tottenham, then on the line of the 1909 chase
east across Tottenham Marshes to Stonebridge Lock, south down the Lea towpath past the Walthamstow reservoirs and
marshes, through Hackney Wick and home by Victoria Park and the canal side streets. Theme: Russian revolution in
Hackney, the Latvian robbers of Tottenham, and the first British aeroplane.

| # | id | name | stand (approx lat, lng) | stories |
|---|---|---|---|---|
| 0 | brotherhood-church | Southgate Road, the Brotherhood Church | north corner of Balmes Road, 51.5382, -0.0846 | The chapel and the 28 July 1917 meeting to found a Workers' and Soldiers' Council after the February Revolution: the mob, Bertrand Russell and the women who saved him, Francis Meynell (core, Russia). One sentence may recall the 1907 congress; do not retell it. |
| 1 | chesnut-road | Tottenham, Chesnut Road | High Road corner, by the old factory site and the police station | The Tottenham Outrage, part one: 23 January 1909, Schnurmann's factory, Hefeld and Lepidus, PC Tyler, Ralph Joscelyne, the run east down Chesnut Road (core, Russia). |
| 2 | stonebridge-lock | Stonebridge Lock | on the towpath by the lock | Part two: the marshes, the crossing here, Banbury Reservoir, the No. 9 tram on Chingford Road, the milk cart, Hale End, the funerals, the King's Police Medal if it is truly linked, the line to Sidney Street two years later in one sentence (core, Russia). |
| 3 | roe-arches | Walthamstow Marshes, the Avro arches | towpath under the railway viaduct | A. V. Roe, his triplane built and flown here in 1909, the first all-British powered flight, the eviction (core). |
| 4 | hackney-wick | Hackney Wick | Wallis Road or White Post Lane | Parkesine, the first plastic, and Carless's petrol, if both are checkable (optional, bright). |
| 5 | home | Wenlock Basin, home | 51.53153, -0.096019 | A short closer, about 100 words, not the Eagle and not the canal cargo (optional). |

Asides: about 9, for example Abney Park cemetery (William Booth; PC Tyler's grave), Poe's school in Stoke Newington,
Stamford Hill, the Walthamstow Wetlands and the Coppermill, Springfield Park, Hackney Marshes on Blitz rubble, the
Olympic Park edge, Victoria Park's speakers and Chartists. Check each against the line.

## Tasks

1. Lines (master): Komoot first lines stop to stop, then `tools/plan_line.py` with via gates on cycle routes, every
   segment rendered and looked at; real stop points from OSM.
2. Writer for `highgate-loop` and writer for `lea-valley` (one agent each, in `/home/claude/work/`): research, stories,
   notes, asides, pictures, sources, as in `it4-00-royal-docks.md` tasks 3 to 5 (same house style, lengths, JSON
   shape and picture rules). Core stories 200 to 300 words (Evgeny wants them a little longer), optional 150 to 240.
   Every story gets `music` and `amb` suggestions from `src/audio/catalogue.json` and up to three `sfx` that obey
   the rules in `docs/adding-a-route.md` step 7.
3. Master: merge into `tools/content/<id>.*.json`, narrate, build, cues, asides, sound.
4. Independent fact check by an agent that wrote neither pack.
5. `npm run check`, simulated rides and the dead-end hunt over every pack, rider's seat screenshots.
