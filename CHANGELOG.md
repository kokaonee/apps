# Changes

Newest first. Dates are when the build was pushed.

## Dec 18 2026

- **Cluster Themes 0.19.73:** Live Cockpit comes up faster: its static numbers, labels and units are drawn into the two scale art images (sent once, R8, kept between builds) instead of image sheets, and far-apart changing texts get small sheets of their own. What a build sends shrinks from ~4.9 MB of sheets to ~0.2 MB, pixel memory from 11.7 to 2.8 MiB. The rev needle follows the engine quicker (50 ms filter; the rpm readout keeps 120 ms). The rebuild log line gives the build time, and each sheet its box and widgets.

## Dec 15 2026

- **Cluster Themes 0.19.72:** Live Cockpit set in Saira (SIL OFL) throughout — scale and rev numbers, speed and gear, values, labels and units. Of 20 free faces Saira came nearest BMW's M numbers by outline on the M5 photo (BMW's own face is licensed, not ours to copy). The numbers widened 1.2 and bold as BMW's, the scale numbers set at their own widths (BMW's '100' is tight); Sport, M view and Vector keep their fonts.
- **Cluster Themes 0.19.71:** Live Cockpit's corner dial numbers: the battery's where BMW sets the right corner dial's (the M5's oil gauge) — the '100' lower and further in, clear of the line and the end notch; the fuel '1' set off by our wider 1, the full end's soft line shorter so it ends before it.
- **Cluster Themes 0.19.70:** Live Cockpit: the speed and rev needles now pull BMW's lit track as the corner dials do (M5 photo): a bright line 13 px inside the scale's line from 0 up to the needle, turning in at 0, with a grey fill inside it. The scale numbers placed from their marks as on the M5 (offsets measured on the photo's mph and rev numbers, the km/h ones take the mph offsets at their place), Michroma narrowed to BMW's width (0.83), the rev numbers bigger (30 px) as BMW's.
- **Cluster Themes 0.19.69:** the corner dials' details as on the M5: open notches (the line gives way to the two legs) and deeper (10 px); the full end's leg back down and in at BMW's angle; the soft lines to the numbers start broad and bright; the reserve ends in empty's open notch with its red soft line and glow, no red run-out past it; the dial line a touch finer and greyer than the scale's. No dark rim where a line crosses the dial's fill.
- **Cluster Themes 0.19.68:** the corner dials' corner in the upper quarter softer, as BMW's: its round now the radius that fits the M5 photo's line best (38 px, 0.3 px off it) instead of 12.
- **Cluster Themes 0.19.67:** Live Cockpit's corner dials (fuel, battery): the upper quarter as BMW's M view draws it — a straight run down from the full end, a marked corner, a straight run down — instead of an even round (the first trace's smoothing had rounded the corner off). Re-traced on the M5 photo (tools/ref/lc_m5_dial_corner.py).
- **Cluster Themes 0.19.66:** Live Cockpit: every scale line's bright core was dropped since 0.19.64 (its value sat on the edge between white and red in the art layers' image and could read back as red with no strength), leaving the lines as thin double or dotted edges, the corner dials most visibly. Gaps between the value ranges now; the lines are solid again, as BMW's.
- **Cluster Themes 0.19.65:** Live Cockpit's M view runs in the car (0.19.64 stable, lines clean, needle flush on the marks, fuel and battery right, rev band from the set redline): the fallback test layout "LC Test: ohne Skalenbild" removed.

## Dec 14 2026

- **Cluster Themes 0.19.64:** fix for the cluster restart since 0.19.59: the car's tests showed that any texture lookup in Live Cockpit's big scale layer restarts the KOMBI (one tiny blank image included), while the layer without lookups runs. The scale art (line, marks, corner dials) and the needles now sit in two small layers above it, one a side, each with one R8 image (composed in the app: white, red, dial fill) and a short shader, as the glyph layers that have always run; the big layer has no samplers any more. Test layouts removed; "LC Test: ohne Skalenbild" (no art layers) stays as a fallback for now.
- **Cluster Themes 0.19.63:** all three 0.19.62 test layouts restart the cluster too (even the scale layer alone, even without its images): new test layouts with the scale's shader cut down — "LC Test: keine Textur" (no image samplers), "eine Textur", "zwei Texturen", "minimal" (no samplers, no corner dials, no speed/gear line).
- **Cluster Themes 0.19.62:** the cluster restarts with 0.19.61 as soon as Live Cockpit shows: three test layouts to find the part — "LC Test: ohne Eckanzeigen" (no RGBA8 dial image), "LC Test: ohne Bilder" (no scale images at all, one blank 4x4 image instead), "LC Test: nur Skala" (the scale layer alone).
- **Cluster Themes 0.19.61:** Live Cockpit's corner dials redone closer to BMW's M view (M5 photo): empty is now a red notch at the bottom with its soft line, the red reserve runs from an eighth down to it and fades out past it; the outer line sits further out and ends just past empty; the full end turns in as BMW's; the needle is a broad red bar starting on an inner line and pointing right (turning as the marks' soft lines do), with the inner line and a dark fill lit from empty up to it.
- **Cluster Themes 0.19.60:** Live Cockpit's corner dials as BMW's M view too (M5 photo): fuel on the left, the hybrid battery mirrored on the right; the dial's line as BMW's with its outer line, notches at full and half with soft lines to the numbers, small marks at a quarter and three quarters, a red reserve at the bottom, and the value as a red bar running in from the line; numbers in the scale's font where BMW's are.
- **Cluster Themes 0.19.59:** Live Cockpit becomes BMW's M view (after an M5 press photo): the line follows BMW's curve exactly (traced from the photo, smooth, no more kinks where arcs met), thin and crisp with a dim outer line; short square marks, a small notch at each number with a soft line fading towards it; black inside (no grey panels); a red needle with a fine red dot glow; three slashes and a bar at the end of the speed and gear lines. The lines and marks are drawn once as images (hud/scales) the shader reads: less work for the cluster's GPU than before.

## Dec 6 2026

- **Cluster Themes 0.19.58:** Live Cockpit's needle confirmed on the marks all the way round in the car; the set-speed test needle is gone again (LIM / CC with the set speed stays).

## Dec 5 2026

