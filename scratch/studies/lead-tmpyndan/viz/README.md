# Activity studies for LEAD-502

Six analyses of how attention moves over the record, proposed in
conversation on 2026-12-14 and run the same day ("just do them all"). The
scripts are here; data and outputs stay in the scratchpad.

## Running

```
python3 -I scratch/tools/record_history/cli.py run --repo=. --out=$RH --keep_events=True
python3 -I scratch/studies/lead-tmpyndan/viz/build.py $RH $ATTRIB record $DS        # ATTRIB: git_attribution's attrib.csv
python3 -I scratch/studies/lead-tmpyndan/viz/run_attach.py $DS $OUT                 # 3
python3 -I scratch/studies/lead-tmpyndan/viz/run_hawkes.py $DS $OUT                 # 2 (--rhythm=False: flat baseline)
python3 -I scratch/studies/lead-tmpyndan/viz/fig_hawkes.py $DS $OUT
python3 -I scratch/studies/lead-tmpyndan/viz/figs.py $DS $OUT                       # 4, 5, 6
python3 -I scratch/studies/lead-tmpyndan/viz/embed.py $DS $OUT/embed.npz --step_days=10 --n_epochs=60  # 1, about 8 minutes
python3 -I scratch/studies/lead-tmpyndan/viz/page.py $DS $OUT
python3 -m pytest scratch/studies/lead-tmpyndan/viz
```

Needs numba, scipy, scikit-learn, umap-learn, leidenalg, python-igraph,
matplotlib, pandas, loguru, fire.

## Data

- **Activity.** record_history's events with mechanical, bot and sweep events
  dropped. Commits less than 30 minutes apart form a session, and an entry
  active in a session is one event at the session's start. The history
  walk includes branch commits, most of which name no pull request, so the
  session stands in for the batch. 15,624 events after creation, over
  14,317 entries and 79.5 days.
- **Graph.** Relations, timed by their add and remove events (19,698
  pairs), plus co-noting from the git attribution: entries noted on one
  occasion, weighted 1/(n-1).
- **Communities.** Leiden (RB modularity, resolution 1) on the tip graph and
  co-noting: 32 communities of 40 or more, and a periphery of 3,211
  isolates and small LIT–NOTE–THEORY clusters. Each is labelled by its
  commonest declared line and its most active entry.

## 3. Preferential attachment (`3-attachment.png`)

Weekly gain against state at the week's start, over 65,736 entry-weeks:

| gain | by in-degree | by past activity |
|---|---|---|
| new incoming relations | slope 0.99 ± 0.15 | 0.90 ± 0.15 |
| activity sessions | 0.41 ± 0.15 | 0.69 ± 0.08 |

Citation is close to Price's linear preference. Activity is sublinear
overall but curved: steep from in-degree 3 to 30, flat above. The kernel
does not separate age from degree.

## 2. Contagion (`2-hawkes.png`, `2-hawkes.json`)

A pooled exponential Hawkes model. Each entry's intensity is a baseline
for its community, plus excitation from four channels:

- its own activity, creation included (`self`);
- the activity of the entries it was linked to at the time, weighted by
  1/degree (`nbr`);
- the rest of its community (`comm`);
- everything else (`glob`).

The decay β is profiled over a grid; the best is β = 2 per day, a
half-life of about 8 hours. Two nulls, five draws each:

- *shift*: each entry's events are rotated within its own lifetime;
- *relabel*: within each day, events are dealt out again among the entries
  of the same creation week that already existed.

| channel | flat baseline | shift | daily-rhythm baseline | shift | relabel |
|---|---|---|---|---|---|
| self | 0.143 | 0.077–0.078 | **0.146** | 0.082–0.083 | 0.107–0.109 |
| nbr | 0.079 | 0.020–0.023 | 0.062 | 0.041–0.044 | 0.129–0.132 |
| comm | 0.131 | 0 | 0.000 | 0.118–0.138 | 0.000–0.002 |
| glob | 0.081 | 0–0.009 | 0.000 | 0.397–0.419 | 0 |

With a flat baseline every channel beats the shift null, and the model
seems to show contagion through links and communities. That is mostly
the record's daily rhythm: on a busy day everything is touched. With the
baseline scaled by the day's volume, the fit improves by 3,200 in
log-likelihood, and `comm` and `glob` fall to zero. A test with planted
rhythm and no excitation (`test_rhythm_baseline_absorbs_a_busy_day`)
shows the flat model making exactly this mistake.

What survives:

- **Self-excitation** beats both nulls. An entry touched is likelier to
  be touched again within hours: about 28 % of events, against 61 %
  baseline.
- **The neighbour channel is not established.** It beats the shift null,
  but the relabel null gives it twice the weight. The relabelled data
  also fit this model better than the real data (log-likelihood about
  −55,430 against −56,926). So the relabel produces structure that the
  model reads as neighbour excitation, and why is not yet understood.
  Until then, no claim of contagion through links.

## 4. Streamgraph (`4-streamgraph.png`)

Daily activity by community, the eight most active coloured. The largest
sessions:

| date | entries | work |
|---|---|---|
| 2026-11-12 | 839 | the exchange "luria experiment design" |
| 2026-11-22 | 580 | LEAD-041 work in progress |
| 2026-11-22 | 563 | a status review of the #743 batch |
| 2026-11-25 | 446 | retitling 236 arguments |
| 2026-12-04 | 455 | ten turns on will engineering |

Communities take turns. `pragmatic-transport` dominates October, and
`realizability` has one episode in early November.

## 5. Raster (`5-raster.png`)

The 200 most active entries. Kleinberg two-state bursts (s = 3, γ = 1) are
measured against the record's daily total, so a day busy for the whole
record is not a burst. That finds 76 bursts. Bursts come in blocks,
community by community: a community's hubs burst together.

## 6. Alluvial (`6-alluvial.png`)

Communities re-detected on the graph as it stood on 27 October and on
12 and 28 November, and at the tip: 23, 29, 35 and 36 communities of 60 or
more. The large communities persist, and the middle churns. The entries
that change community most are CASEs, which are applied across lines.

## 1. Weather map (`1-weather-map.html`)

A self-contained page:

- **Layout.** Positions come from AlignedUMAP on snapshots every 10 days (8
  layouts; SVD of the normalized adjacency, cosine metric; 60 epochs, since
  weekly snapshots at 200 epochs ran past half an hour), anchored on
  persisting entries and interpolated between snapshots. Communities
  interleave in small clumps rather than forming separate regions.
- **Colour.** The tip community.
- **Glow.** The fitted intensity of the rhythm model, on a 12-hour grid.
- **Controls.** Play, seek on the total-intensity strip, scroll to zoom,
  drag to pan, hover for an entry.

Read it with study 2 in mind. The glow is the baseline (the day's volume)
plus self-excitation. It is not evidence that attention spreads along
links.

## Caveats

- Ten weeks of history.
- Every session's events share one timestamp, so excitation within a
  session cannot be seen.
- The baseline rhythm is estimated from the same events.
- Communities are taken at the tip, except in study 6.
- The model has no age term.
