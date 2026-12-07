# Sound credits

The story effects in `public/sounds/fx/` are generated with ElevenLabs Sound Effects (see
`tools/sound/elevenlabs_fx.py` and `tools/sound/elevenlabs-fx.json`). Every other recorded sound in `public/sounds/`
comes from Wikimedia Commons or a free soundfont. Licences are CC0, public
domain or CC BY (attribution given below and in the app). Nothing under CC BY-SA, NC, ND or GFDL is used. Licence
strings and authors are as Commons showed them when the files were fetched.

`tools/sound/build_sounds.py` cuts each file, mixes it to mono, high-passes it (60 Hz unless noted), normalises it and
encodes it as mp3 (loops about -26 LUFS at 64 kbps, effects about -27 LUFS, the ship's bell about -24 LUFS). The list of
sources is `tools/sound/sources.json`; this page is written by `python3 tools/sound/build_sounds.py credits` from
`src/audio/credits-sounds.json` and `src/audio/credits-music.json`. The app joins the end of each loop to its start
with a 1.5 s crossfade when it decodes the file.

## Loops

| File | Source page on Commons | Author | Licence | Cut |
| --- | --- | --- | --- | --- |
| bells.mp3 | [Church bells - Leverkusen, 2007.oga](https://commons.wikimedia.org/wiki/File:Church_bells_-_Leverkusen,_2007.oga) | natalie | Public domain | 40 s from the start |
| birds.mp3 | [Birds singing in garden.ogg](https://commons.wikimedia.org/wiki/File:Birds_singing_in_garden.ogg) | ezwa | Public domain | 45 s from 4 s |
| church.mp3 | [Church people walking steps with reverb.ogg](https://commons.wikimedia.org/wiki/File:Church_people_walking_steps_with_reverb.ogg) | stephan | Public domain | 30 s from the start |
| cobbles.mp3 | [Hooves and wheels on cobbles](tools/sound/sfx/design.py) | Composed for Versta | CC0 | A 30 s seamless loop, rendered offline by tools/sound/sfx/make.py |
| creak.mp3 | [WWS Creakingfloors.ogg](https://commons.wikimedia.org/wiki/File:WWS_Creakingfloors.ogg) | Work With Sounds / Torsten Nilsson | CC BY 4.0 | 45 s from 32 s |
| crowd.mp3 | [211146 unfa another-crowd.flac](https://commons.wikimedia.org/wiki/File:211146_unfa_another-crowd.flac) | unfa | CC0 | 50 s from the start |
| dockyard.mp3 | [A working dock in the distance](tools/sound/sfx/design.py) | Composed for Versta | CC0 | A 30 s seamless loop, rendered offline by tools/sound/sfx/make.py |
| drips.mp3 | [WWS Waterdrainingthroughtherock.ogg](https://commons.wikimedia.org/wiki/File:WWS_Waterdrainingthroughtherock.ogg) | Work With Sounds / Technical Museum of Slovenia | CC BY 4.0 | 35 s from 6 s |
| gulls.mp3 | [Gull 1.ogg](https://commons.wikimedia.org/wiki/File:Gull_1.ogg) | avphillips | Public domain | 18 s from the start |
| gulls2.mp3 | [Gulls above the street at dawn.ogg](https://commons.wikimedia.org/wiki/File:Gulls_above_the_street_at_dawn.ogg) | earthcalling | Public domain | 45 s from 12 s |
| hum.mp3 | [Pump.ogg](https://commons.wikimedia.org/wiki/File:Pump.ogg) | ezwa | Public domain | 30 s from the start, low-pass 2500 Hz |
| ice.mp3 | [Singing iceberg.oga](https://commons.wikimedia.org/wiki/File:Singing_iceberg.oga) | Müller, Christian; Schlindwein, Vera; Eckstaller, Alfons; Miller, Heinz (2005) | CC BY 3.0 | 40 s from 161 s |
| lap.mp3 | [WWS Smallwaves.ogg](https://commons.wikimedia.org/wiki/File:WWS_Smallwaves.ogg) | Work With Sounds / Torsten Nilsson | CC BY 4.0 | 45 s from 2 s, high-pass 90 Hz |
| murmur.mp3 | [360703 eguobyte large-crowd-medium-distance-stereo.wav](https://commons.wikimedia.org/wiki/File:360703_eguobyte_large-crowd-medium-distance-stereo.wav) | eguobyte | CC0 | 40 s from 12 s |
| office.mp3 | [LA2 kitchen clock.ogg](https://commons.wikimedia.org/wiki/File:LA2_kitchen_clock.ogg) | LA2 | Public domain | 20 s from the start |
| pub.mp3 | [Restaurant ambience.ogg](https://commons.wikimedia.org/wiki/File:Restaurant_ambience.ogg) | stephan | Public domain | 45 s from 31 s |
| rigging.mp3 | [Rigging in the wind](tools/sound/sfx/design.py) | Composed for Versta | CC0 | A 30 s seamless loop, rendered offline by tools/sound/sfx/make.py |
| river.mp3 | [433589 jackthemurray stream-river-water-up-close.wav](https://commons.wikimedia.org/wiki/File:433589_jackthemurray_stream-river-water-up-close.wav) | jackthemurray | CC0 | 60 s from 7 s |
| shore.mp3 | [On a pebble beach.ogg](https://commons.wikimedia.org/wiki/File:On_a_pebble_beach.ogg) | earthcalling | Public domain | 40 s from the start, high-pass 100 Hz |
| tick.mp3 | [Clock (tic tac).ogg](https://commons.wikimedia.org/wiki/File:Clock_(tic_tac).ogg) | Saaabaaato | CC0 | 18 s from the start |
| tide.mp3 | [Water over rocks as tide recedes.ogg](https://commons.wikimedia.org/wiki/File:Water_over_rocks_as_tide_recedes.ogg) | earthcalling | Public domain | 30 s from the start, high-pass 100 Hz |
| timber.mp3 | [WWS Wheelwrightcarvingaspoke.ogg](https://commons.wikimedia.org/wiki/File:WWS_Wheelwrightcarvingaspoke.ogg) | Work With Sounds / Museum of Municipal Engineering | CC BY 4.0 | 40 s from 42 s |
| tunnel.mp3 | [The foot tunnel under the Thames](tools/sound/sfx/design.py) | Composed for Versta | CC0 | A 30 s seamless loop, rendered offline by tools/sound/sfx/make.py |
| waders.mp3 | [Wading birds on a tidal shore](tools/sound/sfx/design.py) | Composed for Versta | CC0 | A 30 s seamless loop, rendered offline by tools/sound/sfx/make.py |
| water.mp3 | [Shallow small river with stony riverbed.ogg](https://commons.wikimedia.org/wiki/File:Shallow_small_river_with_stony_riverbed.ogg) | stephan | Public domain | 18 s from the start |
| weir.mp3 | [Vojníkov, 3. jez, středa.ogg](https://commons.wikimedia.org/wiki/File:Vojníkov,_3._jez,_středa.ogg) | Juandev | Public domain | 40 s from the start |
| wharf.mp3 | [Boat by a wharf 2.ogg](https://commons.wikimedia.org/wiki/File:Boat_by_a_wharf_2.ogg) | ezwa | Public domain | 40 s from 59 s, high-pass 100 Hz |
| wind.mp3 | [Howling wind.ogg](https://commons.wikimedia.org/wiki/File:Howling_wind.ogg) | Tvabutzku1234 | CC0 | 40 s from 34 s |

## Effects

| File | Source page on Commons | Author | Licence | Cut |
| --- | --- | --- | --- | --- |
| fx/adze.mp3 | [Adze chopping into an oak beam, a few rhythmic strokes, wood chips falling](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/aero-engine.mp3 | [Tiny 1909 aeroplane engine sputtering into life, small propeller buzzing, open field](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |
| fx/big-bell.mp3 | [One stroke of a huge bronze tower bell, deep resonant strike, long ringing decay](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |
| fx/birdsong.mp3 | [Blackbird and robin singing in a quiet London park in the morning](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 5 s of a take from eleven_text_to_sound_v3 |
| fx/bubbling.mp3 | [Large copper vat of thick liquid bubbling and simmering, slow heavy bubbles](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/camera-shutter.mp3 | [Old mechanical camera shutter click, then film advance lever wind, close](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 2 s of a take from eleven_text_to_sound_v3 |
| fx/cell-door.mp3 | [Heavy iron prison cell door slammed shut, bolt thrown, echo down a stone corridor](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/chain.mp3 | [Heavy iron anchor chain running out over a wooden deck, rattling links](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/church-bell.mp3 | [A parish church bell tolling slowly three times, heard from across a cemetery](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |
| fx/clock-tick.mp3 | [Old mantel clock ticking steadily in a quiet room](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/crates.mp3 | [Wooden crates being stacked on a dockside, heavy thuds and scrapes, dock workers](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/crowd.mp3 | [Large angry crowd gathering in a street, murmuring rising to shouts, outdoors, early 1900s](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |
| fx/distant-cannon.mp3 | [A single cannon fired far away, low muffled boom rolling over water, long echo](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |
| fx/door-knock.mp3 | [Three firm knocks on a heavy wooden front door, hallway echo](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/fire-crackle.mp3 | [Timber building fire crackling and roaring, wood popping, close](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 5 s of a take from eleven_text_to_sound_v3 |
| fx/footsteps.mp3 | [Leather shoes walking unhurried on a stone pavement, close](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/hammer.mp3 | [Wooden mallet striking a timber beam, four slow solid blows, shipyard](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/horse-cart.mp3 | [Horse and cart trotting fast on a dirt road, hooves and rattling wooden wheels](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 5 s of a take from eleven_text_to_sound_v3 |
| fx/ice-creak.mp3 | [Sea ice groaning and creaking against a wooden ship's hull, deep slow cracks](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/letter-open.mp3 | [Paper envelope torn open, letter pulled out and unfolded, close](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 2 s of a take from eleven_text_to_sound_v3 |
| fx/morse-key.mp3 | [Fast Morse code beeps from a shortwave radio receiver, thin tone over faint hiss](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/newspaper.mp3 | [Broadsheet newspaper pages turned and folded, crisp paper rustle](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/oars.mp3 | [Wooden oars dipping and pulling through calm river water, slow strokes, rowlocks creaking](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/parrots.mp3 | [Parrots squawking and chattering in cages inside a small shop](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/pen-scratch.mp3 | [Fountain pen nib scratching across paper, writing a few lines, close](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/police-whistle.mp3 | [Old brass police whistle blown in two long shrill blasts, outdoors, slightly distant](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/radio-static.mp3 | [Old valve radio tuning dial through static and whistles, faint distant voice](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 1 s of a take from eleven_text_to_sound_v3 |
| fx/rain.mp3 | [Steady light rain falling on leaves and a stone path](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 5 s of a take from eleven_text_to_sound_v3 |
| fx/sail-flap.mp3 | [Heavy canvas sails filling with wind, ropes and wooden rigging creaking on a sailing ship](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/ship-horn.mp3 | [Distant ship's foghorn, one long low blast across open water](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 5 s of a take from eleven_text_to_sound_v3 |
| fx/steam-engine.mp3 | [Victorian beam steam engine at work, rhythmic pistons, hissing steam, heavy iron, close](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |
| fx/tankards.mp3 | [Pewter tankards clinking and set down on a wooden table in an old tavern, muffled chatter](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/teacup.mp3 | [China teacup set down on a saucer, teaspoon stirring, quiet hotel bar](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/telegraph.mp3 | [Brass telegraph key tapping Morse code, sharp mechanical clicks, quiet office](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/tram-bell.mp3 | [Old electric tramcar foot gong clanging twice, metallic ding ding](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 3 s of a take from eleven_text_to_sound_v3 |
| fx/typewriter.mp3 | [Old manual typewriter typing a short line, carriage bell and return, quiet office](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/waders.mp3 | [Curlews and redshanks calling over a tidal mudflat, open estuary](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 5 s of a take from eleven_text_to_sound_v3 |
| fx/water-flow.mp3 | [Water rushing through an underground brick sewer tunnel, echoing](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |
| fx/water-lap.mp3 | [River water lapping gently against wooden pilings under a jetty, close](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 4 s of a take from eleven_text_to_sound_v3 |
| fx/water-wheel.mp3 | [Wooden water wheel turning slowly, splashing water, creaking axle](https://elevenlabs.io/sound-effects) | ElevenLabs Sound Effects, generated for Versta | Generated with ElevenLabs on a paid plan, which allows commercial use; no attribution required | 6 s of a take from eleven_text_to_sound_v3 |

## Signals

| File | Source page on Commons | Author | Licence | Cut |
| --- | --- | --- | --- | --- |
| signals/aside.mp3 | [WWS ShipSodekshipsbell.ogg](https://commons.wikimedia.org/wiki/File:WWS_ShipSodekshipsbell.ogg) | Work With Sounds / Museum of Municipal Engineering | CC BY 4.0 | 3 s from 1 s |
| signals/arrive.mp3 | [Arrival signal](tools/music/signals.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | A 2 s motif, rendered offline by tools/music/render.py |
| signals/close.mp3 | [End of a stop's stories signal](tools/music/signals.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | A 2.5 s motif, rendered offline by tools/music/render.py |
| signals/finish.mp3 | [End of the ride signal](tools/music/signals.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | A 4 s motif, rendered offline by tools/music/render.py |

## Music

| File | Source page on Commons | Author | Licence | Cut |
| --- | --- | --- | --- | --- |
| music/noir.mp3 | [Noir: spies and secrets](tools/music/themes/noir.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | One loop plus a 1.5 s tail, rendered offline by tools/music/render.py |
| music/river.mp3 | [River: the working Thames](tools/music/themes/river.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | One loop plus a 1.5 s tail, rendered offline by tools/music/render.py |
| music/solemn.mp3 | [Solemn: loss and remembrance](tools/music/themes/solemn.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | One loop plus a 1.5 s tail, rendered offline by tools/music/render.py |
| music/russia.mp3 | [Russia](tools/music/themes/russia.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | One loop plus a 1.5 s tail, rendered offline by tools/music/render.py |
| music/bright.mp3 | [Bright: light and forward](tools/music/themes/bright.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | One loop plus a 1.5 s tail, rendered offline by tools/music/render.py |
| music/voyage.mp3 | [Voyage: ships and exploration](tools/music/themes/voyage.py. Rendered with FluidR3_GM by Frank Wen (MIT licence)) | Composed for Versta | CC0 | One loop plus a 1.5 s tail, rendered offline by tools/music/render.py |

## Still generated

The stand-in layers in `src/audio/soundscapes.ts` (`gen`) play in place of a recording that fails to load, and
wherever no recording has been fetched yet (below).

With no recording under the licence bar, these are synthesised with sfx-skill (MIT), from synthesis only, and are CC0 (`tools/sound/sfx/README.md` says how to remake them): `cobbles.mp3`, `dockyard.mp3`, `rigging.mp3`, `tunnel.mp3`, `waders.mp3`.
