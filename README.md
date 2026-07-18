<!-- Bilingue FR / EN -->

# ai-jobhunt-concierge

> A multi-agent, fan-out pipeline that turns a candidate profile into a complete, per-role application kit — CV, cover letter, company deep-research, interview prep — with an adversarial fact-check pass before anything ships.
>
> Un pipeline multi-agents qui transforme un profil candidat en kit de candidature complet par poste — CV, lettre, deep-research entreprise, prépa entretien — avec une passe de vérification adversariale avant livraison.

---

## English

### What it does

Given one candidate profile, the system builds, **for every target role**:

1. **Application package** — a CV and cover letter tailored to the specific posting (metrics left as clearly-marked placeholders to fill, never fabricated).
2. **Company dossier** — identity, recent situation, leadership, and *who is likely to interview you*, from public sources with citations.
3. **Interview readiness** — a full mock Q&A, a two-minute opening pitch, salary-negotiation angle, questions **you** ask to detect a toxic culture, dress code by sector (non-gendered), and day-of logistics.
4. **Adversarial verification** — an independent re-check of the risky facts (leadership names, financials, ownership) that catches stale or wrong claims *before* they reach the candidate.
5. **One hub page** — everything assembled into a single, mobile-first HTML kit (one link).

### Why it's different

- **Fan-out, then verify.** Each step is parallel agents; a final adversarial pass refutes claims rather than trusting them. In practice this caught things like "company X is owned by Y" when the acquisition was 18 months stale.
- **No fabrication.** Missing numbers become `[TO COMPLETE]` markers, not invented figures. The candidate stays defensible in the interview.
- **Sector-agnostic targeting.** A digital-marketing profile is matched across e-commerce, fintech, retail, travel, media — not boxed into one vertical.

### Pipeline

```
profile ──┬─▶ scan open roles (ATS-direct, zero LLM)
          ├─▶ per role: application package  ─┐
          ├─▶ per role: company deep-research ─┤─▶ adversarial verify ─▶ assemble hub kit (HTML)
          └─▶ per role: interview readiness   ─┘
```

### Use

1. Copy `examples/profile.example.json` and fill it with a real profile.
2. Run the workflows in `workflows/` (each is a documented fan-out you can adapt to your agent runner).
3. Render the kit with `assemble_kit.py` (Markdown fragments → one self-contained HTML page).

> Built on top of open-source job scanners (e.g. reverse ATS scanners) for role discovery; the value here is the packaging, research and verification layer.

---

## Français

### Ce que ça fait

À partir d'un seul profil candidat, le système construit, **pour chaque poste visé** :

1. **Package de candidature** — CV et lettre adaptés à l'annonce précise (les chiffres manquants restent des marqueurs à compléter, jamais inventés).
2. **Dossier entreprise** — identité, situation récente, dirigeants, et *qui va probablement te recevoir en entretien*, à partir de sources publiques sourcées.
3. **Prépa entretien** — mock Q&A complet, pitch d'ouverture, angle de négociation salariale, les questions que **toi** tu poses pour détecter une culture toxique, tenue par secteur (non genrée), logistique jour J.
4. **Vérification adversariale** — un re-check indépendant des faits risqués (noms de dirigeants, finances, actionnariat) qui attrape les erreurs *avant* qu'elles n'arrivent au candidat.
5. **Une page hub** — le tout assemblé en un kit HTML mobile-first (un seul lien).

### Pourquoi c'est différent

- **Fan-out, puis vérification.** Chaque étape = des agents en parallèle ; une passe adversariale finale *réfute* les affirmations au lieu de leur faire confiance. En pratique ça a attrapé un « la boîte X appartient à Y » périmé de 18 mois.
- **Zéro invention.** Les chiffres manquants deviennent des marqueurs `[À COMPLÉTER]`, pas des données inventées. Le candidat reste défendable en entretien.
- **Ciblage transversal.** Un profil digital marketing est matché à travers e-commerce, fintech, retail, voyage, média — pas enfermé dans une seule verticale.

### Utilisation

1. Copie `examples/profile.example.json` et remplis-le avec un vrai profil.
2. Lance les workflows de `workflows/` (chacun est un fan-out documenté, adaptable à ton runner d'agents).
3. Rends le kit avec `assemble_kit.py` (fragments Markdown → une page HTML autonome).

---

## Privacy & anonymisation

This repository ships **only** a fictional example profile (`Alex Martin`). No real personal data, employer data, or third-party documents are included. Adapt to your own use responsibly and use only public, sourced information for any real person or company.

## License

MIT — see [LICENSE](LICENSE).