- **Cluster Themes 0.19.57:** Live Cockpit runs stable in the car again. The needle lies on the numbered marks' lines (it ran beside the 30 mark in the corner); the test layouts are gone.
- **Cluster Themes 0.19.56:** the cluster restarts with Live Cockpit found: its proportional text (the °C values, the bottom strip) laid each value out per pixel, nine layers of it were too much for the cluster (test layouts: only the scale held, everything but the scale restarted it). Now the app lays proportional text out and the shader only picks the glyph (atextp); plain atext is 0.19.35's again. Looks the same.
- **Cluster Themes 0.19.55:** KOMBI guard: when the cluster goes away twice within 8 s of a layout showing, that layout is no longer shown (BMW's own cluster instead, remembered across restarts) until a layout is picked again; the app showing it again and again had left the cluster black.
- **Cluster Themes 0.19.54 (test):** three temporary layouts to find what restarts the cluster with Live Cockpit in the car (logs: the panel goes "display service not available" 1.5-2.5 s after showing, since 0.19.51; 0.19.36 ran all day): "LC Test: nur Skala" (only the scale layer), "LC Test: ohne Skala" (everything but it), "LC Test: alte Skala" (0.19.35's scale shader with today's rest).

## Dec 4 2026

- **Cluster Themes 0.19.53:** Live Cockpit's shader cut back to what the car held in 0.19.36: 47 uniform vectors instead of 130 (the cluster restarted as soon as the layout showed, also with 0.19.52), less loop work than 0.19.36. The line is sent as its 6 corners, the numbered marks' lines packed two points a float, the needles worked out in the app. Looks the same.
- **Cluster Themes 0.19.52:** Live Cockpit much lighter on the cluster's GPU: the numbered marks' and the needles' exact points on the line are worked out once / per value in the app instead of for every pixel every frame (0.19.49 had the cluster crash in the car); the marks are only drawn near the line. Looks the same.

## Dec 3 2026

- **Cluster Themes 0.19.51:** Live Cockpit, standing with the limiter or cruise control set: a second needle at the set speed, in exactly the speed needle's place and shape, to check the needle against the marks without driving. Gone as soon as the car moves. (Replaces 0.19.50's thin green line.)
- **Cluster Themes 0.19.49:** Live Cockpit's scale as BMW's rim: a bright line with a lighter band inside it, the marks hanging off the band as short blocks, the numbered ones as a V (stub and line parting at the band). 30 km/h runs straight out of the corner (the numbered marks' points are now worked out exactly round the corners); the rim ends square at 330 with a wide notch instead of fading out.
- **Cluster Themes 0.19.48:** Live Cockpit's numbered marks re-measured on a magnified grid of the photo: shorter and flatter where they were too long and steep (up to 240 km/h, and the slant from 270 on); the thin lines taper and fade towards the number; none at 0 (the needle's place) and 330 (only its stub), as BMW's. The needle at 0 lies flatter, as BMW's.
- **Cluster Themes 0.19.47:** Live Cockpit's marks drawn like BMW's: each starts as a short stub square off the line, wide at the line and tapering; the numbered ones carry on from its tip as a thin slanted line to the number. The needle leans like the marks at its value.
- **Cluster Themes 0.19.46:** Live Cockpit's numbered marks and numbers traced from a photo of BMW's view laid over the layout: each mark sits where BMW's does, with its slant and length (long on the sides, short along the top), the values in between evenly; the numbers where BMW's are. The rev scale and mph follow the same table. Scale numbers 22 px.
- **Cluster Themes 0.19.45:** Live Cockpit's marks lean towards the middle as BMW's (square to the line only at 120 km/h, slanting down above it and up below it), the numbers along them; 0 a little further left, so 0 to 120 spread as on BMW's.
- **Cluster Themes 0.19.44:** Live Cockpit's outline fitted to BMW's: the outer line was traced from a photo of BMW's view and the corners and radii fitted to it (tools/ref/fit_lc_outline.py; 3 px off on average, was 13). The numbers are set in towards the dial's middle, so they keep their spacing round the tighter outer corner.
- **Cluster Themes 0.19.43:** Live Cockpit below 120 km/h (3000 rpm) as on BMW's: a gentle outward curve, steep under 120 and flatter towards 30, then a tight bend into the bottom line (was one straight slant).
- **Cluster Themes 0.19.42:** Live Cockpit's scale outline after BMW's own: the top nearly level, one wide sweep down to the outermost point, a straight slant down to the bottom corner (no upright side, no bow). 120 km/h (3000 rpm) sits at the outermost point as on BMW's: the scale runs at two rates, wider below 120. Smaller scale numbers; the temperature bars a little lower, clear of the numbers.
- **Cluster Themes 0.19.41:** Live Cockpit after photos of BMW's own view: heavy, wide scale numbers, speed and gear again (Michroma with extra weight); long marks across the dark band up to the numbers; BMW's raster of small red squares round the needle; the panels' edge towards the map curves round its middle instead of meeting in a sharp point (the map window and the bars follow it); a faint dot raster on the panels; the line over the speed starts clear of the 120.
- **Cluster Themes 0.19.40:** Live Cockpit's temperature bars go from blue (up to 40 °C) through orange to bright red at 100 °C (was white, red from 80); over a warning limit (your oil / coolant warning, gearbox 120 °C) the bar blinks red.
- **Cluster Themes 0.19.39:** Live Cockpit's temperature bars (coolant, oil, gearbox) change colour with the temperature: blue up to 40 °C, a soft change through white, bright red from 80 °C. The consumption bar stays white.
- **Cluster Themes 0.19.38:** Live Cockpit's average consumption is back beside the consumption gauge (centred in height), still set proportionally.
- **Cluster Themes 0.19.37:** Live Cockpit looks more like BMW's own: one type family (Barlow) for the scale numbers, speed, gear and readouts instead of wide squared numbers mixed with narrow labels; finer line and marks, smaller numbers with more room; a soft glow by the needle instead of red dots and a fainter trail; the redline as a thin orange-to-red band instead of dashes; the temperature and consumption gauges as plain bars on a faint track (no rails, no orange tip); the average consumption under the consumption gauge's name. Readouts with a "." or ":" are set proportionally (atext "prop"), so "7.4" no longer spreads over three cells.

## Dec 2 2026

- **Cluster Themes 0.19.36:** merged bimmer-lab/apps up to Cluster Themes 0.19.11 (Power setting hp / kW, Maps on cluster naming, upstream's own Waze map hosting, which replaces this fork's). Live Cockpit's map window uses it.
- **Cluster Themes 0.19.35:** "LIM" is green too while the speed limiter is on.
- **Cluster Themes 0.19.34:** "CC" is green while cruise control holds the speed and dim while it waits (after braking), from FASuS's displayXCC (88 vs 80) and displayRequestSpeed (10 vs 6) as read on the car; "LIM" stays white (the car reports no override on kickdown). The temporary raw line is gone.
- **Cluster Themes 0.19.33 (temporary):** A dim line under "CC" / "LIM" shows the raw cruise control / limiter states (function, set speed, XCC display raw and nibble-fixed, SLD display, request speed display, ISA) whenever the car sends them, to tell active from standby on the car.

