# Lane B scouting build (2026-12-27)
Built SCOUTING cheapest-first + high-value set as 7 zero-dep MIT crates, tests green ProArt+Thor identical numbers, GitHub public, crates.io via paced finisher (429-aware, 660s spacing; first attempt 10:22Z hit shared-queue 429, retry after 10:30:39 GMT):
- multivalued-logic (#1): Kleene/Lukasiewicz/Bochvar/Belnap one trait, exhaustive law verification, SQL-NULL interop. Finding: Bochvar absorption fails; excluded middle fails all four; self-implication only Lukasiewicz.
- anytime-valid (#7): e-values, Bernoulli betting e-process, Hoeffding CS, Ville type-I sim. Note: separate e-process duet lane also exists — merge/choose later.
- gaussian-eisenstein: Z[i]+Z[w] UFD factorization, norm certificates, grid-verified.
- pslq-stern-brocot: Stern-Brocot best approx (brute-force verified), CF convergents, integer relation via LLL embedding (documented honestly, not classic PSLQ iteration).
- entropy-estimators (#2): plug-in/Miller-Madow/jackknife/Chao-Shen, Renyi/min-entropy, corrected MI, honest refusal n<5K.
- certified-spectral-gap: residual eigenvalue enclosures + Cheeger bounds, cannot-certify state. Sequel: #5 mixing certificates.
- deadband-primitive: no-chatter theorem events <= 1+TV/width + receipt; Schmitt trigger.
Synergy: certificates-and-honesty family; Belnap pooling -> #9 coordination merge; spectral gap -> #5; deadband+anytime-valid -> drift monitors.