## Nov 29 2026

- **Cluster Themes 0.19.32:** "CC" / "LIM" show the set speed: FASuS's valueRequestSpeed arrives with its nibbles rotated (limiter 30 km/h read 0xE01, 100 km/h 0x406); decoded back to km/h, checked against eight settings from 30 to 100 on the car. The temporary raw value line is gone again.
- **Cluster Themes 0.19.31 (temporary):** While "CC" / "LIM" shows, a dim line under it shows the raw set speed candidates (F: FASuS request speed, XCC, SLD, request speed display; D: DASS request speed, XCC, SLD; S: DASS set speed, info), to find the right field on the car without its log.

## Nov 27 2026

- **Cluster Themes 0.19.30:** Second candidate for the cruise control / limiter set speed: the driver assistance function availability's `valueSetSpeed`, used when plausible; changes logged (`set speed: …`).
- **Cluster Themes 0.19.29:** "CC" / "LIM" show a set speed only while it is plausible (5 to 300): on the car the field read a constant 2050 whatever was set; until the right field is found, just "CC" / "LIM".
- **Cluster Themes 0.19.28:** Cruise control / limiter: the two sources no longer overwrite each other (the one reporting cruise control or the limiter on wins); the log leaves out the messages' checksums and counters, which made every message (5 a second) a new log line and pushed the drive out of the log; the set speed is logged in hex too.
- **Cluster Themes 0.19.27:** Cruise control, speed limiter and Auto Hold: enum values are read whether the car sends their name or their number (0.19.25 only took numbers, a likely reason nothing showed); a second source for cruise control and the limiter (the newer driver assistance traffic sign display); the log now has each message raw (`cruise (fasus|dass): …`, `standstill: …`) and whether each service subscribed (`signal FASuS subscribed`).

## Nov 26 2026

- **Cluster Themes 0.19.26:** Live Cockpit's coolant, oil and gearbox (EGS) gauges run from 0 to 150 °C (were 50 to 150), so a cold engine already shows a little.
- **Cluster Themes 0.19.25:** Live Cockpit shows cruise control and the speed limiter with their set speed under the speed ("CC 120", "LIM 120") and Auto Hold under the drive mode ("AUTO H", green while it holds the car), from BMW's own driver assistance and stability control messages. First version: the set speed's scale and the cruise control's states are not known yet, so every change is logged (`cruise: …`, `standstill: …`). Not yet tested on a car.

## Nov 24 2026

- **Cluster Themes 0.19.24:** The speed digits glide to each new speed from the car (87, 88, 89, 90 instead of jumping from 87 to 90), over 0.6 of the time between two samples and at most 300 ms, like the needle. Once a minute while driving, the log says how often the speed came (`speed: N samples in 60 s, every … ms on average, longest gap … ms`).
- **Cluster Themes 0.19.23:** Live Cockpit's map window ends flush with the grey panels at the top and bottom (it reached above them), with crisp top and bottom edges; the sides still fade into the panels.

## Nov 23 2026

- **Cluster Themes 0.19.22:** Live Cockpit's two slanted sides (30 to 120 and 150 to 210 km/h, and their mirror on the rev scale) bow out a little instead of running dead straight. The small step of the bottom lines by the middle has sharp corners now (the line has room for 16 points).
- **Cluster Themes 0.19.21:** Live Cockpit's outline is 0.19.19's again, with softer corners (170 to 280 px) that keep its outer edges where they were: each corner point moves outwards so the wider curve still reaches the old one's outermost point, instead of cutting the corner towards the middle as 0.19.20 did.
- **Cluster Themes 0.19.20:** Live Cockpit's outer side is one wide bend now (no second corner), with softer corners all round (200 to 260 px). The right half's text moved to a connection of its own, which keeps the theme at 10 MiB of cluster-render's 16 MiB pixel memory (0.19.19 was at its limit).
- **Cluster Themes 0.19.19:** Live Cockpit's corners are softer still (110 to 180 px), the straight pieces and the nearly level tops stay.
- **Cluster Themes 0.19.18:** Live Cockpit's outline a little rounder again (corners of 60 to 120 px), and the tops of the speed and rev scales run nearly level, as in BMW's M Performance view.
- **Cluster Themes 0.19.17:** Live Cockpit takes the angular shape of BMW's M Performance view: straight scale lines with small rounded corners instead of M view's wide curves, the numbers set along them, the bottom lines stepping up towards the middle (no check-control frame), the speed and the gear both standing on their lines, and the rev limit as yellow, orange and red dashes outside the line.
- **Cluster Themes 0.19.16:** the gearbox temperature and the consumption no longer drop to "--" while driving: once a unit has answered, a missed answer is asked again with the same identifier (waiting 1.5 s at most) instead of trying every identifier in the list, which could hold up all engine-unit readings for many seconds. The gearbox temperature keeps its last value for a minute. Live Cockpit's speed and gear figures follow every 50 ms update.
- **Cluster Themes 0.19.15:** Live Cockpit's Waze map is no longer a small oval: it fills the whole middle between the two dark panels, like BMW's own map view, and fades out at the panels' edges and at the top and bottom. The lines over the speed and under the gear and the check-control frame stay drawn over it.
- **Cluster Themes 0.19.14:** the Waze map inside the theme works again with Waze on Cluster 0.14.5 and later: those have no command to move the map any more, so the status stayed at "Moving the map into the theme". The theme now asks cluster-render (after 0.8.1) to host the map in its window, and Waze on Cluster draws it there under the theme's frame. With an older cluster-render the old way is kept. The bench can play the new cluster-render (`BENCH_HOST_LAYERS=1`).
- **Cluster Themes 0.19.13:** on Live Cockpit every changing figure is drawn by the graphics chip now: the coolant, oil, gearbox and consumption values, the average consumption, the battery charge, the clock, the range and the outside temperature (they keep their colours, the warning flash and the cold-blue outside temperature). The theme uses three connections to cluster-render for it. GPU text (atext) can now hold just the characters it needs ("chars") and colours itself like other text.
- **Cluster Themes 0.19.12:** Live Cockpit's speed and gear figures are drawn by the graphics chip now, the same way as the needles: a new value is one small message instead of new pixels, so the figures keep up with the needles (they lagged behind while driving).
- **Cluster Themes 0.19.11:** Live Cockpit's speed and gear figures update up to 10 times a second instead of 5.
- **Cluster Themes 0.19.10:** a new theme, **Live Cockpit**, after BMW's own Live Cockpit Professional standard view: the speed scale on the left, the rev scale on the right (round lines like M view's), the speed under the line and the gear over it, an orange-red needle with BMW's red glow. Four bracket gauges like BMW's sport displays, labelled **Coolant**, **Oil**, **EGS** (gearbox oil) and **Mileage** (fuel consumption now), with the average consumption beside it from BMW's own trip computer (trip 1). For plug-in hybrids the high-voltage battery sits in the lower right corner. The Waze map opens in the middle. New readouts: **Gearbox oil temperature**, **Fuel consumption now** and **Fuel consumption, this drive**, read from the engine unit over the read-only link (fuel flow 5656, gearbox temperature 4650 on the B48 / B58 DME, from cauliflowermossgrape's Live Data catalog). Not yet tested on a car.
## Nov 28 2026

- **Cluster Themes 0.19.11, HUD Widgets 0.15.10:** a **Power** setting in Cluster Themes (issue #37): hp or kW, whatever the speed unit. It starts on Match speed (hp with mph, kW with km/h), so nothing changes until you pick one. The Map tab and the README now use the new name of robertnisipeanu's app, Maps on cluster (it was Waze on Cluster). Not yet tested on a car.

## Nov 24 2026

- **Cluster Themes 0.19.10, HUD Widgets 0.15.9:** "Show Waze map inside the theme" works again. Waze on Cluster 0.10.10 and newer stopped taking the way the theme used to move its map, so no theme showed the map and the Map tab stayed on "Moving the map into the theme". The theme now asks cluster-render to show the map in its window, a way robertnisipeanu added after we asked (robertnisipeanu/idrive-apps#250). It needs Maps on cluster (its waze-on-cluster part 0.14.5 or newer) and cluster-render 0.8.2 or newer. GT3, Sport, M, M view and Vector show the same part of the map as before. The holiday lights show again when a badge is set (on some themes they found no room). M view's top line now runs into its corner in one smooth sweep instead of bending suddenly. Not yet tested on a car.

## Nov 22 2026

- **Cluster Themes 0.19.9, HUD Widgets 0.15.8:** M view's scale lines are now perfectly round curves (before, they bent in small corners you could see on the car). The holiday lights were redone on every theme: they never cross a theme's own lines, hang the same on both sides, and leave out the short pieces that looked broken. On M view they hang between the two dials under the M stripes, and on Vector they no longer run into the rev counter or the music panel. Not yet tested on a car.

## Nov 21 2026

- **Cluster Themes 0.19.8:** Cruise's clock, range and outside temperature along the bottom are now as big as the fuel and oil figures, about twice their old height, so they read at a glance (issue #33). Not yet tested on a car.
- **Cluster Themes 0.19.7, HUD Widgets 0.15.7:** plug-in hybrids get **In Hybrid** and **In Electric** next to Comfort, Sport and Eco Pro on the Themes tab (issue #31). Hybrid, Hybrid Eco Pro and Battery Control use the Hybrid theme, Electric uses the Electric one. Both start on "Same as the drive mode", so nothing changes until you pick one. They show once the car has sent a plug-in hybrid mode. The idea comes from FDX100's KurdBimmer Themes. Not yet tested on a car.
- **Cluster Themes 0.19.6, HUD Widgets 0.15.6:** a **Start with the car** switch on the Settings tab, on by default. Turn it off and the app waits until you open it before it draws anything, as it did before 0.19.4. On smaller screens the Settings tab's rows sit a little closer together so all of them fit.
- **Cluster Themes 0.19.5, HUD Widgets 0.15.5:** in Adaptive, the themes and layouts now say ADAPTIVE next to the gear instead of COMFORT (issue #29). Adaptive still uses your Comfort theme or layout.
- **Cluster Themes 0.19.4, HUD Widgets 0.15.4: both apps start with the car** (issue #16). The car now starts them by itself when it starts, so the theme and the HUD layout come up without you opening the app first. You only need to open them to change something. Not yet tested on a car: if the theme doesn't come up by itself, or the app's page won't open after that, please say so in #16.
- **Cluster Themes 0.19.3, HUD Widgets 0.15.3:** a safety net for installing. When the Store builds the app on your car, anything your car's software doesn't have (a signal, or one way of reading it) is now left out of that build, instead of the Store refusing the whole app as it did with 0.19.0. The app then runs without that one readout and says so in its log. Nothing changes on cars that have everything. This comes from the MGU App Kit, which alexpereap pointed to in #26. Not yet tested on a car.

## Nov 20 2026

- **Cluster Themes 0.19.2, HUD Widgets 0.15.2:**
  - **Plug-in hybrids switch with the drive mode** (issue #31): Sport and Sport Plus pick your Sport theme or layout, Hybrid, Electric and Battery Control count as Comfort, and Hybrid Eco Pro as Eco Pro. Before, a plug-in hybrid's modes weren't recognised and nothing switched. Thanks to the reporter of #31 for finding the values on a 330e. Other cars switch as before.
  - **Temperature and pressure units of their own** (issues #24, #32): two new settings under Units in Cluster Themes, Temperature (°C or °F) and Pressure (bar or psi), for mph with °C and psi as in the UK. Both start on Match speed, so nothing changes until you pick one. HUD Widgets keeps its one Units setting.
  - **Leave BMW's bottom strip clear** (Cluster Themes, off by default): for cars where BMW still draws two black boxes over the theme, like M cars and the G22 4 Series (issues #11, #1). The theme then ends just above BMW's bottom strip, and BMW shows its own clock, range and outside temperature there. Nothing is squeezed or shrunk.
  - The Settings tab's rows get a little shorter on smaller screens so all of them fit.
  - Not yet tested on a car.
- **Cluster Themes 0.19.1, HUD Widgets 0.15.1:** fixes the Store refusing to install 0.19.0 and 0.15.0 on some cars ("instance "1" is not on this unit"). The music panel now asks the car for the front screen's now playing by the name the car uses. Nothing else changes. Not yet tested on a car.

## Nov 15 2026

- **Cluster Themes 0.19.0, HUD Widgets 0.15.0:**
  - **New theme: Vector,** a race-sim style dash with angled frames: a round segmented rev counter with the speed and gear inside, ring gauges for coolant, oil, fuel and boost, and boost, torque and power bars in the middle. With "Show Waze map inside the theme" on, the map shows in the middle instead of the bars.
  - **Music panel (experimental):** Vector shows the song that is playing, with the title, artist and time, read from the car's own now playing. When nothing is playing, or your car doesn't send it, the panel shows average speed, peak boost and lateral G instead. So far this has only been tried on the bench, so please tell us in an issue whether it works with radio, Bluetooth, USB and CarPlay on your car.
  - **M view:** closer to BMW's own M view. Dark panels inside both scales, the map window is now an oval that fades into the black, the speed in the other unit sits under the line (km/h under mph, or the other way round), and the red glow by the needle shows even when parked.
  - **HUD Widgets: two new layouts.** M view: the rev bar, a big gear with the drive mode, and the speed in the other unit next to BMW's own. Vector: shift lights, oil, coolant and boost rings, and the song playing (or range and outside temperature when nothing plays).
  - Not yet tested on a car.
- **HUD Widgets 0.14.9:** on Redline, two readouts showing the same long name (like TORQUE LB-FT in both) no longer run together into one line.
- **Cluster Themes 0.18.1, HUD Widgets 0.14.8:**
  - **Every theme redrawn for full screen.** Now that leaving BMW's gear letter uncovered keeps its black box away (0.17.8), the themes no longer leave room for it: the right side of each theme lines up with the left again, and everything reaches down to the theme's own clock, range and outside temperature row.
  - **GT3:** the right column mirrors the left, the boxes are a little taller, and the Waze map window is wider.
  - **Sport:** the brackets are taller, and the boost and coolant bar sits right above the bottom row.
  - **Dyno:** Power and Torque are each two rows tall, in line with the grid.
  - **Drag, Track, Rally, Retro 80s and Ribbon:** the right side mirrors the left, so the theme sits centred.
  - **Retro 80s:** the clock, range and outside temperature are in seven-segment digits.
  - **M, M view, Cruise and Minimal:** the range is centred in the bottom row.
  - HUD Widgets: no change you will see.
  - Not yet tested on a car.
- **Cluster Themes 0.18.0, HUD Widgets 0.14.7:**
  - **New theme: M view,** after the M view of the M3 / M5 Live Cockpit in Sport (issue #15). Speed on the left (0 to 200 mph or 0 to 330 km/h) and revs on the right (0 to 8000), each scale lit up to its needle, with the speed and gear in big figures, the drive mode under the gear, and fuel and oil temperature dials at the far edges. Pick it on the Themes tab.
  - **M view and the Waze map:** the middle of the theme is a window for the map. It opens when the map shows and closes when it goes, without the theme redrawing.
  - Thanks to Asksket, who drew the first version of this theme on their own branch; its shape and look are used here.
  - The theme previews on the Themes tab now leave the same small gap over BMW's gear letter that the cluster does.
  - HUD Widgets: no change you will see.
  - Not yet tested on a car.

## Nov 14 2026

- **Cluster Themes 0.17.8, HUD Widgets 0.14.6:**
  - **Roadster is gone.** If it was your theme, the cluster switches to GT3; pick another on the Themes tab.
  - **M:** SPORT PLUS in the setup rows no longer gets cut off (it read SPORT PLL).
  - **Full screen** covers a little more of BMW's drive mode, so no letter of it shows next to the gear letter.
  - HUD Widgets: no change you will see.
  - Not yet tested on a car.
- **Cluster Themes 0.17.7, HUD Widgets 0.14.5:**
  - **Full screen leaves only BMW's gear letter uncovered.** On a test car, 0.17.6 kept BMW's black box away by leaving the drive mode and gear letter open; now the theme also covers the drive mode and leaves just the gear letter. The theme's own drive mode still shows next to its gear.
  - **Leave BMW's bottom strip clear is gone.** With BMW's gear letter uncovered, BMW no longer draws its black box (issue #5), so the switch has nothing left to fix. If you had it on, your theme goes full screen.
  - HUD Widgets: no change you will see.
  - Not yet tested on a car.
- **Cluster Themes 0.17.6, HUD Widgets 0.14.4:**
  - **Full screen leaves BMW's drive mode and gear letter uncovered.** On a test car, BMW drew its black box whenever a theme covered the gear letter in its bottom strip, and it went away once the strip was clear. Full screen now covers the strip on both sides of the drive mode and gear letter but leaves that spot open, to see if full screen can work without the box. If the box still shows on your car, turn on Leave BMW's bottom strip clear (issue #5); it goes away at the next gear change.
  - **M:** the fuel and oil dials are cleaner. A sharp red line marks the level inside the glass, the unlit glass shows faintly above it, the glass and the bezel end on the same line, and the °F and oil can sit clear of the bezel.
  - **Sport:** the theme reaches further down, so the gap above BMW's strip is gone. The boost and coolant bar sits just above it.
  - HUD Widgets only gets the shared engine change.
  - Not yet tested on a car.
- **Cluster Themes 0.17.5, HUD Widgets 0.14.3:** **full screen is back as the default, and Leave BMW's bottom strip clear is back as a switch.** Every theme fills the whole cluster again and shows its own clock, range and outside temperature along the bottom, in the theme's style. Turn on Leave BMW's bottom strip clear on the Settings tab and the theme ends just above BMW's own strip (the 0.17 look), without the squeeze that uncovered BMW's gauges before 0.17.4. If BMW draws a black box over the theme on your car, try the switch: owners found that leaving the strip clear stops it (issue #5). Both apps also stop logging a false "still stalled" warning after cluster-render restarts (a car log showed the layers were on screen the whole time); that is the only change in HUD Widgets. Not yet tested on a car.
- **Cluster Themes 0.17.4, HUD Widgets 0.14.2:** M cars now switch with the drive mode (issue #8). The apps read the mode M Setup shows, so Efficient uses your In Comfort pick and Sport and Sport+ use In Sport. Thanks to the reporter of issue #8 for pointing to the signal, found by the idv7lol project and tested there on an X4 M Competition. On other cars nothing changes. The drive mode check on the Settings tab now shows that signal. **Leave BMW's bottom strip clear is gone:** since 0.17.0 every theme already ends above BMW's strip, and the setting only squeezed the theme further up, which uncovered the bottoms of BMW's own gauges. If you had it on, the theme goes back to its normal size. Not yet tested on a car.
- **Cluster Themes 0.17.3, HUD Widgets 0.14.1:** fixes from a code review.
  - **Readout names and values no longer get cut off.** Some picks on the Readouts tab could lose letters or digits: a clock or 4-digit value in M's readouts, LAST SHIFT in M, TORQUE LB-FT in GT3, Rally and the HUD's Sport and Redline, LB-FT next to a value in GT3 and the HUD's Daily. Every box now fits every readout. On M, Last shift is called SHIFTED, the readouts sit a little further left so LB-FT clears the rev blade, and with the Waze map on a clock or 4-digit value uses smaller digits. On the HUD's Sport layout the values sit a little further right.
  - **Drive mode check (issue #8):** all four lines now fit on every screen; before, only the first one showed on some screens. The Settings rows get slightly shorter to make room when needed. HUD Widgets lists only the two signals it reads, and the check does no work while Change with the drive mode is off.
  - **Play demo on the calibration screens** (Calibration grid and Map calibration, the HUD's grid and Window calibration) shows the DEMO tag again.
  - Not yet tested on a car.

## Nov 13 2026

- **Cluster Themes 0.17.2:** a drive mode check for M cars (issue #8). With Change with the drive mode on, the Settings tab lists what the car sends on four signals, so an M owner can photograph it in Efficient, Sport and Sport+ and the M modes can be added. Nothing else changes.
- **Cluster Themes 0.17.1:** Badge: added the 545e (issue #10).
- **Cluster Themes 0.17.0, HUD Widgets 0.14.0:**
  - **Cleaner cluster themes:** every theme now ends just above BMW's own bottom strip, so the car's range, clock, street, drive mode and outside temperature always show and no theme repeats them. Every theme shows the drive mode next to the gear. Readouts that used to show the clock, range or outside temperature now show fuel (GT3, Roadster, Rally), torque and power (Roadster), or your shift point and last shift (Dyno). Ribbon shows your average speed in their place, Cruise shows oil, coolant and rpm, and Drag, Track and Minimal gained fuel, oil or coolant.
  - **M:** the tyre block is gone. In its place are four readouts, boost, coolant, oil and intake air out of the box, each one changeable on the Readouts tab. The four setup rows sit together where the M8 has them, and the badge moved off the M stripes. With the Waze map on, the blades keep their shape and numbers and move out to the sides, the map fills the middle, and the gear, speed and drive mode sit in a row under it.
  - **Sport:** a big speed in the middle with the gear and drive mode under it, over a road like BMW's own Sport view whose lane dashes run towards you at your speed. The fuel and oil bars moved up the brackets, and the boost and coolant bar sits higher, clear of BMW's strip.
  - **M and Sport no longer leave a gap for BMW's black gear box.** It may be a leftover of a coding change; if your car still draws it, it can cover part of the right side.
  - **Holiday lights:** a string of glowing lights along the top of every cluster theme and the HUD while a holiday edition is on (Christmas, Thanksgiving, New Year, Fourth of July). They twinkle gently only while you're stopped. The Cluster Themes setting is now called **Holiday editions** and covers every theme, not just Ribbon.
  - **Play demo starts faster:** it no longer reloads the layout to start or stop.
  - **Time zone names:** BMW's own settings list now shows the zone names (Not set (UTC), US Eastern, UTC+5:30 and so on) instead of number codes.
  - Not yet tested on a car.
- **Cluster Themes 0.16.0, HUD Widgets 0.13.0:**
  - **Directions on the HUD:** while a route runs, the next turn, its distance and the street or lanes show in a corner of every HUD layout, with "then" for a turn close behind and roundabout exits. Ported from Redline (cauliflowermossgrape/idrive7-apps, MIT). Works with CarPlay and Apple Maps; Waze over CarPlay sends the car no turns. Setting: While a route runs / Near turns / Off.
  - **Play demo:** a button on both apps' pages plays a 60-second show on the HUD or cluster while the car stands, with a DEMO tag. It stops as soon as the car moves, and nothing from it is kept. **Demo data On** now also switches back to the car's own data as soon as the car moves faster than 5 km/h.
  - **Shift lights count in:** they fill over about the last second before the shift point however fast the revs climb, and flash early by your reaction time, learned from your upshifts. The old fixed rpm band is still a choice. From Redline.
  - **Temperatures only when they matter** (off by default): oil and coolant only while cold, warming up or hot, coloured blue, yellow or red. The outside temperature turns blue at 3°C (37°F) and under.
  - **Holiday colours on the HUD:** Christmas (red, green and gold, the shift lights as a string of bulbs, MERRY CHRISTMAS while stopped), Thanksgiving, New Year and the Fourth of July, by the date. Nothing moves on the glass.
  - **Switch-off guard:** nothing new is put on the HUD or cluster while the car switches on or off, and the layers come down at switch-off, so cluster-render never counts a strike against the display. From Redline.
  - **Lighter G-meter:** the same picture with less than half the GPU uniforms, kept well inside what the cluster's graphics handle safely.
  - **Halloween is gone** from Ribbon's holiday editions. If you had picked it, Ribbon shows in its normal colours.
- **Cluster Themes 0.15.0, HUD Widgets 0.12.9:** a new Ribbon theme, calm and premium. One ribbon of light runs along under the top edge of the cluster and fills with the revs, cool white warming to amber and red, with a dot and a number at every thousand. The speed sits in the middle in big thin numbers, the gear in a small frame above it, and oil, coolant and boost on the left with range, fuel and outside temperature on the right. Ribbon has holiday editions: Christmas (the ribbon becomes a string of coloured bulbs that light up with the revs, with falling snow), Halloween, Thanksgiving, New Year and the Fourth of July, each with its own colours, a little artwork and a greeting. A new setting, **Holiday editions**, picks one or leaves it on Auto (the default), which puts on the right one by the date and goes back to plain Ribbon after. With Leave room for the driver camera on, the ribbon dips under the camera instead of being cut. The numbers use the Outfit font (SIL OFL, credit in NOTICE). HUD Widgets only gets the shared engine update. Not yet tested on a car.
- **Cluster Themes 0.14.9, HUD Widgets 0.12.8:** quieter logs. A layer that takes a moment to appear after a theme or layout loads (its pixels are still on their way to cluster-render) is normal and is no longer logged as a warning. The apps now warn only when a layer is still missing after 5 seconds, naming the part of the layout, and note when it shows up.
- **Cluster Themes 0.14.8:** a new setting, off by default: **Leave room for the driver camera**, for newer cars with a camera in the top middle of the cluster. The shift lights and rev bars of GT3, Track, Dyno and Rally become two mirrored wings either side of the camera that fill from the outer ends in towards it, Track's rpm numbers are left out and M's logo is hidden. Not yet tested on a car with a camera; please report how it lines up on yours.

## Nov 12 2026

- **Cluster Themes 0.14.7, HUD Widgets 0.12.7:** shift grades updated to match Redline 2.0.40. LIMITER now means within 25 rpm of the redline (it was 60, which caught good shifts near the shift point). Only shifts aimed at the shift point are graded: an everyday shift more than 1500 rpm under it, or one the gearbox made itself in D or S, is left out and the last grade stays on screen. When Redline 2.0.28 or newer is running, the shift lights and grades use Redline's own shift point for the gear you're in (it learns one per gear) and its grade, read from the file Redline shares for other apps (thanks @biscotit, issue #4). Without Redline, nothing changes.

## Nov 11 2026

- **Cluster Themes 0.14.6, HUD Widgets 0.12.6:** the Time zone (clock) setting now also lists named zones (US Eastern, Central, Mountain, Pacific, Alaska, Hawaii, Arizona, Canada Atlantic, Mexico, UK / Ireland / Portugal, Central Europe, Eastern Europe). A named zone switches to and from daylight saving by itself, so you set it once. The plain UTC offsets are still there for everywhere else. Night colours (Auto) now works out sunset for the zone you pick instead of one fixed US city. The apps' reads from the car's control units (boost, intake, fuel %, hybrid battery) now go through the kit's read-only link, which refuses anything that isn't a read before it leaves the head unit. New Cluster Themes setting, off by default: **Leave BMW's bottom strip clear** draws the theme only above BMW's own bottom strip (range, clock, belt light, P), squeezed to fit. One M car owner found that leaving the strip clear stopped BMW drawing black boxes over the theme (issue #5). Not yet tested on a car with this setting; please report how it works on yours. HUD Widgets now makes way for Redline: while Redline holds the HUD, HUD Widgets draws nothing, and it comes back by itself when Redline lets go (it uses the kit's HUD claim, the same one Cluster functions uses).
- **Cluster Themes 0.14.5, HUD Widgets 0.12.5:** a cluster theme and a HUD layout can show at the same time. cluster-render 0.5.1 and newer give the cluster its own screen, so the two apps no longer ask you to turn one off. On older cluster-render, where only one can show, they still take turns as before. Both apps also get new icons (sources in tools/icons/).
- **Cluster Themes 0.14.4, HUD Widgets 0.12.4:** two new settings. Time zone (clock): the head unit's clock runs on UTC, so the clock could show 5 to 7 hours off; pick your offset from UTC (for example UTC-5 for New York in winter) and the clock shows your time. Automatic keeps the old behaviour. Fuel: the gauge now asks the engine unit for the fuel level in % (standard OBD), which is right on any car; where the engine unit doesn't answer, it works it out from the litres the car reports and a new Fuel tank size setting (65 L on an X3, 59 L on a 3 Series). On cars with drive modes the apps don't know yet (M cars' Efficient, Sport and Sport+), the Settings page now shows the value the car sends, so it can be added.

## Nov 10 2026

- **Cluster Themes 0.14.3, HUD Widgets 0.12.3:** a new readout for plug-in hybrids (330e, X5 45e and others): Hybrid battery, the high-voltage battery's charge in %. Pick it for any readout box in Settings > Readouts. It is read from the car's battery unit only while a box shows it, and shows -- on a car without one. Not yet checked on a hybrid; please report how it reads on yours.
- **Cluster Themes 0.14.2, HUD Widgets 0.12.2:** Dyno rebuilt so it no longer blacks out the cluster. 0.14.1 split the tiles into smaller layers, but the car still restarted the cluster, so the trouble was the tile drawing itself. The tile frames now use the same drawing as the GT3 theme, which runs fine on the car, and each bar is its own small layer. A tile no longer turns red over its warning limit; its number flashes red instead.
- **Cluster Themes 0.14.1:** a first try at fixing the Dyno theme blacking out the cluster. Dyno drew every tile with one large shader over the whole cluster, and on the car that made the cluster's display drop and restart every few seconds, sometimes leaving it black. Each tile is now its own small layer over a plain black background, and Dyno draws steadily. If your cluster is stuck black, lock the car for a couple of minutes and it comes back.
- **Cluster Themes 0.14.1, HUD Widgets 0.12.1:** the layout check writes each warning once instead of on every reload, so the apps' logs keep their history.

## Nov 9 2026

- **Cluster Themes 0.14.0, HUD Widgets 0.12.0:** a better G-meter for Rally and Track. The dot turns amber from 0.5 g and red from 0.8 g and leaves a fading trail, an outline shows the most g reached this drive in every direction, and the meter has a bezel with ticks and finer rings. Under it (Rally) or beside it (Track): the g now, as left or right and accelerating or braking, and the best of the drive. A new G-meter tab on the center screen sets the range (0.8 to 2.0 g, 1.2 by default) and the trail length, holds the two swap switches ("swap accel / brake" is now "Brake on top"), shows the bests of the drive with a Reset button, and has a live copy of the meter.
- **HUD Widgets 0.11.0:** every layout spread out to the HUD's real edges. BMW's own height-adjust frame shows the picture reaching about 80 px further right than the layouts used, so they now run from x 120 to 680 instead of stopping at 600. Every layout also leaves the bottom-left corner empty, where BMW draws its speed and speed-limit sign and, in Sport, its own rev band, so no layout gets covered in any drive mode. Cruise's figures are bigger. The Window calibration frame shows the new edges.

## Nov 8 2026

- **Cluster Themes 0.13.0:** a new Dyno theme in BMW M colours: twelve readout tiles (rpm, speed, boost, oil, coolant, intake, cornering and braking g, gear, fuel, range, outside temperature) and tall Power and Torque tiles, each with a bar, and a rev bar across the top. A tile turns red while its oil, coolant or boost reading is over the warning limit. Every tile but the gear can show another sensor (the Readouts tab now lists long slot lists in two columns). The G-meter now moves the way the car accelerates (into the turn, up when speeding up), and two new settings swap left and right or accelerating and braking. G readings are smoothed over 0.15 s and a reading over 3 g is ignored. A readout set to intake air or boost now asks the engine unit for it (before, only Warm-up and readouts that named it did).
- **HUD Widgets 0.10.0:** the same G-meter changes and settings for the Track layout, and the same intake and boost fix for the readouts.

## Nov 7 2026

- **Cluster Themes 0.12.0:** three more themes. Rally (a segmented rev arc sweeping across the top, a huge gear, a G-meter, boost with a peak-hold bar), Retro 80s (amber seven-segment digits over their unlit 8s, a segmented rev bar and bar graphs for oil, water and fuel) and Cruise (calm and quiet: the speed and a row of range, fuel, outside temperature, average speed and the time). Track's readouts show the ° after a temperature again (0.11.0 dropped it), and a readout whose font can't draw a character switches to one that can. Credits for the Orbitron and DSEG7 fonts are in NOTICE.
- **HUD Widgets 0.9.0:** three more layouts. Track (shift lights, the gear and a G-meter), Cruise (range, outside temperature, average speed and the time) and Retro (amber seven-segment figures with bar graphs).
- **Cluster Themes 0.11.0:** four new themes. Minimal (just the speed, the gear and a fuel line), Roadster (two classic round dials with chrome rings), Track (a big gear, the four tyres, oil, coolant and boost) and Drag (a full-width shift bar and a 0 to 60 timer that keeps your best time). The Themes tab shows every theme in two rows. A readout can now show the intake air temperature, read from the engine unit.
- **HUD Widgets 0.8.0:** four new layouts. Minimal (built round BMW's own speed and speed-limit sign), Shift only, Boost (a gauge that holds the peak) and Warm-up (oil, coolant and intake air as bars until the engine is warm). The Layouts tab shows the cards in two rows.
- **Cluster Themes 0.10.0:** M gets a map version too: a window between the rev blades, with the gear and speed side by side under it. The map window in GT3 and Sport is narrower, so it ends before BMW's black gear box instead of running into it, and Sport's speed and gear move beside the map while its fuel and oil gauges step off it. M uses much less of cluster-render's picture memory (9.1 MiB instead of 13.2): on the car its speed unit, clock and oil numbers could go missing when the memory ran out. Picking a theme while HUD Widgets is on now asks whether to turn the HUD off.
- **HUD Widgets 0.7.0:** an Off card first among the layouts turns the HUD off in every drive mode. Picking a layout while a cluster theme is on asks whether to turn the theme off. The layout pictures show the day colours.
- **Cluster Themes 0.9.0:** a page of its own on the center screen instead of BMW's settings list: the themes with pictures, the readout boxes (pick any car sensor for each GT3 box), a model badge, the Waze map, alerts and settings. "Show Waze map inside the theme" replaces "Leave room for the map": Waze on Cluster draws its map inside GT3 or Sport, above BMW's own map view, so BMW's speed and gauges no longer show twice. Warnings flash a readout red over an oil, coolant or boost limit, a button tests the shift lights, and the colours dim after sunset.
- **HUD Widgets 0.6.0:** the same kind of page: layouts with pictures, the readouts, the HUD's position and size on the glass, colours, alerts and settings. Brighter, solid colours that read better on the glass, warnings, and the shift-light test.
- **Cluster Themes 0.8.4:** the M theme fills the panel: taller blades and cards that reach from the top of the screen to the bottom, bigger side groups, and black cards with a grey rim so BMW's black gear box no longer shows as a hole. New Map calibration theme for measuring the map cut-out on a photo.

## Nov 6 2026

- **Cluster Themes 0.8.2:** installs from the Store again. 0.8.1 (and 0.8.0) asked to read the car's M Drive gearbox display, which the car only sends as updates, so the head unit's app manager refused to install the app. It now only listens for those updates; the S or M next to the gear works as before.
- **Cluster Themes 0.8.1:** the M theme traced 1:1 off the M8 photo instead of restyled from it: the cards' curved top edge and big rounded corners, the blades' exact curve, width and ticks, the fuel and oil dials as the M8's thin glass brackets cut from the photo's own circles (a hatched chrome bezel, glass lit from the bottom up to the level, a red streak at the level and at the reserve or hot end), every number and label in a squared bold face like BMW's (Orbitron, open licence; S no longer reads as 8), and every readout at the photo's position and size. The only departures are forced by the X3: the setup rows are split round BMW's black box (two above it, two below), the badge is the M stripes alone, and the rev scale ends at 7.
- **Cluster Themes 0.8.0:** the M theme reworked from the car photos: near-black cards stretched to the panel's full height, round fuel and oil dials in the lower corners, taller rev blades, the gear with its shifter programme (D, S or M), the setup rows for all five drive modes (Individual shows as INDIVIDUAL: the car does not report what each part is set to), and the tyre block reading the car's own units (it showed 32 psi as 464 psi). The layer budget per theme is 24 after the car drew all sixteen probe layers of the calibration grid.
- **Cluster Themes 0.7.5:** the Sport and M rev scales end at 7000 rpm, like the M40i's own cluster (they read to 8 before). The red marks always cover at least the last 500 rpm, with the yellow ones in the 700 rpm before them.
- **Cluster Themes 0.7.4:** the M theme rebuilt against the M8 photo. Bowed glass rev blades with a red marker at the rpm, charcoal cards, white gear and speed, and the tyre pressure and temperature block (from the car's tyre monitor) in place of the G-meter.

## Nov 5 2026

- **Cluster Themes 0.7.3, HUD Widgets 0.5.3:** the calibration grids carry a line of text drawn by a shader from a glyph atlas, a test for a lighter way to draw readouts.
- **Cluster Themes 0.7.2, HUD Widgets 0.5.2:** the drawing engine can use several connections to cluster-render (8 layers each), counts the pixel memory a layout costs, and sends only the pixels of text that changed.
- **Cluster Themes 0.7.1, HUD Widgets 0.5.1:** the shift lights come on from 3000 rpm, so they are not dark when revving parked.
- **Cluster Themes 0.7.0:** the Dials theme is removed after the car test.
- **Cluster Themes 0.6.0, HUD Widgets 0.5.0:** fixes from the second car test. Every theme fits in the car's limit of 8 layers, backdrops are pure black (dark tints show on the panel), and nothing sits under the hood line or BMW's black gear box. The HUD layouts are fitted to the visible window measured from the grid photo.
- **Cluster Themes 0.5.1:** the M and Sport themes match BMW's own clusters.
- **Cluster Themes 0.5.0:** a Dials theme (removed again in 0.7.0), Sport restyled, 200 mph speed scale.

## Nov 4 2026

- **Cluster Themes 0.4.0:** Sport theme, after BMW's Live Cockpit view.
- **Cluster Themes 0.3.0:** M theme.
- **Cluster Themes 0.2.0, HUD Widgets 0.4.0:** fixes from the first car test. Shapes drew upside down, boost did not show (now read from the engine computer as a backup), and the rpm wobbled at idle. Both apps get an Off option and drive mode switching; the calibration grids are added.
- **Cluster Themes 0.1.0:** first release, with the GT3 race dash.
- **HUD Widgets 0.3.0:** Daily, Sport and Redline layouts.
